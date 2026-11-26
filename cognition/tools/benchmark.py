from __future__ import annotations

import argparse
import json
import time
from pathlib import Path
from typing import Any

from cognition.engine.contracts import ExecutionContext, GovernanceContext
from cognition.engine.runtime import CognitionEngineRuntime


def _load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def _adapt_persona(raw: dict[str, Any]) -> dict[str, Any]:
    # SF-13 (AD-REAL-CHO-02-IDENTITY-EXCEPTIONS-01 §6, RECLASSIFIED): the
    # version fallbacks in these adapter functions are display-only defaults
    # for benchmark tooling — Operational Metadata, not canonical registry identity.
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
        "cognition": {"mode": "benchmark"},
        "config": {"output_type": "cluster_result"},
        "persona_ids": persona_ids,
        "weights": {"base": 1.0},
        "memory_spec": {
            "scope": "cluster",
            "retention": "ephemeral",
            "fields": ["cluster_state"],
        },
    }


def _build_context(run_id: int, query: str) -> ExecutionContext:
    return ExecutionContext(
        execution_id=f"benchmark-execution-{run_id:03d}",
        request_id=f"benchmark-request-{run_id:03d}",
        input_payload={"query": query},
        user_intent="analysis",
        risk_level="medium",
        cluster_type="default",
        governance=GovernanceContext(
            profile_id="baseline",
            policy_version="1.0",
            rights={"execution_allowed": True},
        ),
        determinism_seed=f"benchmark-seed-{run_id:03d}",
        routing_metadata={"route": "benchmark"},
    )


def _default_persona_paths(repo_root: Path) -> list[Path]:
    return [
        repo_root / "chorais" / "x10" / "personas" / "bundles" / "analyst_core" / "persona.json",
        repo_root / "chorais" / "x10" / "personas" / "bundles" / "operator_guard" / "persona.json",
    ]


def _default_cluster_path(repo_root: Path) -> Path:
    return repo_root / "tests" / "fixtures" / "execution" / "minimal_cluster.json"


def _wrap_stages(runtime: CognitionEngineRuntime, metrics: dict[str, list[float]]) -> None:
    stage_methods = [
        "_validate_input",
        "_run_pre_hooks",
        "_initialise_memory",
        "_evaluate_pre_behaviour",
        "_execute_personas",
        "_apply_epistemic_ops",
        "_apply_weights",
        "_aggregate_consensus",
        "_propagate_metadata",
        "_execute_cluster",
        "_evaluate_governance",
        "_finalise_trace",
    ]

    for name in stage_methods:
        original = getattr(runtime.orchestrator, name)

        def _wrapper(*args: Any, _name: str = name, _original: Any = original, **kwargs: Any) -> Any:
            start = time.perf_counter_ns()
            try:
                return _original(*args, **kwargs)
            finally:
                elapsed_ms = (time.perf_counter_ns() - start) / 1_000_000
                metrics.setdefault(_name, []).append(elapsed_ms)

        setattr(runtime.orchestrator, name, _wrapper)


def _compute_stats(samples: list[float]) -> dict[str, float]:
    ordered = sorted(samples)
    p95_index = int(0.95 * (len(ordered) - 1))
    return {
        "min_ms": round(ordered[0], 4),
        "mean_ms": round(sum(ordered) / len(ordered), 4),
        "max_ms": round(ordered[-1], 4),
        "p95_ms": round(ordered[p95_index], 4),
    }


def run_benchmark(args: argparse.Namespace) -> dict[str, Any]:
    repo_root = Path(__file__).resolve().parents[2]
    persona_paths = [Path(path) for path in args.persona] or _default_persona_paths(repo_root)
    cluster_path = Path(args.cluster) if args.cluster else _default_cluster_path(repo_root)

    persona_raw = [_load_json(path) for path in persona_paths]
    cluster_raw = _load_json(cluster_path)

    run_summaries: list[dict[str, Any]] = []
    stage_metrics: dict[str, list[float]] = {}

    for run_id in range(1, args.runs + 1):
        runtime = CognitionEngineRuntime()
        _wrap_stages(runtime, stage_metrics)

        personas = [runtime.load_persona(_adapt_persona(raw)) for raw in persona_raw]
        cluster = runtime.load_cluster(_adapt_cluster(cluster_raw, [persona.persona_id for persona in personas]))

        context = _build_context(run_id=run_id, query=args.query)
        start = time.perf_counter_ns()
        result = runtime.execute(cluster, personas, context)
        total_ms = (time.perf_counter_ns() - start) / 1_000_000
        run_summaries.append(
            {
                "run_id": run_id,
                "total_ms": round(total_ms, 4),
                "trace_hash": result.trace_hash,
                "selected_persona_id": result.output_payload.get("selected_persona_id", ""),
            }
        )

    return {
        "runs": args.runs,
        "query": args.query,
        "run_summaries": run_summaries,
        "stage_metrics": {name: _compute_stats(samples) for name, samples in sorted(stage_metrics.items())},
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Benchmark cognition orchestrator stages")
    parser.add_argument("--runs", type=int, default=5)
    parser.add_argument("--query", default="Benchmark deterministic cognition path")
    parser.add_argument("--persona", action="append", default=[], help="Path to persona bundle JSON")
    parser.add_argument("--cluster", default="", help="Path to cluster JSON")
    parser.add_argument("--json", action="store_true", dest="as_json", help="Emit compact JSON")
    parser.add_argument("--pretty", action="store_true", help="Emit indented JSON")
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    if args.runs <= 0:
        raise SystemExit("--runs must be > 0")

    payload = run_benchmark(args)
    if args.as_json:
        print(json.dumps(payload, sort_keys=True, separators=(",", ":")))
        return 0
    if args.pretty:
        print(json.dumps(payload, sort_keys=True, indent=2))
        return 0

    print(f"runs={payload['runs']}")
    for run in payload["run_summaries"]:
        print(
            f"run={run['run_id']} total_ms={run['total_ms']} selected_persona={run['selected_persona_id']}"
        )
    for stage, stats in payload["stage_metrics"].items():
        print(
            f"stage={stage} mean_ms={stats['mean_ms']} p95_ms={stats['p95_ms']} "
            f"min_ms={stats['min_ms']} max_ms={stats['max_ms']}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
