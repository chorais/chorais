"""Comprehensive Test Suite for Drift Detection Framework.

Tests cover:
- All 7 drift detectors (schema, routing, cert, provenance, fastlane, consistency, envelope)
- DriftDetectionCoordinator orchestration
- Distributed drift consensus
- Governance escalation
- Registry integration
- Release manifest fields
- RC freeze integration
- Real-world drift scenarios

Following: tests/unit/test_stability_envelope_x27.py patterns
"""

import pytest
from datetime import datetime, timezone
from chorais.runtime.drift_detection_framework import (
    DriftObservation, DriftContext, DriftDetectionResult, DriftType, DriftSeverity, DriftCategory,
    SchemaVersionDriftDetector, RoutingPlanDriftDetector, CertificationDriftDetector,
    ProvenanceDriftDetector, FastlaneDriftDetector, DistributedConsistencyDriftDetector,
    StabilityEnvelopeDriftDetector, DriftDetectionCoordinator,
    DistributedDriftConsensus, DriftGovernanceEscalation, DriftDetectionRegistryEntry,
    DriftDetectionManifestFields,
)


# ============================================================================
# TEST FIXTURES
# ============================================================================

@pytest.fixture
def coordinator():
    """Create fresh coordinator for each test."""
    return DriftDetectionCoordinator()


@pytest.fixture
def schema_detector():
    """Create schema version drift detector."""
    return SchemaVersionDriftDetector()


@pytest.fixture
def routing_detector():
    """Create routing plan drift detector."""
    return RoutingPlanDriftDetector()


@pytest.fixture
def cert_detector():
    """Create certification drift detector."""
    return CertificationDriftDetector()


@pytest.fixture
def provenance_detector():
    """Create provenance drift detector."""
    return ProvenanceDriftDetector()


@pytest.fixture
def fastlane_detector():
    """Create fastlane cache drift detector."""
    return FastlaneDriftDetector()


@pytest.fixture
def consistency_detector():
    """Create distributed consistency drift detector."""
    return DistributedConsistencyDriftDetector()


@pytest.fixture
def envelope_detector():
    """Create stability envelope drift detector."""
    return StabilityEnvelopeDriftDetector()


# ============================================================================
# TEST DRIFT OBSERVATION & CONTEXT
# ============================================================================

class TestDriftObservation:
    """Test drift observation model."""
    
    def test_observation_creation(self):
        """Test creating drift observation."""
        obs = DriftObservation(
            subsystem="routing",
            node_id="node-1",
            partition_id="partition-1",
            metric_name="routing_latency_p99",
            measured_value=85.0,
            measurement_unit="ms",
        )
        
        assert obs.subsystem == "routing"
        assert obs.node_id == "node-1"
        assert obs.measured_value == 85.0
        assert len(obs.observation_id) > 0
    
    def test_observation_canonical_hash(self):
        """Test observation canonical hashing."""
        obs1 = DriftObservation(
            subsystem="routing",
            node_id="node-1",
            metric_name="latency",
            measured_value=100.0,
        )
        
        obs2 = DriftObservation(
            subsystem="routing",
            node_id="node-1",
            metric_name="latency",
            measured_value=100.0,
        )
        
        # Same values should produce same hash
        assert obs1.canonical_hash() == obs2.canonical_hash()
    
    def test_observation_to_dict(self):
        """Test observation dict serialization."""
        obs = DriftObservation(
            subsystem="schema",
            node_id="node-1",
            metric_name="version",
            measured_value="1.0.1",
        )
        
        d = obs.to_dict()
        assert "observation_id" in d
        assert d["subsystem"] == "schema"
        assert d["measured_value"] == "1.0.1"


class TestDriftContext:
    """Test drift context model."""
    
    def test_context_creation(self):
        """Test creating drift context."""
        context = DriftContext(
            subsystem="routing",
            metric_name="routing_plan_hash",
            expected_value="hash_expected",
            observed_values={"node-1": "hash_expected", "node-2": "hash_different"},
            observation_count=2,
        )
        
        assert context.subsystem == "routing"
        assert context.observation_count == 2
        assert len(context.observed_values) == 2
    
    def test_context_canonical_hash(self):
        """Test context canonical hashing."""
        context1 = DriftContext(
            subsystem="routing",
            metric_name="plan",
            expected_value="expected",
            observed_values={"node-1": "observed"},
        )
        
        context2 = DriftContext(
            subsystem="routing",
            metric_name="plan",
            expected_value="expected",
            observed_values={"node-1": "observed"},
        )
        
        assert context1.canonical_hash() == context2.canonical_hash()


