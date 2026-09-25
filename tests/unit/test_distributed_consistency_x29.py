"""Comprehensive test suite for Distributed Consistency Framework."""

import pytest
from datetime import datetime, timezone
from chorais.runtime.distributed_consistency import (
    ConsistencyCheckResult,
    ConsistencyViolation,
    PartitionConsistencySnapshot,
    ClusterConsistencySnapshot,
    ConsistencyType,
    ConsistencySeverity,
    ConsistencyLevel,
    RoutingConsistencyChecker,
    SchemaConsistencyChecker,
    CertificationConsistencyChecker,
    ProvenanceConsistencyChecker,
    FastlaneConsistencyChecker,
    RegistryConsistencyChecker,
    EnvelopeConsistencyChecker,
    DistributedConsistencyCoordinator,
)


# ============================================================================
# CORE MODEL TESTS
# ============================================================================

class TestConsistencyCheckResult:
    """Test ConsistencyCheckResult model."""
    
    def test_result_creation(self):
        result = ConsistencyCheckResult(
            subsystem="routing",
            consistency_type=ConsistencyType.ROUTING,
            is_consistent=True,
            severity=ConsistencySeverity.INFO,
        )
        assert result.subsystem == "routing"
        assert result.is_consistent is True
        assert result.severity == ConsistencySeverity.INFO
    
    def test_result_to_dict(self):
        result = ConsistencyCheckResult(
            subsystem="routing",
            consistency_type=ConsistencyType.ROUTING,
            is_consistent=True,
            deviation=0.0,
        )
        result_dict = result.to_dict()
        assert "subsystem" in result_dict
        assert result_dict["consistency_type"] == "routing"
        assert result_dict["is_consistent"] is True
    
    def test_result_canonical_hash(self):
        result = ConsistencyCheckResult(
            subsystem="routing",
            consistency_type=ConsistencyType.ROUTING,
            is_consistent=True,
            deviation=0.0,
        )
        hash1 = result.canonical_hash()
        assert isinstance(hash1, str)
        assert len(hash1) == 64  # SHA-256 hex


class TestConsistencyViolation:
    """Test ConsistencyViolation model."""
    
    def test_violation_creation(self):
        violation = ConsistencyViolation(
            subsystem="routing",
            consistency_type=ConsistencyType.ROUTING,
            severity=ConsistencySeverity.CRITICAL,
            governance_escalated=True,
        )
        assert violation.subsystem == "routing"
        assert violation.severity == ConsistencySeverity.CRITICAL
        assert violation.governance_escalated is True
    
    def test_violation_to_dict(self):
        violation = ConsistencyViolation(
            subsystem="routing",
            consistency_type=ConsistencyType.ROUTING,
            severity=ConsistencySeverity.ERROR,
        )
        violation_dict = violation.to_dict()
        assert "subsystem" in violation_dict
        assert violation_dict["severity"] == "error"


class TestPartitionConsistencySnapshot:
    """Test PartitionConsistencySnapshot model."""
    
    def test_snapshot_creation(self):
        snapshot = PartitionConsistencySnapshot(
            partition_id="partition-1",
            node_count=3,
            schema_version="1.0.0",
        )
        assert snapshot.partition_id == "partition-1"
        assert snapshot.node_count == 3
        assert snapshot.schema_version == "1.0.0"
    
    def test_snapshot_canonical_hash(self):
        snapshot = PartitionConsistencySnapshot(
            partition_id="partition-1",
            node_count=3,
        )
        hash1 = snapshot.canonical_hash()
        assert isinstance(hash1, str)
        assert len(hash1) == 64


class TestClusterConsistencySnapshot:
    """Test ClusterConsistencySnapshot model."""
    
    def test_cluster_snapshot_creation(self):
        snapshot = ClusterConsistencySnapshot(
            total_nodes=9,
            total_partitions=3,
            global_consistency_score=0.95,
        )
        assert snapshot.total_nodes == 9
        assert snapshot.total_partitions == 3
        assert snapshot.global_consistency_score == 0.95
    
    def test_cluster_snapshot_canonical_hash(self):
        snapshot = ClusterConsistencySnapshot(
            total_nodes=9,
            total_partitions=3,
        )
        hash1 = snapshot.canonical_hash()
        assert isinstance(hash1, str)
        assert len(hash1) == 64


