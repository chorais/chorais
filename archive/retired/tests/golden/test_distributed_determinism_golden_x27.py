"""
Golden tests for distributed determinism (CEIT-2.7.0 Phase 2).

Tests deterministic outputs across runs:
- Deterministic scoring results
- Deterministic drift detection
- Deterministic gate decisions
- Stable outputs across repeated runs
"""

from __future__ import annotations

import unittest
from typing import Any, Mapping


class TestDistributedDeterminismGoldenX27(unittest.TestCase):
    """Test golden/deterministic outputs."""

    def setUp(self) -> None:
        """Set up test fixtures."""
        from chorais.runtime.distributed_hooks_v2 import DistributedRuntimeHooksV2

        self.hooks = DistributedRuntimeHooksV2()

    def test_golden_determinism_score_reproducible_fixed_seed(self) -> None:
        """Test that scoring is reproducible with fixed inputs."""
        traces = {
            "0": [
                {"event_kind": "stage_start", "stage_id": "s1", "timestamp": 0},
                {"event_kind": "tool_invoke", "tool_id": "t1", "invocation_id": "i1"},
            ],
            "1": [
                {"event_kind": "stage_start", "stage_id": "s1", "timestamp": 0},
                {"event_kind": "tool_invoke", "tool_id": "t1", "invocation_id": "i1"},
            ],
        }

        scores = [
            self.hooks.determinism_scoring(partition_traces=traces)
            for _ in range(5)
        ]

        # All scores must be identical
        for i in range(1, len(scores)):
            self.assertEqual(scores[0]["confidence"], scores[i]["confidence"])
            self.assertEqual(scores[0]["unique_traces"], scores[i]["unique_traces"])
            self.assertEqual(scores[0]["canonical_hash"], scores[i]["canonical_hash"])

    def test_golden_determinism_score_order_independent(self) -> None:
        """Test that partition ordering doesn't affect determinism score."""
        trace = [{"event_kind": "s1", "id": 1}]

        traces_order_1 = {"0": trace, "1": trace, "2": trace, "3": trace}
        traces_order_2 = {"3": trace, "1": trace, "0": trace, "2": trace}
        traces_order_3 = {"2": trace, "3": trace, "1": trace, "0": trace}

        score_1 = self.hooks.determinism_scoring(partition_traces=traces_order_1)
        score_2 = self.hooks.determinism_scoring(partition_traces=traces_order_2)
        score_3 = self.hooks.determinism_scoring(partition_traces=traces_order_3)

        self.assertEqual(score_1["confidence"], score_2["confidence"])
        self.assertEqual(score_2["confidence"], score_3["confidence"])
        self.assertEqual(score_1["unique_traces"], score_2["unique_traces"])
        self.assertEqual(score_2["unique_traces"], score_3["unique_traces"])

    def test_golden_determinism_score_canonical_hash_stable(self) -> None:
        """Test that canonical hash remains stable."""
        traces = {
            "partition_a": [{"event_kind": "s1"}],
            "partition_b": [{"event_kind": "s1"}],
        }

        hashes = [
            self.hooks.determinism_scoring(partition_traces=traces)["canonical_hash"]
            for _ in range(3)
        ]

        # All hashes must be identical
        self.assertEqual(hashes[0], hashes[1])
        self.assertEqual(hashes[1], hashes[2])

    def test_golden_gate_deterministic_decision_pass(self) -> None:
        """Test gate makes deterministic PASS decisions."""
        score = {
            "confidence": 0.98,
            "drift_detected": False,
            "unique_traces": 1,
            "partition_count": 5,
            "max_drift_distance": 0.0,
        }

        decisions = [
            self.hooks.determinism_gate(score=score, min_confidence=0.95)
            for _ in range(5)
        ]

        for decision in decisions:
            self.assertTrue(decision["gate_passes"])
            self.assertEqual(decision["gate_reason"], "ok")
            self.assertEqual(len(decision["violations"]), 0)

    def test_golden_gate_deterministic_decision_block_confidence(self) -> None:
        """Test gate makes deterministic BLOCK decisions on confidence."""
        score = {
            "confidence": 0.90,
            "drift_detected": False,
            "unique_traces": 1,
            "partition_count": 5,
        }

        decisions = [
            self.hooks.determinism_gate(score=score, min_confidence=0.95)
            for _ in range(5)
        ]

        for decision in decisions:
            self.assertFalse(decision["gate_passes"])
            self.assertEqual(decision["gate_reason"], "insufficient_confidence")

    def test_golden_gate_deterministic_decision_block_drift(self) -> None:
        """Test gate makes deterministic BLOCK decisions on drift."""
        score = {
            "confidence": 0.99,
            "drift_detected": True,
            "unique_traces": 2,
            "partition_count": 5,
            "max_drift_distance": 0.4,
        }

        decisions = [
            self.hooks.determinism_gate(score=score, min_confidence=0.90, allow_drift=False)
            for _ in range(5)
        ]

        for decision in decisions:
            self.assertFalse(decision["gate_passes"])
            self.assertEqual(decision["gate_reason"], "drift_detected")
            self.assertGreater(len(decision["violations"]), 0)

    def test_golden_drift_detector_no_change_no_drift(self) -> None:
        """Test drift detection is stable when no change occurs."""
        current = {"confidence": 0.95, "unique_traces": 1}
        previous = {"confidence": 0.95, "unique_traces": 1}

        drifts = [
            self.hooks.determinism_drift_detector(
                current_score=current,
                previous_score=previous,
                drift_threshold=0.05,
            )
            for _ in range(3)
        ]

        for drift in drifts:
            self.assertFalse(drift["drift_detected"])
            self.assertEqual(drift["drift_reason"], "none")
            self.assertEqual(drift["severity"], "none")

    def test_golden_drift_detector_critical_severity_stable(self) -> None:
        """Test drift severity is deterministically CRITICAL."""
        current = {"confidence": 0.70, "unique_traces": 1}
        previous = {"confidence": 0.95, "unique_traces": 1}

        drifts = [
            self.hooks.determinism_drift_detector(
                current_score=current,
                previous_score=previous,
                drift_threshold=0.05,
            )
            for _ in range(3)
        ]

        for drift in drifts:
            self.assertTrue(drift["drift_detected"])
            self.assertEqual(drift["drift_reason"], "confidence_drop")
            self.assertEqual(drift["severity"], "critical")

    def test_golden_trace_equivalence_computation_fixed(self) -> None:
        """Test trace equivalence computation is deterministic."""
        traces_identical = {
            "0": [{"e": "a"}, {"e": "b"}, {"e": "c"}],
            "1": [{"e": "a"}, {"e": "b"}, {"e": "c"}],
            "2": [{"e": "a"}, {"e": "b"}, {"e": "c"}],
        }

        from chorais.runtime.determinism_contract import _compute_trace_equivalence

        scores = [
            _compute_trace_equivalence(traces_identical)
            for _ in range(5)
        ]

        # All should be 0.0 (perfect equivalence = zero divergence)
        for score in scores:
            self.assertEqual(score, 0.0)

    def test_golden_scoring_output_structure_consistent(self) -> None:
        """Test scoring output has consistent structure."""
        traces = {
            "0": [{"event": "s1"}],
            "1": [{"event": "s1"}],
        }

        expected_keys = {
            "confidence",
            "partition_count",
            "unique_traces",
            "drift_detected",
            "max_drift_distance",
            "canonical_hash",
        }

        result = self.hooks.determinism_scoring(partition_traces=traces)

        self.assertEqual(set(result.keys()), expected_keys)

        # Type checks
        self.assertIsInstance(result["confidence"], (int, float))
        self.assertIsInstance(result["partition_count"], int)
        self.assertIsInstance(result["unique_traces"], int)
        self.assertIsInstance(result["drift_detected"], bool)
        self.assertIsInstance(result["max_drift_distance"], (int, float))
        self.assertIsInstance(result["canonical_hash"], str)

    def test_golden_drift_detector_output_structure(self) -> None:
        """Test drift detector output has consistent structure."""
        current = {"confidence": 0.90, "unique_traces": 2}
        previous = {"confidence": 0.95, "unique_traces": 1}

        expected_keys = {
            "drift_detected",
            "drift_reason",
            "severity",
            "confidence_delta",
            "trace_divergence_delta",
            "current_confidence",
            "previous_confidence",
        }

        result = self.hooks.determinism_drift_detector(
            current_score=current,
            previous_score=previous,
        )

        self.assertEqual(set(result.keys()), expected_keys)

        # Type checks
        self.assertIsInstance(result["drift_detected"], bool)
        self.assertIsInstance(result["drift_reason"], str)
        self.assertIsInstance(result["severity"], str)
        self.assertIsInstance(result["confidence_delta"], (int, float))
        self.assertIsInstance(result["trace_divergence_delta"], int)

    def test_golden_gate_output_structure(self) -> None:
        """Test gate output has consistent structure."""
        score = {
            "confidence": 0.95,
            "drift_detected": False,
            "unique_traces": 1,
            "partition_count": 5,
        }

        expected_keys = {
            "gate_passes",
            "gate_reason",
            "violations",
            "determinism_confidence",
            "min_required_confidence",
            "drift_detected",
            "allow_drift",
        }

        result = self.hooks.determinism_gate(score=score)

        self.assertEqual(set(result.keys()), expected_keys)

        # Type checks
        self.assertIsInstance(result["gate_passes"], bool)
        self.assertIsInstance(result["gate_reason"], str)
        self.assertIsInstance(result["violations"], list)
        self.assertIsInstance(result["determinism_confidence"], (int, float))
        self.assertIsInstance(result["min_required_confidence"], (int, float))

    def test_golden_perfect_determinism_always_1_0(self) -> None:
        """Test that perfect determinism always scores 1.0."""
        perfect_trace = [
            {"event": f"e{i}", "seq": i}
            for i in range(10)
        ]

        for partition_count in [1, 2, 5, 10, 20]:
            traces = {str(i): perfect_trace for i in range(partition_count)}
            result = self.hooks.determinism_scoring(partition_traces=traces)
            self.assertEqual(
                result["confidence"],
                1.0,
                f"Expected 1.0 for {partition_count} identical partitions, got {result['confidence']}"
            )

    def test_golden_complete_divergence_always_0_0(self) -> None:
        """Test that complete divergence always scores 0.0."""
        for partition_count in [2, 3, 5, 10]:
            traces = {
                str(i): [{"event": f"unique_to_{i}"}]
                for i in range(partition_count)
            }
            result = self.hooks.determinism_scoring(partition_traces=traces)
            self.assertEqual(
                result["confidence"],
                0.0,
                f"Expected 0.0 for {partition_count} divergent partitions, got {result['confidence']}"
            )


if __name__ == "__main__":
    unittest.main()
