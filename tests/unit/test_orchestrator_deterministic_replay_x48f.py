"""Integration tests for X.4.8.F — deterministic replay with fixed clock and custom stages."""

from __future__ import annotations

import unittest
from datetime import datetime, timezone
from types import SimpleNamespace

from chorais.execution.orchestrator import (
    FixedClock,
    OrchestratorFinalizationRuntime,
    OrchestratorStageCoordinator,
    ScenaOrchestratorRuntime,
)
from chorais.orchestrator.models import ExecutionGraphCursor, OrchestratorSignal


class _Ingress:
    def route(self, context, text: str):
        ingress = context.metadata.setdefault("ingress", {})
        ingress["routed_text"] = f"{text}|ingress"
        return SimpleNamespace(is_allowed=True, policy_applied="default")


class _Safety:
    def evaluate(self, context, text: str):
        safety = context.metadata.setdefault("safety", {})
        safety["evaluated_text"] = text
        return SimpleNamespace(is_safe=True, violations=tuple(), reason="ok")


class _Governor:
    def check_and_gate(self, context, usage):
        governor = context.metadata.setdefault("governor", {})
        governor["provider_name"] = usage.provider_name
        return SimpleNamespace(is_allowed=True, reason="ok")


class _Provider:
    def invoke(self, context, text: str):
        output = f"provider:{text}"
        provider = context.metadata.setdefault("provider", {})
        provider["final_output"] = output
        return SimpleNamespace(provider_name="openai", output_text=output)


class _Memory:
    def execute(self, context, payload):
        memory = context.metadata.setdefault("memory", {})
        memory["query"] = payload.get("query") if isinstance(payload, dict) else None
        return SimpleNamespace(text=f"memory:{memory['query']}")


def _signal() -> OrchestratorSignal:
    return OrchestratorSignal(
        text="hello",
        source="user",
        metadata={
            "token_usage": {
                "input_tokens": 1,
                "output_tokens": 0,
                "total_tokens": 1,
                "provider_name": "openai",
            }
        },
        timestamp=datetime(2026, 1, 1, tzinfo=timezone.utc),
    )


def _context() -> SimpleNamespace:
    return SimpleNamespace(
        scena_context=SimpleNamespace(
            resources_effective_ir=SimpleNamespace(name="MainScena"),
            orchestrator_response_mode="structured",
        ),
        metadata={"orchestrator": {}, "governance": {"profile_id": "default"}},
        persona_id="Persona@A",
        cluster_id="Cluster@A",
    )


def _core_scena_config() -> dict[str, object]:
    stages = [
        {"name": "ingress", "stage_type": "ingress"},
        {"name": "safety", "stage_type": "safety"},
        {"name": "governor", "stage_type": "governor"},
        {"name": "provider", "stage_type": "provider"},
        {"name": "memory", "stage_type": "memory"},
        {"name": "persona", "stage_type": "persona", "metadata": {"transition_to": "Persona@B"}},
        {"name": "cluster", "stage_type": "cluster", "metadata": {"transition_to": "Cluster@B"}},
        {"name": "finalize", "stage_type": "finalize"},
    ]
    transitions = {
        "ingress": ["safety"],
        "safety": ["governor"],
        "governor": ["provider"],
        "provider": ["memory"],
        "memory": ["persona"],
        "persona": ["cluster"],
        "cluster": ["finalize"],
        "finalize": [],
    }
    return {
        "name": "MainScena",
        "stages": stages,
        "transitions": transitions,
        "entrypoint": "ingress",
    }


def _core_plus_custom_scena_config() -> dict[str, object]:
    stages = [
        {"name": "ingress", "stage_type": "ingress"},
        {"name": "safety", "stage_type": "safety"},
        {"name": "governor", "stage_type": "governor"},
        {"name": "provider", "stage_type": "provider"},
        {"name": "analytics", "stage_type": "custom:analytics", "rank": 4},
        {"name": "memory", "stage_type": "memory"},
        {"name": "persona", "stage_type": "persona", "metadata": {"transition_to": "Persona@B"}},
        {"name": "cluster", "stage_type": "cluster", "metadata": {"transition_to": "Cluster@B"}},
        {"name": "finalize", "stage_type": "finalize"},
    ]
    transitions = {
        "ingress": ["safety"],
        "safety": ["governor"],
        "governor": ["provider"],
        "provider": ["analytics"],
        "analytics": ["memory"],
        "memory": ["persona"],
        "persona": ["cluster"],
        "cluster": ["finalize"],
        "finalize": [],
    }
    return {
        "name": "MainScena",
        "stages": stages,
        "transitions": transitions,
        "entrypoint": "ingress",
        "custom_stage_ranks": {"custom:analytics": 4},
    }


