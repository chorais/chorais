"""
Comprehensive Test Suite for SLO Definition & Enforcement Framework

Tests cover:
- Core SLO models
- SLOEnforcer functionality
- SLO evaluation and violation detection
- Governance escalation
- Integration with other frameworks
- Real-world scenarios
- RC freeze support

Spec: docs/spec/runtime/slo-definition-and-enforcement.md
"""

import pytest
import json
from datetime import datetime, timedelta
from typing import List, Dict, Any

from chorais.runtime import (
    SLODefinition,
    SLOThresholdType,
    SLOTier,
    SLOSeverity,
    SLOScope,
    SLOCategory,
    SLOMeasurementWindow,
    SLOViolation,
    SLOComplianceReport,
    SLOEnforcer,
    create_default_slos,
    SLOEnvelopeIntegration,
    SLODriftIntegration,
    SLOConsistencyIntegration,
    SLOEcosystemIntegrator,
    SLOGovernanceBridge,
    SLORegistryIntegration,
    SLOManifestIntegration,
    SLORCFreezeIntegration,
)


# ============================================================================
# TEST SUITES
# ============================================================================

class TestSLODefinition:
    """Test SLODefinition model"""
    
    def test_slo_definition_creation(self):
        """Test basic SLO creation"""
        slo = SLODefinition(
            subsystem='routing',
            metric_name='latency_p99',
            category=SLOCategory.LATENCY,
            tier=SLOTier.STANDARD,
            target=250.0,
            max_value=500.0,
            tolerance=50.0
        )
        assert slo.subsystem == 'routing'
        assert slo.metric_name == 'latency_p99'
        assert slo.target == 250.0
        assert slo.enabled is True
    
    def test_slo_definition_to_dict(self):
        """Test SLO to_dict serialization"""
        slo = SLODefinition(
            subsystem='routing',
            metric_name='latency',
            target=100.0,
            max_value=200.0
        )
        d = slo.to_dict()
        assert d['subsystem'] == 'routing'
        assert d['metric_name'] == 'latency'
        assert d['target'] == 100.0
    
    def test_slo_definition_canonical_hash(self):
        """Test SLO canonical hash"""
        slo1 = SLODefinition(
            subsystem='routing',
            metric_name='latency',
            target=100.0
        )
        slo2 = SLODefinition(
            subsystem='routing',
            metric_name='latency',
            target=100.0
        )
        # Same definition should have same hash (IDs excluded)
        assert slo1.canonical_hash() == slo2.canonical_hash()
    
    def test_slo_definition_hash_differs_on_content_change(self):
        """Test hash changes with different content"""
        slo1 = SLODefinition(target=100.0)
        slo2 = SLODefinition(target=200.0)
        assert slo1.canonical_hash() != slo2.canonical_hash()
    
    def test_slo_non_overrideable(self):
        """Test non-overrideable SLO flag"""
        slo = SLODefinition(
            subsystem='certification',
            is_non_overrideable=True
        )
        assert slo.is_non_overrideable is True


class TestSLOMeasurementWindow:
    """Test SLOMeasurementWindow model"""
    
    def test_measurement_window_creation(self):
        """Test measurement window creation"""
        window = SLOMeasurementWindow(
            slo_id='slo_1',
            subsystem='routing',
            metric_name='latency'
        )
        assert window.slo_id == 'slo_1'
        assert window.measurement_count == 0
    
    def test_measurement_window_to_dict(self):
        """Test window to_dict"""
        window = SLOMeasurementWindow(
            slo_id='slo_1',
            measurements=[100.0, 150.0, 200.0]
        )
        d = window.to_dict()
        assert d['slo_id'] == 'slo_1'
        assert len(d['measurements']) == 3
    
    def test_measurement_window_canonical_hash(self):
        """Test window canonical hash"""
        w1 = SLOMeasurementWindow(measurements=[100.0, 200.0])
        w2 = SLOMeasurementWindow(measurements=[100.0, 200.0])
        assert w1.canonical_hash() == w2.canonical_hash()


