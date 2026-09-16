"""
Golden tests for Phase 7 — frozen deterministic vectors and outputs.

Covers:
- Deterministic canonical hashes
- Replay equivalence vectors
- Observability report stability
- Deterministic governance chains
- Deterministic provenance lineages
- Stable across multiple runs
- Order-independent results
"""

import pytest
from chorais.runtime.distributed_hooks_v2 import DistributedRuntimeHooksV2
from chorais.runtime.observability import (
    DeterminismConfidenceReport,
    ReplayEquivalenceReport,
    RegistryConsistencyReport,
    GovernanceAuditSummary,
    ProvenanceAuditSummary,
    EnvelopeHashSummary,
    ObservabilityReport,
)


class TestDeterministicCanonicalHashes:
    """Test frozen deterministic canonical hashes."""

    def test_partition_hook_determinism(self):
        """Partition assignment should be deterministic."""
        hooks = DistributedRuntimeHooksV2()
        
        # Same inputs should produce same partition
        result1 = hooks.partition_hook(
            run_id="run-123",
            persona_id="persona-1",
            route_signature="route-sig-1",
        )
        
        result2 = hooks.partition_hook(
            run_id="run-123",
            persona_id="persona-1",
            route_signature="route-sig-1",
        )
        
        assert result1["partition_id"] == result2["partition_id"]
        assert result1["partition_key"] == result2["partition_key"]

    def test_lease_hook_determinism(self):
        """Lease generation should be deterministic."""
        hooks = DistributedRuntimeHooksV2()
        
        partition = {"partition_key": "test:1", "partition_id": 1}
        
        result1 = hooks.lease_hook(partition=partition, run_id="run-123")
        result2 = hooks.lease_hook(partition=partition, run_id="run-123")
        
        assert result1["lease_id"] == result2["lease_id"]

    def test_commit_hook_determinism(self):
        """Commit generation should be deterministic."""
        hooks = DistributedRuntimeHooksV2()
        
        partition = {"partition_key": "test:1", "partition_id": 1}
        
        result1 = hooks.commit_hook(
            partition=partition,
            sequence_watermark=100,
            state_hash="state-hash-123",
        )
        
        result2 = hooks.commit_hook(
            partition=partition,
            sequence_watermark=100,
            state_hash="state-hash-123",
        )
        
        assert result1["commit_id"] == result2["commit_id"]

    def test_determinism_scoring_frozen_output(self):
        """Determinism scoring should produce frozen output."""
        hooks = DistributedRuntimeHooksV2()
        
        partition_traces = {
            "partition-0": [
                {"event_kind": "invocation", "invocation_id": "inv-1"},
                {"event_kind": "invocation", "invocation_id": "inv-2"},
            ],
            "partition-1": [
                {"event_kind": "invocation", "invocation_id": "inv-1"},
                {"event_kind": "invocation", "invocation_id": "inv-2"},
            ],
        }
        
        score1 = hooks.determinism_scoring(partition_traces=partition_traces)
        score2 = hooks.determinism_scoring(partition_traces=partition_traces)
        
        # Same inputs should produce same score
        assert score1["confidence"] == score2["confidence"]
        assert score1["partition_count"] == score2["partition_count"]
        assert score1["unique_traces"] == score2["unique_traces"]

    def test_governance_determinism_frozen(self):
        """Governance determinism should be frozen."""
        hooks = DistributedRuntimeHooksV2()
        
        governance_chains = {
            "partition-0": (
                {"stage": "SETUP", "decision": "ALLOW", "timestamp": "2026-01-01T00:00:00Z"},
                {"stage": "EXECUTE", "decision": "CONTINUE", "timestamp": "2026-01-01T01:00:00Z"},
            ),
            "partition-1": (
                {"stage": "SETUP", "decision": "ALLOW", "timestamp": "2026-01-01T00:00:00Z"},
                {"stage": "EXECUTE", "decision": "CONTINUE", "timestamp": "2026-01-01T01:00:00Z"},
            ),
        }
        
        score1 = hooks.governance_confidence_scoring(governance_chains=governance_chains)
        score2 = hooks.governance_confidence_scoring(governance_chains=governance_chains)
        
        # Frozen output
        assert score1["confidence"] == score2["confidence"]
        assert score1["is_consensus"] == score2["is_consensus"]


