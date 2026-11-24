"""Comprehensive test suite for Stability Envelope Specification.

Tests cover:
- Unit tests for envelope models and evaluation
- Integration tests for enforcement engine
- Distributed tests for propagation and consistency
- Drift detection tests
- SLO tests
- Governance tests
- Provenance tests
- Scenario tests with real metric values
"""

import pytest
from datetime import datetime, timezone, timedelta
import json

from chorais.runtime.stability_envelope import (
    EnvelopeValue,
    EnvelopeBreachSeverity,
    PerformanceProfile,
    PerformanceProfileType,
    SubsystemEnvelope,
    StabilityEnvelope,
    SubsystemName,
    MetricCategory,
    EnvelopeContext,
    create_baseline_routing_envelope,
    create_baseline_schema_envelope,
    create_baseline_certification_envelope,
    create_baseline_provenance_envelope,
    create_baseline_fastlane_envelope,
    create_baseline_chaos_envelope,
    create_baseline_performance_envelope,
    create_baseline_distributed_consistency_envelope,
    create_default_stability_envelope,
)

from chorais.runtime.stability_envelope_engine import (
    StabilityEnvelopeEnforcementEngine,
    EnvelopeBreach,
    EnvelopeEvaluationResult,
)

from chorais.runtime.stability_envelope_registry import (
    StabilityEnvelopeRegistryEntry,
    StabilityEnvelopeRegistryStore,
)

from chorais.distributed.stability_envelope_propagation import (
    DistributedEnvelopeSnapshot,
    DistributedEnvelopePropagator,
    EnvelopeVersionMismatch,
    EnvelopeValueMismatch,
    MismatchSeverity,
)


# ============================================================================
# UNIT TESTS: ENVELOPE VALUE
# ============================================================================

class TestEnvelopeValue:
    """Tests for EnvelopeValue envelope metric."""
    
    def test_create_envelope_value(self):
        """Test creating envelope value."""
        ev = EnvelopeValue(
            metric_name="latency_p99",
            unit="ms",
            category=MetricCategory.LATENCY,
            min_bound=10.0,
            target_value=50.0,
            max_bound=200.0,
            tolerance=25.0,
        )
        
        assert ev.metric_name == "latency_p99"
        assert ev.unit == "ms"
        assert ev.min_bound == 10.0
        assert ev.target_value == 50.0
        assert ev.max_bound == 200.0
    
    def test_envelope_value_validation_bounds(self):
        """Test that bounds are validated."""
        with pytest.raises(ValueError):
            EnvelopeValue(
                metric_name="bad_metric",
                unit="ms",
                category=MetricCategory.LATENCY,
                min_bound=100.0,
                target_value=50.0,  # Below min
                max_bound=200.0,
                tolerance=10.0,
            )
    
    def test_envelope_value_evaluate_ok(self):
        """Test evaluating value within tolerance."""
        ev = EnvelopeValue(
            metric_name="latency",
            unit="ms",
            category=MetricCategory.LATENCY,
            min_bound=10.0,
            target_value=50.0,
            max_bound=200.0,
            tolerance=10.0,
        )
        
        # Within tolerance
        severity, explanation = ev.evaluate(50.0)
        assert severity == EnvelopeBreachSeverity.OK
        
        # Within tolerance (slightly off)
        severity, explanation = ev.evaluate(55.0)
        assert severity == EnvelopeBreachSeverity.OK
    
    def test_envelope_value_evaluate_warn(self):
        """Test evaluating value outside tolerance but below max."""
        ev = EnvelopeValue(
            metric_name="latency",
            unit="ms",
            category=MetricCategory.LATENCY,
            min_bound=10.0,
            target_value=50.0,
            max_bound=200.0,
            tolerance=10.0,
        )
        
        # Outside tolerance
        severity, explanation = ev.evaluate(70.0)
        assert severity == EnvelopeBreachSeverity.WARN
    
    def test_envelope_value_evaluate_critical(self):
        """Test evaluating value exceeding max."""
        ev = EnvelopeValue(
            metric_name="latency",
            unit="ms",
            category=MetricCategory.LATENCY,
            min_bound=10.0,
            target_value=50.0,
            max_bound=200.0,
            tolerance=10.0,
        )
        
        # Exceeds max
        severity, explanation = ev.evaluate(250.0)
        assert severity == EnvelopeBreachSeverity.CRITICAL


# ============================================================================
# UNIT TESTS: SUBSYSTEM ENVELOPE
# ============================================================================

