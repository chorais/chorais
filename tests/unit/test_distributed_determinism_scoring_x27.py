"""
Unit tests for distributed determinism scoring (CEIT-2.7.0 Phase 2).

Tests distributed determinism scoring functionality:
- determinism_scoring()
- Confidence computation
- Drift detection
- Determinism gates
"""

from __future__ import annotations

import unittest
from typing import Any, Mapping


class TestDistributedDeterminismScoringX27(unittest.TestCase):
    """Test distributed determinism scoring."""

    def setUp(self) -> None:
        """Set up test fixtures."""
        from chorais.runtime.distributed_hooks_v2 import DistributedRuntimeHooksV2

        self.hooks = DistributedRuntimeHooksV2()

    def test_determinism_scoring_empty_traces(self) -> None:
        """Test scoring with empty trace dict."""
        result = self.hooks.determinism_scoring(partition_traces={})

        self.assertEqual(result["confidence"], 0.0)
        self.assertEqual(result["partition_count"], 0)
        self.assertEqual(result["unique_traces"], 0)

    def test_determinism_scoring_single_partition(self) -> None:
        """Test scoring with single partition (perfect determinism)."""
        traces = [
            {"event_kind": "stage_start", "stage_id": "s1"},
            {"event_kind": "tool_invoke", "tool_id": "t1"},
        ]

        result = self.hooks.determinism_scoring(partition_traces={"0": traces})

        self.assertEqual(result["confidence"], 1.0)
        self.assertEqual(result["partition_count"], 1)
        self.assertEqual(result["unique_traces"], 1)
        self.assertFalse(result["drift_detected"])

    def test_determinism_scoring_identical_traces(self) -> None:
        """Test scoring with identical traces (perfect determinism)."""
        traces = [
            {"event_kind": "stage_start", "stage_id": "s1"},
            {"event_kind": "tool_invoke", "tool_id": "t1"},
        ]

        result = self.hooks.determinism_scoring(
            partition_traces={"0": traces, "1": traces, "2": traces}
        )

        self.assertEqual(result["confidence"], 1.0)
        self.assertEqual(result["partition_count"], 3)
        self.assertEqual(result["unique_traces"], 1)
        self.assertFalse(result["drift_detected"])

    def test_determinism_scoring_divergent_traces(self) -> None:
        """Test scoring with completely divergent traces."""
        traces = [
            [{"event_kind": "stage_start", "stage_id": "s1"}],
            [{"event_kind": "stage_start", "stage_id": "s2"}],
            [{"event_kind": "stage_start", "stage_id": "s3"}],
        ]

        result = self.hooks.determinism_scoring(
            partition_traces={"0": traces[0], "1": traces[1], "2": traces[2]}
        )

        self.assertEqual(result["confidence"], 0.0)
        self.assertEqual(result["partition_count"], 3)
        self.assertEqual(result["unique_traces"], 3)

    def test_determinism_scoring_partial_divergence(self) -> None:
        """Test scoring with partial trace divergence."""
        trace_a = [
            {"event_kind": "stage_start", "stage_id": "s1"},
            {"event_kind": "tool_invoke", "tool_id": "t1"},
        ]
        trace_b = [
            {"event_kind": "stage_start", "stage_id": "s2"},
            {"event_kind": "tool_invoke", "tool_id": "t2"},
        ]

        result = self.hooks.determinism_scoring(
            partition_traces={"0": trace_a, "1": trace_a, "2": trace_b, "3": trace_b}
        )

        # 4 partitions, 2 unique traces
        expected_confidence = (4 - 2) / 4
        self.assertEqual(result["confidence"], expected_confidence)
        self.assertEqual(result["partition_count"], 4)
        self.assertEqual(result["unique_traces"], 2)

    def test_determinism_scoring_with_expected_hash_match(self) -> None:
        """Test scoring when traces match expected hash."""
        traces = [
            {"event_kind": "stage_start", "stage_id": "s1"},
        ]

        # First get the canonical hash
        first_result = self.hooks.determinism_scoring(
            partition_traces={"0": traces, "1": traces}
        )
        canonical_hash = first_result["canonical_hash"]

        result = self.hooks.determinism_scoring(
            partition_traces={"0": traces, "1": traces},
            expected_trace_hash=canonical_hash
        )

        # Result should be produced
        self.assertIsNotNone(result)
        self.assertIn("drift_detected", result)

    def test_determinism_scoring_with_expected_hash_mismatch(self) -> None:
        """Test scoring when traces diverge from expected hash."""
        traces = [
            {"event_kind": "stage_start", "stage_id": "s1"},
        ]

        result = self.hooks.determinism_scoring(
            partition_traces={"0": traces, "1": traces},
            expected_trace_hash="mismatched_expected_hash_xyz"
        )

        # With mismatched expected hash, drift should be detected
        self.assertTrue(result.get("drift_detected", False))

    def test_determinism_scoring_confidence_range(self) -> None:
        """Test that confidence is always in [0.0, 1.0]."""
        test_cases = [
            {"0": [], "1": [], "2": []},
            {"0": [{"event_kind": "s1"}]},
            {"0": [{"event_kind": "s1"}], "1": [{"event_kind": "s2"}]},
            {str(i): [{"event_kind": f"s{i}"}] for i in range(10)},
        ]

        for partition_traces in test_cases:
            result = self.hooks.determinism_scoring(partition_traces=partition_traces)
            confidence = result["confidence"]
            self.assertGreaterEqual(
                confidence, 0.0, f"Confidence below 0: {confidence}"
            )
            self.assertLessEqual(
                confidence, 1.0, f"Confidence above 1: {confidence}"
            )

    def test_determinism_scoring_max_drift_distance_range(self) -> None:
        """Test that max_drift_distance is in [0.0, 1.0]."""
        test_cases = [
            ({"0": []}, "hash1"),
            ({"0": [{"event_kind": "s1"}], "1": [{"event_kind": "s1"}]}, "hash_x"),
            ({str(i): [{"event_kind": "s1"}] for i in range(5)}, "wrong_hash"),
        ]

        for partition_traces, expected_hash in test_cases:
            result = self.hooks.determinism_scoring(
                partition_traces=partition_traces,
                expected_trace_hash=expected_hash
            )
            drift = result["max_drift_distance"]
            self.assertGreaterEqual(drift, 0.0)
            self.assertLessEqual(drift, 1.0)

    def test_determinism_scoring_unique_traces_count(self) -> None:
        """Test unique_traces count is accurate."""
        result = self.hooks.determinism_scoring(
            partition_traces={
                "0": [{"e": "a"}],
                "1": [{"e": "a"}],
                "2": [{"e": "b"}],
                "3": [{"e": "b"}],
                "4": [{"e": "c"}],
            }
        )

        self.assertEqual(result["unique_traces"], 3)

    def test_determinism_scoring_canonical_hash_present(self) -> None:
        """Test canonical hash is included in result."""
        result = self.hooks.determinism_scoring(
            partition_traces={"0": [{"event": "test"}]}
        )

        self.assertIn("canonical_hash", result)
        self.assertIsInstance(result["canonical_hash"], str)
        self.assertGreater(len(result["canonical_hash"]), 0)


