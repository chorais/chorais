"""
Tests for observability surfaces (Phase 7).

Covers:
- Determinism confidence reports
- Replay equivalence reports
- Registry consistency reports
- Governance audit summaries
- Provenance audit summaries
- Envelope hash summaries
- Master observability report
- Health score computation
"""

import pytest
from datetime import datetime
from chorais.runtime.observability import (
    DeterminismConfidenceReport,
    ReplayEquivalenceReport,
    RegistryConsistencyReport,
    GovernanceAuditSummary,
    ProvenanceAuditSummary,
    EnvelopeHashSummary,
    ObservabilityReport,
    compute_health_score,
)


class TestDeterminismConfidenceReport:
    """Test determinism confidence reporting."""

    def test_report_creation(self):
        """Should create determinism confidence report."""
        report = DeterminismConfidenceReport(
            run_id="run-123",
            confidence_score=0.98,
            partition_count=4,
            consistent_partitions=4,
            divergent_partitions=0,
            drift_detected=False,
            drift_severity="none",
            drift_percentage=0.0,
            decision_ordering_hash="abc123",
            governance_chain_hash="def456",
            replay_equivalence_confidence=0.99,
            determinism_gates_passed=True,
            gate_failures=[],
        )
        assert report.run_id == "run-123"
        assert report.confidence_score == 0.98
        assert report.determinism_gates_passed is True

    def test_report_is_immutable(self):
        """Report should be frozen."""
        report = DeterminismConfidenceReport(
            run_id="run-123",
            confidence_score=0.98,
            partition_count=1,
            consistent_partitions=1,
            divergent_partitions=0,
            drift_detected=False,
            drift_severity="none",
            drift_percentage=0.0,
            decision_ordering_hash="hash",
            governance_chain_hash="hash",
            replay_equivalence_confidence=1.0,
            determinism_gates_passed=True,
        )
        with pytest.raises(Exception):  # FrozenInstanceError
            report.confidence_score = 0.50

    def test_to_canonical_dict(self):
        """Should produce canonical dict."""
        report = DeterminismConfidenceReport(
            run_id="run-123",
            confidence_score=0.95,
            partition_count=4,
            consistent_partitions=4,
            divergent_partitions=0,
            drift_detected=False,
            drift_severity="none",
            drift_percentage=0.0,
            decision_ordering_hash="hash",
            governance_chain_hash="hash",
            replay_equivalence_confidence=0.95,
            determinism_gates_passed=True,
            gate_failures=["violation1", "violation2"],
        )
        canonical = report.to_canonical_dict()
        assert canonical["run_id"] == "run-123"
        assert canonical["confidence_score"] == 0.95
        # Gate failures should be sorted
        assert canonical["gate_failures"] == ["violation1", "violation2"]

    def test_canonical_hash(self):
        """Should compute canonical hash."""
        report = DeterminismConfidenceReport(
            run_id="run-123",
            confidence_score=0.95,
            partition_count=4,
            consistent_partitions=4,
            divergent_partitions=0,
            drift_detected=False,
            drift_severity="none",
            drift_percentage=0.0,
            decision_ordering_hash="hash",
            governance_chain_hash="hash",
            replay_equivalence_confidence=0.95,
            determinism_gates_passed=True,
        )
        hash1 = report.canonical_hash()
        assert len(hash1) == 64  # SHA256 hex digest
        # Same report should produce same hash
        report2 = DeterminismConfidenceReport(
            run_id="run-123",
            confidence_score=0.95,
            partition_count=4,
            consistent_partitions=4,
            divergent_partitions=0,
            drift_detected=False,
            drift_severity="none",
            drift_percentage=0.0,
            decision_ordering_hash="hash",
            governance_chain_hash="hash",
            replay_equivalence_confidence=0.95,
            determinism_gates_passed=True,
        )
        hash2 = report2.canonical_hash()
        assert hash1 == hash2

    def test_degraded_confidence(self):
        """Should represent degraded confidence."""
        report = DeterminismConfidenceReport(
            run_id="run-123",
            confidence_score=0.75,
            partition_count=4,
            consistent_partitions=2,
            divergent_partitions=2,
            drift_detected=True,
            drift_severity="moderate",
            drift_percentage=50.0,
            decision_ordering_hash="hash1",
            governance_chain_hash="hash2",
            replay_equivalence_confidence=0.70,
            determinism_gates_passed=False,
            gate_failures=["drift detected", "low confidence"],
        )
        assert report.confidence_score == 0.75
        assert report.drift_detected is True
        assert len(report.gate_failures) == 2


