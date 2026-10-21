"""
Integration tests for distributed determinism flow (CEIT-2.7.0 Phase 2).

Tests the complete distributed determinism workflow:
- Multi-partition validation
- Cross-partition trace equivalence
- Determinism scoring and drift detection
- Gate enforcement
"""

from __future__ import annotations

import unittest
from typing import Any, Mapping


class TestDistributedDeterminismFlowX27(unittest.TestCase):
    """Test integrated distributed determinism workflow."""

    def setUp(self) -> None:
        """Set up test fixtures."""
        from chorais.runtime.distributed_hooks_v2 import DistributedRuntimeHooksV2

        self.hooks = DistributedRuntimeHooksV2()

    def test_determinism_flow_perfect_consistency(self) -> None:
        """Test complete flow with perfect trace consistency."""
        traces = {
            "0": [
                {"event_kind": "stage_start", "stage_id": "s1"},
                {"event_kind": "tool_invoke", "invocation_id": "i1"},
            ],
            "1": [
                {"event_kind": "stage_start", "stage_id": "s1"},
                {"event_kind": "tool_invoke", "invocation_id": "i1"},
            ],
            "2": [
                {"event_kind": "stage_start", "stage_id": "s1"},
                {"event_kind": "tool_invoke", "invocation_id": "i1"},
            ],
        }

        # Step 1: Score determinism
        score = self.hooks.determinism_scoring(partition_traces=traces)
        self.assertEqual(score["confidence"], 1.0)
        self.assertFalse(score["drift_detected"])

        # Step 2: Check for drift (no baseline)
        drift = self.hooks.determinism_drift_detector(
            current_score=score,
            previous_score=None,
        )
        self.assertFalse(drift["drift_detected"])

        # Step 3: Enforce gate
        gate = self.hooks.determinism_gate(score=score, min_confidence=0.95)
        self.assertTrue(gate["gate_passes"])

    def test_determinism_flow_degraded_performance(self) -> None:
        """Test flow with degraded determinism performance."""
        traces_good = [{"event_kind": "stage_start"}]
        traces_bad = [{"event_kind": "stage_end"}]

        traces = {
            "0": traces_good,
            "1": traces_good,
            "2": traces_bad,
        }

        # Score
        score = self.hooks.determinism_scoring(partition_traces=traces)
        self.assertLess(score["confidence"], 1.0)
        self.assertGreater(score["confidence"], 0.0)

        # Gate should block if threshold is strict
        gate = self.hooks.determinism_gate(score=score, min_confidence=0.99)
        self.assertFalse(gate["gate_passes"])

    def test_determinism_flow_drift_detection(self) -> None:
        """Test drift detection across measurements."""
        # First measurement
        traces_1 = {
            "0": [{"event_kind": "s1"}],
            "1": [{"event_kind": "s1"}],
        }
        score_1 = self.hooks.determinism_scoring(partition_traces=traces_1)

        # Second measurement with divergence
        traces_2 = {
            "0": [{"event_kind": "s1"}],
            "1": [{"event_kind": "s2"}],
        }
        score_2 = self.hooks.determinism_scoring(partition_traces=traces_2)

        # Detect drift
        drift = self.hooks.determinism_drift_detector(
            current_score=score_2,
            previous_score=score_1,
            drift_threshold=0.1,
        )

        self.assertTrue(drift["drift_detected"])

    def test_determinism_flow_gate_enforcement_strict(self) -> None:
        """Test gate enforcement with strict requirements."""
        score = {
            "confidence": 0.94,
            "drift_detected": False,
            "unique_traces": 2,
            "partition_count": 10,
        }

        gate = self.hooks.determinism_gate(
            score=score,
            min_confidence=0.95,
            allow_drift=False,
        )

        self.assertFalse(gate["gate_passes"])
        self.assertIn("insufficient_confidence", gate["gate_reason"])

    def test_determinism_flow_gate_enforcement_lenient(self) -> None:
        """Test gate with lenient requirements."""
        score = {
            "confidence": 0.75,
            "drift_detected": False,
            "unique_traces": 2,
            "partition_count": 10,
        }

        gate = self.hooks.determinism_gate(
            score=score,
            min_confidence=0.70,
            allow_drift=True,
        )

        self.assertTrue(gate["gate_passes"])

    def test_determinism_flow_multi_partition_scale(self) -> None:
        """Test flow scales to many partitions."""
        # Create 100 identical traces
        trace = [{"event_kind": "s1"}]
        traces = {str(i): trace for i in range(100)}

        score = self.hooks.determinism_scoring(partition_traces=traces)
        self.assertEqual(score["confidence"], 1.0)
        self.assertEqual(score["partition_count"], 100)

        gate = self.hooks.determinism_gate(score=score)
        self.assertTrue(gate["gate_passes"])

    def test_determinism_flow_recovery_from_drift(self) -> None:
        """Test recovery from drift condition."""
        # Initial good state
        traces_good = {
            "0": [{"event_kind": "s1"}],
            "1": [{"event_kind": "s1"}],
        }
        score_good = self.hooks.determinism_scoring(partition_traces=traces_good)

        # Degraded state
        traces_bad = {
            "0": [{"event_kind": "s1"}],
            "1": [{"event_kind": "s2"}],
        }
        score_bad = self.hooks.determinism_scoring(partition_traces=traces_bad)

        drift_detected = self.hooks.determinism_drift_detector(
            current_score=score_bad,
            previous_score=score_good,
        )
        self.assertTrue(drift_detected["drift_detected"])

        # Recovery to good state
        score_recovered = self.hooks.determinism_scoring(partition_traces=traces_good)

        recovery = self.hooks.determinism_drift_detector(
            current_score=score_recovered,
            previous_score=score_bad,
        )
        # Recovery should not be detected as drift (improvement)
        self.assertFalse(recovery["drift_detected"])