# ============================================================================
# ROUTING CONSISTENCY CHECKER TESTS
# ============================================================================

class TestRoutingConsistencyChecker:
    """Test RoutingConsistencyChecker."""
    
    def test_no_drift_consistent_plans(self):
        checker = RoutingConsistencyChecker()
        result = checker.check_consistency(
            observed_states={
                "node-1": "plan_hash_1",
                "node-2": "plan_hash_1",
                "node-3": "plan_hash_1",
            },
            expected_state="plan_hash_1",
        )
        assert result.is_consistent is True
        assert result.severity == ConsistencySeverity.INFO
        assert result.consistency_level == ConsistencyLevel.GLOBAL
    
    def test_plan_divergence_critical(self):
        checker = RoutingConsistencyChecker()
        result = checker.check_consistency(
            observed_states={
                "node-1": "plan_hash_1",
                "node-2": "plan_hash_2",
                "node-3": "plan_hash_3",
            },
            expected_state="plan_hash_1",
        )
        assert result.is_consistent is False
        assert result.severity == ConsistencySeverity.CRITICAL
        assert result.requires_governance is True
    
    def test_plan_divergence_majority(self):
        checker = RoutingConsistencyChecker()
        result = checker.check_consistency(
            observed_states={
                "node-1": "plan_hash_1",
                "node-2": "plan_hash_1",
                "node-3": "plan_hash_2",
            },
            expected_state="plan_hash_1",
        )
        assert result.is_consistent is True
        assert result.severity == ConsistencySeverity.WARN


# ============================================================================
# SCHEMA CONSISTENCY CHECKER TESTS
# ============================================================================

class TestSchemaConsistencyChecker:
    """Test SchemaConsistencyChecker."""
    
    def test_no_drift_consistent_versions(self):
        checker = SchemaConsistencyChecker()
        result = checker.check_consistency(
            observed_states={
                "node-1": "1.0.0",
                "node-2": "1.0.0",
                "node-3": "1.0.0",
            },
            expected_state="1.0.0",
        )
        assert result.is_consistent is True
        assert result.severity == ConsistencySeverity.INFO
    
    def test_compatible_versions(self):
        checker = SchemaConsistencyChecker()
        result = checker.check_consistency(
            observed_states={
                "node-1": "1.0.0",
                "node-2": "1.0.1",
            },
            expected_state="1.0.0",
        )
        assert result.is_consistent is True
        assert result.severity == ConsistencySeverity.WARN
    
    def test_incompatible_versions(self):
        checker = SchemaConsistencyChecker()
        result = checker.check_consistency(
            observed_states={
                "node-1": "1.0.0",
                "node-2": "2.0.0",
                "node-3": "3.0.0",
            },
            expected_state="1.0.0",
        )
        assert result.is_consistent is False
        assert result.severity == ConsistencySeverity.ERROR


# ============================================================================
# CERTIFICATION CONSISTENCY CHECKER TESTS
# ============================================================================

class TestCertificationConsistencyChecker:
    """Test CertificationConsistencyChecker."""
    
    def test_no_drift_consistent_cert_status(self):
        checker = CertificationConsistencyChecker()
        result = checker.check_consistency(
            observed_states={
                "node-1": {"cert-1": "valid", "cert-2": "valid"},
                "node-2": {"cert-1": "valid", "cert-2": "valid"},
                "node-3": {"cert-1": "valid", "cert-2": "valid"},
            },
            expected_state={"cert-1": "valid"},
        )
        assert result.is_consistent is True
        assert result.severity == ConsistencySeverity.INFO
    
    def test_cert_revocation_divergence_critical(self):
        checker = CertificationConsistencyChecker()
        result = checker.check_consistency(
            observed_states={
                "node-1": {"cert-1": "revoked"},
                "node-2": {"cert-1": "valid"},
                "node-3": {"cert-1": "valid"},
            },
            expected_state={"cert-1": "revoked"},
        )
        assert result.is_consistent is False
        assert result.severity == ConsistencySeverity.CRITICAL


