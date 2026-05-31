"""Unit tests for X.4.8.5 — orchestrator finalization runtime."""

from __future__ import annotations

import unittest
from datetime import datetime, timezone
from types import SimpleNamespace

from chorais.execution.orchestrator import OrchestratorFinalizationRuntime
from chorais.orchestrator.models import (
    OrchestratorDecision,
    OrchestratorError,
    OrchestratorStage,
    OrchestratorStageResult,
)
from chorais.providers.models import ProviderResponse


def _stage(name: str, stage_type: str, order: int) -> OrchestratorStage:
    return OrchestratorStage(name=name, stage_type=stage_type, order=order)


def _result(
    name: str,
    stage_type: str,
    order: int,
    success: bool,
    output=None,
    errors=(),
) -> OrchestratorStageResult:
    return OrchestratorStageResult(
        stage=_stage(name, stage_type, order),
        is_success=success,
        output=output,
        errors=errors,
        timestamp=datetime(2026, 1, 1, tzinfo=timezone.utc),
    )


def _context(mode: str = "structured") -> SimpleNamespace:
    return SimpleNamespace(
        scena_context=SimpleNamespace(
            resources_effective_ir=SimpleNamespace(name="MainScena"),
            orchestrator_response_mode=mode,
        ),
        metadata={"orchestrator": {}, "governance": {"profile_id": "default"}},
    )


class TestOrchestratorFinalizationRuntimeX485(unittest.TestCase):
    def setUp(self) -> None:
        self.runtime = OrchestratorFinalizationRuntime()

    def test_extract_primary_output_prefers_finalize_then_provider_then_memory(self) -> None:
        provider = ProviderResponse(
            provider_name="openai",
            model_name="gpt-4.1",
            output_text="provider text",
            raw_output={},
            latency_ms=2.0,
        )
        decision = OrchestratorDecision(
            is_allowed=True,
            stage_results=[
                _result("provider", "provider", 1, True, output=provider),  # type: ignore[arg-type]
                _result("memory", "memory", 2, True, output={"content": "memory text"}),
                _result("finalize", "finalize", 3, True, output="final text"),
            ],  # type: ignore[arg-type]
            metadata={"scena_name": "MainScena"},
            timestamp=datetime(2026, 1, 1, tzinfo=timezone.utc),
        )

        self.assertEqual(self.runtime.extract_primary_output(decision), "final text")

        decision_no_finalize = OrchestratorDecision(
            is_allowed=True,
            stage_results=[
                _result("provider", "provider", 1, True, output=provider),  # type: ignore[arg-type]
                _result("memory", "memory", 2, True, output={"content": "memory text"}),
            ],  # type: ignore[arg-type]
            metadata={"scena_name": "MainScena"},
            timestamp=datetime(2026, 1, 1, tzinfo=timezone.utc),
        )
        self.assertEqual(self.runtime.extract_primary_output(decision_no_finalize), "provider text")

        decision_memory_only = OrchestratorDecision(
            is_allowed=True,
            stage_results=[
                _result("memory", "memory", 1, True, output={"content": "memory text"}),
            ],  # type: ignore[arg-type]
            metadata={"scena_name": "MainScena"},
            timestamp=datetime(2026, 1, 1, tzinfo=timezone.utc),
        )
        self.assertEqual(self.runtime.extract_primary_output(decision_memory_only), "memory text")

    def test_extract_primary_output_returns_none_when_blocked(self) -> None:
        decision = OrchestratorDecision(
            is_allowed=False,
            stage_results=[
                _result("safety", "safety", 0, False),
            ],  # type: ignore[arg-type]
            metadata={"blocked_at_stage": "safety"},
            timestamp=datetime(2026, 1, 1, tzinfo=timezone.utc),
        )
        self.assertIsNone(self.runtime.extract_primary_output(decision))

    def test_build_response_payload_includes_transitions_and_errors(self) -> None:
        err = OrchestratorError(
            error_type="safety",
            message="blocked",
            stage="safety",
            metadata={"detail": "x"},
            timestamp=datetime(2026, 1, 1, tzinfo=timezone.utc),
        )
        decision = OrchestratorDecision(
            is_allowed=False,
            stage_results=[
                _result("safety", "safety", 0, False, errors=(err,)),
            ],
            persona_transition=None,
            cluster_transition=None,
            metadata={"scena_name": "MainScena", "blocked_at_stage": "safety"},
            timestamp=datetime(2026, 1, 1, tzinfo=timezone.utc),
        )
        payload = self.runtime.build_response_payload(_context(), decision, None)

        self.assertFalse(payload["allowed"])
        self.assertIsNone(payload["output"])
        self.assertEqual(payload["blocked_at_stage"], "safety")
        self.assertEqual(payload["errors"][0]["type"], "safety")
        self.assertEqual(payload["metadata"]["scena"], "MainScena")

    def test_finalize_updates_context_metadata_and_returns_structured(self) -> None:
        decision = OrchestratorDecision(
            is_allowed=True,
            stage_results=[
                _result("finalize", "finalize", 0, True, output="hello"),
            ],
            persona_transition="Persona@B",
            cluster_transition="Cluster@B",
            metadata={"scena_name": "MainScena"},
            timestamp=datetime(2026, 1, 1, tzinfo=timezone.utc),
        )
        ctx = _context(mode="structured")

        result = self.runtime.finalize(ctx, decision)

        self.assertIsInstance(result, dict)
        assert isinstance(result, dict)
        self.assertEqual(result["output"], "hello")
        self.assertEqual(result["persona_transition"], "Persona@B")
        self.assertIn("final", ctx.metadata["orchestrator"])
        self.assertTrue(ctx.metadata["orchestrator"]["final"]["output_present"])

    def test_finalize_text_only_mode(self) -> None:
        decision = OrchestratorDecision(
            is_allowed=True,
            stage_results=[
                _result("provider", "provider", 0, True, output="plain text"),
            ],
            metadata={"scena_name": "MainScena"},
            timestamp=datetime(2026, 1, 1, tzinfo=timezone.utc),
        )

        result = self.runtime.finalize(_context(mode="text"), decision)
        self.assertEqual(result, "plain text")

    def test_finalize_blocked_text_contains_reason(self) -> None:
        err = OrchestratorError(
            error_type="governor",
            message="token budget exceeded",
            stage="governor",
            metadata={},
            timestamp=datetime(2026, 1, 1, tzinfo=timezone.utc),
        )
        decision = OrchestratorDecision(
            is_allowed=False,
            stage_results=[
                _result("governor", "governor", 0, False, errors=(err,)),
            ],
            metadata={"scena_name": "MainScena", "blocked_at_stage": "governor"},
            timestamp=datetime(2026, 1, 1, tzinfo=timezone.utc),
        )

        result = self.runtime.finalize(_context(mode="text"), decision)
        self.assertIn("governor", result)
        self.assertIn("token budget exceeded", result)

    def test_finalize_is_deterministic(self) -> None:
        decision = OrchestratorDecision(
            is_allowed=True,
            stage_results=[
                _result("finalize", "finalize", 0, True, output="stable"),
            ],
            metadata={"scena_name": "MainScena"},
            timestamp=datetime(2026, 1, 1, tzinfo=timezone.utc),
        )
        ctx_a = _context(mode="structured")
        ctx_b = _context(mode="structured")

        a = self.runtime.finalize(ctx_a, decision)
        b = self.runtime.finalize(ctx_b, decision)

        self.assertEqual(a, b)


if __name__ == "__main__":
    unittest.main()