class TestDistributedDeterminismDarkX27(unittest.TestCase):
    """Test failure scenarios in distributed determinism."""

    def setUp(self) -> None:
        """Set up test fixtures."""
        from chorais.runtime.distributed_hooks_v2 import DistributedRuntimeHooksV2

        self.hooks = DistributedRuntimeHooksV2()

    def test_dark_empty_partition_traces(self) -> None:
        """Test handling of empty traces."""
        result = self.hooks.determinism_scoring(partition_traces={"0": [], "1": []})

        self.assertEqual(result["confidence"], 1.0)
        self.assertEqual(result["unique_traces"], 1)

    def test_dark_corrupted_trace_events(self) -> None:
        """Test handling of corrupted trace events."""
        traces = {
            "0": [None, {"event_kind": "s1"}, "invalid"],
            "1": [{"event_kind": "s1"}],
        }

        # Should not crash
        try:
            result = self.hooks.determinism_scoring(partition_traces=traces)
            # Result might have low confidence or divergence
            self.assertIsNotNone(result)
        except (TypeError, AttributeError, ValueError):
            # Acceptable to raise on corrupted data
            pass

    def test_dark_missing_event_metadata(self) -> None:
        """Test handling of events with missing metadata."""
        traces = {
            "0": [{"event_kind": "s1"}],
            "1": [{"event_kind": "s1", "metadata": None}],
            "2": [{"event_kind": "s1", "metadata": {}}],
        }

        result = self.hooks.determinism_scoring(partition_traces=traces)
        # Should still produce a result
        self.assertIsNotNone(result)

    def test_dark_extreme_drift(self) -> None:
        """Test handling of extreme drift scenarios."""
        traces = {
            str(i): [{"event_kind": f"s{i}"} for _ in range(100)]
            for i in range(10)
        }

        result = self.hooks.determinism_scoring(partition_traces=traces)
        self.assertEqual(result["confidence"], 0.0)
        self.assertEqual(result["unique_traces"], 10)

    def test_dark_gate_with_null_score(self) -> None:
        """Test gate handles malformed score."""
        incomplete_score = {"confidence": 0.95}

        result = self.hooks.determinism_gate(score=incomplete_score)
        # Should handle missing fields gracefully
        self.assertIsNotNone(result)
        self.assertIn("gate_passes", result)

    def test_dark_drift_detector_with_invalid_thresholds(self) -> None:
        """Test drift detector with invalid threshold values."""
        current = {"confidence": 0.95}
        previous = {"confidence": 0.90}

        # Negative threshold
        result = self.hooks.determinism_drift_detector(
            current_score=current,
            previous_score=previous,
            drift_threshold=-0.1,
        )
        self.assertIsNotNone(result)

        # Very large threshold
        result = self.hooks.determinism_drift_detector(
            current_score=current,
            previous_score=previous,
            drift_threshold=10.0,
        )
        self.assertIsNotNone(result)