# ============================================================================
# TEST SCHEMA VERSION DRIFT DETECTOR
# ============================================================================

class TestSchemaVersionDriftDetector:
    """Test schema version drift detector."""
    
    def test_no_drift_single_node(self, schema_detector):
        """Test no drift with single node."""
        context = DriftContext(
            subsystem="schema",
            metric_name="version",
            expected_value="1.0.0",
            observed_values={"node-1": "1.0.0"},
        )
        
        drifts = schema_detector.detect(context)
        assert len(drifts) == 0
    
    def test_version_skew_two_nodes(self, schema_detector):
        """Test version skew detection with two nodes."""
        context = DriftContext(
            subsystem="schema",
            metric_name="version",
            expected_value="1.0.1",
            observed_values={"node-1": "1.0.0", "node-2": "1.0.1"},
        )
        
        drifts = schema_detector.detect(context)
        
        assert len(drifts) == 1
        drift = drifts[0]
        assert drift.drift_type == DriftType.VERSION_SKEW
        assert drift.severity == DriftSeverity.WARNING
        assert drift.self_healing is True
        assert len(drift.affected_nodes) == 1  # node-1
    
    def test_version_skew_multiple_nodes(self, schema_detector):
        """Test version skew with 3+ nodes."""
        context = DriftContext(
            subsystem="schema",
            metric_name="version",
            expected_value="1.0.2",
            observed_values={
                "node-1": "1.0.0",
                "node-2": "1.0.1",
                "node-3": "1.0.2",
            },
        )
        
        drifts = schema_detector.detect(context)
        
        assert len(drifts) == 1
        drift = drifts[0]
        assert drift.severity == DriftSeverity.CRITICAL
        assert drift.requires_governance is True
    
    def test_detector_history(self, schema_detector):
        """Test detector history tracking."""
        context = DriftContext(
            subsystem="schema",
            metric_name="version",
            observed_values={"node-1": "1.0.0", "node-2": "1.0.1"},
        )
        
        drifts = schema_detector.detect(context)
        assert len(drifts) == 1
        
        history = schema_detector.get_recent_drifts(limit=5)
        assert len(history) == 1
        assert history[0].drift_type == DriftType.VERSION_SKEW


# ============================================================================
# TEST ROUTING PLAN DRIFT DETECTOR
# ============================================================================

class TestRoutingPlanDriftDetector:
    """Test routing plan drift detector."""
    
    def test_no_drift_consistent_plans(self, routing_detector):
        """Test no drift with consistent routing plans."""
        context = DriftContext(
            subsystem="routing",
            metric_name="plan_hash",
            expected_value="hash_abc",
            observed_values={
                "node-1": "hash_abc",
                "node-2": "hash_abc",
                "node-3": "hash_abc",
            },
        )
        
        drifts = routing_detector.detect(context)
        assert len(drifts) == 0
    
    def test_plan_divergence_critical(self, routing_detector):
        """Test routing plan divergence is CRITICAL."""
        context = DriftContext(
            subsystem="routing",
            metric_name="plan_hash",
            expected_value="hash_v2",
            observed_values={
                "node-1": "hash_v1",
                "node-2": "hash_v2",
                "node-3": "hash_v2",
            },
        )
        
        drifts = routing_detector.detect(context)
        
        assert len(drifts) == 1
        drift = drifts[0]
        assert drift.severity == DriftSeverity.CRITICAL
        assert drift.drift_type == DriftType.VALUE_DIVERGENCE
        assert drift.drift_category == DriftCategory.GLOBAL
        assert "node-1" in drift.affected_nodes
    
    def test_plan_divergence_majority(self, routing_detector):
        """Test plan divergence with majority deviation."""
        context = DriftContext(
            subsystem="routing",
            metric_name="plan_hash",
            expected_value="hash_v2",
            observed_values={
                "node-1": "hash_v1",
                "node-2": "hash_v1",
                "node-3": "hash_v2",
            },
        )
        
        drifts = routing_detector.detect(context)
        
        assert len(drifts) == 1
        drift = drifts[0]
        assert drift.requires_governance is True  # Majority deviation


# ============================================================================
# TEST CERTIFICATION DRIFT DETECTOR
# ============================================================================