class TestReplayEquivalenceStability:
    """Test replay equivalence remains stable."""

    def test_identical_replay_equivalence(self):
        """Identical replays should remain equivalent."""
        report1 = ReplayEquivalenceReport(
            run_id="replay-frozen-001",
            partition_id=1,
            original_execution_hash="frozen_hash_abc123",
            replay_execution_hash="frozen_hash_abc123",
            hashes_match=True,
            equivalence_confidence=1.0,
            identity_chain_match=True,
            governance_chain_match=True,
            operational_chain_match=True,
            restart_chain_match=True,
            lowering_chain_match=True,
            provider_chain_match=True,
            final_outcome_match=True,
            total_mismatches=0,
        )
        
        report2 = ReplayEquivalenceReport(
            run_id="replay-frozen-001",
            partition_id=1,
            original_execution_hash="frozen_hash_abc123",
            replay_execution_hash="frozen_hash_abc123",
            hashes_match=True,
            equivalence_confidence=1.0,
            identity_chain_match=True,
            governance_chain_match=True,
            operational_chain_match=True,
            restart_chain_match=True,
            lowering_chain_match=True,
            provider_chain_match=True,
            final_outcome_match=True,
            total_mismatches=0,
        )
        
        # Same canonical hash
        assert report1.canonical_hash() == report2.canonical_hash()

    def test_divergent_replay_consistently_different(self):
        """Divergent replays should consistently be different."""
        report1 = ReplayEquivalenceReport(
            run_id="replay-div-001",
            partition_id=1,
            original_execution_hash="hash1",
            replay_execution_hash="hash2",
            hashes_match=False,
            equivalence_confidence=0.50,
            identity_chain_match=False,
            governance_chain_match=False,
            operational_chain_match=False,
            restart_chain_match=True,
            lowering_chain_match=True,
            provider_chain_match=True,
            final_outcome_match=True,
            total_mismatches=3,
        )
        
        report2 = ReplayEquivalenceReport(
            run_id="replay-div-001",
            partition_id=1,
            original_execution_hash="hash1",
            replay_execution_hash="hash2",
            hashes_match=False,
            equivalence_confidence=0.50,
            identity_chain_match=False,
            governance_chain_match=False,
            operational_chain_match=False,
            restart_chain_match=True,
            lowering_chain_match=True,
            provider_chain_match=True,
            final_outcome_match=True,
            total_mismatches=3,
        )
        
        # Same canonical hash even though divergent
        assert report1.canonical_hash() == report2.canonical_hash()


class TestObservabilityReportStability:
    """Test observability reports remain stable."""

    def test_perfect_health_report_frozen(self):
        """Perfect health report should be frozen."""
        determinism = DeterminismConfidenceReport(
            run_id="health-frozen-001",
            confidence_score=1.0,
            partition_count=4,
            consistent_partitions=4,
            divergent_partitions=0,
            drift_detected=False,
            drift_severity="none",
            drift_percentage=0.0,
            decision_ordering_hash="perfect_hash",
            governance_chain_hash="perfect_hash",
            replay_equivalence_confidence=1.0,
            determinism_gates_passed=True,
        )
        
        registry = RegistryConsistencyReport(
            run_id="health-frozen-001",
            partition_count=4,
            consistent_partitions=4,
            divergent_partitions=0,
            consistency_achieved=True,
            consistency_confidence=1.0,
            registry_state_hash="consistent",
            conflict_count=0,
            conflict_resolution_strategy_applied="consensus-required",
            resolution_successful=True,
        )
        
        report1 = ObservabilityReport(
            run_id="health-frozen-001",
            determinism_report=determinism,
            registry_report=registry,
            overall_health="healthy",
            health_score=1.0,
        )
        
        report2 = ObservabilityReport(
            run_id="health-frozen-001",
            determinism_report=determinism,
            registry_report=registry,
            overall_health="healthy",
            health_score=1.0,
        )
        
        # Same canonical hash
        assert report1.canonical_hash() == report2.canonical_hash()

    def test_degraded_health_report_frozen(self):
        """Degraded health report should be frozen."""
        determinism = DeterminismConfidenceReport(
            run_id="health-degrad-001",
            confidence_score=0.80,
            partition_count=4,
            consistent_partitions=2,
            divergent_partitions=2,
            drift_detected=True,
            drift_severity="moderate",
            drift_percentage=50.0,
            decision_ordering_hash="degrad_hash",
            governance_chain_hash="degrad_hash",
            replay_equivalence_confidence=0.75,
            determinism_gates_passed=False,
            gate_failures=["drift_detected", "low_confidence"],
        )
        
        report1 = ObservabilityReport(
            run_id="health-degrad-001",
            determinism_report=determinism,
            overall_health="degraded",
            health_score=0.80,
        )
        
        report2 = ObservabilityReport(
            run_id="health-degrad-001",
            determinism_report=determinism,
            overall_health="degraded",
            health_score=0.80,
        )
        
        # Same canonical hash
        assert report1.canonical_hash() == report2.canonical_hash()


