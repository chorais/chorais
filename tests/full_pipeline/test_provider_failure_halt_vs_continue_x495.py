"""Unit tests for X.4.9.5 — Provider Failure: Halt vs Continue.

This module validates deterministic scena-level branching when the provider
stage raises an exception. In halt mode the pipeline stops at provider; in
continue mode it proceeds through the remaining stages using a deterministic
provider-error fallback path.
"""

from __future__ import annotations

import unittest
from datetime import datetime, timezone

from chorais.orchestrator.models import OrchestratorSignal

from tests.fixtures.canonical_scenarios import clone_scenario
from tests.fixtures.canonical_signals import PROVIDER_FAILURE_SIGNAL
from tests.full_pipeline.fixtures.mocks import FailureConfig
from tests.full_pipeline.harness import (
    assert_full_pipeline_equal,
    build_test_context,
    build_test_orchestrator,
    run_full_pipeline,
)


def _provider_failing_signal() -> OrchestratorSignal:
    """Canonical provider-failing signal used for both policy branches."""
    return OrchestratorSignal(
        text=PROVIDER_FAILURE_SIGNAL,
        source="user",
        metadata={
            "token_usage": {
                "input_tokens": 3,
                "output_tokens": 0,
                "total_tokens": 3,
                "provider_name": "mock-provider",
            },
            "final_output": "provider_error_fallback",
        },
        timestamp=datetime(2026, 1, 1, tzinfo=timezone.utc),
    )


def _provider_failure_halt_scena() -> dict[str, object]:
    """Canonical scena that halts on provider exception."""
    return clone_scenario("provider_failure_halt")


def _provider_failure_continue_scena() -> dict[str, object]:
    """Canonical scena that continues after provider exception."""
    return clone_scenario("provider_failure_continue")


class TestProviderFailureHaltVsContinueX495(unittest.TestCase):
    """X.4.9.5 provider-failure integration tests for halt/continue branching."""

    def test_provider_failure_halts_pipeline_when_halt_mode_enabled(self) -> None:
        failures = FailureConfig(failures={"provider": "mock_provider_failure"})
        orchestrator = build_test_orchestrator(failures=failures)
        context = build_test_context()
        scena = _provider_failure_halt_scena()
        signal = _provider_failing_signal()

        run = run_full_pipeline(orchestrator, context, signal, scena)

        decision = run.decision
        self.assertFalse(decision.is_allowed)
        self.assertEqual(decision.metadata.get("blocked_at_stage"), "provider")
        self.assertEqual(
            [result.stage.name for result in decision.stage_results],
            ["ingress", "safety", "governor", "provider"],
        )

        provider_result = decision.stage_results[-1]
        self.assertFalse(provider_result.is_success)
        self.assertEqual(provider_result.errors[0].error_type, "provider")
        self.assertEqual(provider_result.errors[0].message, "mock_provider_failure")

        for namespace in ("memory", "persona", "cluster"):
            self.assertNotIn(namespace, context.metadata)

        payload = run.payload
        self.assertFalse(payload.get("allowed"))
        self.assertIsNone(payload.get("output"))
        self.assertEqual(payload.get("blocked_at_stage"), "provider")
        self.assertIn("mock_provider_failure", str(payload.get("errors", [])))

    def test_provider_failure_continues_pipeline_when_continue_mode_enabled(self) -> None:
        failures = FailureConfig(failures={"provider": "mock_provider_failure"})
        orchestrator = build_test_orchestrator(failures=failures)
        context = build_test_context()
        scena = _provider_failure_continue_scena()
        signal = _provider_failing_signal()

        run = run_full_pipeline(orchestrator, context, signal, scena)

        decision = run.decision
        self.assertTrue(decision.is_allowed)
        self.assertEqual(
            [result.stage.name for result in decision.stage_results],
            ["ingress", "safety", "governor", "provider", "memory", "persona", "cluster", "finalize"],
        )

        provider_result = decision.stage_results[3]
        self.assertFalse(provider_result.is_success)
        self.assertEqual(provider_result.errors[0].error_type, "provider")
        self.assertEqual(provider_result.errors[0].message, "mock_provider_failure")
        self.assertFalse(provider_result.metadata.get("halt_execution"))

        provider_meta = context.metadata.get("provider", {})
        self.assertEqual(provider_meta.get("reason"), "mock_provider_failure")
        self.assertTrue(provider_meta.get("failed"))

        memory_meta = context.metadata.get("memory", {})
        self.assertEqual(memory_meta.get("query"), "provider_error")
        self.assertEqual(memory_meta.get("source"), "provider_error")
        self.assertEqual(memory_meta.get("reason"), "mock_provider_failure")

        self.assertEqual(decision.persona_transition, "Persona@Fallback")
        self.assertEqual(decision.cluster_transition, "Cluster@Fallback")

        payload = run.payload
        self.assertTrue(payload.get("allowed"))
        self.assertEqual(payload.get("output"), "provider_error_fallback")
        self.assertEqual(payload.get("persona_transition"), "Persona@Fallback")
        self.assertEqual(payload.get("cluster_transition"), "Cluster@Fallback")

    def test_provider_failure_halt_mode_is_deterministic(self) -> None:
        scena = _provider_failure_halt_scena()
        signal = _provider_failing_signal()
        failures = FailureConfig(failures={"provider": "mock_provider_failure"})

        run1 = run_full_pipeline(
            build_test_orchestrator(failures=failures),
            build_test_context(),
            signal,
            scena,
        )
        run2 = run_full_pipeline(
            build_test_orchestrator(failures=failures),
            build_test_context(),
            signal,
            scena,
        )

        assert_full_pipeline_equal(run1, run2)

    def test_provider_failure_continue_mode_is_deterministic(self) -> None:
        scena = _provider_failure_continue_scena()
        signal = _provider_failing_signal()
        failures = FailureConfig(failures={"provider": "mock_provider_failure"})

        run1 = run_full_pipeline(
            build_test_orchestrator(failures=failures),
            build_test_context(),
            signal,
            scena,
        )
        run2 = run_full_pipeline(
            build_test_orchestrator(failures=failures),
            build_test_context(),
            signal,
            scena,
        )

        assert_full_pipeline_equal(run1, run2)


if __name__ == "__main__":
    unittest.main()