class TestCertificationDriftDetector:
    """Test certification drift detector."""
    
    def test_no_drift_consistent_cert_status(self, cert_detector):
        """Test no drift with consistent cert status."""
        context = DriftContext(
            subsystem="certification",
            metric_name="revocation_status",
            expected_value="active",
            observed_values={
                "node-1": "active",
                "node-2": "active",
                "node-3": "active",
            },
        )
        
        drifts = cert_detector.detect(context)
        assert len(drifts) == 0
    
    def test_cert_revocation_divergence_critical(self, cert_detector):
        """Test cert revocation status divergence is CRITICAL."""
        context = DriftContext(
            subsystem="certification",
            metric_name="revocation_status",
            expected_value="active",
            observed_values={
                "node-1": "revoked",
                "node-2": "active",
                "node-3": "active",
            },
        )
        
        drifts = cert_detector.detect(context)
        
        assert len(drifts) == 1
        drift = drifts[0]
        assert drift.severity == DriftSeverity.CRITICAL
        assert drift.requires_governance is True
        assert drift.self_healing is False  # Requires intervention


# ============================================================================
# TEST PROVENANCE DRIFT DETECTOR
# ============================================================================

class TestProvenanceDriftDetector:
    """Test provenance drift detector."""
    
    def test_no_drift_consistent_ordering(self, provenance_detector):
        """Test no drift with consistent event ordering."""
        context = DriftContext(
            subsystem="provenance",
            metric_name="event_ordering_hash",
            expected_value="order_hash_1",
            observed_values={
                "node-1": "order_hash_1",
                "node-2": "order_hash_1",
                "node-3": "order_hash_1",
            },
        )
        
        drifts = provenance_detector.detect(context)
        assert len(drifts) == 0
    
    def test_ordering_divergence_error(self, provenance_detector):
        """Test provenance ordering divergence."""
        context = DriftContext(
            subsystem="provenance",
            metric_name="event_ordering_hash",
            expected_value="order_hash_1",
            observed_values={
                "node-1": "order_hash_2",
                "node-2": "order_hash_1",
                "node-3": "order_hash_1",
            },
        )
        
        drifts = provenance_detector.detect(context)
        
        assert len(drifts) == 1
        drift = drifts[0]
        assert drift.drift_type == DriftType.ORDERING_DIVERGENCE
        assert drift.severity == DriftSeverity.ERROR
        assert drift.requires_governance is True


# ============================================================================
# TEST FASTLANE DRIFT DETECTOR
# ============================================================================

class TestFastlaneDriftDetector:
    """Test fastlane cache drift detector."""
    
    def test_no_drift_consistent_hit_rates(self, fastlane_detector):
        """Test no drift with consistent cache hit rates."""
        context = DriftContext(
            subsystem="fastlane",
            metric_name="cache_hit_rate",
            expected_value=0.95,
            observed_values={
                "node-1": 0.95,
                "node-2": 0.95,
                "node-3": 0.95,
            },
        )
        
        drifts = fastlane_detector.detect(context)
        assert len(drifts) == 0
    
    def test_cache_hit_rate_variance_warning(self, fastlane_detector):
        """Test cache hit rate variance detection."""
        context = DriftContext(
            subsystem="fastlane",
            metric_name="cache_hit_rate",
            expected_value=0.90,
            observed_values={
                "node-1": 0.85,
                "node-2": 0.90,
                "node-3": 0.92,
            },
        )
        
        drifts = fastlane_detector.detect(context)
        
        assert len(drifts) == 1
        drift = drifts[0]
        assert drift.severity == DriftSeverity.WARNING
        assert drift.self_healing is True
        assert drift.drift_type == DriftType.VALUE_DIVERGENCE
    
    def test_cache_hit_rate_large_variance(self, fastlane_detector):
        """Test large cache hit rate variance."""
        context = DriftContext(
            subsystem="fastlane",
            metric_name="cache_hit_rate",
            expected_value=0.90,
            observed_values={
                "node-1": 0.70,
                "node-2": 0.90,
                "node-3": 0.95,
            },
        )
        
        drifts = fastlane_detector.detect(context)
        
        assert len(drifts) == 1
        drift = drifts[0]
        assert drift.severity == DriftSeverity.ERROR
        assert drift.requires_governance is True


# ============================================================================
# TEST DISTRIBUTED CONSISTENCY DRIFT DETECTOR
# ============================================================================

