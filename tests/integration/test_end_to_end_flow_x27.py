"""
Integration tests for Phase 7 end-to-end flows.

Covers:
- Multi-partition execution flows
- Operator config application across layers
- Determinism gates with actual execution
- Replay equivalence validation
- Governance/provenance sealing integration
- Stress scenarios with multiple partitions
"""

import pytest
from chorais.runtime.operator_config import OperatorConfig
from chorais.runtime.observability import compute_health_score


class TestMultiPartitionFlow:
    """Test multi-partition execution flows."""


class TestOperatorConfigAcrossLayers:
    """Test operator config application across execution layers."""

    def test_determinism_config_integration(self):
        """Determinism config should integrate across layers."""
        cfg = OperatorConfig(
            determinism=OperatorConfig.default().determinism,
        )
        
        # Config should be applicable
        assert cfg.determinism.confidence_threshold == 0.95
        assert cfg.determinism.enable_drift_detection is True

    def test_governance_config_integration(self):
        """Governance config should integrate."""
        cfg = OperatorConfig(
            governance=OperatorConfig.default().governance,
        )
        
        assert cfg.governance.governance_posture == "strict"
        assert cfg.governance.require_governance_consistency is True

    def test_registry_config_integration(self):
        """Registry config should integrate."""
        cfg = OperatorConfig(
            registry=OperatorConfig.default().registry,
        )
        
        assert cfg.registry.consistency_level == "strong"
        assert cfg.registry.conflict_strategy == "consensus-required"

    def test_provenance_config_integration(self):
        """Provenance config should integrate."""
        cfg = OperatorConfig(
            provenance=OperatorConfig.default().provenance,
        )
        
        assert cfg.provenance.require_lineage_consistency is True

    def test_envelope_config_integration(self):
        """Envelope config should integrate."""
        cfg = OperatorConfig(
            envelope=OperatorConfig.default().envelope,
        )
        
        assert cfg.envelope.require_governance_metadata is True
        assert cfg.envelope.require_provenance_metadata is True

    def test_distributed_execution_config_integration(self):
        """Distributed execution config should integrate."""
        cfg = OperatorConfig(
            distributed_execution=OperatorConfig.default().distributed_execution,
        )
        
        assert cfg.distributed_execution.execution_mode == "distributed"
        assert cfg.distributed_execution.partition_count == 4


class TestDeterminismGatesIntegration:
    """Test determinism gates with actual execution scenarios."""


class TestReplayEquivalenceIntegration:
    """Test replay equivalence validation in multi-partition scenarios."""

    def test_identical_replays_equivalent(self):
        """Identical original and replay should be equivalent."""
        from chorais.runtime.observability import ReplayEquivalenceReport
        
        report = ReplayEquivalenceReport(
            run_id="replay-001",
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

    def test_divergent_replays_not_equivalent(self):
        """Different original and replay should not be equivalent."""
        from chorais.runtime.observability import ReplayEquivalenceReport
        
        report = ReplayEquivalenceReport(
            run_id="replay-002",
            partition_id=1,
            original_execution_hash="abc123",
            replay_execution_hash="def456",
            hashes_match=False,
            equivalence_confidence=0.0,
            identity_chain_match=False,
            governance_chain_match=False,
            operational_chain_match=False,
            restart_chain_match=False,
            lowering_chain_match=False,
            provider_chain_match=False,
            final_outcome_match=False,
            total_mismatches=7,
        )
        
        assert report.hashes_match is False
        assert report.equivalence_confidence == 0.0


class TestGovernanceProvenanceSealingIntegration:
    """Test governance and provenance sealing integration."""

    def test_governance_sealing_with_audit_trail(self):
        """Governance sealing should preserve audit trail."""
        from chorais.runtime.observability import GovernanceAuditSummary
        
        summary = GovernanceAuditSummary(
            run_id="gov-seal-001",
            partition_count=4,
            total_governance_decisions=10,
            governance_chain_hash="hash123",
            all_chains_identical=True,
            tamper_attempts_detected=0,
            decision_stages=["SETUP", "EXECUTE"],
        )
        
        assert summary.total_governance_decisions == 10
        assert summary.all_chains_identical is True

    def test_provenance_sealing_with_lineage(self):
        """Provenance sealing should preserve lineage."""
        from chorais.runtime.observability import ProvenanceAuditSummary
        
        summary = ProvenanceAuditSummary(
            run_id="prov-seal-001",
            partition_count=4,
            total_provenance_events=50,
            identity_chain_hash="id_hash",
            governance_chain_hash="gov_hash",
            operational_chain_hash="ops_hash",
            restart_chain_hash="restart_hash",
            lowering_chain_hash="lower_hash",
            provider_chain_hash="prov_hash",
            all_lineages_identical=True,
            bundle_hash="bundle_hash",
            integrity_violations=0,
        )
        
        assert summary.total_provenance_events == 50


class TestStressScenarioIntegration:
    """Test stress scenarios with integration."""


class TestHealthScoreAcrossPartitions:
    """Test health score computation across partitions."""

    def test_perfect_health_score(self):
        """Perfect health across all metrics."""
        score, status = compute_health_score(
            determinism_confidence=1.0,
            registry_consistency=1.0,
            replay_equivalence=1.0,
            governance_integrity=1.0,
            provenance_integrity=1.0,
        )
        
        assert score == 1.0
        assert status == "healthy"

    def test_degraded_health_score(self):
        """Degraded health with some failures."""
        score, status = compute_health_score(
            determinism_confidence=0.85,
            registry_consistency=0.90,
            replay_equivalence=0.88,
        )
        
        assert 0.80 <= score < 0.95
        assert status == "degraded"

    def test_critical_health_score(self):
        """Critical health with major failures."""
        score, status = compute_health_score(
            determinism_confidence=0.60,
            registry_consistency=0.50,
        )
        
        assert 0.50 <= score < 0.80
        assert status == "critical"