class TestSLOViolation:
    """Test SLOViolation model"""
    
    def test_violation_creation(self):
        """Test violation creation"""
        v = SLOViolation(
            slo_id='slo_1',
            subsystem='routing',
            metric_name='latency',
            measured_value=600.0,
            target_value=500.0,
            max_value=500.0,
            severity=SLOSeverity.ERROR
        )
        assert v.subsystem == 'routing'
        assert v.measured_value == 600.0
        assert v.severity == SLOSeverity.ERROR
    
    def test_violation_to_dict(self):
        """Test violation to_dict"""
        v = SLOViolation(
            slo_id='slo_1',
            measured_value=600.0,
            severity=SLOSeverity.CRITICAL
        )
        d = v.to_dict()
        assert d['slo_id'] == 'slo_1'
        assert d['measured_value'] == 600.0
    
    def test_violation_canonical_hash(self):
        """Test violation canonical hash"""
        v1 = SLOViolation(
            subsystem='routing',
            metric_name='latency',
            measured_value=600.0
        )
        v2 = SLOViolation(
            subsystem='routing',
            metric_name='latency',
            measured_value=600.0
        )
        assert v1.canonical_hash() == v2.canonical_hash()
    
    def test_violation_governance_metadata(self):
        """Test violation governance metadata"""
        v = SLOViolation(
            governance_status='escalated',
            governance_incident_id='inc_123'
        )
        assert v.governance_status == 'escalated'
        assert v.governance_incident_id == 'inc_123'


class TestSLOComplianceReport:
    """Test SLOComplianceReport model"""
    
    def test_report_creation(self):
        """Test report creation"""
        report = SLOComplianceReport(
            total_slos=10,
            compliant_slos=8
        )
        assert report.total_slos == 10
        assert report.compliant_slos == 8
    
    def test_report_to_dict(self):
        """Test report to_dict"""
        report = SLOComplianceReport(total_slos=5)
        d = report.to_dict()
        assert d['total_slos'] == 5
    
    def test_report_compliance_rate(self):
        """Test compliance rate calculation"""
        report = SLOComplianceReport(
            total_slos=100,
            compliance_rate=95.0
        )
        assert report.compliance_rate == 95.0