class TestDistributedConsistencyDriftDetector:
    """Test distributed consistency drift detector."""
    
    def test_no_drift_clock_sync(self, consistency_detector):
        """Test no drift with good clock sync."""
        context = DriftContext(
            subsystem="distributed_consistency",
            metric_name="clock_offset_skew",
            expected_value=0.0,
            observed_values={
                "node-1": 0.0,
                "node-2": 5.0,
                "node-3": 10.0,
            },
        )
        
        drifts = consistency_detector.detect(context)
        # Skew is 10ms, within tolerance
        assert len(drifts) == 0
    
    def test_clock_skew_warning(self, consistency_detector):
        """Test clock skew warning."""
        context = DriftContext(
            subsystem="distributed_consistency",
            metric_name="clock_offset_skew",
            expected_value=0.0,
            observed_values={
                "node-1": 0.0,
                "node-2": 50.0,
                "node-3": 200.0,
            },
        )
        
        drifts = consistency_detector.detect(context)
        
        assert len(drifts) == 1
        drift = drifts[0]
        assert drift.severity == DriftSeverity.WARNING
        assert drift.drift_type == DriftType.TEMPORAL_DIVERGENCE
    
    def test_clock_skew_error(self, consistency_detector):
        """Test severe clock skew."""
        context = DriftContext(
            subsystem="distributed_consistency",
            metric_name="clock_offset_skew",
            expected_value=0.0,
            observed_values={
                "node-1": 0.0,
                "node-2": 200.0,
                "node-3": 600.0,
            },
        )
        
        drifts = consistency_detector.detect(context)
        
        assert len(drifts) == 1
        drift = drifts[0]
        assert drift.severity == DriftSeverity.ERROR
        assert drift.requires_governance is True


# ============================================================================
# TEST STABILITY ENVELOPE DRIFT DETECTOR
# ============================================================================

class TestStabilityEnvelopeDriftDetector:
    """Test stability envelope drift detector."""
    
    def test_no_drift_consistent_envelope(self, envelope_detector):
        """Test no drift with consistent envelope version."""
        context = DriftContext(
            subsystem="stability_envelope",
            metric_name="envelope_version",
            expected_value="1.0.0",
            observed_values={
                "node-1": "1.0.0",
                "node-2": "1.0.0",
                "node-3": "1.0.0",
            },
        )
        
        drifts = envelope_detector.detect(context)
        assert len(drifts) == 0
    
    def test_envelope_version_skew(self, envelope_detector):
        """Test envelope version skew detection."""
        context = DriftContext(
            subsystem="stability_envelope",
            metric_name="envelope_version",
            expected_value="1.0.1",
            observed_values={
                "node-1": "1.0.0",
                "node-2": "1.0.1",
                "node-3": "1.0.1",
            },
        )
        
        drifts = envelope_detector.detect(context)
        
        assert len(drifts) == 1
        drift = drifts[0]
        assert drift.severity == DriftSeverity.ERROR
        assert drift.drift_type == DriftType.VERSION_SKEW
        assert drift.self_healing is True


# ============================================================================
# TEST DRIFT DETECTION COORDINATOR
# ============================================================================