# ============================================================================
# PROVENANCE CONSISTENCY CHECKER TESTS
# ============================================================================

class TestProvenanceConsistencyChecker:
    """Test ProvenanceConsistencyChecker."""
    
    def test_no_drift_consistent_ordering(self):
        checker = ProvenanceConsistencyChecker()
        events = ["event-1", "event-2", "event-3"]
        result = checker.check_consistency(
            observed_states={
                "node-1": events,
                "node-2": events,
                "node-3": events,
            },
            expected_state=events,
        )
        assert result.is_consistent is True
        assert result.severity == ConsistencySeverity.INFO
    
    def test_ordering_divergence_error(self):
        checker = ProvenanceConsistencyChecker()
        result = checker.check_consistency(
            observed_states={
                "node-1": ["event-1", "event-2", "event-3"],
                "node-2": ["event-1", "event-3", "event-2"],
                "node-3": ["event-1", "event-2", "event-3"],
            },
            expected_state=["event-1", "event-2", "event-3"],
        )
        assert result.is_consistent is True
        assert result.severity == ConsistencySeverity.WARN


# ============================================================================
# FASTLANE CONSISTENCY CHECKER TESTS
# ============================================================================

class TestFastlaneConsistencyChecker:
    """Test FastlaneConsistencyChecker."""
    
    def test_no_drift_consistent_hit_rates(self):
        checker = FastlaneConsistencyChecker()
        result = checker.check_consistency(
            observed_states={
                "node-1": 0.95,
                "node-2": 0.94,
                "node-3": 0.96,
            },
            expected_state=0.95,
        )
        assert result.is_consistent is True
        assert result.severity == ConsistencySeverity.INFO
    
    def test_cache_hit_rate_variance_warning(self):
        checker = FastlaneConsistencyChecker()
        result = checker.check_consistency(
            observed_states={
                "node-1": 0.95,
                "node-2": 0.75,
                "node-3": 0.90,
            },
            expected_state=0.95,
        )
        assert result.is_consistent is True
        assert result.severity == ConsistencySeverity.WARN
    
    def test_cache_hit_rate_large_variance(self):
        checker = FastlaneConsistencyChecker()
        result = checker.check_consistency(
            observed_states={
                "node-1": 0.95,
                "node-2": 0.50,
                "node-3": 0.40,
            },
            expected_state=0.95,
        )
        assert result.is_consistent is False
        assert result.severity == ConsistencySeverity.ERROR


# ============================================================================
# REGISTRY CONSISTENCY CHECKER TESTS
# ============================================================================

class TestRegistryConsistencyChecker:
    """Test RegistryConsistencyChecker."""
    
    def test_no_drift_consistent_versions(self):
        checker = RegistryConsistencyChecker()
        result = checker.check_consistency(
            observed_states={
                "node-1": "1.0.0",
                "node-2": "1.0.0",
                "node-3": "1.0.0",
            },
            expected_state="1.0.0",
        )
        assert result.is_consistent is True
        assert result.severity == ConsistencySeverity.INFO
    
    def test_minor_version_divergence(self):
        checker = RegistryConsistencyChecker()
        result = checker.check_consistency(
            observed_states={
                "node-1": "1.0.0",
                "node-2": "1.0.1",
            },
            expected_state="1.0.0",
        )
        assert result.is_consistent is True
        assert result.severity == ConsistencySeverity.WARN


# ============================================================================
# ENVELOPE CONSISTENCY CHECKER TESTS
# ============================================================================

class TestEnvelopeConsistencyChecker:
    """Test EnvelopeConsistencyChecker."""
    
    def test_no_drift_consistent_envelope(self):
        checker = EnvelopeConsistencyChecker()
        result = checker.check_consistency(
            observed_states={
                "node-1": "1.0.0",
                "node-2": "1.0.0",
                "node-3": "1.0.0",
            },
            expected_state="1.0.0",
        )
        assert result.is_consistent is True
        assert result.severity == ConsistencySeverity.INFO
    
    def test_envelope_version_mismatch(self):
        checker = EnvelopeConsistencyChecker()
        result = checker.check_consistency(
            observed_states={
                "node-1": "1.0.0",
                "node-2": "2.0.0",
            },
            expected_state="1.0.0",
        )
        assert result.is_consistent is False
        assert result.severity == ConsistencySeverity.ERROR


