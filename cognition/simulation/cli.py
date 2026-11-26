from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from cognition.engine.contracts import ExecutionContext, GovernanceContext
from cognition.engine.runtime import CognitionEngineRuntime
from cognition.provider.dispatcher import get_llm_client, resolve_provider_name
from cognition.simulation.cluster_simulator import simulate_cluster_decision
from cognition.simulation.persona_scoring import score_personas_batch


def _default_persona_paths(repo_root: Path) -> list[Path]:
    return [
        repo_root / "chorais" / "x10" / "personas" / "bundles" / "analyst_core" / "persona.json",
        repo_root / "chorais" / "x10" / "personas" / "bundles" / "operator_guard" / "persona.json",
    ]


def _default_cluster_path(repo_root: Path) -> Path:
    return repo_root / "tests" / "fixtures" / "execution" / "minimal_cluster.json"


def _load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def _adapt_persona(raw: dict[str, Any]) -> dict[str, Any]:
    # SF-13 (AD-REAL-CHO-02-IDENTITY-EXCEPTIONS-01 §6, RECLASSIFIED): the
    # version fallbacks in these adapter functions are display-only defaults
    # for simulation tooling — Operational Metadata, not canonical registry identity.
    persona_id = str(raw.get("persona_id") or raw.get("name", "persona")).lower().replace(" ", "-")
    return {
        "persona_id": persona_id,
        "version": str(raw.get("version", "1.0.0")),
        "cognition": {
            "capabilities": raw.get("capabilities", {}),
            "provider_compatibility": raw.get("provider_compatibility", {}),
        },
        "config": {"required_output_fields": ["persona_id", "prompt", "input_payload"]},
        "weights": {"base": 1.0},
        "behaviour_config": {
            "active_modes": ["default"],
            "triggers": {"default": {"user_intent": "analysis"}},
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
        "cognition": {"mode": "simulation"},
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


def _build_context(query: str) -> ExecutionContext:
    return ExecutionContext(
        execution_id="simulation-execution-001",
        request_id="simulation-request-001",
        input_payload={"query": query},
        user_intent="analysis",
        risk_level="medium",
        cluster_type="default",
        governance=GovernanceContext(
            profile_id="baseline",
            policy_version="1.0",
            rights={"execution_allowed": True},
        ),
        determinism_seed="simulation-seed-001",
        routing_metadata={"route": "simulation"},
    )


def run(args: argparse.Namespace) -> int:
    repo_root = Path(__file__).resolve().parents[2]
    runtime = CognitionEngineRuntime()

    persona_paths = [Path(path) for path in args.persona] or _default_persona_paths(repo_root)
    cluster_path = Path(args.cluster) if args.cluster else _default_cluster_path(repo_root)

    persona_models = [runtime.load_persona(_adapt_persona(_load_json(path))) for path in persona_paths]
    cluster_model = runtime.load_cluster(
        _adapt_cluster(_load_json(cluster_path), [persona.persona_id for persona in persona_models])
    )

    provider_name = resolve_provider_name(args.provider, config={"provider": args.config_provider})
    provider = get_llm_client(provider_name)
    context = _build_context(args.query)

    persona_scores = score_personas_batch(
        persona_models=persona_models,
        context=context,
        provider=provider,
        behaviour_engine=runtime.behaviour,
        weight_engine=runtime.weights,
        memory_manager=runtime.memory,
    )

    report = simulate_cluster_decision(
        cluster_model=cluster_model,
        persona_scores=persona_scores,
        context=context,
    )

    print("persona_scores=")
    for item in report["ranked_personas"]:
        print(
            f"- {item['persona_id']}: score={item['score']:.4f} flags={','.join(item['flags']) if item['flags'] else 'none'}"
        )

    print(f"consensus={report['consensus_winner']}")
    print(f"selected_persona={report['selected_persona']}")
    print(f"dissent_ratio={report['dissent_ratio']:.4f}")
    print("evaluation_summary=")
    print(json.dumps(report["metrics"], sort_keys=True, indent=2))
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Run cognition simulation and evaluation")
    parser.add_argument("--provider", choices=["openai", "azure", "local", "gemini", "claude"], default="")
    parser.add_argument("--config-provider", default="")
    parser.add_argument("--persona", action="append", default=[], help="Path to persona bundle JSON")
    parser.add_argument("--cluster", default="", help="Path to cluster fixture JSON")
    parser.add_argument("--query", default="Assess simulation quality")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    return run(args)
