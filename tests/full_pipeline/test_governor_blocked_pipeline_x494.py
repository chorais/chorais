"""Unit tests for X.4.9.4 — Governor-Blocked Pipeline (Deterministic Halt at Governor Stage).

This test module validates that a scena halts deterministically when a governor
policy violation occurs at the governor stage. No downstream stages execute, and
the orchestrator produces a blocked decision with safe, redacted payload.
"""

from __future__ import annotations

import unittest
from datetime import datetime, timezone

from chorais.orchestrator.models import OrchestratorSignal

from tests.fixtures.canonical_scenarios import clone_scenario
from tests.fixtures.canonical_signals import GOVERNOR_BLOCK_SIGNAL
from tests.full_pipeline.fixtures.clock import DEFAULT_FIXED_TIME, FixedClock
from tests.full_pipeline.fixtures.mocks import ViolationConfig
from tests.full_pipeline.harness import (
    assert_full_pipeline_equal,
    build_test_context,
    build_test_orchestrator,
    run_full_pipeline,
)


def _governor_violating_signal() -> OrchestratorSignal:
    """Canonical governor-violating signal that deterministically exceeds token budget."""
    return OrchestratorSignal(
        text=GOVERNOR_BLOCK_SIGNAL,
        source="user",
        metadata={
            "token_usage": {
                "input_tokens": 12,
                "output_tokens": 0,
                "total_tokens": 12,
                "provider_name": "mock-provider",
            }
        },
        timestamp=datetime(2026, 1, 1, tzinfo=timezone.utc),
    )


def _governor_block_scena() -> dict[str, object]:
    """Canonical scena for governor-block testing with strict governor policy."""
    return clone_scenario("governor_block")