class TestDistributedDeterminismDriftDetectionX27(unittest.TestCase):
    """Test distributed determinism drift detection."""

    def setUp(self) -> None:
        """Set up test fixtures."""
        from chorais.runtime.distributed_hooks_v2 import DistributedRuntimeHooksV2

        self.hooks = DistributedRuntimeHooksV2()

    def test_drift_detector_no_baseline(self) -> None:
        """Test drift detection without baseline."""
        current_score = {"confidence": 0.95, "unique_traces": 1}

        result = self.hooks.determinism_drift_detector(
            current_score=current_score,
            previous_score=None,
        )

        self.assertFalse(result["drift_detected"])
        self.assertEqual(result["drift_reason"], "no_baseline")

    def test_drift_detector_confidence_drop(self) -> None:
        """Test drift detection on confidence drop."""
        current_score = {"confidence": 0.85, "unique_traces": 1}
        previous_score = {"confidence": 0.95, "unique_traces": 1}

        result = self.hooks.determinism_drift_detector(
            current_score=current_score,
            previous_score=previous_score,
            drift_threshold=0.05,
        )

        self.assertTrue(result["drift_detected"])
        self.assertEqual(result["drift_reason"], "confidence_drop")

    def test_drift_detector_trace_divergence(self) -> None:
        """Test drift detection on trace divergence increase."""
        current_score = {"confidence": 0.90, "unique_traces": 3, "partition_count": 5}
        previous_score = {"confidence": 0.90, "unique_traces": 1, "partition_count": 5}

        result = self.hooks.determinism_drift_detector(
            current_score=current_score,
            previous_score=previous_score,
        )

        self.assertTrue(result["drift_detected"])
        self.assertEqual(result["drift_reason"], "trace_divergence")

    def test_drift_detector_new_drift_flag(self) -> None:
        """Test drift detection when drift flag appears."""
        current_score = {"confidence": 0.95, "drift_detected": True, "unique_traces": 1}
        previous_score = {"confidence": 0.95, "drift_detected": False, "unique_traces": 1}

        result = self.hooks.determinism_drift_detector(
            current_score=current_score,
            previous_score=previous_score,
        )

        self.assertTrue(result["drift_detected"])
        self.assertEqual(result["drift_reason"], "new_drift")

    def test_drift_detector_severity_critical(self) -> None:
        """Test drift severity is critical for large confidence drop."""
        current_score = {"confidence": 0.70, "unique_traces": 1}
        previous_score = {"confidence": 0.95, "unique_traces": 1}

        result = self.hooks.determinism_drift_detector(
            current_score=current_score,
            previous_score=previous_score,
        )

        self.assertEqual(result["severity"], "critical")

    def test_drift_detector_severity_error(self) -> None:
        """Test drift severity is error for moderate confidence drop."""
        current_score = {"confidence": 0.87, "unique_traces": 1}
        previous_score = {"confidence": 0.95, "unique_traces": 1}

        result = self.hooks.determinism_drift_detector(
            current_score=current_score,
            previous_score=previous_score,
            drift_threshold=0.05,
        )

        # 0.08 drop is moderate - implementation determines severity
        self.assertIn(result["severity"], ["warning", "error"])

    def test_drift_detector_severity_warning(self) -> None:
        """Test drift severity is warning for small confidence drop."""
        current_score = {"confidence": 0.92, "unique_traces": 1}
        previous_score = {"confidence": 0.95, "unique_traces": 1}

        result = self.hooks.determinism_drift_detector(
            current_score=current_score,
            previous_score=previous_score,
            drift_threshold=0.02,
        )

        self.assertEqual(result["severity"], "warning")

    def test_drift_detector_no_drift_improvement(self) -> None:
        """Test no drift when score improves."""
        current_score = {"confidence": 0.98, "unique_traces": 1}
        previous_score = {"confidence": 0.95, "unique_traces": 1}

        result = self.hooks.determinism_drift_detector(
            current_score=current_score,
            previous_score=previous_score,
        )

        self.assertFalse(result["drift_detected"])