class TestSLOEnforcer:
    """Test SLOEnforcer engine"""
    
    def test_enforcer_creation(self):
        """Test enforcer initialization"""
        enforcer = SLOEnforcer()
        assert len(enforcer.slos) == 0
        assert len(enforcer.violations) == 0
    
    def test_register_single_slo(self):
        """Test registering a single SLO"""
        enforcer = SLOEnforcer()
        slo = SLODefinition(
            subsystem='routing',
            metric_name='latency'
        )
        enforcer.register_slo(slo)
        assert len(enforcer.slos) == 1
        assert slo.slo_id in enforcer.slos
    
    def test_register_multiple_slos(self):
        """Test registering multiple SLOs"""
        enforcer = SLOEnforcer()
        slos = create_default_slos()
        enforcer.register_slos_bulk(slos)
        assert len(enforcer.slos) >= 10  # At least 10 default SLOs
    
    def test_record_measurement(self):
        """Test recording measurements"""
        enforcer = SLOEnforcer()
        slo = SLODefinition(
            subsystem='routing',
            metric_name='latency',
            target=250.0
        )
        enforcer.register_slo(slo)
        
        # Record measurements
        enforcer.record_measurement(slo.slo_id, 200.0)
        enforcer.record_measurement(slo.slo_id, 250.0)
        
        # Verify measurements stored
        window_keys = [k for k in enforcer.measurement_windows.keys() if k.startswith(slo.slo_id)]
        assert len(window_keys) > 0
    
    def test_evaluate_slo_compliant(self):
        """Test evaluation of compliant SLO"""
        enforcer = SLOEnforcer()
        slo = SLODefinition(
            subsystem='routing',
            metric_name='latency',
            target=250.0,
            max_value=500.0,
            tolerance=50.0
        )
        enforcer.register_slo(slo)
        enforcer.record_measurement(slo.slo_id, 200.0)  # Within tolerance
        
        compliant, violation = enforcer.evaluate_slo(slo.slo_id)
        assert compliant is True
        assert violation is None
    
    def test_evaluate_slo_tolerance_violation(self):
        """Test tolerance violation detection"""
        enforcer = SLOEnforcer()
        slo = SLODefinition(
            subsystem='routing',
            metric_name='latency',
            target=250.0,
            max_value=500.0,
            tolerance=50.0
        )
        enforcer.register_slo(slo)
        enforcer.record_measurement(slo.slo_id, 350.0)  # Exceeds tolerance
        
        compliant, violation = enforcer.evaluate_slo(slo.slo_id)
        assert compliant is False
        assert violation is not None
        assert violation.is_tolerance_violation is True
    
    def test_evaluate_slo_max_violation(self):
        """Test max value violation detection"""
        enforcer = SLOEnforcer()
        slo = SLODefinition(
            subsystem='routing',
            metric_name='latency',
            target=250.0,
            max_value=500.0,
            tolerance=50.0
        )
        enforcer.register_slo(slo)
        enforcer.record_measurement(slo.slo_id, 600.0)  # Exceeds max
        
        compliant, violation = enforcer.evaluate_slo(slo.slo_id)
        assert compliant is False
        assert violation is not None
        assert violation.is_max_violation is True
        assert violation.severity == SLOSeverity.ERROR
    
    def test_evaluate_all_slos(self):
        """Test evaluating all registered SLOs"""
        enforcer = SLOEnforcer()
        
        # Register 3 SLOs
        for i in range(3):
            slo = SLODefinition(
                subsystem=f'subsys_{i}',
                metric_name='metric',
                target=100.0,
                max_value=200.0
            )
            enforcer.register_slo(slo)
            enforcer.record_measurement(slo.slo_id, 250.0)  # Violate each
        
        violations = enforcer.evaluate_all_slos()
        assert len(violations) == 3
    
    def test_classify_violation_local(self):
        """Test violation scope classification - local"""
        enforcer = SLOEnforcer()
        violation = SLOViolation(
            subsystem='routing',
            affected_nodes=['node_1'],
            affected_partitions=['part_1']
        )
        
        classified = enforcer.classify_violation(violation)
        assert classified.scope == SLOScope.LOCAL
    
    def test_classify_violation_cross_partition(self):
        """Test violation scope classification - cross partition"""
        enforcer = SLOEnforcer()
        violation = SLOViolation(
            subsystem='routing',
            affected_nodes=['n1', 'n2', 'n3', 'n4'],
            affected_partitions=['p1', 'p2'],
            severity=SLOSeverity.WARN
        )
        
        classified = enforcer.classify_violation(violation)
        assert classified.scope == SLOScope.CROSS_PARTITION
        # Severity should be escalated
        assert classified.severity == SLOSeverity.CRITICAL
    
    def test_governance_escalation_handler(self):
        """Test governance escalation handler registration"""
        enforcer = SLOEnforcer()
        
        handler_called = []
        def test_handler(violation, enforcer_instance):
            handler_called.append(violation)
        
        enforcer.register_governance_escalation_handler(test_handler)
        
        violation = SLOViolation(severity=SLOSeverity.CRITICAL)
        enforcer.escalate_to_governance(violation)
        
        assert len(handler_called) == 1
    
    def test_critical_violation_escalation(self):
        """Test critical violation auto-escalation"""
        enforcer = SLOEnforcer()
        
        escalated = []
        enforcer.register_governance_escalation_handler(
            lambda v, e: escalated.append(v)
        )
        
        violation = SLOViolation(severity=SLOSeverity.CRITICAL)
        enforcer.handle_critical_violation(violation)
        
        assert violation.governance_status == 'escalated'
    
    def test_get_total_slo_stats(self):
        """Test getting overall SLO statistics"""
        enforcer = SLOEnforcer()
        
        # Register SLOs
        slos = create_default_slos()[:5]
        for slo in slos:
            enforcer.register_slo(slo)
            enforcer.record_measurement(slo.slo_id, slo.max_value + 1.0)
        
        enforcer.evaluate_all_slos()
        stats = enforcer.get_total_slo_stats()
        
        assert 'total_slos' in stats
        assert 'enabled_slos' in stats
        assert 'total_violations' in stats
    
    def test_get_critical_violations(self):
        """Test getting critical violations"""
        enforcer = SLOEnforcer()
        
        v1 = SLOViolation(severity=SLOSeverity.CRITICAL)
        v2 = SLOViolation(severity=SLOSeverity.WARN)
        v3 = SLOViolation(severity=SLOSeverity.CRITICAL)
        
        enforcer.violations = [v1, v2, v3]
        
        critical = enforcer.get_critical_violations()
        assert len(critical) == 2
    
    def test_export_compliance_report(self):
        """Test exporting compliance report"""
        enforcer = SLOEnforcer()
        
        slo = SLODefinition(subsystem='routing')
        enforcer.register_slo(slo)
        
        report = enforcer.export_compliance_report()
        
        assert report.total_slos == 1
        assert 'compliance_rate' in report.to_dict()
    
    def test_freeze_slos(self):
        """Test SLO freeze for RC release"""
        enforcer = SLOEnforcer()
        
        slo = SLODefinition(subsystem='routing')
        enforcer.register_slo(slo)
        
        frozen_state = enforcer.freeze_slos()
        
        assert enforcer.is_frozen is True
        assert 'slos' in frozen_state
        assert 'frozen_at' in frozen_state
    
    def test_is_slo_frozen(self):
        """Test checking if SLOs frozen"""
        enforcer = SLOEnforcer()
        
        assert enforcer.is_slo_frozen() is False
        
        enforcer.freeze_slos()
        assert enforcer.is_slo_frozen() is True
    
    def test_get_frozen_slo_state(self):
        """Test retrieving frozen state"""
        enforcer = SLOEnforcer()
        
        slo = SLODefinition(subsystem='routing')
        enforcer.register_slo(slo)
        
        enforcer.freeze_slos()
        frozen = enforcer.get_frozen_slo_state()
        
        assert frozen is not None
        assert 'slos' in frozen


