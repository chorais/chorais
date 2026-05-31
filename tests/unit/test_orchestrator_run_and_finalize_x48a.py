"""Unit tests for X.4.8.A — run_and_finalize orchestrator entrypoint."""

from __future__ import annotations

import unittest
from datetime import datetime, timezone
from types import SimpleNamespace

from chorais.execution.orchestrator import ScenaOrchestratorRuntime
from chorais.orchestrator.models import ExecutionGraph, OrchestratorSignal, OrchestratorStage


class _Ingress:
    def route(self, context, text: str):
        context.metadata.setdefault("ingress", {})["routed_text"] = text
        return SimpleNamespace(is_allowed=True, policy_applied="default")


class _SafetyAllow:
    def evaluate(self, context, text: str):
        context.metadata.setdefault("safety", {})["checked"] = text
        return SimpleNamespace(is_safe=True, violations=tuple())


class _SafetyBlock:
    def evaluate(self, context, text: str):
        context.metadata.setdefault("safety", {})["checked"] = text
        return SimpleNamespace(is_safe=False, violations=tuple())


class _GovernorAllow:
    def check_and_gate(self, context, usage):
        context.metadata.setdefault("governor", {})["provider"] = usage.provider_name
        return SimpleNamespace(is_allowed=True, reason="ok")


class _GovernorBlock:
    def check_and_gate(self, context, usage):
        context.metadata.setdefault("governor", {})["provider"] = usage.provider_name
        return SimpleNamespace(is_allowed=False, reason="blocked")


class _Provider:
    def invoke(self, context, text: str):
        context.metadata.setdefault("provider", {})["final_output"] = "final answer"
        return {"output_text": "final answer", "provider_name": "openai"}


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


class TestOrchestratorRunAndFinalizeX48A(unittest.TestCase):
    def test_orchestrator_run_and_finalize_happy_path(self) -> None:
        runtime = ScenaOrchestratorRuntime(
            ingress_runtime=_Ingress(),
            safety_runtime=_SafetyAllow(),
            governor_runtime=_GovernorAllow(),
            provider_runtime=_Provider(),
            memory_runtime=_Memory(),
        )
        ctx = _context()

        payload = runtime.run_and_finalize(ctx, _signal(), _graph())

        self.assertIsInstance(payload, dict)
        assert isinstance(payload, dict)
        self.assertTrue(payload["allowed"])
        self.assertEqual(payload["output"], "final answer")
        self.assertIn("final", ctx.metadata["orchestrator"])

    def test_orchestrator_run_and_finalize_blocked_by_safety(self) -> None:
        runtime = ScenaOrchestratorRuntime(
            ingress_runtime=_Ingress(),
            safety_runtime=_SafetyBlock(),
            governor_runtime=_GovernorAllow(),
            provider_runtime=_Provider(),
            memory_runtime=_Memory(),
        )

        payload = runtime.run_and_finalize(_context(), _signal(), _graph())

        self.assertIsInstance(payload, dict)
        assert isinstance(payload, dict)
        self.assertFalse(payload["allowed"])
        self.assertEqual(payload["blocked_at_stage"], "safety")
        self.assertIsNone(payload["output"])

    def test_orchestrator_run_and_finalize_blocked_by_governor(self) -> None:
        runtime = ScenaOrchestratorRuntime(
            ingress_runtime=_Ingress(),
            safety_runtime=_SafetyAllow(),
            governor_runtime=_GovernorBlock(),
            provider_runtime=_Provider(),
            memory_runtime=_Memory(),
        )

        payload = runtime.run_and_finalize(_context(), _signal(), _graph())

        self.assertIsInstance(payload, dict)
        assert isinstance(payload, dict)
        self.assertFalse(payload["allowed"])
        self.assertEqual(payload["blocked_at_stage"], "ingress")
        self.assertIsNone(payload["output"])


if __name__ == "__main__":
    unittest.main()