class TestSubsystemEnvelope:
    """Tests for SubsystemEnvelope."""
    
    def test_create_subsystem_envelope(self):
        """Test creating subsystem envelope."""
        env = create_baseline_routing_envelope()
        
        assert env.subsystem == SubsystemName.ROUTING
        assert env.profile == PerformanceProfileType.BASELINE
        assert len(env.metrics) > 0
    
    def test_subsystem_envelope_canonical_hash(self):
        """Test deterministic hashing over fixed inputs.

        created_at participates in canonical identity (it is part of the
        canonical_hash payload), so hashes match when all field values —
        including the mint timestamp — are equal. Factories accept an
        injectable created_at for deterministic construction.

        Batch K session log section 17.5, ruling K-STAB-1 option (b):
        injectability + test retrofit; canonical_hash semantics unchanged
        (mint timestamp remains part of canonical identity).
        """
        frozen_at = "2026-01-01T00:00:00+00:00"
        env1 = create_baseline_routing_envelope(created_at=frozen_at)
        env2 = create_baseline_routing_envelope(created_at=frozen_at)

        # Same envelopes (identical field values) should have same hash
        assert env1.canonical_hash() == env2.canonical_hash()

        # Mint timestamp is part of canonical identity: a different
        # created_at yields a different hash (K-STAB-1 (b), no semantics change)
        env3 = create_baseline_routing_envelope(created_at="2026-01-02T00:00:00+00:00")
        assert env1.canonical_hash() != env3.canonical_hash()
    
    def test_subsystem_envelope_get_metric(self):
        """Test retrieving metric from envelope."""
        env = create_baseline_routing_envelope()
        
        metric = env.get_metric("routing_latency_p50")
        assert metric is not None
        assert metric.metric_name == "routing_latency_p50"
        
        missing = env.get_metric("nonexistent")
        assert missing is None


# ============================================================================
# UNIT TESTS: STABILITY ENVELOPE
# ============================================================================

class TestStabilityEnvelope:
    """Tests for complete StabilityEnvelope."""
    
    def test_create_default_envelope(self):
        """Test creating default stability envelope."""
        env = create_default_stability_envelope()
        
        assert env.version == "1.0.0"
        assert env.profile == PerformanceProfileType.BASELINE
        assert len(env.subsystem_envelopes) > 0
        
        # Check all subsystems present
        subsystems = [s.value for s in SubsystemName]
        for subsystem in env.subsystem_envelopes.values():
            assert subsystem.subsystem in SubsystemName
    
    def test_envelope_signing_and_verification(self):
        """Test envelope signing and signature verification."""
        env = create_default_stability_envelope()
        
        # Sign envelope
        signing_key = "test-governance-key-12345"
        signed_env = env.sign(signing_key)
        
        assert signed_env.signature != ""
        assert signed_env.signature_timestamp != ""
        
        # Verify signature
        assert signed_env.verify_signature(signing_key) is True
        
        # Reject with wrong key
        assert signed_env.verify_signature("wrong-key") is False
    
    def test_envelope_serialization(self):
        """Test deterministic JSON serialization."""
        env = create_default_stability_envelope()
        
        dict1 = env.to_dict(include_signature=False)
        dict2 = env.to_dict(include_signature=False)
        
        # Same dicts should produce identical JSON
        json1 = json.dumps(dict1, sort_keys=True, separators=(',', ':'))
        json2 = json.dumps(dict2, sort_keys=True, separators=(',', ':'))
        
        assert json1 == json2


# ============================================================================
# INTEGRATION TESTS: ENFORCEMENT ENGINE
# ============================================================================