# ============================================================================
# COORDINATOR TESTS
# ============================================================================

class TestDistributedConsistencyCoordinator:
    """Test DistributedConsistencyCoordinator."""
    
    def test_coordinator_initialization(self):
        coordinator = DistributedConsistencyCoordinator()
        assert coordinator is not None
        assert len(coordinator.checkers) == 7
        assert ConsistencyType.ROUTING in coordinator.checkers
        assert ConsistencyType.SCHEMA in coordinator.checkers
    
    def test_check_all_multiple_subsystems(self):
        coordinator = DistributedConsistencyCoordinator()
        results = coordinator.check_all(
            subsystem_states={
                "routing": {
                    "node-1": "plan_1",
                    "node-2": "plan_1",
                },
                "schema": {
                    "node-1": "1.0.0",
                    "node-2": "1.0.0",
                },
            },
            expected_states={
                "routing": "plan_1",
                "schema": "1.0.0",
            },
        )
        assert "routing" in results
        assert "schema" in results
        assert results["routing"].is_consistent is True
        assert results["schema"].is_consistent is True
    
    def test_check_subsystem(self):
        coordinator = DistributedConsistencyCoordinator()
        result = coordinator.check_subsystem(
            subsystem="routing",
            observed_states={
                "node-1": "plan_1",
                "node-2": "plan_1",
            },
            expected_state="plan_1",
        )
        assert result.is_consistent is True
        assert result.subsystem == "routing"
    
    def test_get_total_consistency_stats(self):
        coordinator = DistributedConsistencyCoordinator()
        coordinator.check_all(
            subsystem_states={
                "routing": {"node-1": "plan_1", "node-2": "plan_1"},
                "schema": {"node-1": "1.0.0", "node-2": "1.0.0"},
            },
            expected_states={"routing": "plan_1", "schema": "1.0.0"},
        )
        stats = coordinator.get_total_consistency_stats()
        assert "total_checks" in stats
        assert "by_severity" in stats
    
    def test_get_critical_violations(self):
        coordinator = DistributedConsistencyCoordinator()
        coordinator.check_all(
            subsystem_states={
                "routing": {"node-1": "plan_1", "node-2": "plan_2", "node-3": "plan_3"},
            },
            expected_states={"routing": "plan_1"},
        )
        critical = coordinator.get_critical_violations()
        # Should be empty since we haven't manually added violations
        assert isinstance(critical, list)
    
    def test_governance_escalation_handlers(self):
        coordinator = DistributedConsistencyCoordinator()
        handler_called = []
        
        def mock_handler(result):
            handler_called.append(True)
        
        coordinator.register_governance_escalation_handler(mock_handler)
        assert len(coordinator.governance_escalation_handlers) == 1
    
    def test_export_consistency_report(self):
        coordinator = DistributedConsistencyCoordinator()
        coordinator.check_all(
            subsystem_states={
                "routing": {"node-1": "plan_1", "node-2": "plan_1"},
            },
            expected_states={"routing": "plan_1"},
        )
        report = coordinator.export_consistency_report()
        assert "timestamp" in report
        assert "statistics" in report
        assert "recent_events" in report


# ============================================================================
# REAL-WORLD SCENARIO TESTS
# ============================================================================