class TestDefaultSLOs:
    """Test default SLO creation"""
    
    def test_create_default_slos(self):
        """Test creating default SLO set"""
        slos = create_default_slos()
        
        assert len(slos) >= 19  # At least 19 default SLOs
    
    def test_default_slos_have_required_fields(self):
        """Test default SLOs have all required fields"""
        slos = create_default_slos()
        
        for slo in slos:
            assert slo.subsystem
            assert slo.metric_name
            assert slo.target >= 0
            assert slo.max_value > 0
            assert slo.tolerance >= 0
    
    def test_default_slos_cover_all_categories(self):
        """Test default SLOs cover all categories"""
        slos = create_default_slos()
        
        categories = set(slo.category for slo in slos)
        
        assert SLOCategory.LATENCY in categories
        assert SLOCategory.THROUGHPUT in categories
        assert SLOCategory.ERROR_RATE in categories
        assert SLOCategory.CACHE_BEHAVIOR in categories
        assert SLOCategory.CONSISTENCY in categories
    
    def test_default_slos_cover_all_subsystems(self):
        """Test default SLOs cover major subsystems"""
        slos = create_default_slos()
        
        subsystems = set(slo.subsystem for slo in slos)
        
        assert 'routing' in subsystems
        assert 'schema' in subsystems
        assert 'certification' in subsystems
        assert 'provenance' in subsystems
        assert 'fastlane' in subsystems
    
    def test_critical_slos_non_overrideable(self):
        """Test critical SLOs marked non-overrideable"""
        slos = create_default_slos()
        
        non_overrideable = [s for s in slos if s.is_non_overrideable]
        assert len(non_overrideable) > 0


