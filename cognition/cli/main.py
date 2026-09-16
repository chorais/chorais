from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any

from cognition.engine.contracts import ExecutionContext, GovernanceContext, PersonaModel
from cognition.engine.runtime import CognitionEngineRuntime
from cognition.provider.base import LLMClient
from cognition.provider.dispatcher import get_llm_client, resolve_provider_name
from cognition.provider.truncation import detect_truncation
from cognition.prompt_builder.persona import PersonaPromptBuilder
from cognition.cli.resolve import resolve_cluster_reference, resolve_persona_reference

# Import standardized argument parsing from chorais CLI utilities
try:
    from chorais.cli.argparse_utils import (
        add_global_versioning_flags,
        parse_args_with_standard_behavior,
        get_output_format_from_args_or_env,
        should_use_color,
        create_version_context_from_args,
        colorize_json_output,
    )
except ImportError:
    # Fallback if not available
    def add_global_versioning_flags(parser):
        parser.add_argument('--envelope-version', type=int, choices=[1, 2], default=1,
                          help='NatosEnvelope version (1=backward compat, 2=namespace-aware)')
        parser.add_argument('--namespace', type=str, default=None,
                          help='Abyss namespace prefix (format: prefix/identifier)')
        parser.add_argument('--output-format', type=str, choices=['json', 'yaml', 'text'], 
                          dest='output_format',
                          help='Output format (overrides CHORAIS_OUTPUT_FORMAT)')
        parser.add_argument('--no-color', action='store_true',
                          help='Disable ANSI color output')


def _default_persona_references() -> list[str]:
    return [
        "analyst@1.0",
        "core/researcher@1.0",
    ]


def _default_cluster_reference() -> str:
    return "arbiter@1.0"


def _build_client(args: argparse.Namespace) -> LLMClient:
    config = {
        "provider": args.config_provider,
    }
    selected = resolve_provider_name(args.provider, config=config)
    return get_llm_client(selected)


def _build_context(query: str) -> ExecutionContext:
    return ExecutionContext(
        execution_id="cli-execution-001",
        request_id="cli-request-001",
        input_payload={"query": query},
        user_intent="analysis",
        risk_level="medium",
        cluster_type="default",
        governance=GovernanceContext(
            profile_id="baseline",
            policy_version="1.0",
            rights={"execution_allowed": True},
        ),
        determinism_seed="cli-seed-001",
        routing_metadata={"route": "cli"},
    )


def _build_persona_prompt(
    runtime: CognitionEngineRuntime,
    persona_model: PersonaModel,
    context: ExecutionContext,
) -> dict[str, Any]:
    behaviour_state = runtime.behaviour.evaluate_pre_execution_behaviour(persona_model, context)
    effective_weights = runtime.weights.compose_persona_weights(persona_model, context)
    memory_snapshot = runtime.memory.allocate_persona_scope(
        context.execution_id,
        persona_model.persona_id,
        persona_model.memory_spec or {},
    )
    return dict(
        PersonaPromptBuilder().build(
            model=persona_model,
            context=context,
            effective_weights=effective_weights,
            behaviour_state=behaviour_state,
            memory_snapshot=memory_snapshot,
        )
    )


def run(args: argparse.Namespace) -> int:
    repo_root = Path(__file__).resolve().parents[2]
    runtime = CognitionEngineRuntime()

    persona_refs = [str(value) for value in args.persona]
    if not persona_refs:
        persona_refs = _default_persona_references()

    cluster_ref = str(args.cluster) if args.cluster else _default_cluster_reference()

    persona_models = [
        resolve_persona_reference(reference=reference, repo_root=repo_root)
        for reference in persona_refs
    ]

    cluster_model = resolve_cluster_reference(reference=cluster_ref, repo_root=repo_root)
    if not cluster_model.persona_ids:
        cluster_model = cluster_model.__class__(
            cluster_id=cluster_model.cluster_id,
            version=cluster_model.version,
            cognition=dict(cluster_model.cognition),
            config=dict(cluster_model.config),
            persona_ids=[model.persona_id for model in persona_models],
            weights=cluster_model.weights,
            hooks_config=cluster_model.hooks_config,
            memory_spec=cluster_model.memory_spec,
            governance_spec=cluster_model.governance_spec,
            metadata=cluster_model.metadata,
        )

    context = _build_context(args.query)
    result = runtime.execute(cluster_model, persona_models, context)

    selected_persona = str(result.output_payload.get("selected_persona_id") or persona_models[0].persona_id)
    selected_model = next(
        (model for model in persona_models if model.persona_id == selected_persona),
        persona_models[0],
    )

    persona_prompt = _build_persona_prompt(runtime, selected_model, context)
    client = _build_client(args)
    llm_output = client.generate(persona_prompt)

    # Detect truncation in LLM output
    # Note: Empty output from operations like cross_reference (no sources found) is graceful,
    # not truncation. The truncation detector handles this by checking for empty content
    # and not flagging it as truncated.
    truncation_info = detect_truncation(
        content=llm_output,
        max_tokens=None,  # Will be set by provider if available
    )
    
    # Warn user if truncation is detected
    if truncation_info.truncation_detected:
        warning = (
            f"\n⚠️  OUTPUT TRUNCATION DETECTED\n"
            f"   Reason: {truncation_info.truncation_reason}\n"
            f"   Content length: {truncation_info.content_length} chars\n"
        )
        if truncation_info.suggested_action:
            warning += f"   Suggested action: {truncation_info.suggested_action}\n"
        sys.stderr.write(warning)

    print(f"selected_persona={selected_model.persona_id}")
    print(f"llm_output={llm_output}")
    print(f"truncation_detected={truncation_info.truncation_detected}")
    if truncation_info.truncation_reason:
        print(f"truncation_reason={truncation_info.truncation_reason}")
    if truncation_info.suggested_action:
        print(f"suggested_action={truncation_info.suggested_action}")
    print(f"trace_hash={result.trace_hash}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Run cognition engine with a selected LLM provider")
    
    # Add global versioning flags
    add_global_versioning_flags(parser)
    
    parser.add_argument(
        "--provider",
        choices=["openai", "azure", "local", "gemini", "claude", "ollama", "vllm"],
        default="",
    )
    parser.add_argument(
        "--persona",
        action="append",
        default=[],
        help="Persona reference (name@version, namespace/name@version, stdlib:, workspace:, plugin:, path:)",
    )
    parser.add_argument(
        "--cluster",
        default="",
        help="Cluster reference (name@version, namespace/name@version, stdlib:, workspace:, plugin:, path:)",
    )
    parser.add_argument("--query", default="Assess deterministic cognition pipeline state")

    parser.add_argument("--config-provider", default="", help="Fallback provider from config semantics")
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    return run(args)


if __name__ == "__main__":
    raise SystemExit(main())
