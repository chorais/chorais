"""Unit tests for X.4.8.4 — orchestrator error and escalation handling."""

from __future__ import annotations

import unittest
from datetime import datetime, timezone
from types import SimpleNamespace

from chorais.execution.orchestrator import OrchestratorErrorHandler, ScenaOrchestratorRuntime
from chorais.orchestrator.models import ExecutionGraph, OrchestratorSignal, OrchestratorStage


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


def _context(**policy_flags) -> SimpleNamespace:
    return SimpleNamespace(
        scena_context=SimpleNamespace(
            resources_effective_ir=SimpleNamespace(name="MainScena"),
            orchestrator_error_policy=policy_flags or {},
        ),
        metadata={"orchestrator": {}, "governance": {"profile_id": "default"}},
        persona_id="Persona@A",
        cluster_id="Cluster@A",
    )


class _IngressOk:
    def route(self, context, text: str):
        context.metadata.setdefault("ingress", {})["routed_text"] = text
        return SimpleNamespace(is_allowed=True, policy_applied="default")


class _IngressFail:
    def route(self, context, text: str):
        raise ValueError(f"bad ingress: {text}")


class _SafetyOk:
    def evaluate(self, context, text: str):
        return SimpleNamespace(is_safe=True, violations=tuple())


class _GovernorOk:
    def check_and_gate(self, context, usage):
        return SimpleNamespace(is_allowed=True, reason="ok")


class _GovernorBlock:
    def check_and_gate(self, context, usage):
        return SimpleNamespace(is_allowed=False, reason="token budget exceeded")


class _ProviderFail:
    def invoke(self, context, text: str):
        raise RuntimeError("provider down")


class _FinalizeMarkerMemory:
    def execute(self, context, payload):
        return SimpleNamespace(ok=True, payload=payload)


class TestOrchestratorErrorEscalationX484(unittest.TestCase):
    def test_handle_stage_error_converts_exception(self) -> None:
        handler = OrchestratorErrorHandler()
        stage = OrchestratorStage("provider", "provider", order=0)
        ctx = _context()
        ctx.metadata["provider"] = {"endpoint": "x"}

        err = handler.handle_stage_error(ctx, stage, RuntimeError("boom"))

        self.assertEqual(err.error_type, "provider")
        self.assertEqual(err.stage, "provider")
        self.assertEqual(err.metadata["exception_type"], "RuntimeError")
        self.assertEqual(err.metadata["scena_name"], "MainScena")

    def test_should_halt_rules_and_configurable_paths(self) -> None:
        handler = OrchestratorErrorHandler()
        stage = OrchestratorStage("provider", "provider", order=0)

        halt_err = handler.handle_stage_error(_context(), stage, RuntimeError("x"))
        self.assertTrue(handler.should_halt("provider", halt_err))

        continue_err = handler.handle_stage_error(
            _context(continue_on_provider_error=True),
            stage,
            RuntimeError("x"),
        )
        self.assertFalse(handler.should_halt("provider", continue_err))

        safety_stage = OrchestratorStage("safety", "safety", order=1)
        safety_err = handler.handle_stage_error(_context(), safety_stage, RuntimeError("x"))
        self.assertTrue(handler.should_halt("safety", safety_err))

    def test_record_escalation_appends_context_metadata(self) -> None:
        handler = OrchestratorErrorHandler()
        stage = OrchestratorStage("memory", "memory", order=0)
        ctx = _context()
        err = handler.handle_stage_error(ctx, stage, RuntimeError("memory fail"))

        handler.record_escalation(ctx, stage, err)

        escalations = ctx.metadata["orchestrator"].get("escalations", [])
        self.assertEqual(len(escalations), 1)
        self.assertEqual(escalations[0]["stage"], "memory")
        self.assertEqual(escalations[0]["error_type"], "memory")

    def test_run_stage_failure_produces_failed_stage_result(self) -> None:
        runtime = ScenaOrchestratorRuntime(
            ingress_runtime=_IngressFail(),
            safety_runtime=_SafetyOk(),
            governor_runtime=_GovernorOk(),
            provider_runtime=_ProviderFail(),
            memory_runtime=_FinalizeMarkerMemory(),
        )
        ctx = _context()

        graph = ExecutionGraph(
            stages=[
                OrchestratorStage("ingress", "ingress", order=0),
                OrchestratorStage("finalize", "finalize", order=1),
            ],  # type: ignore[arg-type]
            transitions={"ingress": ["finalize"], "finalize": []},
            entrypoint="ingress",
        )

        decision = runtime.run(ctx, _signal(), graph)

        self.assertFalse(decision.is_allowed)
        self.assertIsNone(decision.final_output)
        self.assertEqual(len(decision.stage_results), 1)
        failed = decision.stage_results[0]
        self.assertFalse(failed.is_success)
        self.assertEqual(len(failed.errors), 1)
        self.assertTrue(failed.metadata["halt_execution"])
        self.assertIsNotNone(failed.metadata["escalation"])
        self.assertEqual(decision.metadata["blocked_at_stage"], "ingress")
        self.assertIsNotNone(decision.metadata["error_summary"])

    def test_provider_error_can_continue_when_policy_allows(self) -> None:
        runtime = ScenaOrchestratorRuntime(
            ingress_runtime=_IngressOk(),
            safety_runtime=_SafetyOk(),
            governor_runtime=_GovernorOk(),
            provider_runtime=_ProviderFail(),
            memory_runtime=_FinalizeMarkerMemory(),
        )
        ctx = _context(continue_on_provider_error=True)

        graph = ExecutionGraph(
            stages=[
                OrchestratorStage("ingress", "ingress", order=0),
                OrchestratorStage("provider", "provider", order=1),
                OrchestratorStage("finalize", "finalize", order=2),
            ],  # type: ignore[arg-type]
            transitions={
                "ingress": ["provider"],
                "provider": ["finalize"],
                "finalize": [],
            },
            entrypoint="ingress",
        )

        decision = runtime.run(ctx, _signal(), graph)

        self.assertTrue(decision.is_allowed)
        self.assertEqual([r.stage.name for r in decision.stage_results], ["ingress", "provider", "finalize"])
        provider_result = decision.stage_results[1]
        self.assertFalse(provider_result.is_success)
        self.assertFalse(provider_result.metadata["halt_execution"])

    def test_non_exception_failure_uses_subsystem_reason_in_error_summary(self) -> None:
        runtime = ScenaOrchestratorRuntime(
            ingress_runtime=_IngressOk(),
            safety_runtime=_SafetyOk(),
            governor_runtime=_GovernorBlock(),
            provider_runtime=_ProviderFail(),
            memory_runtime=_FinalizeMarkerMemory(),
        )

        graph = ExecutionGraph(
            stages=[
                OrchestratorStage("ingress", "ingress", order=0),
                OrchestratorStage("safety", "safety", order=1),
                OrchestratorStage("governor", "governor", order=2),
                OrchestratorStage("finalize", "finalize", order=3),
            ],  # type: ignore[arg-type]
            transitions={
                "ingress": ["safety"],
                "safety": ["governor"],
                "governor": ["finalize"],
                "finalize": [],
            },
            entrypoint="ingress",
        )

        decision = runtime.run(_context(), _signal(), graph)

        self.assertFalse(decision.is_allowed)
        assert isinstance(decision.metadata.get("error_summary"), dict)
        self.assertEqual(decision.metadata["error_summary"]["stage"], "ingress")
        self.assertEqual(
            decision.metadata["error_summary"]["message"],
            "Governance denied stage execution: token budget exceeded",
        )


if __name__ == "__main__":
    unittest.main()
