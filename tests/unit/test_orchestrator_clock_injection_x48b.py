"""Unit tests for X.4.8.B — deterministic clock injection in orchestrator runtime."""

from __future__ import annotations

import unittest
from datetime import datetime, timezone
from types import SimpleNamespace

from chorais.execution.orchestrator import (
    FixedClock,
    OrchestratorErrorHandler,
    OrchestratorFinalizationRuntime,
    ScenaOrchestratorRuntime,
)
from chorais.orchestrator.models import ExecutionGraph, OrchestratorSignal, OrchestratorStage


class _Ingress:
    def route(self, context, text: str):
        context.metadata.setdefault("ingress", {})["routed_text"] = text
        return SimpleNamespace(is_allowed=True, policy_applied="default")


class _Safety:
    def evaluate(self, context, text: str):
        context.metadata.setdefault("safety", {})["evaluated_text"] = text
        return SimpleNamespace(is_safe=True, violations=tuple())


class _Governor:
    def check_and_gate(self, context, usage):
        context.metadata.setdefault("governor", {})["provider"] = usage.provider_name
        return SimpleNamespace(is_allowed=True, reason="ok")


class _Provider:
    def invoke(self, context, text: str):
        output = f"output:{text}"
        context.metadata.setdefault("provider", {})["final_output"] = output
        return {"output_text": output, "provider_name": "openai"}


class _Memory:
    def execute(self, context, payload):
        context.metadata.setdefault("memory", {})["payload"] = payload
        return SimpleNamespace(text="memory")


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


def _graph() -> ExecutionGraph:
    stages = [
        OrchestratorStage("ingress", "ingress", order=0),
        OrchestratorStage("safety", "safety", order=1),
        OrchestratorStage("governor", "governor", order=2),
        OrchestratorStage("provider", "provider", order=3),
        OrchestratorStage("finalize", "finalize", order=4),
    ]
    transitions = {
        "ingress": ["safety"],
        "safety": ["governor"],
        "governor": ["provider"],
        "provider": ["finalize"],
        "finalize": [],
    }
    return ExecutionGraph(stages=stages, transitions=transitions, entrypoint="ingress")


class TestOrchestratorClockInjectionX48B(unittest.TestCase):
    def test_fixed_clock_produces_replay_equal_decision_and_payload(self) -> None:
        fixed_time = datetime(2026, 1, 1, 12, 0, tzinfo=timezone.utc)

        def run_once():
            clock = FixedClock(fixed_time)
            runtime = ScenaOrchestratorRuntime(
                ingress_runtime=_Ingress(),
                safety_runtime=_Safety(),
                governor_runtime=_Governor(),
                provider_runtime=_Provider(),
                memory_runtime=_Memory(),
                clock=clock,
            )
            ctx = _context()
            decision = runtime.run(ctx, _signal(), _graph())
            payload = runtime.run_and_finalize(_context(), _signal(), _graph())
            return decision.to_dict(), payload, ctx.metadata["orchestrator"]

        decision_a, payload_a, orchestrator_meta_a = run_once()
        decision_b, payload_b, orchestrator_meta_b = run_once()

        self.assertEqual(decision_a, decision_b)
        self.assertEqual(payload_a, payload_b)
        self.assertEqual(orchestrator_meta_a, orchestrator_meta_b)
        self.assertEqual(decision_a["timestamp"], fixed_time.isoformat())

    def test_error_handler_uses_injected_clock_for_error_and_escalation_timestamps(self) -> None:
        fixed_time = datetime(2026, 1, 2, 0, 0, tzinfo=timezone.utc)
        handler = OrchestratorErrorHandler(clock=FixedClock(fixed_time))
        stage = OrchestratorStage("provider", "provider", order=0)
        ctx = _context()

        err = handler.handle_stage_error(ctx, stage, RuntimeError("boom"))
        handler.record_escalation(ctx, stage, err)

        self.assertEqual(err.timestamp.isoformat(), fixed_time.isoformat())
        escalations = ctx.metadata["orchestrator"].get("escalations", [])
        self.assertEqual(len(escalations), 1)
        self.assertEqual(escalations[0]["timestamp"], fixed_time.isoformat())

    def test_finalization_runtime_accepts_clock_dependency(self) -> None:
        fixed_time = datetime(2026, 1, 3, 0, 0, tzinfo=timezone.utc)
        runtime = OrchestratorFinalizationRuntime(clock=FixedClock(fixed_time))
        self.assertEqual(runtime.clock.now().isoformat(), fixed_time.isoformat())


if __name__ == "__main__":
    unittest.main()