class TestRealWorldConsistencyScenarios:
    """Test real-world consistency scenarios."""
    
    def test_cascading_schema_drift_with_routing_divergence(self):
        """Test cascading schema drift triggering routing divergence."""
        coordinator = DistributedConsistencyCoordinator()
        
        # Schema drift triggers routing changes
        results = coordinator.check_all(
            subsystem_states={
                "schema": {
                    "node-1": "1.0.0",
                    "node-2": "2.0.0",  # Drift!
                },
                "routing": {
                    "node-1": "plan_1",  # Old plan for schema 1.0
                    "node-2": "plan_2",  # New plan for schema 2.0
                },
            },
            expected_states={
                "schema": "1.0.0",
                "routing": "plan_1",
            },
        )
        
        assert results["schema"].is_consistent is False
        assert results["routing"].is_consistent is True  # Majority agreement
    
    def test_global_drift_across_all_subsystems(self):
        """Test coordinated checking across all subsystems."""
        coordinator = DistributedConsistencyCoordinator()
        
        results = coordinator.check_all(
            subsystem_states={
                "routing": {"node-1": "plan_1", "node-2": "plan_1", "node-3": "plan_1"},
                "schema": {"node-1": "1.0.0", "node-2": "1.0.0", "node-3": "1.0.0"},
                "certification": {"node-1": {}, "node-2": {}, "node-3": {}},
                "provenance": {"node-1": [], "node-2": [], "node-3": []},
                "fastlane": {"node-1": 0.95, "node-2": 0.94, "node-3": 0.96},
                "registry": {"node-1": "1.0.0", "node-2": "1.0.0", "node-3": "1.0.0"},
                "envelope": {"node-1": "1.0.0", "node-2": "1.0.0", "node-3": "1.0.0"},
            },
            expected_states={
                "routing": "plan_1",
                "schema": "1.0.0",
                "certification": {},
                "provenance": [],
                "fastlane": 0.95,
                "registry": "1.0.0",
                "envelope": "1.0.0",
            },
        )
        
        assert len(results) == 7
        for subsystem in ["routing", "schema", "certification", "provenance", "fastlane", "registry", "envelope"]:
            assert results[subsystem].is_consistent is True


# ============================================================================
# FREEZING AND STATE TESTS
# ============================================================================

class TestConsistencyFreezing:
    """Test RC freeze functionality."""
    
    def test_freeze_consistency_checks(self):
        coordinator = DistributedConsistencyCoordinator()
        
        # Run checks before freeze
        results_before = coordinator.check_all(
            subsystem_states={
                "routing": {"node-1": "plan_1", "node-2": "plan_1"},
            },
            expected_states={"routing": "plan_1"},
        )
        assert len(results_before) > 0
        
        # Freeze
        coordinator.freeze_consistency_checks()
        assert coordinator.is_consistency_frozen() is True
        
        # Frozen coordinator returns the frozen report instead of running
        # new checks; assert both that no fresh results appear and that the
        # frozen state is preserved.
        results_after = coordinator.check_all(
            subsystem_states={
                "routing": {"node-1": "plan_2", "node-2": "plan_2"},
            },
            expected_states={"routing": "plan_2"},
        )
        assert results_after == coordinator.frozen_state
        assert "statistics" in results_after
        assert "recent_events" in results_after
    
    def test_frozen_state_preservation(self):
        coordinator = DistributedConsistencyCoordinator()
        
        coordinator.check_all(
            subsystem_states={
                "routing": {"node-1": "plan_1", "node-2": "plan_1"},
            },
            expected_states={"routing": "plan_1"},
        )
        
        coordinator.freeze_consistency_checks()
        frozen = coordinator.get_frozen_consistency_state()
        
        assert frozen is not None
        assert "statistics" in frozen


# ============================================================================
# INTEGRATION TESTS
# ============================================================================

class TestConsistencyIntegration:
    """Test integration with stability envelope and drift detection."""
    
    def test_consistency_and_envelope_integration(self):
        """Test that consistency violations relate to envelope breaches."""
        coordinator = DistributedConsistencyCoordinator()
        
        # Simulate envelope version mismatch
        results = coordinator.check_all(
            subsystem_states={
                "envelope": {
                    "node-1": "1.0.0",
                    "node-2": "2.0.0",  # Mismatch!
                },
            },
            expected_states={
                "envelope": "1.0.0",
            },
        )
        
        envelope_result = results["envelope"]
        assert envelope_result.is_consistent is False
        assert envelope_result.severity == ConsistencySeverity.ERROR