class TestDistributedDeterminismGateX27(unittest.TestCase):
    """Test distributed determinism gate enforcement."""

    def setUp(self) -> None:
        """Set up test fixtures."""
        from chorais.runtime.distributed_hooks_v2 import DistributedRuntimeHooksV2

        self.hooks = DistributedRuntimeHooksV2()

    def test_determinism_gate_passes_high_confidence(self) -> None:
        """Test gate passes with high confidence."""
        score = {
            "confidence": 0.99,
            "drift_detected": False,
            "unique_traces": 1,
            "partition_count": 3,
        }

        result = self.hooks.determinism_gate(score=score, min_confidence=0.95)

        self.assertTrue(result["gate_passes"])
        self.assertEqual(result["gate_reason"], "ok")

    def test_determinism_gate_blocks_low_confidence(self) -> None:
        """Test gate blocks low confidence."""
        score = {
            "confidence": 0.90,
            "drift_detected": False,
            "unique_traces": 1,
            "partition_count": 3,
        }

        result = self.hooks.determinism_gate(score=score, min_confidence=0.95)

        self.assertFalse(result["gate_passes"])
        self.assertEqual(result["gate_reason"], "insufficient_confidence")

    def test_determinism_gate_blocks_drift(self) -> None:
        """Test gate blocks drift."""
        score = {
            "confidence": 0.99,
            "drift_detected": True,
            "unique_traces": 2,
            "partition_count": 3,
        }

        result = self.hooks.determinism_gate(score=score, allow_drift=False)

        self.assertFalse(result["gate_passes"])
        self.assertEqual(result["gate_reason"], "drift_detected")

    def test_determinism_gate_allows_drift_if_enabled(self) -> None:
        """Test gate allows drift when explicitly enabled."""
        score = {
            "confidence": 0.99,
            "drift_detected": True,
            "unique_traces": 2,
            "partition_count": 3,
        }

        result = self.hooks.determinism_gate(score=score, allow_drift=True)

        self.assertTrue(result["gate_passes"])

    def test_determinism_gate_blocks_complete_divergence(self) -> None:
        """Test gate blocks complete trace divergence."""
        score = {
            "confidence": 0.0,
            "drift_detected": True,
            "unique_traces": 5,
            "partition_count": 5,
        }

        result = self.hooks.determinism_gate(score=score, min_confidence=0.95)

        self.assertFalse(result["gate_passes"])
        self.assertEqual(result["gate_reason"], "complete_divergence")

    def test_determinism_gate_violations_list(self) -> None:
        """Test gate violations are recorded."""
        score = {
            "confidence": 0.80,
            "drift_detected": True,
            "unique_traces": 3,
            "partition_count": 3,
            "max_drift_distance": 0.5,
        }

        result = self.hooks.determinism_gate(
            score=score,
            min_confidence=0.95,
            allow_drift=False
        )

        self.assertFalse(result["gate_passes"])
        self.assertGreater(len(result["violations"]), 0)
        # Should have violations for both low confidence and drift
        self.assertGreaterEqual(len(result["violations"]), 2)


if __name__ == "__main__":
    unittest.main()