class TestGovernorBlockedPipelineX494(unittest.TestCase):
    """X.4.9.4 governor-block integration tests validating deterministic halt behavior."""

    def test_governor_block_halts_pipeline_after_governor(self) -> None:
        """Validate that governor violation halts pipeline with only ingress+safety+governor executed."""
        violations = ViolationConfig(violations={"governor": True})
        orchestrator = build_test_orchestrator(
            clock=FixedClock(DEFAULT_FIXED_TIME),
            violations=violations,
        )
        context = build_test_context()
        scena = _governor_block_scena()
        signal = _governor_violating_signal()

        run = run_full_pipeline(orchestrator, context, signal, scena)

        decision = run.decision

        self.assertEqual(
            len(decision.stage_results),
            1,
            f"canonical governance denial should halt at ingress, got {len(decision.stage_results)} stages",
        )

        executed_stages = [result.stage.name for result in decision.stage_results]
        # C-cluster orchestration rewrite: governance denial is emitted on ingress.
        expected_stages = ["ingress"]
        self.assertEqual(
            executed_stages,
            expected_stages,
            f"expected only {expected_stages}, got {executed_stages}",
        )

        blocked_stages = ["safety", "governor", "provider", "memory", "persona", "cluster", "finalize"]
        for stage_name in blocked_stages:
            self.assertNotIn(
                stage_name,
                executed_stages,
                f"stage {stage_name} should not execute after governor block",
            )
        governance_checks = context.metadata.get("orchestrator", {}).get("governance", {}).get("stage_checks", [])
        self.assertEqual(len(governance_checks), 1)
        self.assertEqual(governance_checks[0].get("stage"), "ingress")
        self.assertFalse(governance_checks[0].get("allowed"))
        self.assertEqual(governance_checks[0].get("reason"), "token_limit_exceeded")

    def test_governor_block_produces_correct_decision(self) -> None:
        """Validate that decision reflects blocked state with correct governor error metadata."""
        violations = ViolationConfig(violations={"governor": True})
        orchestrator = build_test_orchestrator(
            clock=FixedClock(DEFAULT_FIXED_TIME),
            violations=violations,
        )
        context = build_test_context()
        scena = _governor_block_scena()
        signal = _governor_violating_signal()

        run = run_full_pipeline(orchestrator, context, signal, scena)

        decision = run.decision

        self.assertFalse(decision.is_allowed, "decision.is_allowed should be False after governor block")
        self.assertEqual(
            decision.metadata.get("blocked_at_stage"),
            "ingress",
            "decision metadata should record blocked_at_stage='ingress' under governance gating",
        )

        ingress_result = decision.stage_results[0]
        self.assertEqual(ingress_result.stage.name, "ingress", "stage 0 should be ingress")
        self.assertFalse(ingress_result.is_success, "ingress stage should fail under governance denial")
        self.assertGreater(len(ingress_result.errors), 0, "ingress stage should record errors")
        self.assertEqual(ingress_result.errors[0].error_type, "governor")
        self.assertEqual(ingress_result.errors[0].message, "Governance denied stage execution: token_limit_exceeded")

        # C-cluster orchestration rewrite: assert governance metadata diagnostics, not legacy stage-local summaries.
        summary = ingress_result.metadata.get("summary", {})
        self.assertEqual(summary.get("reason"), "token_limit_exceeded")
        self.assertFalse(summary.get("is_allowed"), "ingress summary should record blocked state")

        governance_checks = context.metadata.get("orchestrator", {}).get("governance", {}).get("stage_checks", [])
        self.assertEqual(len(governance_checks), 1)
        self.assertEqual(governance_checks[0].get("stage"), "ingress")
        self.assertFalse(governance_checks[0].get("allowed"))
        self.assertEqual(governance_checks[0].get("reason"), "token_limit_exceeded")

        orchestrator_meta = context.metadata.get("orchestrator", {})
        self.assertEqual(
            orchestrator_meta.get("blocked_at_stage"),
            "ingress",
            "orchestrator should record blocked_at_stage='ingress'",
        )

        for namespace in ("safety", "provider", "memory", "persona", "cluster"):
            self.assertNotIn(namespace, context.metadata, f"{namespace} metadata should not exist")

    def test_governor_block_produces_correct_final_payload(self) -> None:
        """Validate that finalization produces safe, redacted payload."""
        violations = ViolationConfig(violations={"governor": True})
        orchestrator = build_test_orchestrator(
            clock=FixedClock(DEFAULT_FIXED_TIME),
            violations=violations,
        )
        context = build_test_context()
        scena = _governor_block_scena()
        signal = _governor_violating_signal()

        run = run_full_pipeline(orchestrator, context, signal, scena)

        payload = run.payload

        self.assertFalse(payload.get("allowed"), "payload['allowed'] should be False after block")
        self.assertIsNone(payload.get("output"), "payload['output'] should be None (no execution)")
        self.assertEqual(
            payload.get("blocked_at_stage"),
            "ingress",
            "payload should show blocked_at_stage='ingress' under governance gating",
        )
        self.assertIn("errors", payload, "payload should contain 'errors' key")
        errors = payload.get("errors", [])
        self.assertGreater(len(errors), 0, "payload should contain error details")
        # C-cluster orchestration rewrite: use canonical governance diagnostic string.
        self.assertEqual(errors[0].get("type"), "governor")
        self.assertEqual(errors[0].get("stage"), "ingress")
        self.assertIn("token_limit_exceeded", str(errors[0].get("message")))

        governance_meta = payload.get("metadata", {}).get("governance", {})
        self.assertEqual(governance_meta.get("stage_count"), 1)
        self.assertEqual(governance_meta.get("error_count"), 1)

        self.assertIsNone(
            payload.get("persona_transition"),
            "persona_transition should be None (persona stage did not run)",
        )
        self.assertIsNone(
            payload.get("cluster_transition"),
            "cluster_transition should be None (cluster stage did not run)",
        )

    def test_governor_block_pipeline_is_deterministic(self) -> None:
        """Validate that governor blocks are deterministic across repeated runs."""
        scena = _governor_block_scena()
        signal = _governor_violating_signal()
        violations = ViolationConfig(violations={"governor": True})

        orchestrator1 = build_test_orchestrator(
            clock=FixedClock(DEFAULT_FIXED_TIME),
            violations=violations,
        )
        context1 = build_test_context()
        run1 = run_full_pipeline(orchestrator1, context1, signal, scena)

        orchestrator2 = build_test_orchestrator(
            clock=FixedClock(DEFAULT_FIXED_TIME),
            violations=violations,
        )
        context2 = build_test_context()
        run2 = run_full_pipeline(orchestrator2, context2, signal, scena)

        assert_full_pipeline_equal(run1, run2)

        self.assertEqual(
            len(run1.decision.stage_results),
            len(run2.decision.stage_results),
            "stage count should be identical (3 stages)",
        )

        stage_names_1 = [result.stage.name for result in run1.decision.stage_results]
        stage_names_2 = [result.stage.name for result in run2.decision.stage_results]
        self.assertEqual(stage_names_1, stage_names_2, "stage ordering should be deterministic")
        self.assertEqual(run1.decision.metadata, run2.decision.metadata)
        self.assertEqual(run1.context.metadata.get("governor"), run2.context.metadata.get("governor"))


if __name__ == "__main__":
    unittest.main()