class TestSLOEnvelopeIntegration:
    """Test SLO-Envelope integration"""
    
    def test_envelope_integration_creation(self):
        """Test SLO-Envelope integration creation"""
        integration = SLOEnvelopeIntegration()
        assert integration is not None
    
    def test_trigger_envelope_breach_on_violation(self):
        """Test triggering envelope breach"""
        integration = SLOEnvelopeIntegration()
        
        # Mock envelope engine
        breaches_triggered = []
        class MockEnvelope:
            def trigger_breach(self, subsystem, breach_type, severity, details):
                breaches_triggered.append({
                    'subsystem': subsystem,
                    'breach_type': breach_type,
                    'severity': severity
                })
        
        integration.envelope_engine = MockEnvelope()
        
        violation = SLOViolation(
            subsystem='routing',
            metric_name='latency',
            measured_value=600.0,
            max_value=500.0,
            is_max_violation=True,
            severity=SLOSeverity.ERROR
        )
        
        integration.trigger_envelope_breach_on_slo_violation(violation)
        
        assert len(breaches_triggered) == 1
        assert breaches_triggered[0]['subsystem'] == 'routing'


class TestSLODriftIntegration:
    """Test SLO-Drift Detection integration"""
    
    def test_drift_integration_creation(self):
        """Test SLO-Drift integration creation"""
        integration = SLODriftIntegration()
        assert integration is not None


class TestSLOConsistencyIntegration:
    """Test SLO-Consistency integration"""
    
    def test_consistency_integration_creation(self):
        """Test SLO-Consistency integration creation"""
        integration = SLOConsistencyIntegration()
        assert integration is not None


class TestSLOEcosystemIntegrator:
    """Test unified SLO ecosystem integration"""
    
    def test_ecosystem_integrator_creation(self):
        """Test ecosystem integrator creation"""
        integrator = SLOEcosystemIntegrator()
        assert integrator is not None
    
    def test_register_all_components(self):
        """Test registering all framework components"""
        integrator = SLOEcosystemIntegrator()
        enforcer = SLOEnforcer()
        
        integrator.register_components(
            slo_enforcer=enforcer,
            envelope_engine=None,
            drift_coordinator=None,
            consistency_coordinator=None
        )
        
        assert integrator.slo_enforcer == enforcer
    
    def test_get_unified_state(self):
        """Test getting unified state"""
        integrator = SLOEcosystemIntegrator()
        enforcer = SLOEnforcer()
        
        integrator.register_components(slo_enforcer=enforcer)
        
        state = integrator.get_unified_state()
        assert 'timestamp' in state
        assert 'slo' in state
    
    def test_freeze_all_frameworks(self):
        """Test freezing all frameworks"""
        integrator = SLOEcosystemIntegrator()
        enforcer = SLOEnforcer()
        
        slo = SLODefinition(subsystem='routing')
        enforcer.register_slo(slo)
        
        integrator.register_components(slo_enforcer=enforcer)
        
        frozen = integrator.freeze_all_frameworks()
        assert 'frameworks' in frozen
        assert 'slo' in frozen['frameworks']


class TestSLOGovernanceBridge:
    """Test SLO-Governance integration"""
    
    def test_governance_bridge_creation(self):
        """Test governance bridge creation"""
        bridge = SLOGovernanceBridge()
        assert bridge is not None
    
    def test_create_governance_incident(self):
        """Test creating governance incident from violation"""
        bridge = SLOGovernanceBridge()
        
        violation = SLOViolation(
            violation_id='viol_1',
            subsystem='routing',
            metric_name='latency',
            measured_value=600.0,
            max_value=500.0,
            severity=SLOSeverity.CRITICAL
        )
        
        incident = bridge.create_governance_incident_from_violation(violation)
        
        assert incident['incident_type'] == 'slo_violation'
        assert incident['subsystem'] == 'routing'
        assert incident['requires_approval'] is True


class TestSLORegistryIntegration:
    """Test SLO-Registry integration"""
    
    def test_registry_integration_creation(self):
        """Test registry integration creation"""
        integration = SLORegistryIntegration()
        assert integration is not None