class TestDistributedDeterminismGoldenX27(unittest.TestCase):
    """Test golden (deterministic output) scenarios."""

    def setUp(self) -> None:
        """Set up test fixtures."""
        from chorais.runtime.distributed_hooks_v2 import DistributedRuntimeHooksV2

        self.hooks = DistributedRuntimeHooksV2()

    def test_golden_determinism_score_reproducible(self) -> None:
        """Test that scoring is reproducible."""
        traces = {
            "0": [{"event_kind": "s1", "id": "i1"}],
            "1": [{"event_kind": "s1", "id": "i1"}],
        }

        score_1 = self.hooks.determinism_scoring(partition_traces=traces)
        score_2 = self.hooks.determinism_scoring(partition_traces=traces)

        self.assertEqual(score_1["confidence"], score_2["confidence"])
        self.assertEqual(score_1["unique_traces"], score_2["unique_traces"])
        self.assertEqual(score_1["canonical_hash"], score_2["canonical_hash"])

    def test_golden_determinism_score_order_independent(self) -> None:
        """Test that partition order doesn't affect score."""
        trace = [{"event_kind": "s1"}]
        traces_order_1 = {"0": trace, "1": trace, "2": trace}
        traces_order_2 = {"2": trace, "0": trace, "1": trace}

        score_1 = self.hooks.determinism_scoring(partition_traces=traces_order_1)
        score_2 = self.hooks.determinism_scoring(partition_traces=traces_order_2)

        self.assertEqual(score_1["confidence"], score_2["confidence"])
        self.assertEqual(score_1["unique_traces"], score_2["unique_traces"])

    def test_golden_gate_deterministic_decision(self) -> None:
        """Test gate makes deterministic decisions."""
        score = {
            "confidence": 0.97,
            "drift_detected": False,
            "unique_traces": 1,
            "partition_count": 5,
        }

        decision_1 = self.hooks.determinism_gate(score=score, min_confidence=0.95)
        decision_2 = self.hooks.determinism_gate(score=score, min_confidence=0.95)

        self.assertEqual(decision_1["gate_passes"], decision_2["gate_passes"])
        self.assertEqual(decision_1["gate_reason"], decision_2["gate_reason"])

    def test_golden_drift_detection_boundary(self) -> None:
        """Test drift detection at threshold boundary."""
        current = {"confidence": 0.89, "unique_traces": 1}
        previous = {"confidence": 0.95, "unique_traces": 1}

        # Significantly above threshold to ensure detection
        result = self.hooks.determinism_drift_detector(
            current_score=current,
            previous_score=previous,
            drift_threshold=0.05,
        )

        self.assertTrue(result["drift_detected"])

        # Just slightly above threshold should also detect
        result = self.hooks.determinism_drift_detector(
            current_score=current,
            previous_score=previous,
            drift_threshold=0.059,
        )

        self.assertTrue(result["drift_detected"])


if __name__ == "__main__":
    unittest.main()
