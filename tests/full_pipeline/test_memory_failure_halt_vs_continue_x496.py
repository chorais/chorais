"""Unit tests for X.4.9.6 — Memory Failure: Halt vs Continue.

This module validates deterministic scena-level branching when the memory
stage raises an exception. In halt mode the pipeline stops at memory; in
continue mode it proceeds through persona/cluster/finalize using a deterministic
memory-error fallback path.
"""

from __future__ import annotations

import unittest
from datetime import datetime, timezone

from chorais.orchestrator.models import OrchestratorSignal

from tests.fixtures.canonical_scenarios import clone_scenario
from tests.fixtures.canonical_signals import MEMORY_FAILURE_SIGNAL
from tests.full_pipeline.fixtures.mocks import FailureConfig
from tests.full_pipeline.harness import (
    assert_full_pipeline_equal,
    build_test_context,
    build_test_orchestrator,
    run_full_pipeline,
)


def _memory_failing_signal() -> OrchestratorSignal:
    """Canonical memory-failing signal used for both policy branches."""
    return OrchestratorSignal(
        text=MEMORY_FAILURE_SIGNAL,
        source="user",
        metadata={
            "token_usage": {
                "input_tokens": 3,
                "output_tokens": 0,
                "total_tokens": 3,
                "provider_name": "mock-provider",
            },
            "final_output": "memory_error_fallback",
        },
        timestamp=datetime(2026, 1, 1, tzinfo=timezone.utc),
    )


def _memory_failure_halt_scena() -> dict[str, object]:
    """Canonical scena that halts on memory exception."""
    return clone_scenario("memory_failure_halt")


def _memory_failure_continue_scena() -> dict[str, object]:
    """Canonical scena that continues after memory exception."""
    return clone_scenario("memory_failure_continue")


class TestMemoryFailureHaltVsContinueX496(unittest.TestCase):
    """X.4.9.6 memory-failure integration tests for halt/continue branching."""

    def test_memory_failure_halts_pipeline_when_halt_mode_enabled(self) -> None:
        failures = FailureConfig(failures={"memory": "mock_memory_failure"})
        orchestrator = build_test_orchestrator(failures=failures)
        context = build_test_context()
        scena = _memory_failure_halt_scena()
        signal = _memory_failing_signal()

        run = run_full_pipeline(orchestrator, context, signal, scena)

        decision = run.decision
        self.assertFalse(decision.is_allowed)
        self.assertEqual(decision.metadata.get("blocked_at_stage"), "memory")
        self.assertEqual(
            [result.stage.name for result in decision.stage_results],
            ["ingress", "safety", "governor", "provider", "memory"],
        )

        memory_result = decision.stage_results[-1]
        self.assertFalse(memory_result.is_success)
        self.assertEqual(memory_result.errors[0].error_type, "memory")
        self.assertEqual(memory_result.errors[0].message, "mock_memory_failure")

        for namespace in ("persona", "cluster"):
            self.assertNotIn(namespace, context.metadata)

        payload = run.payload
        self.assertFalse(payload.get("allowed"))
        self.assertIsNone(payload.get("output"))
        self.assertEqual(payload.get("blocked_at_stage"), "memory")
        self.assertIn("mock_memory_failure", str(payload.get("errors", [])))

    def test_memory_failure_continues_pipeline_when_continue_mode_enabled(self) -> None:
        failures = FailureConfig(failures={"memory": "mock_memory_failure"})
        orchestrator = build_test_orchestrator(failures=failures)
        context = build_test_context()
        scena = _memory_failure_continue_scena()
        signal = _memory_failing_signal()

        run = run_full_pipeline(orchestrator, context, signal, scena)

        decision = run.decision
        self.assertTrue(decision.is_allowed)
        self.assertEqual(
            [result.stage.name for result in decision.stage_results],
            ["ingress", "safety", "governor", "provider", "memory", "persona", "cluster", "finalize"],
        )

        memory_result = decision.stage_results[4]
        self.assertFalse(memory_result.is_success)
        self.assertEqual(memory_result.errors[0].error_type, "memory")
        self.assertEqual(memory_result.errors[0].message, "mock_memory_failure")
        self.assertFalse(memory_result.metadata.get("halt_execution"))

        memory_meta = context.metadata.get("memory", {})
        self.assertEqual(memory_meta.get("reason"), "mock_memory_failure")
        self.assertTrue(memory_meta.get("failed"))
        self.assertEqual(memory_meta.get("source"), "memory_error")

        persona_meta = context.metadata.get("persona", {})
        self.assertEqual(persona_meta.get("source"), "memory_error")
        self.assertEqual(persona_meta.get("reason"), "mock_memory_failure")
        cluster_meta = context.metadata.get("cluster", {})
        self.assertEqual(cluster_meta.get("source"), "memory_error")
        self.assertEqual(cluster_meta.get("reason"), "mock_memory_failure")

        self.assertEqual(decision.persona_transition, "Persona@MemoryFallback")
        self.assertEqual(decision.cluster_transition, "Cluster@MemoryFallback")

        payload = run.payload
        self.assertTrue(payload.get("allowed"))
        self.assertEqual(payload.get("output"), "memory_error_fallback")
        self.assertEqual(payload.get("persona_transition"), "Persona@MemoryFallback")
        self.assertEqual(payload.get("cluster_transition"), "Cluster@MemoryFallback")

    def test_memory_failure_halt_mode_is_deterministic(self) -> None:
        scena = _memory_failure_halt_scena()
        signal = _memory_failing_signal()
        failures = FailureConfig(failures={"memory": "mock_memory_failure"})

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

    def test_memory_failure_continue_mode_is_deterministic(self) -> None:
        scena = _memory_failure_continue_scena()
        signal = _memory_failing_signal()
        failures = FailureConfig(failures={"memory": "mock_memory_failure"})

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