class TestReplayEquivalenceReport:
    """Test replay equivalence reporting."""

    def test_report_creation(self):
        """Should create replay equivalence report."""
        report = ReplayEquivalenceReport(
            run_id="run-123",
            partition_id=1,
            original_execution_hash="abc123",
            replay_execution_hash="abc123",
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
        assert report.hashes_match is True
        assert report.equivalence_confidence == 1.0
        assert report.total_mismatches == 0

    def test_mismatched_hashes(self):
        """Should represent mismatched hashes."""
        report = ReplayEquivalenceReport(
            run_id="run-123",
            partition_id=1,
            original_execution_hash="abc123",
            replay_execution_hash="def456",
            hashes_match=False,
            equivalence_confidence=0.50,
            identity_chain_match=True,
            governance_chain_match=False,
            operational_chain_match=False,
            restart_chain_match=True,
            lowering_chain_match=True,
            provider_chain_match=True,
            final_outcome_match=True,
            total_mismatches=2,
            mismatch_details=["governance chain mismatch", "operational chain mismatch"],
        )
        assert report.hashes_match is False
        assert report.equivalence_confidence == 0.50
        assert report.total_mismatches == 2

    def test_canonical_hash_determinism(self):
        """Report hashes should be deterministic."""
        report1 = ReplayEquivalenceReport(
            run_id="run-123",
            partition_id=1,
            original_execution_hash="abc123",
            replay_execution_hash="abc123",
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
            run_id="run-123",
            partition_id=1,
            original_execution_hash="abc123",
            replay_execution_hash="abc123",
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
        assert report1.canonical_hash() == report2.canonical_hash()


class TestRegistryConsistencyReport:
    """Test registry consistency reporting."""

    def test_consistent_registry(self):
        """Should represent consistent registry."""
        report = RegistryConsistencyReport(
            run_id="run-123",
            partition_count=4,
            consistent_partitions=4,
            divergent_partitions=0,
            consistency_achieved=True,
            consistency_confidence=1.0,
            registry_state_hash="consistent_hash",
            conflict_count=0,
            conflict_resolution_strategy_applied="consensus-required",
            resolution_successful=True,
        )
        assert report.consistency_achieved is True
        assert report.consistency_confidence == 1.0
        assert report.conflict_count == 0

    def test_divergent_registry(self):
        """Should represent divergent registry."""
        report = RegistryConsistencyReport(
            run_id="run-123",
            partition_count=4,
            consistent_partitions=2,
            divergent_partitions=2,
            consistency_achieved=False,
            consistency_confidence=0.50,
            registry_state_hash="divergent_hash",
            conflict_count=3,
            conflicts_detected=["key1_mismatch", "key2_mismatch", "key3_mismatch"],
            conflict_resolution_strategy_applied="consensus-required",
            resolution_successful=False,
        )
        assert report.consistency_achieved is False
        assert report.conflict_count == 3

    def test_canonical_dict_sorting(self):
        """Conflicts should be sorted in canonical dict."""
        report = RegistryConsistencyReport(
            run_id="run-123",
            partition_count=4,
            consistent_partitions=2,
            divergent_partitions=2,
            consistency_achieved=False,
            consistency_confidence=0.50,
            registry_state_hash="hash",
            conflict_count=2,
            conflicts_detected=["conflict_z", "conflict_a"],
            conflict_resolution_strategy_applied="abort",
            resolution_successful=False,
        )
        canonical = report.to_canonical_dict()
        # Conflicts should be sorted
        assert canonical["conflicts_detected"] == ["conflict_a", "conflict_z"]


class TestGovernanceAuditSummary:
    """Test governance audit summaries."""

    def test_governance_summary_creation(self):
        """Should create governance summary."""
        summary = GovernanceAuditSummary(
            run_id="run-123",
            partition_count=4,
            total_governance_decisions=10,
            decision_stages=["SETUP", "EXECUTE", "FINALIZE"],
            governance_chain_hash="hash123",
            all_chains_identical=True,
            tamper_attempts_detected=0,
        )
        assert summary.total_governance_decisions == 10
        assert summary.all_chains_identical is True

    def test_governance_with_tamper_detection(self):
        """Should detect governance tampering."""
        summary = GovernanceAuditSummary(
            run_id="run-123",
            partition_count=4,
            total_governance_decisions=10,
            decision_stages=["SETUP", "EXECUTE"],
            governance_chain_hash="hash123",
            all_chains_identical=False,
            tamper_attempts_detected=2,
            tamper_details=[
                "partition_2: signature_mismatch",
                "partition_3: ordering_change",
            ],
        )
        assert summary.tamper_attempts_detected == 2
        assert len(summary.tamper_details) == 2


class TestProvenanceAuditSummary:
    """Test provenance audit summaries."""

    def test_provenance_summary_creation(self):
        """Should create provenance summary."""
        summary = ProvenanceAuditSummary(
            run_id="run-123",
            partition_count=4,
            total_provenance_events=50,
            identity_chain_hash="identity_hash",
            governance_chain_hash="gov_hash",
            operational_chain_hash="ops_hash",
            restart_chain_hash="restart_hash",
            lowering_chain_hash="lowering_hash",
            provider_chain_hash="provider_hash",
            all_lineages_identical=True,
            bundle_hash="bundle_hash",
            integrity_violations=0,
        )
        assert summary.total_provenance_events == 50
        assert summary.all_lineages_identical is True

    def test_provenance_with_violations(self):
        """Should track integrity violations."""
        summary = ProvenanceAuditSummary(
            run_id="run-123",
            partition_count=4,
            total_provenance_events=50,
            identity_chain_hash="hash1",
            governance_chain_hash="hash2",
            operational_chain_hash="hash3",
            restart_chain_hash="hash4",
            lowering_chain_hash="hash5",
            provider_chain_hash="hash6",
            all_lineages_identical=False,
            bundle_hash="bundle_hash",
            integrity_violations=2,
            violation_details=[
                "operational_chain: event_hash_mismatch at partition_2",
                "provider_chain: ordering_issue at partition_3",
            ],
        )
        assert summary.integrity_violations == 2


class TestEnvelopeHashSummary:
    """Test envelope hash summaries."""

    def test_envelope_summary_creation(self):
        """Should create envelope summary."""
        summary = EnvelopeHashSummary(
            run_id="run-123",
            partition_count=4,
            total_envelopes_sealed=3,
            result_envelope_hash="result_hash",
            replay_envelope_hash="replay_hash",
            debug_envelope_hash="debug_hash",
            governance_metadata_hash="gov_hash",
            provenance_metadata_hash="prov_hash",
            all_envelope_signatures_valid=True,
            signature_validation_failures=0,
        )
        assert summary.total_envelopes_sealed == 3
        assert summary.all_envelope_signatures_valid is True

    def test_envelope_with_signature_failures(self):
        """Should track signature validation failures."""
        summary = EnvelopeHashSummary(
            run_id="run-123",
            partition_count=4,
            total_envelopes_sealed=3,
            result_envelope_hash="result_hash",
            replay_envelope_hash="replay_hash",
            debug_envelope_hash="debug_hash",
            governance_metadata_hash="gov_hash",
            provenance_metadata_hash="prov_hash",
            all_envelope_signatures_valid=False,
            signature_validation_failures=2,
            validation_failure_details=[
                "envelope_2: algorithm mismatch",
                "envelope_3: signature verification failed",
            ],
        )
        assert summary.signature_validation_failures == 2


class TestMasterObservabilityReport:
    """Test master observability report."""

    def test_report_creation(self):
        """Should create master observability report."""
        determinism_report = DeterminismConfidenceReport(
            run_id="run-123",
            confidence_score=0.95,
            partition_count=4,
            consistent_partitions=4,
            divergent_partitions=0,
            drift_detected=False,
            drift_severity="none",
            drift_percentage=0.0,
            decision_ordering_hash="hash",
            governance_chain_hash="hash",
            replay_equivalence_confidence=0.95,
            determinism_gates_passed=True,
        )
        
        report = ObservabilityReport(
            run_id="run-123",
            determinism_report=determinism_report,
            overall_health="healthy",
            health_score=0.95,
        )
        
        assert report.run_id == "run-123"
        assert report.overall_health == "healthy"
        assert report.determinism_report == determinism_report

    def test_master_report_immutable(self):
        """Master report should be frozen."""
        report = ObservabilityReport(
            run_id="run-123",
            overall_health="healthy",
            health_score=0.95,
        )
        with pytest.raises(Exception):  # FrozenInstanceError
            report.overall_health = "degraded"

    def test_canonical_dict_with_all_reports(self):
        """Should include all reports in canonical dict."""
        determinism_report = DeterminismConfidenceReport(
            run_id="run-123",
            confidence_score=0.95,
            partition_count=4,
            consistent_partitions=4,
            divergent_partitions=0,
            drift_detected=False,
            drift_severity="none",
            drift_percentage=0.0,
            decision_ordering_hash="hash",
            governance_chain_hash="hash",
            replay_equivalence_confidence=0.95,
            determinism_gates_passed=True,
        )
        
        replay_report = ReplayEquivalenceReport(
            run_id="run-123",
            partition_id=1,
            original_execution_hash="abc",
            replay_execution_hash="abc",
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
        
        report = ObservabilityReport(
            run_id="run-123",
            determinism_report=determinism_report,
            replay_reports={1: replay_report},
            overall_health="healthy",
            health_score=0.95,
        )
        
        canonical = report.to_canonical_dict()
        assert "determinism_report" in canonical
        assert "replay_reports" in canonical


class TestHealthScoreComputation:
    """Test health score computation."""

    def test_perfect_health_all_1_0(self):
        """Score 1.0 when all components are perfect."""
        score, status = compute_health_score(
            determinism_confidence=1.0,
            registry_consistency=1.0,
            replay_equivalence=1.0,
            governance_integrity=1.0,
            provenance_integrity=1.0,
        )
        assert score == 1.0
        assert status == "healthy"

    def test_healthy_score(self):
        """Score >= 0.95 is healthy."""
        score, status = compute_health_score(
            determinism_confidence=0.95,
            registry_consistency=0.96,
            replay_equivalence=0.97,
        )
        assert score >= 0.95
        assert status == "healthy"

    def test_degraded_score(self):
        """Score 0.80-0.95 is degraded."""
        score, status = compute_health_score(
            determinism_confidence=0.85,
            registry_consistency=0.82,
        )
        assert 0.80 <= score < 0.95
        assert status == "degraded"

    def test_critical_score(self):
        """Score 0.50-0.80 is critical."""
        score, status = compute_health_score(
            determinism_confidence=0.70,
            registry_consistency=0.60,
        )
        assert 0.50 <= score < 0.80
        assert status == "critical"

    def test_failed_score(self):
        """Score < 0.50 is failed."""
        score, status = compute_health_score(
            determinism_confidence=0.30,
            registry_consistency=0.20,
        )
        assert score < 0.50
        assert status == "failed"

    def test_single_component(self):
        """Should work with single component."""
        score, status = compute_health_score(determinism_confidence=0.95)
        assert score == 0.95
        assert status == "healthy"

    def test_no_components(self):
        """Should return unknown when no components."""
        score, status = compute_health_score()
        assert score == 0.5
        assert status == "unknown"

    def test_average_calculation(self):
        """Should average multiple components."""
        score, status = compute_health_score(
            determinism_confidence=1.0,
            registry_consistency=0.80,
        )
        expected = (1.0 + 0.80) / 2
        assert abs(score - expected) < 0.001