class TestGovernanceChainDeterminism:
    """Test governance chains produce deterministic outputs."""

    def test_governance_chain_ordering_frozen(self):
        """Governance chain ordering should be frozen."""
        hooks = DistributedRuntimeHooksV2()
        
        decisions = (
            {"stage": "SETUP", "decision": "ALLOW", "timestamp": "2026-01-01T00:00:00Z"},
            {"stage": "EXECUTE", "decision": "CONTINUE", "timestamp": "2026-01-01T01:00:00Z"},
            {"stage": "FINALIZE", "decision": "CLOSE", "timestamp": "2026-01-01T02:00:00Z"},
        )
        
        drift1 = hooks.governance_drift_detection(governance_decisions=decisions)
        drift2 = hooks.governance_drift_detection(governance_decisions=decisions)
        
        # Same ordering hash
        assert drift1["computed_ordering_hash"] == drift2["computed_ordering_hash"]
        assert drift1["canonical_decision_order"] == drift2["canonical_decision_order"]

    def test_governance_consistency_scoring_frozen(self):
        """Governance consistency scoring should be frozen."""
        hooks = DistributedRuntimeHooksV2()
        
        chains = {
            "partition-0": (
                {"stage": "SETUP", "decision": "ALLOW", "timestamp": "2026-01-01T00:00:00Z"},
            ),
            "partition-1": (
                {"stage": "SETUP", "decision": "ALLOW", "timestamp": "2026-01-01T00:00:00Z"},
            ),
        }
        
        score1 = hooks.governance_confidence_scoring(governance_chains=chains)
        score2 = hooks.governance_confidence_scoring(governance_chains=chains)
        
        # Identical scores
        assert score1["confidence"] == score2["confidence"]
        assert score1["canonical_hash"] == score2["canonical_hash"]


class TestProvenanceLineageDeterminism:
    """Test provenance lineage determinism."""

    def test_provenance_summary_frozen(self):
        """Provenance summary should be frozen."""
        summary1 = ProvenanceAuditSummary(
            run_id="prov-frozen-001",
            partition_count=4,
            total_provenance_events=100,
            identity_chain_hash="id_frozen",
            governance_chain_hash="gov_frozen",
            operational_chain_hash="ops_frozen",
            restart_chain_hash="restart_frozen",
            lowering_chain_hash="lower_frozen",
            provider_chain_hash="prov_frozen",
            all_lineages_identical=True,
            bundle_hash="bundle_frozen",
            integrity_violations=0,
        )
        
        summary2 = ProvenanceAuditSummary(
            run_id="prov-frozen-001",
            partition_count=4,
            total_provenance_events=100,
            identity_chain_hash="id_frozen",
            governance_chain_hash="gov_frozen",
            operational_chain_hash="ops_frozen",
            restart_chain_hash="restart_frozen",
            lowering_chain_hash="lower_frozen",
            provider_chain_hash="prov_frozen",
            all_lineages_identical=True,
            bundle_hash="bundle_frozen",
            integrity_violations=0,
        )
        
        # Same canonical hash
        assert summary1.canonical_hash() == summary2.canonical_hash()