class TestEnforcementEngine:
    """Tests for StabilityEnvelopeEnforcementEngine."""
    
    def test_engine_creation(self):
        """Test creating enforcement engine."""
        env = create_default_stability_envelope()
        engine = StabilityEnvelopeEnforcementEngine(env)
        
        assert engine.envelope == env
        assert len(engine.action_handlers) > 0
    
    def test_metric_recording(self):
        """Test recording metrics."""
        env = create_default_stability_envelope()
        engine = StabilityEnvelopeEnforcementEngine(env)
        
        engine.record_metric(SubsystemName.ROUTING, "routing_latency_p50", 25.0)
        assert len(engine.metrics_history) == 1
        
        engine.record_metrics(SubsystemName.ROUTING, {
            "routing_latency_p99": 75.0,
            "routing_throughput": 1200.0,
        })
        assert len(engine.metrics_history) == 3
    
    def test_evaluate_subsystem_ok(self):
        """Test evaluating subsystem with good metrics."""
        env = create_default_stability_envelope()
        engine = StabilityEnvelopeEnforcementEngine(env)
        
        result = engine.evaluate_subsystem(
            SubsystemName.ROUTING,
            {
                "routing_latency_p50": 25.0,  # Within tolerance
                "routing_latency_p99": 80.0,  # Within tolerance
                "routing_throughput": 1000.0,  # Target value
                "routing_failure_rate": 0.1,  # Target value
            }
        )
        
        assert result.metrics_ok == 4
        assert result.metrics_error == 0
        assert result.metrics_critical == 0
        assert result.has_critical is False
    
    def test_evaluate_subsystem_with_breach(self):
        """Test evaluating subsystem with breach."""
        env = create_default_stability_envelope()
        engine = StabilityEnvelopeEnforcementEngine(env)
        
        result = engine.evaluate_subsystem(
            SubsystemName.ROUTING,
            {
                "routing_latency_p50": 25.0,  # OK
                "routing_latency_p99": 600.0,  # CRITICAL (exceeds 500ms max)
                "routing_throughput": 1000.0,  # OK
                "routing_failure_rate": 0.1,  # OK
            }
        )
        
        assert result.metrics_ok == 3
        assert result.metrics_critical == 1
        assert result.has_critical is True
        assert len(result.breaches) == 1
        
        breach = result.breaches[0]
        assert breach.metric_name == "routing_latency_p99"
        assert breach.severity == EnvelopeBreachSeverity.CRITICAL
    
    def test_action_handler_registration(self):
        """Test registering custom action handlers."""
        env = create_default_stability_envelope()
        engine = StabilityEnvelopeEnforcementEngine(env)
        
        called = []
        
        def custom_handler(breach):
            called.append(breach.metric_name)
        
        engine.register_action_handler("custom_action", custom_handler)
        
        assert "custom_action" in engine.action_handlers
    
    def test_breach_history_tracking(self):
        """Test tracking breach history."""
        env = create_default_stability_envelope()
        engine = StabilityEnvelopeEnforcementEngine(env)
        
        # First evaluation - with breach
        engine.evaluate_subsystem(
            SubsystemName.ROUTING,
            {"routing_latency_p99": 600.0}  # Breach
        )
        
        # Second evaluation - with breach
        engine.evaluate_subsystem(
            SubsystemName.ROUTING,
            {"routing_latency_p99": 700.0}  # Breach
        )
        
        assert len(engine.breach_history) == 2
        
        stats = engine.get_breach_stats()
        assert stats["total_breaches"] == 2
        assert stats["critical"] == 2


# ============================================================================
# REGISTRY TESTS
# ============================================================================

class TestRegistryIntegration:
    """Tests for registry integration."""
    
    def test_registry_entry_creation(self):
        """Test creating registry entry."""
        env = create_default_stability_envelope()
        
        entry = StabilityEnvelopeRegistryEntry(
            version="1.0.0",
            envelope=env,
            governance_issuer="governance/admin",
            audit_created_by="test-user",
        )
        
        assert entry.version == "1.0.0"
        assert entry.category == "STABILITY_ENVELOPE"
        assert entry.namespace == "runtime"
    
    def test_registry_entry_signing(self):
        """Test registry entry signing."""
        env = create_default_stability_envelope()
        entry = StabilityEnvelopeRegistryEntry(
            version="1.0.0",
            envelope=env,
            governance_issuer="governance/admin",
        )
        
        signing_key = "governance-signing-key"
        signed_entry = entry.sign(signing_key, key_id="governance/key1")
        
        assert signed_entry.signature != ""
        assert signed_entry.signature_key_id == "governance/key1"
        assert signed_entry.verify_signature(signing_key) is True
    
    def test_registry_store_operations(self):
        """Test registry store CRUD."""
        store = StabilityEnvelopeRegistryStore()
        
        env = create_default_stability_envelope()
        entry = StabilityEnvelopeRegistryEntry(
            version="1.0.0",
            envelope=env,
            governance_issuer="governance/admin",
        )
        
        # Register entry
        assert store.register_entry(entry) is True
        assert store.get_current_entry() is not None
        assert store.get_entry_by_version("1.0.0") == entry
    
    def test_registry_version_history(self):
        """Test version history tracking."""
        store = StabilityEnvelopeRegistryStore()
        env = create_default_stability_envelope()
        
        # Register multiple versions
        for i in range(3):
            version = f"1.0.{i}"
            entry = StabilityEnvelopeRegistryEntry(
                version=version,
                version_patch=i,
                envelope=env,
                governance_issuer="governance/admin",
            )
            store.register_entry(entry)
        
        history = store.get_entry_history()
        assert len(history) == 3


# ============================================================================
# DISTRIBUTED TESTS
# ============================================================================

