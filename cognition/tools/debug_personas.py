from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from cognition.engine.contracts import ExecutionContext, GovernanceContext
from cognition.engine.runtime import CognitionEngineRuntime
from cognition.prompt_builder.cluster import ClusterPromptBuilder
from cognition.prompt_builder.persona import PersonaPromptBuilder


def _load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def _adapt_persona(raw: dict[str, Any]) -> dict[str, Any]:
    # SF-13 (AD-REAL-CHO-02-IDENTITY-EXCEPTIONS-01 §6, RECLASSIFIED): the
    # version fallbacks in these adapter functions are display-only defaults
    # for debug tooling — Operational Metadata, not canonical registry identity.
    persona_id = str(raw.get("persona_id") or raw.get("name", "persona")).lower().replace(" ", "-")
    return {
        "persona_id": persona_id,
        "version": str(raw.get("version", "1.0.0")),
        "cognition": {"capabilities": raw.get("capabilities", {})},
        "config": {"required_output_fields": ["persona_id", "prompt", "input_payload"]},
        "weights": {"base": 1.0},
        "behaviour_config": {
            "active_modes": ["default"],
            "triggers": {"default": {"user_intent": "analysis"}},
        },
        "hooks_config": {
            "before_reasoning": ["pre_persona"],
            "after_reasoning": ["post_persona"],
        },
        "memory_spec": {
            "scope": "node",
            "retention": "ephemeral",
            "fields": ["working_set"],
        },
        "metadata": raw.get("metadata", {}),
    }


def _adapt_cluster(raw: dict[str, Any], persona_ids: list[str]) -> dict[str, Any]:
    return {
        "cluster_id": str(raw.get("cluster_id") or raw.get("name", "default_cognition_cluster")).lower(),
        "version": str(raw.get("version", "1.0.0")),
        "cognition": {"mode": "debug"},
        "config": {"output_type": "cluster_result"},
        "persona_ids": persona_ids,
        "weights": {"base": 1.0},
        "memory_spec": {
            "scope": "cluster",
            "retention": "ephemeral",
            "fields": ["cluster_state"],
        },
        "metadata": raw.get("metadata", {}),
    }


def _default_persona_paths(repo_root: Path) -> list[Path]:
    return [
        repo_root / "chorais" / "x10" / "personas" / "bundles" / "analyst_core" / "persona.json",
        repo_root / "chorais" / "x10" / "personas" / "bundles" / "operator_guard" / "persona.json",
    ]


def _default_cluster_path(repo_root: Path) -> Path:
    return repo_root / "tests" / "fixtures" / "execution" / "minimal_cluster.json"


def _build_context(query: str) -> ExecutionContext:
    return ExecutionContext(
        execution_id="persona-debug-execution-001",
        request_id="persona-debug-request-001",
        input_payload={"query": query},
        user_intent="analysis",
        risk_level="medium",
        cluster_type="default",
        governance=GovernanceContext(
            profile_id="baseline",
            policy_version="1.0",
            rights={"execution_allowed": True},
        ),
        determinism_seed="persona-debug-seed-001",
        routing_metadata={"route": "persona_debug"},
    )


def _build_persona_prompt(runtime: CognitionEngineRuntime, model: Any, context: ExecutionContext) -> dict[str, Any]:
    behaviour_state = runtime.behaviour.evaluate_pre_execution_behaviour(model, context)
    effective_weights = runtime.weights.compose_persona_weights(model, context)
    memory_snapshot = runtime.memory.allocate_persona_scope(
        context.execution_id,
        model.persona_id,
        model.memory_spec or {},
    )
    return dict(
        PersonaPromptBuilder().build(
            model=model,
            context=context,
            effective_weights=effective_weights,
            behaviour_state=behaviour_state,
            memory_snapshot=memory_snapshot,
        )
    )


def run_dashboard(args: argparse.Namespace) -> dict[str, Any]:
    repo_root = Path(__file__).resolve().parents[2]
    runtime = CognitionEngineRuntime()

    persona_paths = [Path(path) for path in args.persona] or _default_persona_paths(repo_root)
    cluster_path = Path(args.cluster) if args.cluster else _default_cluster_path(repo_root)

    persona_models = [
        runtime.load_persona(_adapt_persona(_load_json(path)))
        for path in persona_paths
    ]
    cluster_model = runtime.load_cluster(
        _adapt_cluster(_load_json(cluster_path), [model.persona_id for model in persona_models])
    )

    context = _build_context(args.query)
    dashboard: dict[str, Any] = {
        "cluster": {
            "cluster_id": cluster_model.cluster_id,
            "version": cluster_model.version,
            "persona_ids": list(cluster_model.persona_ids or []),
            "metadata": dict(cluster_model.metadata or {}),
        },
        "personas": [
            {
                "persona_id": model.persona_id,
                "version": model.version,
                "capabilities": sorted(dict(model.cognition.get("capabilities", {})).keys()),
                "metadata": dict(model.metadata or {}),
            }
            for model in persona_models
        ],
    }

    if args.dry_run:
        prompts: dict[str, Any] = {}
        for model in persona_models:
            if args.persona_id and model.persona_id != args.persona_id:
                continue
            prompts[model.persona_id] = _build_persona_prompt(runtime, model, context)

        cluster_prompt = ClusterPromptBuilder().build(
            model=cluster_model,
            context=context,
            candidates=[],
            propagated_metadata={"dry_run": True},
        )
        dashboard["dry_run"] = {
            "persona_prompts": prompts,
            "cluster_prompt": cluster_prompt,
        }

    return dashboard


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Inspect cognition personas, clusters, and prompts")
    parser.add_argument("--persona", action="append", default=[], help="Path to persona bundle JSON")
    parser.add_argument("--cluster", default="", help="Path to cluster JSON")
    parser.add_argument("--query", default="Inspect cognition debug dashboard")
    parser.add_argument("--dry-run", action="store_true", help="Include dry-run prompt payloads")
    parser.add_argument("--persona-id", default="", help="Restrict dry-run output to one persona id")
    parser.add_argument("--json", action="store_true", dest="as_json", help="Emit compact JSON")
    parser.add_argument("--pretty", action="store_true", help="Emit indented JSON")
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    payload = run_dashboard(args)

    if args.as_json:
        print(json.dumps(payload, sort_keys=True, separators=(",", ":")))
        return 0
    if args.pretty:
        print(json.dumps(payload, sort_keys=True, indent=2))
        return 0

    print(f"cluster={payload['cluster']['cluster_id']}")
    print("personas=")
    for persona in payload["personas"]:
        capabilities = ",".join(persona["capabilities"]) if persona["capabilities"] else "none"
        print(f"- {persona['persona_id']} (v{persona['version']}) caps={capabilities}")
    if "dry_run" in payload:
        print(f"dry_run_persona_prompts={len(payload['dry_run']['persona_prompts'])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