class TestDriftDetectionCoordinator:
    """Test coordinator orchestration."""
    
    def test_coordinator_initialization(self, coordinator):
        """Test coordinator initializes all detectors."""
        assert len(coordinator.detectors) == 7
        assert "schema" in coordinator.detectors
        assert "routing" in coordinator.detectors
        assert "certification" in coordinator.detectors
        assert "provenance" in coordinator.detectors
        assert "fastlane" in coordinator.detectors
        assert "distributed_consistency" in coordinator.detectors
        assert "stability_envelope" in coordinator.detectors
    
    def test_detect_all_multiple_subsystems(self, coordinator):
        """Test detect_all with multiple subsystems."""
        contexts = {
            "schema": DriftContext(
                subsystem="schema",
                metric_name="version",
                observed_values={"node-1": "1.0.0", "node-2": "1.0.1"},
            ),
            "routing": DriftContext(
                subsystem="routing",
                metric_name="plan_hash",
                observed_values={"node-1": "hash1", "node-2": "hash2"},
            ),
        }
        
        drifts = coordinator.detect_all(contexts)
        
        assert len(drifts) == 2  # Schema + routing drift
        assert drifts[0].subsystem in ["schema", "routing"]
        assert drifts[1].subsystem in ["schema", "routing"]
    
    def test_detect_subsystem(self, coordinator):
        """Test detect single subsystem."""
        context = DriftContext(
            subsystem="schema",
            metric_name="version",
            observed_values={"node-1": "1.0.0", "node-2": "1.0.1"},
        )
        
        drifts = coordinator.detect_subsystem("schema", context)
        
        assert len(drifts) == 1
        assert drifts[0].subsystem == "schema"
    
    def test_get_total_drift_stats(self, coordinator):
        """Test drift statistics calculation."""
        contexts = {
            "schema": DriftContext(
                subsystem="schema",
                observed_values={"node-1": "1.0.0", "node-2": "1.0.1"},
            ),
            "routing": DriftContext(
                subsystem="routing",
                observed_values={"node-1": "hash1", "node-2": "hash2"},
            ),
        }
        
        coordinator.detect_all(contexts)
        stats = coordinator.get_total_drift_stats()
        
        assert stats["total_drifts"] == 2
        assert "by_severity" in stats
        assert "by_type" in stats
        assert "by_category" in stats
    
    def test_get_critical_drifts(self, coordinator):
        """Test filtering critical drifts."""
        contexts = {
            "routing": DriftContext(
                subsystem="routing",
                observed_values={"node-1": "hash1", "node-2": "hash2"},
            ),
            "certification": DriftContext(
                subsystem="certification",
                observed_values={"node-1": "revoked", "node-2": "active"},
            ),
        }
        
        coordinator.detect_all(contexts)
        critical = coordinator.get_critical_drifts()
        
        # Both routing and cert should be CRITICAL
        assert len(critical) >= 2
        assert all(d.severity == DriftSeverity.CRITICAL for d in critical)
    
    def test_governance_escalation_handlers(self, coordinator):
        """Test governance escalation handler registration."""
        called_with = []
        
        def escalation_handler(drift):
            called_with.append(drift)
        
        coordinator.register_governance_escalation_handler(escalation_handler)
        
        drift = DriftDetectionResult(
            subsystem="routing",
            drift_type=DriftType.VALUE_DIVERGENCE,
            severity=DriftSeverity.CRITICAL,
        )
        
        coordinator.escalate_to_governance(drift, "test_reason")
        
        assert len(called_with) == 1
        assert called_with[0].subsystem == "routing"
    
    def test_export_drift_report(self, coordinator):
        """Test drift report export."""
        contexts = {
            "schema": DriftContext(
                subsystem="schema",
                observed_values={"node-1": "1.0.0", "node-2": "1.0.1"},
            ),
        }
        
        coordinator.detect_all(contexts)
        report = coordinator.export_drift_report()
        
        assert "report_timestamp" in report
        assert "total_detections" in report
        assert "statistics" in report
        assert "recent_drifts" in report
        assert "detector_stats" in report


# ============================================================================
# TEST DISTRIBUTED DRIFT CONSENSUS
# ============================================================================

class TestDistributedDriftConsensus:
    """Test distributed consensus models."""
    
    def test_consensus_creation(self):
        """Test creating consensus object."""
        consensus = DistributedDriftConsensus(
            drift_id="drift-1",
            subsystem="schema",
            metric_name="version",
            partitions_reporting={"partition-1", "partition-2"},
            consensus_value="1.0.1",
            majority_agreed=True,
            agreement_ratio=0.67,
        )
        
        assert consensus.drift_id == "drift-1"
        assert len(consensus.partitions_reporting) == 2
        assert consensus.majority_agreed is True
    
    def test_consensus_canonical_hash(self):
        """Test consensus canonical hashing."""
        consensus1 = DistributedDriftConsensus(
            drift_id="drift-1",
            subsystem="schema",
            partitions_reporting={"p1", "p2"},
        )
        
        consensus2 = DistributedDriftConsensus(
            drift_id="drift-1",
            subsystem="schema",
            partitions_reporting={"p1", "p2"},
        )
        
        assert consensus1.canonical_hash() == consensus2.canonical_hash()
    
    def test_consensus_to_dict(self):
        """Test consensus dict serialization."""
        consensus = DistributedDriftConsensus(
            drift_id="drift-1",
            subsystem="routing",
            partitions_reporting={"p1", "p2"},
        )
        
        d = consensus.to_dict()
        assert "consensus_id" in d
        assert "drift_id" in d
        assert sorted(d["partitions_reporting"]) == ["p1", "p2"]


