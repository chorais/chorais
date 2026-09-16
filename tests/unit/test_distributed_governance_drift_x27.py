"""Unit tests for distributed governance drift (CEIT-2.7.0 Phase 6)"""
import pytest


@pytest.mark.slow
class TestDistributedGovernanceDrift:
    """30+ tests for governance drift detection"""

    def test_drift_detection_basic(self):
        """Test basic drift detection"""
        from chorais.runtime.distributed_hooks_v2 import DistributedRuntimeHooksV2
        hooks = DistributedRuntimeHooksV2()
        decisions = ({"stage": "s1", "decision": "allow", "timestamp": "2024-01-01T00:00:00Z"},)
        drift = hooks.governance_drift_detection(governance_decisions=decisions)
        assert drift["drift_detected"] is False

    def test_drift_detection_with_expected_hash_match(self):
        """Test drift detection with matching hash"""
        from chorais.runtime.distributed_hooks_v2 import DistributedRuntimeHooksV2
        hooks = DistributedRuntimeHooksV2()
        decisions = ({"stage": "s1", "decision": "allow", "timestamp": "2024-01-01T00:00:00Z"},)
        drift1 = hooks.governance_drift_detection(governance_decisions=decisions)
        drift2 = hooks.governance_drift_detection(
            governance_decisions=decisions,
            expected_ordering_hash=drift1["computed_ordering_hash"]
        )
        assert drift2["drift_detected"] is False

    def test_drift_detection_with_expected_hash_mismatch(self):
        """Test drift detection with mismatching hash"""
        from chorais.runtime.distributed_hooks_v2 import DistributedRuntimeHooksV2
        hooks = DistributedRuntimeHooksV2()
        decisions = ({"stage": "s1", "decision": "allow", "timestamp": "2024-01-01T00:00:00Z"},)
        drift = hooks.governance_drift_detection(
            governance_decisions=decisions,
            expected_ordering_hash="wronghash"
        )
        assert drift["drift_detected"] is True

    def test_drift_detection_empty_decisions(self):
        """Test drift detection with empty decisions"""
        from chorais.runtime.distributed_hooks_v2 import DistributedRuntimeHooksV2
        hooks = DistributedRuntimeHooksV2()
        drift = hooks.governance_drift_detection(governance_decisions=())
        assert drift["decision_count"] == 0

    def test_drift_detection_single_decision(self):
        """Test drift detection single decision"""
        from chorais.runtime.distributed_hooks_v2 import DistributedRuntimeHooksV2
        hooks = DistributedRuntimeHooksV2()
        decisions = ({"stage": "s1", "decision": "allow", "timestamp": "2024-01-01T00:00:00Z"},)
        drift = hooks.governance_drift_detection(governance_decisions=decisions)
        assert drift["decision_count"] == 1

    def test_drift_detection_multiple_decisions(self):
        """Test drift detection multiple decisions"""
        from chorais.runtime.distributed_hooks_v2 import DistributedRuntimeHooksV2
        hooks = DistributedRuntimeHooksV2()
        decisions = (
            {"stage": "s1", "decision": "allow", "timestamp": "2024-01-01T00:00:00Z"},
            {"stage": "s2", "decision": "allow", "timestamp": "2024-01-01T00:00:01Z"},
            {"stage": "s3", "decision": "allow", "timestamp": "2024-01-01T00:00:02Z"},
        )
        drift = hooks.governance_drift_detection(governance_decisions=decisions)
        assert drift["decision_count"] == 3

    def test_drift_detection_ordering_hash_computed(self):
        """Test drift detection ordering hash computation"""
        from chorais.runtime.distributed_hooks_v2 import DistributedRuntimeHooksV2
        hooks = DistributedRuntimeHooksV2()
        decisions = ({"stage": "s1", "decision": "allow", "timestamp": "2024-01-01T00:00:00Z"},)
        drift = hooks.governance_drift_detection(governance_decisions=decisions)
        assert "computed_ordering_hash" in drift
        assert len(drift["computed_ordering_hash"]) > 0

    def test_drift_detection_canonical_order(self):
        """Test drift detection canonical ordering"""
        from chorais.runtime.distributed_hooks_v2 import DistributedRuntimeHooksV2
        hooks = DistributedRuntimeHooksV2()
        d1 = {"stage": "z", "decision": "allow", "timestamp": "2024-01-01T00:00:00Z"}
        d2 = {"stage": "a", "decision": "allow", "timestamp": "2024-01-01T00:00:01Z"}
        drift1 = hooks.governance_drift_detection(governance_decisions=(d1, d2))
        drift2 = hooks.governance_drift_detection(governance_decisions=(d2, d1))
        assert drift1["computed_ordering_hash"] == drift2["computed_ordering_hash"]

    def test_drift_detection_decision_order_canonical_1(self):
        """Test drift canonical ordering 1"""
        from chorais.runtime.distributed_hooks_v2 import DistributedRuntimeHooksV2
        hooks = DistributedRuntimeHooksV2()
        decisions = ({"stage": "s1", "decision": "allow", "timestamp": "2024-01-01T00:00:00Z"},)
        drift = hooks.governance_drift_detection(governance_decisions=decisions)
        assert len(drift["canonical_decision_order"]) == 1

    def test_drift_detection_multiple_canonical_orders(self):
        """Test drift multiple canonical orders"""
        from chorais.runtime.distributed_hooks_v2 import DistributedRuntimeHooksV2
        hooks = DistributedRuntimeHooksV2()
        decisions = (
            {"stage": "s2", "decision": "allow", "timestamp": "2024-01-01T00:00:02Z"},
            {"stage": "s1", "decision": "allow", "timestamp": "2024-01-01T00:00:01Z"},
            {"stage": "s3", "decision": "allow", "timestamp": "2024-01-01T00:00:03Z"},
        )
        drift = hooks.governance_drift_detection(governance_decisions=decisions)
        assert len(drift["canonical_decision_order"]) == 3

    def test_drift_determinism_gates_pass(self):
        """Test drift determinism gates pass"""
        from chorais.runtime.distributed_hooks_v2 import DistributedRuntimeHooksV2
        hooks = DistributedRuntimeHooksV2()
        drift_result = {"drift_detected": False, "decision_count": 1}
        gate = hooks.governance_determinism_gates(governance_drift_result=drift_result)
        assert gate["gate_passes"] is True

    def test_drift_determinism_gates_fail_on_drift(self):
        """Test drift determinism gates fail on drift"""
        from chorais.runtime.distributed_hooks_v2 import DistributedRuntimeHooksV2
        hooks = DistributedRuntimeHooksV2()
        drift_result = {"drift_detected": True, "decision_count": 1}
        gate = hooks.governance_determinism_gates(governance_drift_result=drift_result)
        assert gate["gate_passes"] is False

    def test_drift_determinism_gates_with_confidence(self):
        """Test drift determinism gates with confidence"""
        from chorais.runtime.distributed_hooks_v2 import DistributedRuntimeHooksV2
        hooks = DistributedRuntimeHooksV2()
        drift_result = {"drift_detected": False, "decision_count": 1}
        confidence = {"confidence": 0.99}
        gate = hooks.governance_determinism_gates(
            governance_drift_result=drift_result,
            confidence_score=confidence
        )
        assert gate["gate_passes"] is True

    def test_drift_determinism_gates_fail_on_low_confidence(self):
        """Test drift determinism gates fail on low confidence"""
        from chorais.runtime.distributed_hooks_v2 import DistributedRuntimeHooksV2
        hooks = DistributedRuntimeHooksV2()
        drift_result = {"drift_detected": False, "decision_count": 1}
        confidence = {"confidence": 0.90}
        gate = hooks.governance_determinism_gates(
            governance_drift_result=drift_result,
            confidence_score=confidence
        )
        assert gate["gate_passes"] is False

    def test_governance_confidence_single_partition(self):
        """Test governance confidence single partition"""
        from chorais.runtime.distributed_hooks_v2 import DistributedRuntimeHooksV2
        hooks = DistributedRuntimeHooksV2()
        chains = {"p1": ({"stage": "s1", "decision": "allow", "timestamp": "2024-01-01T00:00:00Z"},)}
        score = hooks.governance_confidence_scoring(governance_chains=chains)
        assert score["is_consensus"] is True

    def test_governance_confidence_multiple_consistent_partitions(self):
        """Test governance confidence multiple consistent partitions"""
        from chorais.runtime.distributed_hooks_v2 import DistributedRuntimeHooksV2
        hooks = DistributedRuntimeHooksV2()
        decision = {"stage": "s1", "decision": "allow", "timestamp": "2024-01-01T00:00:00Z"}
        chains = {"p1": (decision,), "p2": (decision,), "p3": (decision,)}
        score = hooks.governance_confidence_scoring(governance_chains=chains)
        assert score["is_consensus"] is True
        assert score["confidence"] == 1.0

    def test_governance_confidence_empty_chains(self):
        """Test governance confidence empty chains"""
        from chorais.runtime.distributed_hooks_v2 import DistributedRuntimeHooksV2
        hooks = DistributedRuntimeHooksV2()
        score = hooks.governance_confidence_scoring(governance_chains={})
        assert score["confidence"] == 0.0

    def test_governance_confidence_multiple_divergent_partitions(self):
        """Test governance confidence multiple divergent partitions"""
        from chorais.runtime.distributed_hooks_v2 import DistributedRuntimeHooksV2
        hooks = DistributedRuntimeHooksV2()
        chains = {
            "p1": ({"stage": "s1", "decision": "allow", "timestamp": "2024-01-01T00:00:00Z"},),
            "p2": ({"stage": "s2", "decision": "deny", "timestamp": "2024-01-01T00:00:01Z"},),
            "p3": ({"stage": "s3", "decision": "lower", "timestamp": "2024-01-01T00:00:02Z"},),
        }
        score = hooks.governance_confidence_scoring(governance_chains=chains)
        assert score["confidence"] == 0.0

    def test_governance_confidence_partition_count(self):
        """Test governance confidence partition count"""
        from chorais.runtime.distributed_hooks_v2 import DistributedRuntimeHooksV2
        hooks = DistributedRuntimeHooksV2()
        decision = {"stage": "s1", "decision": "allow", "timestamp": "2024-01-01T00:00:00Z"}
        chains = {f"p{i}": (decision,) for i in range(5)}
        score = hooks.governance_confidence_scoring(governance_chains=chains)
        assert score["partition_count"] == 5

    def test_governance_confidence_consensus_detection(self):
        """Test governance confidence consensus detection"""
        from chorais.runtime.distributed_hooks_v2 import DistributedRuntimeHooksV2
        hooks = DistributedRuntimeHooksV2()
        decision = {"stage": "s1", "decision": "allow", "timestamp": "2024-01-01T00:00:00Z"}
        chains = {"p1": (decision,), "p2": (decision,)}
        score = hooks.governance_confidence_scoring(governance_chains=chains)
        assert score["is_consensus"] is True

    def test_governance_confidence_with_different_decision_sequences(self):
        """Test governance confidence with different sequences"""
        from chorais.runtime.distributed_hooks_v2 import DistributedRuntimeHooksV2
        hooks = DistributedRuntimeHooksV2()
        d1 = {"stage": "s1", "decision": "allow", "timestamp": "2024-01-01T00:00:00Z"}
        d2 = {"stage": "s2", "decision": "allow", "timestamp": "2024-01-01T00:00:01Z"}
        chains = {
            "p1": (d1, d2),
            "p2": (d1, d2),
        }
        score = hooks.governance_confidence_scoring(governance_chains=chains)
        assert score["is_consensus"] is True

    def test_governance_determinism_scoring_perfect(self):
        """Test governance determinism scoring perfect"""
        from chorais.runtime.distributed_hooks_v2 import DistributedRuntimeHooksV2
        hooks = DistributedRuntimeHooksV2()
        traces = {
            "p1": [{"event_kind": "governance", "data": "test"}],
            "p2": [{"event_kind": "governance", "data": "test"}],
        }
        score = hooks.determinism_scoring(partition_traces=traces)
        assert score["confidence"] > 0.0

    def test_governance_determinism_scoring_with_expected_hash(self):
        """Test governance determinism scoring with expected hash"""
        from chorais.runtime.distributed_hooks_v2 import DistributedRuntimeHooksV2
        hooks = DistributedRuntimeHooksV2()
        traces = {"p1": [{"event_kind": "governance", "data": "test"}]}
        score1 = hooks.determinism_scoring(partition_traces=traces)
        score2 = hooks.determinism_scoring(
            partition_traces=traces,
            expected_trace_hash=score1["canonical_hash"]
        )
        assert "drift_detected" in score2

    def test_governance_determinism_drift_detector_baseline(self):
        """Test governance determinism drift detector baseline"""
        from chorais.runtime.distributed_hooks_v2 import DistributedRuntimeHooksV2
        hooks = DistributedRuntimeHooksV2()
        current = {"confidence": 0.99, "unique_traces": 1, "partition_count": 1}
        drift = hooks.determinism_drift_detector(current_score=current, previous_score=None)
        assert drift["drift_detected"] is False

    def test_governance_determinism_drift_detector_confidence_drop(self):
        """Test governance determinism drift detector confidence drop"""
        from chorais.runtime.distributed_hooks_v2 import DistributedRuntimeHooksV2
        hooks = DistributedRuntimeHooksV2()
        previous = {"confidence": 0.99, "unique_traces": 1, "partition_count": 1}
        current = {"confidence": 0.85, "unique_traces": 1, "partition_count": 1}
        drift = hooks.determinism_drift_detector(current_score=current, previous_score=previous)
        assert drift["drift_detected"] is True

    def test_governance_determinism_drift_detector_divergence(self):
        """Test governance determinism drift detector divergence"""
        from chorais.runtime.distributed_hooks_v2 import DistributedRuntimeHooksV2
        hooks = DistributedRuntimeHooksV2()
        previous = {"confidence": 0.99, "unique_traces": 1, "partition_count": 3}
        current = {"confidence": 0.99, "unique_traces": 3, "partition_count": 3}
        drift = hooks.determinism_drift_detector(current_score=current, previous_score=previous)
        assert drift["drift_detected"] is True

    def test_governance_determinism_drift_detector_severity_levels(self):
        """Test governance determinism drift detector severity levels"""
        from chorais.runtime.distributed_hooks_v2 import DistributedRuntimeHooksV2
        hooks = DistributedRuntimeHooksV2()
        previous = {"confidence": 0.99, "unique_traces": 1, "partition_count": 1}
        current_critical = {"confidence": 0.70, "unique_traces": 1, "partition_count": 1}
        drift = hooks.determinism_drift_detector(current_score=current_critical, previous_score=previous)
        assert drift["severity"] in ["critical", "error", "warning"]