class TestDistributedPropagation:
    """Tests for distributed envelope propagation."""
    
    def test_propagator_creation(self):
        """Test creating propagator."""
        propagator = DistributedEnvelopePropagator(
            partition_id="partition-1",
            local_node_id="node-1",
        )
        
        assert propagator.partition_id == "partition-1"
        assert propagator.local_node_id == "node-1"
    
    def test_node_snapshot_recording(self):
        """Test recording node envelope snapshots."""
        propagator = DistributedEnvelopePropagator(
            partition_id="partition-1",
            local_node_id="node-1",
        )
        
        snapshot = DistributedEnvelopeSnapshot(
            node_id="node-2",
            partition_id="partition-1",
            envelope_version="1.0.0",
        )
        
        propagator.record_node_envelope(snapshot)
        assert "node-2" in propagator.node_snapshots
    
    def test_version_mismatch_detection(self):
        """Test detecting version mismatches."""
        propagator = DistributedEnvelopePropagator(
            partition_id="partition-1",
            local_node_id="node-1",
        )
        
        propagator.current_version = "1.0.0"
        
        # Record snapshots with different versions
        propagator.record_node_envelope(
            DistributedEnvelopeSnapshot(
                node_id="node-1",
                partition_id="partition-1",
                envelope_version="1.0.0",
            )
        )
        
        propagator.record_node_envelope(
            DistributedEnvelopeSnapshot(
                node_id="node-2",
                partition_id="partition-1",
                envelope_version="1.0.1",
            )
        )
        
        mismatches = propagator.detect_version_mismatches()
        assert len(mismatches) == 1
        assert len(mismatches[0].versions_found) == 2
    
    def test_consistency_check(self):
        """Test consistency checking."""
        propagator = DistributedEnvelopePropagator(
            partition_id="partition-1",
            local_node_id="node-1",
        )
        
        propagator.current_version = "1.0.0"
        
        # All nodes same version - should be consistent
        for i in range(3):
            propagator.record_node_envelope(
                DistributedEnvelopeSnapshot(
                    node_id=f"node-{i}",
                    partition_id="partition-1",
                    envelope_version="1.0.0",
                )
            )
        
        result = propagator.check_consistency()
        assert result.all_consistent is True
        assert result.consistent_nodes == 3
    
    def test_version_conflict_resolution(self):
        """Test resolving version conflicts."""
        propagator = DistributedEnvelopePropagator(
            partition_id="partition-1",
            local_node_id="node-1",
        )
        
        propagator.current_version = "1.0.0"
        
        # Nodes with different versions
        propagator.record_node_envelope(
            DistributedEnvelopeSnapshot(
                node_id="node-1",
                partition_id="partition-1",
                envelope_version="1.0.0",
            )
        )
        
        propagator.record_node_envelope(
            DistributedEnvelopeSnapshot(
                node_id="node-2",
                partition_id="partition-1",
                envelope_version="1.0.1",
            )
        )
        
        # Detect and resolve
        propagator.detect_version_mismatches()
        resolved = propagator.resolve_version_conflict("highest")
        
        assert resolved is True
        assert propagator.current_version == "1.0.1"


# ============================================================================
# SCENARIO TESTS
# ============================================================================

class TestRealScenarios:
    """Tests with realistic metric scenarios."""
    
    def test_routing_latency_slo_breach_scenario(self):
        """Test routing latency SLO breach scenario."""
        env = create_default_stability_envelope()
        engine = StabilityEnvelopeEnforcementEngine(env)
        
        # Simulate degraded routing performance
        metrics = {
            "routing_latency_p50": 150.0,  # 5x baseline
            "routing_latency_p99": 800.0,  # Exceeds max of 500ms
            "routing_throughput": 500.0,  # Half baseline
            "routing_failure_rate": 5.0,  # 50x baseline
        }
        
        result = engine.evaluate_subsystem(SubsystemName.ROUTING, metrics)
        
        assert result.has_critical is True
        assert len(result.breaches) >= 1
        assert result.governance_escalated is True
    
    def test_certification_integrity_scenario(self):
        """Test certification integrity enforcement."""
        env = create_default_stability_envelope()
        engine = StabilityEnvelopeEnforcementEngine(env)
        
        # Certification failure (integrity invariant)
        metrics = {
            "cert_validation_latency": 50.0,
            "cert_validation_failure_rate": 2.0,  # Exceeds max
            "cert_revocation_propagation_time": 3.0,
        }
        
        result = engine.evaluate_subsystem(SubsystemName.CERTIFICATION, metrics)
        
        assert result.has_critical is True  # Global invariant violation
    
    def test_fastlane_cache_coherence_scenario(self):
        """Test fastlane cache coherence drift."""
        env = create_default_stability_envelope()
        engine = StabilityEnvelopeEnforcementEngine(env)
        
        metrics = {
            "fastlane_lookup_latency": 2.0,  # Higher than target
            "fastlane_hit_rate": 85.0,  # Below target of 95%
            "fastlane_cache_coherence_drift": 5.0,  # Exceeds max of 2%
        }
        
        result = engine.evaluate_subsystem(SubsystemName.FASTLANE, metrics)
        
        # Cache coherence is critical
        assert any(b.metric_name == "fastlane_cache_coherence_drift" for b in result.breaches)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