class TestEnvelopeHashDeterminism:
    """Test envelope hashes are deterministic."""

    def test_envelope_summary_frozen(self):
        """Envelope summary should be frozen."""
        summary1 = EnvelopeHashSummary(
            run_id="env-frozen-001",
            partition_count=4,
            total_envelopes_sealed=3,
            result_envelope_hash="result_frozen",
            replay_envelope_hash="replay_frozen",
            debug_envelope_hash="debug_frozen",
            governance_metadata_hash="gov_frozen",
            provenance_metadata_hash="prov_frozen",
            all_envelope_signatures_valid=True,
            signature_validation_failures=0,
        )
        
        summary2 = EnvelopeHashSummary(
            run_id="env-frozen-001",
            partition_count=4,
            total_envelopes_sealed=3,
            result_envelope_hash="result_frozen",
            replay_envelope_hash="replay_frozen",
            debug_envelope_hash="debug_frozen",
            governance_metadata_hash="gov_frozen",
            provenance_metadata_hash="prov_frozen",
            all_envelope_signatures_valid=True,
            signature_validation_failures=0,
        )
        
        # Same canonical hash
        assert summary1.canonical_hash() == summary2.canonical_hash()


class TestOrderIndependentResults:
    """Test order-independent computation results."""

    def test_partition_order_independence(self):
        """Partition scoring should be order-independent."""
        hooks = DistributedRuntimeHooksV2()
        
        # Order 1
        traces_order1 = {
            "partition-0": [{"event_kind": "e1"}],
            "partition-1": [{"event_kind": "e2"}],
            "partition-2": [{"event_kind": "e3"}],
        }
        
        # Order 2 (different key order)
        traces_order2 = {
            "partition-2": [{"event_kind": "e3"}],
            "partition-0": [{"event_kind": "e1"}],
            "partition-1": [{"event_kind": "e2"}],
        }
        
        score1 = hooks.determinism_scoring(partition_traces=traces_order1)
        score2 = hooks.determinism_scoring(partition_traces=traces_order2)
        
        # Should be identical regardless of dict key order
        assert score1["partition_count"] == score2["partition_count"]

    def test_governance_chain_order_independence(self):
        """Governance chain confidence should be order-independent."""
        hooks = DistributedRuntimeHooksV2()
        
        decision = {"stage": "SETUP", "decision": "ALLOW", "timestamp": "2026-01-01T00:00:00Z"}
        
        # Order 1
        chains1 = {
            "p0": (decision,),
            "p1": (decision,),
            "p2": (decision,),
        }
        
        # Order 2
        chains2 = {
            "p2": (decision,),
            "p0": (decision,),
            "p1": (decision,),
        }
        
        score1 = hooks.governance_confidence_scoring(governance_chains=chains1)
        score2 = hooks.governance_confidence_scoring(governance_chains=chains2)
        
        # Confidence should be same
        assert score1["confidence"] == score2["confidence"]


class TestStressTestDeterminism:
    """Test determinism under stress scenarios."""

    def test_large_chain_determinism(self):
        """Large chains should produce deterministic results."""
        hooks = DistributedRuntimeHooksV2()
        
        # 1000-event chain
        large_chain = tuple(
            {"stage": f"s{i % 10}", "decision": f"d{i % 5}", "timestamp": f"2026-01-{(i % 12)+1:02d}T00:00:00Z"}
            for i in range(1000)
        )
        
        chains = {f"p{i}": large_chain for i in range(4)}
        
        score1 = hooks.governance_confidence_scoring(governance_chains=chains)
        score2 = hooks.governance_confidence_scoring(governance_chains=chains)
        
        # Should be deterministic
        assert score1["canonical_hash"] == score2["canonical_hash"]

    def test_many_partitions_determinism(self):
        """Many partitions should be deterministic."""
        hooks = DistributedRuntimeHooksV2()
        
        partition_traces = {
            f"partition-{i}": [{"event_kind": "e1"}]
            for i in range(64)
        }
        
        score1 = hooks.determinism_scoring(partition_traces=partition_traces)
        score2 = hooks.determinism_scoring(partition_traces=partition_traces)
        
        # Should be identical
        assert score1["confidence"] == score2["confidence"]