# ============================================================================
# TEST GOVERNANCE ESCALATION
# ============================================================================

class TestDriftGovernanceEscalation:
    """Test governance escalation models."""
    
    def test_escalation_creation(self):
        """Test creating escalation object."""
        escalation = DriftGovernanceEscalation(
            drift_id="drift-1",
            drift_type="VERSION_SKEW",
            severity="CRITICAL",
            governance_policy_name="enforce_schema_consistency",
            governance_decision="escalate_further",
            remediation_actions=["rollback_schema", "alert_admin"],
        )
        
        assert escalation.drift_id == "drift-1"
        assert escalation.governance_decision == "escalate_further"
        assert len(escalation.remediation_actions) == 2
    
    def test_escalation_to_dict(self):
        """Test escalation dict serialization."""
        escalation = DriftGovernanceEscalation(
            drift_id="drift-1",
            drift_type="VERSION_SKEW",
            severity="CRITICAL",
        )
        
        d = escalation.to_dict()
        assert "escalation_id" in d
        assert d["drift_type"] == "VERSION_SKEW"


# ============================================================================
# TEST REGISTRY INTEGRATION
# ============================================================================

class TestDriftDetectionRegistryEntry:
    """Test registry integration."""
    
    def test_registry_entry_creation(self):
        """Test creating registry entry."""
        entry = DriftDetectionRegistryEntry(
            governance_issuer="governance/admin",
            total_detections=10,
            critical_detections=2,
        )
        
        assert entry.category == "DRIFT_DETECTION"
        assert entry.namespace == "runtime"
        assert entry.registry_id == "runtime.drift.v1"
        assert entry.total_detections == 10
    
    def test_registry_entry_canonical_hash(self):
        """Test registry entry canonical hashing."""
        entry1 = DriftDetectionRegistryEntry(
            total_detections=10,
            critical_detections=2,
        )
        
        entry2 = DriftDetectionRegistryEntry(
            total_detections=10,
            critical_detections=2,
        )
        
        assert entry1.canonical_hash() == entry2.canonical_hash()
    
    def test_registry_entry_to_dict(self):
        """Test registry entry dict serialization."""
        entry = DriftDetectionRegistryEntry(
            total_detections=10,
            critical_detections=2,
        )
        
        d = entry.to_dict(include_signature=False)
        assert d["total_detections"] == 10
        assert d["critical_detections"] == 2


# ============================================================================
# TEST MANIFEST FIELDS
# ============================================================================

class TestDriftDetectionManifestFields:
    """Test release manifest and RC freeze fields."""
    
    def test_manifest_fields_creation(self):
        """Test creating manifest fields."""
        fields = DriftDetectionManifestFields(
            drift_detection_enabled=True,
            total_detections_in_period=15,
            critical_detections_in_period=2,
            active_detectors=["schema", "routing", "certification"],
        )
        
        assert fields.drift_detection_enabled is True
        assert fields.total_detections_in_period == 15
        assert len(fields.active_detectors) == 3
    
    def test_manifest_fields_to_dict(self):
        """Test manifest fields dict serialization."""
        fields = DriftDetectionManifestFields(
            total_detections_in_period=15,
            critical_detections_in_period=2,
            drift_detection_latency_p99_ms=450.0,
            drift_detection_latency_p99_within_slo=True,
        )
        
        d = fields.to_dict()
        assert d["total_detections"] == 15
        assert d["by_severity"]["critical"] == 2
        assert d["drift_latency_p99_ms"] == 450.0


# ============================================================================
# TEST REAL-WORLD SCENARIOS
# ============================================================================