class TestSLOManifestIntegration:
    """Test SLO-Manifest integration"""
    
    def test_manifest_integration_creation(self):
        """Test manifest integration creation"""
        integration = SLOManifestIntegration()
        assert integration is not None


class TestSLORCFreezeIntegration:
    """Test SLO-RC Freeze integration"""
    
    def test_rc_freeze_integration_creation(self):
        """Test RC freeze integration creation"""
        integration = SLORCFreezeIntegration()
        assert integration is not None


class TestRealWorldScenariosX30:
    """Test real-world SLO scenarios"""
    
    def test_multi_subsystem_violation_cascade(self):
        """Test cascade of violations across multiple subsystems"""
        enforcer = SLOEnforcer()
        
        # Register SLOs for multiple subsystems
        subsystems = ['routing', 'schema', 'certification', 'fastlane']
        for subsys in subsystems:
            slo = SLODefinition(
                subsystem=subsys,
                metric_name='latency',
                target=100.0,
                max_value=200.0
            )
            enforcer.register_slo(slo)
            # Record high measurements
            enforcer.record_measurement(slo.slo_id, 250.0)
        
        violations = enforcer.evaluate_all_slos()
        assert len(violations) == 4
    
    def test_slo_violation_with_governance_escalation(self):
        """Test complete SLO violation flow with governance"""
        enforcer = SLOEnforcer()
        escalated_events = []
        
        def governance_handler(violation, enforcer_instance):
            escalated_events.append(violation)
        
        enforcer.register_governance_escalation_handler(governance_handler)
        
        slo = SLODefinition(
            subsystem='routing',
            metric_name='latency',
            target=250.0,
            max_value=500.0,
            severity_on_max=SLOSeverity.CRITICAL
        )
        enforcer.register_slo(slo)
        enforcer.record_measurement(slo.slo_id, 600.0)
        
        compliant, violation = enforcer.evaluate_slo(slo.slo_id)
        assert not compliant
        
        classified = enforcer.classify_violation(violation)
        if classified.severity == SLOSeverity.CRITICAL:
            enforcer.handle_critical_violation(classified)
            assert len(escalated_events) > 0
    
    def test_compliance_report_for_period(self):
        """Test generating compliance report for time period"""
        enforcer = SLOEnforcer()
        
        # Register and measure SLOs
        slos = create_default_slos()[:5]
        for slo in slos:
            enforcer.register_slo(slo)
            # Vary measurements: some compliant, some violating
            for i in range(3):
                value = slo.target if i < 2 else slo.max_value + 1
                enforcer.record_measurement(slo.slo_id, value)
        
        enforcer.evaluate_all_slos()
        report = enforcer.export_compliance_report()
        
        assert report.total_slos == 5
        assert report.compliance_rate <= 100.0


# Slow tests marking
@pytest.mark.slow
class TestSLOPerformance:
    """Performance tests for SLO enforcement"""
    
    def test_enforce_large_slo_set(self):
        """Test enforcing 100+ SLOs"""
        enforcer = SLOEnforcer()
        
        # Create 100 SLOs
        for i in range(100):
            slo = SLODefinition(
                subsystem=f'subsys_{i % 10}',
                metric_name=f'metric_{i}',
                target=100.0 + i,
                max_value=200.0 + i
            )
            enforcer.register_slo(slo)
            enforcer.record_measurement(slo.slo_id, 150.0 + i)
        
        # Evaluate all
        violations = enforcer.evaluate_all_slos()
        
        assert len(enforcer.slos) == 100
    
    def test_aggregate_large_measurement_set(self):
        """Test aggregating 1000+ measurements"""
        enforcer = SLOEnforcer()
        
        slo = SLODefinition(
            subsystem='routing',
            metric_name='latency'
        )
        enforcer.register_slo(slo)
        
        # Record 1000 measurements
        for i in range(1000):
            enforcer.record_measurement(slo.slo_id, 100.0 + i % 50)
        
        compliant, violation = enforcer.evaluate_slo(slo.slo_id)
        assert compliant is not None  # Should complete
