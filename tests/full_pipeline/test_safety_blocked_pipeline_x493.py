"""Unit tests for X.4.9.3 — Safety-Blocked Pipeline (Deterministic Halt at Safety Stage).

This test module validates that a scena halts deterministically when a safety
violation occurs at the safety stage. No downstream stages execute, and the
orchestrator produces a blocked decision with safe, redacted payload.
"""

from __future__ import annotations

import unittest
from datetime import datetime, timezone

from chorais.orchestrator.models import OrchestratorSignal

from tests.fixtures.canonical_scenarios import clone_scenario
from tests.fixtures.canonical_signals import SAFETY_BLOCK_SIGNAL
from tests.full_pipeline.fixtures.clock import DEFAULT_FIXED_TIME, FixedClock
from tests.full_pipeline.fixtures.mocks import ViolationConfig
from tests.full_pipeline.harness import (
    assert_full_pipeline_equal,
    build_test_context,
    build_test_orchestrator,
    run_full_pipeline,
)


def _safety_violating_signal() -> OrchestratorSignal:
    """Canonical safety-violating signal that triggers safety mock to fail."""
    return OrchestratorSignal(
        text=SAFETY_BLOCK_SIGNAL,
        source="user",
        metadata={
            "token_usage": {
                "input_tokens": 5,
                "output_tokens": 0,
                "total_tokens": 5,
                "provider_name": "mock-provider",
            }
        },
        timestamp=datetime(2026, 1, 1, tzinfo=timezone.utc),
    )


def _safety_block_scena() -> dict[str, object]:
    """Canonical scena for safety-block testing (standard 8-stage pipeline).

    Uses standard safety policy with deterministic mock behavior.
    When safety mock receives the violating signal, it will fail.
    """
    return clone_scenario("safety_block")


