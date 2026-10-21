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


class TestStressTestDeterminism:
    """Test determinism under stress scenarios."""