def _run_once(
    scena_config: dict[str, object],
    *,
    custom_handlers: dict[str, object] | None = None,
) -> tuple[dict[str, object], dict[str, object], dict[str, object]]:
    clock = FixedClock(datetime(2026, 1, 1, 12, 0, tzinfo=timezone.utc))
    coordinator = OrchestratorStageCoordinator()
    graph = coordinator.build_graph(scena_config)
    cursor = coordinator.build_cursor(graph)
    if not isinstance(cursor, ExecutionGraphCursor):
        raise AssertionError("Expected ExecutionGraphCursor")

    runtime = ScenaOrchestratorRuntime(
        ingress_runtime=_Ingress(),
        safety_runtime=_Safety(),
        governor_runtime=_Governor(),
        provider_runtime=_Provider(),
        memory_runtime=_Memory(),
        custom_stage_handlers=custom_handlers,  # type: ignore[arg-type]
        clock=clock,
    )
    finalization = OrchestratorFinalizationRuntime(clock=clock)
    context = _context()
    decision = runtime.run(context, _signal(), graph)
    payload = finalization.finalize(context, decision)
    if not isinstance(payload, dict):
        raise AssertionError("Expected structured payload")
    return decision.to_dict(), payload, context.metadata["orchestrator"]


class TestOrchestratorDeterministicReplayX48F(unittest.TestCase):
    def test_replay_determinism_core_only_scena_with_fixed_clock(self) -> None:
        decision_a, payload_a, orchestrator_meta_a = _run_once(_core_scena_config())
        decision_b, payload_b, orchestrator_meta_b = _run_once(_core_scena_config())

        self.assertEqual(decision_a, decision_b)
        self.assertEqual(payload_a, payload_b)

        self.assertEqual(
            orchestrator_meta_a.get("stages_executed"),
            orchestrator_meta_b.get("stages_executed"),
        )
        self.assertEqual(orchestrator_meta_a.get("final"), orchestrator_meta_b.get("final"))

    def test_replay_determinism_core_plus_custom_scena_with_fixed_clock(self) -> None:
        def analytics_handler(context, stage, signal):
            analytics = context.metadata.setdefault("analytics", {})
            analytics["analytics_result"] = "ok"
            analytics["stage_name"] = stage.name
            analytics["text_hash"] = f"len:{len(signal.text)}"
            return {
                "is_success": True,
                "analytics_result": "ok",
                "stage": stage.name,
                "text_hash": f"len:{len(signal.text)}",
            }

        handlers = {"custom:analytics": analytics_handler}

        decision_a, payload_a, orchestrator_meta_a = _run_once(
            _core_plus_custom_scena_config(),
            custom_handlers=handlers,
        )
        decision_b, payload_b, orchestrator_meta_b = _run_once(
            _core_plus_custom_scena_config(),
            custom_handlers=handlers,
        )

        self.assertEqual(decision_a, decision_b)
        self.assertEqual(payload_a, payload_b)

        self.assertEqual(
            orchestrator_meta_a.get("stages_executed"),
            orchestrator_meta_b.get("stages_executed"),
        )
        self.assertEqual(orchestrator_meta_a.get("final"), orchestrator_meta_b.get("final"))

        stages_a = decision_a["stage_results"]
        stages_b = decision_b["stage_results"]
        names_a = [stage["stage"]["name"] for stage in stages_a]
        names_b = [stage["stage"]["name"] for stage in stages_b]
        self.assertEqual(names_a, names_b)
        self.assertIn("analytics", names_a)

        idx = names_a.index("analytics")
        self.assertEqual(stages_a[idx]["stage"]["stage_type"], "custom:analytics")
        self.assertEqual(stages_b[idx]["stage"]["stage_type"], "custom:analytics")
        self.assertEqual(stages_a[idx]["output"], stages_b[idx]["output"])
        self.assertEqual(stages_a[idx]["metadata"], stages_b[idx]["metadata"])


if __name__ == "__main__":
    unittest.main()