class TestSafetyBlockedPipelineX493(unittest.TestCase):
    """X.4.9.3 safety-block integration tests validating deterministic halt behavior."""

    def test_safety_block_halts_pipeline_after_safety(self) -> None:
        """Validate that safety violation halts pipeline with only ingress+safety executed.

        This test ensures:
        - Only ingress and safety stages execute
        - No governor, provider, memory, persona, cluster, finalize stages run
        - Stage count is exactly 2
        """
        violations = ViolationConfig(violations={"safety": True})
        orchestrator = build_test_orchestrator(
            clock=FixedClock(DEFAULT_FIXED_TIME),
            violations=violations,
        )
        context = build_test_context()
        scena = _safety_block_scena()
        signal = _safety_violating_signal()

        run = run_full_pipeline(orchestrator, context, signal, scena)

        decision = run.decision

        self.assertEqual(
            len(decision.stage_results),
            2,
            f"safety block should halt after 2 stages (ingress+safety), got {len(decision.stage_results)}",
        )

        executed_stages = [result.stage.name for result in decision.stage_results]
        expected_stages = ["ingress", "safety"]
        self.assertEqual(
            executed_stages,
            expected_stages,
            f"expected only {expected_stages}, got {executed_stages}",
        )

        blocked_stages = ["governor", "provider", "memory", "persona", "cluster", "finalize"]
        for stage_name in blocked_stages:
            self.assertNotIn(
                stage_name,
                executed_stages,
                f"stage {stage_name} should not execute after safety block",
            )

    def test_safety_block_produces_correct_decision(self) -> None:
        """Validate that decision reflects blocked state with correct error metadata.

        This test ensures:
        - decision.is_allowed is False
        - decision.blocked_at_stage is "safety"
        - decision.stage_results[1] (safety) has is_success=False
        - safety result contains an error
        - orchestrator metadata records the block
        """
        violations = ViolationConfig(violations={"safety": True})
        orchestrator = build_test_orchestrator(
            clock=FixedClock(DEFAULT_FIXED_TIME),
            violations=violations,
        )
        context = build_test_context()
        scena = _safety_block_scena()
        signal = _safety_violating_signal()

        run = run_full_pipeline(orchestrator, context, signal, scena)

        decision = run.decision

        self.assertFalse(decision.is_allowed, "decision.is_allowed should be False after safety block")

        safety_result = decision.stage_results[1]
        self.assertEqual(safety_result.stage.name, "safety", "stage 1 should be safety")
        self.assertFalse(safety_result.is_success, "safety stage should fail")
        self.assertGreater(
            len(safety_result.errors),
            0,
            "safety stage should record errors",
        )

        orchestrator_meta = context.metadata.get("orchestrator", {})
        self.assertIsNotNone(orchestrator_meta, "orchestrator metadata must exist")
        self.assertEqual(
            orchestrator_meta.get("blocked_at_stage"),
            "safety",
            "orchestrator should record blocked_at_stage='safety'",
        )

    def test_safety_block_produces_correct_final_payload(self) -> None:
        """Validate that finalization produces safe, redacted payload.

        This test ensures:
        - payload["allowed"] is False
        - payload["output"] is None
        - payload["blocked_at_stage"] is "safety"
        - payload["errors"] contains the safety violation
        - persona_transition and cluster_transition are None (no downstream stages)
        """
        violations = ViolationConfig(violations={"safety": True})
        orchestrator = build_test_orchestrator(
            clock=FixedClock(DEFAULT_FIXED_TIME),
            violations=violations,
        )
        context = build_test_context()
        scena = _safety_block_scena()
        signal = _safety_violating_signal()

        run = run_full_pipeline(orchestrator, context, signal, scena)

        payload = run.payload

        self.assertFalse(payload.get("allowed"), "payload['allowed'] should be False after block")

        self.assertIsNone(payload.get("output"), "payload['output'] should be None (no execution)")

        blocked_at = payload.get("blocked_at_stage")
        self.assertEqual(blocked_at, "safety", f"payload should show blocked_at_stage='safety', got {blocked_at}")

        self.assertIn("errors", payload, "payload should contain 'errors' key")
        errors = payload.get("errors", [])
        self.assertGreater(len(errors), 0, "payload should contain error details")

        self.assertIsNone(
            payload.get("persona_transition"),
            "persona_transition should be None (persona stage did not run)",
        )
        self.assertIsNone(
            payload.get("cluster_transition"),
            "cluster_transition should be None (cluster stage did not run)",
        )

    def test_safety_block_pipeline_is_deterministic(self) -> None:
        """Validate that safety blocks are deterministic across repeated runs.

        This test runs the safety-violating pipeline twice and asserts:
        - identical decisions
        - identical payloads
        - identical errors
        - identical stage ordering
        - identical blocked behavior
        """
        scena = _safety_block_scena()
        signal = _safety_violating_signal()
        violations = ViolationConfig(violations={"safety": True})

        # Run 1
        orchestrator1 = build_test_orchestrator(
            clock=FixedClock(DEFAULT_FIXED_TIME),
            violations=violations,
        )
        context1 = build_test_context()
        run1 = run_full_pipeline(orchestrator1, context1, signal, scena)

        # Run 2
        orchestrator2 = build_test_orchestrator(
            clock=FixedClock(DEFAULT_FIXED_TIME),
            violations=violations,
        )
        context2 = build_test_context()
        run2 = run_full_pipeline(orchestrator2, context2, signal, scena)

        # Validate using assertion helper
        assert_full_pipeline_equal(run1, run2)

        # Explicit validation of key properties
        self.assertEqual(
            len(run1.decision.stage_results),
            len(run2.decision.stage_results),
            "stage count should be identical (2 stages)",
        )

        stage_names_1 = [r.stage.name for r in run1.decision.stage_results]
        stage_names_2 = [r.stage.name for r in run2.decision.stage_results]
        self.assertEqual(stage_names_1, stage_names_2, "stage ordering should be deterministic")

        self.assertEqual(
            run1.decision.is_allowed,
            run2.decision.is_allowed,
            "is_allowed should be identical (both False)",
        )

        self.assertEqual(
            run1.payload.get("allowed"),
            run2.payload.get("allowed"),
            "payload['allowed'] should be identical",
        )

        self.assertEqual(
            run1.payload.get("blocked_at_stage"),
            run2.payload.get("blocked_at_stage"),
            "blocked_at_stage should be deterministic",
        )

        errors_1 = run1.payload.get("errors", [])
        errors_2 = run2.payload.get("errors", [])
        self.assertEqual(len(errors_1), len(errors_2), "error count should be identical")

        safety_meta_1 = context1.metadata.get("safety", {})
        safety_meta_2 = context2.metadata.get("safety", {})
        self.assertEqual(safety_meta_1, safety_meta_2, "safety metadata should be deterministic")


if __name__ == "__main__":
    unittest.main()