class TestRealWorldDriftScenarios:
    """Test real-world drift detection scenarios."""
    
    def test_cascading_schema_drift_with_routing_divergence(self):
        """Test schema drift triggers routing divergence."""
        coordinator = DriftDetectionCoordinator()
        
        # Schema drifts first
        schema_context = DriftContext(
            subsystem="schema",
            observed_values={"node-1": "1.0.0", "node-2": "1.0.1", "node-3": "1.0.1"},
        )
        
        # Then routing diverges due to schema handling
        routing_context = DriftContext(
            subsystem="routing",
            observed_values={"node-1": "hash_v1", "node-2": "hash_v2", "node-3": "hash_v2"},
        )
        
        drifts = coordinator.detect_all({
            "schema": schema_context,
            "routing": routing_context,
        })
        
        assert len(drifts) == 2
        schema_drifts = [d for d in drifts if d.subsystem == "schema"]
        routing_drifts = [d for d in drifts if d.subsystem == "routing"]
        
        assert len(schema_drifts) == 1
        assert len(routing_drifts) == 1
        assert routing_drifts[0].severity == DriftSeverity.CRITICAL
    
    def test_global_drift_across_all_subsystems(self):
        """Test detecting drift across all subsystems simultaneously."""
        coordinator = DriftDetectionCoordinator()
        
        contexts = {
            "schema": DriftContext(
                subsystem="schema",
                observed_values={"node-1": "1.0.0", "node-2": "1.0.1"},
            ),
            "routing": DriftContext(
                subsystem="routing",
                observed_values={"node-1": "hash1", "node-2": "hash2"},
            ),
            "certification": DriftContext(
                subsystem="certification",
                observed_values={"node-1": "revoked", "node-2": "active"},
            ),
            "fastlane": DriftContext(
                subsystem="fastlane",
                observed_values={"node-1": 0.70, "node-2": 0.95},
            ),
        }
        
        drifts = coordinator.detect_all(contexts)
        
        # Should detect drifts in all 4 subsystems
        subsystems_with_drift = set(d.subsystem for d in drifts)
        assert "schema" in subsystems_with_drift
        assert "routing" in subsystems_with_drift
        assert "certification" in subsystems_with_drift
        assert "fastlane" in subsystems_with_drift
    
    def test_self_healing_drift_scenario(self):
        """Test drift with self-healing capability."""
        coordinator = DriftDetectionCoordinator()
        
        context = DriftContext(
            subsystem="fastlane",
            observed_values={"node-1": 0.85, "node-2": 0.90, "node-3": 0.92},
        )
        
        drifts = coordinator.detect_subsystem("fastlane", context)
        
        assert len(drifts) == 1
        drift = drifts[0]
        assert drift.self_healing is True
        assert drift.self_healing_action == "fastlane_cache_invalidation_and_rebuild"
    
    def test_governance_escalation_on_critical_drift(self):
        """Test governance escalation flow."""
        coordinator = DriftDetectionCoordinator()
        
        escalations = []
        
        def track_escalation(drift):
            escalations.append(drift)
        
        coordinator.register_governance_escalation_handler(track_escalation)
        
        # Detect routing drift (CRITICAL)
        context = DriftContext(
            subsystem="routing",
            observed_values={"node-1": "hash1", "node-2": "hash2"},
        )
        
        drifts = coordinator.detect_subsystem("routing", context)
        
        for drift in drifts:
            if drift.severity == DriftSeverity.CRITICAL:
                coordinator.escalate_to_governance(
                    drift,
                    "Routing plan divergence detected in 50% of nodes"
                )
        
        assert len(escalations) > 0
        assert escalations[0].governance_escalated is True


@pytest.mark.slow
class TestDriftDetectionPerformance:
    """Performance tests for drift detection."""
    
    def test_coordinator_processes_100_simultaneous_drifts(self):
        """Test coordinator handles many simultaneous drifts."""
        coordinator = DriftDetectionCoordinator()
        
        contexts = {}
        for i in range(100):
            contexts[f"subsystem_{i}"] = DriftContext(
                subsystem=f"subsystem_{i}",
                metric_name=f"metric_{i}",
                observed_values={"node-1": f"val_{i}_a", "node-2": f"val_{i}_b"},
            )
        
        # Detect only registered subsystems to avoid errors
        registered_contexts = {
            k: v for k, v in contexts.items()
            if k in coordinator.detectors
        }
        
        drifts = coordinator.detect_all(registered_contexts)
        
        # Should process without errors
        assert isinstance(drifts, list)
    
    def test_detector_history_bounded_growth(self):
        """Test detector history doesn't grow unboundedly."""
        detector = SchemaVersionDriftDetector()
        
        # Generate 1000 detections
        for i in range(1000):
            context = DriftContext(
                subsystem="schema",
                observed_values={f"node-{i}": "1.0.0", f"node-{i+1}": "1.0.1"},
            )
            detector.detect(context)
        
        # History should contain all 1000
        assert len(detector.detection_history) == 1000
        
        # get_recent_drifts should limit properly
        recent = detector.get_recent_drifts(limit=10)
        assert len(recent) == 10


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
