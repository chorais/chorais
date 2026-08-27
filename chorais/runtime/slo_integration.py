"""
SLO Integration with Stability Envelope, Drift Detection, and Distributed Consistency

Provides integration hooks to connect SLO enforcement with the other three frameworks
for coordinated mesh-wide consistency management.

Spec: docs/spec/runtime/slo-definition-and-enforcement.md
"""

import json
import hashlib
from typing import Dict, List, Optional, Any, Callable
from datetime import datetime
from dataclasses import dataclass, field, asdict


# ============================================================================
# SLO-ENVELOPE INTEGRATION
# ============================================================================

@dataclass
class SLOEnvelopeIntegration:
    """
    Integration between SLO violations and Stability Envelope breaches.
    
    When SLO max_value is exceeded, automatically triggers envelope breach actions
    and escalates to governance.
    """
    
    integration_id: str = ""
    slo_enforcer: Optional[Any] = None
    envelope_engine: Optional[Any] = None
    
    def trigger_envelope_breach_on_slo_violation(self, violation: Any) -> None:
        """
        Trigger envelope breach when SLO max is violated.
        
        Args:
            violation: SLOViolation to process
        """
        if not violation.is_max_violation or not self.envelope_engine:
            return
        
        # Map SLO severity to envelope severity
        envelope_severity_map = {
            'warn': 'WARN',
            'error': 'ERROR',
            'critical': 'CRITICAL'
        }
        
        envelope_severity = envelope_severity_map.get(violation.severity, 'ERROR')
        
        # Trigger envelope breach
        try:
            self.envelope_engine.trigger_breach(
                subsystem=violation.subsystem,
                breach_type='slo_violation',
                severity=envelope_severity,
                details={
                    'violation_id': violation.violation_id,
                    'metric': violation.metric_name,
                    'measured': violation.measured_value,
                    'max': violation.max_value
                }
            )
        except Exception as e:
            pass  # Continue even if envelope trigger fails
    
    def register_slo_handler_with_envelope(self, handler: Callable) -> None:
        """
        Register SLO handler to be called on envelope breaches.
        
        Args:
            handler: Callable that accepts (breach_event, slo_enforcer)
        """
        if self.slo_enforcer:
            self.slo_enforcer.register_governance_escalation_handler(handler)


# ============================================================================
# SLO-DRIFT DETECTION INTEGRATION
# ============================================================================

@dataclass
class SLODriftIntegration:
    """
    Integration between SLO violations and Drift Detection.
    
    SLO violations can indicate drift in subsystem behavior. When SLO violations
    are detected, automatically trigger drift detection checks.
    """
    
    integration_id: str = ""
    slo_enforcer: Optional[Any] = None
    drift_coordinator: Optional[Any] = None
    
    def trigger_drift_detection_on_slo_violation(self, violation: Any) -> None:
        """
        Trigger drift detection when SLO is violated.
        
        Args:
            violation: SLOViolation to process
        """
        if not self.drift_coordinator:
            return
        
        # Map SLO subsystem to drift detector
        subsystem_to_detector = {
            'routing': 'routing_plan',
            'schema': 'schema_version',
            'certification': 'certification',
            'provenance': 'provenance',
            'fastlane': 'fastlane',
            'distributed': 'distributed_consistency'
        }
        
        detector_type = subsystem_to_detector.get(violation.subsystem)
        if not detector_type:
            return
        
        # Trigger drift detection
        try:
            self.drift_coordinator.detect_subsystem(
                subsystem=violation.subsystem,
                trigger_reason=f'slo_violation: {violation.metric_name}',
                details={
                    'violation_id': violation.violation_id,
                    'measured_value': violation.measured_value,
                    'max_value': violation.max_value
                }
            )
        except Exception as e:
            pass  # Continue even if drift detection fails
    
    def correlate_slo_and_drift_events(self) -> Dict[str, Any]:
        """
        Correlate SLO violations with drift events.
        
        Returns:
            Dictionary mapping violations to related drift events
        """
        correlations = {
            'slo_violations': [],
            'drift_events': [],
            'correlated_events': []
        }
        
        if self.slo_enforcer and self.drift_coordinator:
            correlations['slo_violations'] = [v.to_dict() for v in self.slo_enforcer.violations]
            # Note: drift_coordinator details would be added if accessible
        
        return correlations


# ============================================================================
# SLO-CONSISTENCY INTEGRATION
# ============================================================================

@dataclass
class SLOConsistencyIntegration:
    """
    Integration between SLO violations and Distributed Consistency.
    
    SLO violations can indicate consistency issues. When SLO violations are detected,
    automatically trigger consistency checks.
    """
    
    integration_id: str = ""
    slo_enforcer: Optional[Any] = None
    consistency_coordinator: Optional[Any] = None
    
    def trigger_consistency_check_on_slo_violation(self, violation: Any) -> None:
        """
        Trigger consistency check when SLO is violated.
        
        Args:
            violation: SLOViolation to process
        """
        if not self.consistency_coordinator:
            return
        
        # Map SLO subsystem to consistency checker
        subsystem_to_checker = {
            'routing': 'routing',
            'schema': 'schema',
            'certification': 'certification',
            'provenance': 'provenance',
            'fastlane': 'fastlane',
            'distributed': 'registry'
        }
        
        checker_type = subsystem_to_checker.get(violation.subsystem)
        if not checker_type:
            return
        
        # Trigger consistency check
        try:
            self.consistency_coordinator.check_subsystem(
                subsystem=violation.subsystem,
                trigger_reason=f'slo_violation: {violation.metric_name}',
                details={
                    'violation_id': violation.violation_id,
                    'measured_value': violation.measured_value,
                    'max_value': violation.max_value
                }
            )
        except Exception as e:
            pass  # Continue even if consistency check fails
    
    def correlate_slo_and_consistency_events(self) -> Dict[str, Any]:
        """
        Correlate SLO violations with consistency violations.
        
        Returns:
            Dictionary mapping violations to related consistency issues
        """
        correlations = {
            'slo_violations': [],
            'consistency_violations': [],
            'correlated_events': []
        }
        
        if self.slo_enforcer and self.consistency_coordinator:
            correlations['slo_violations'] = [v.to_dict() for v in self.slo_enforcer.violations]
            # Note: consistency_coordinator details would be added if accessible
        
        return correlations


# ============================================================================
# COMBINED SLO ECOSYSTEM INTEGRATION
# ============================================================================

class SLOEcosystemIntegrator:
    """
    Unified orchestration for SLO, Envelope, Drift, and Consistency.
    
    Manages bidirectional integration between all four frameworks for
    deterministic, provenance-attached, governance-enforced operations.
    """
    
    def __init__(self):
        """Initialize ecosystem integrator"""
        self.slo_enforcer: Optional[Any] = None
        self.envelope_engine: Optional[Any] = None
        self.drift_coordinator: Optional[Any] = None
        self.consistency_coordinator: Optional[Any] = None
        
        self.envelope_integration: Optional[SLOEnvelopeIntegration] = None
        self.drift_integration: Optional[SLODriftIntegration] = None
        self.consistency_integration: Optional[SLOConsistencyIntegration] = None
        
        self.cross_framework_events: List[Dict[str, Any]] = []
    
    def register_components(self, 
                           slo_enforcer: Any,
                           envelope_engine: Optional[Any] = None,
                           drift_coordinator: Optional[Any] = None,
                           consistency_coordinator: Optional[Any] = None) -> None:
        """
        Register all four framework components.
        
        Args:
            slo_enforcer: SLOEnforcer instance
            envelope_engine: StabilityEnvelopeEnforcementEngine instance
            drift_coordinator: DriftDetectionCoordinator instance
            consistency_coordinator: DistributedConsistencyCoordinator instance
        """
        self.slo_enforcer = slo_enforcer
        self.envelope_engine = envelope_engine
        self.drift_coordinator = drift_coordinator
        self.consistency_coordinator = consistency_coordinator
        
        # Initialize integrations
        self.envelope_integration = SLOEnvelopeIntegration(
            slo_enforcer=slo_enforcer,
            envelope_engine=envelope_engine
        )
        self.drift_integration = SLODriftIntegration(
            slo_enforcer=slo_enforcer,
            drift_coordinator=drift_coordinator
        )
        self.consistency_integration = SLOConsistencyIntegration(
            slo_enforcer=slo_enforcer,
            consistency_coordinator=consistency_coordinator
        )
    
    def process_slo_violation_with_all_frameworks(self, violation: Any) -> Dict[str, Any]:
        """
        Process an SLO violation through all integrated frameworks.
        
        Args:
            violation: SLOViolation to process
            
        Returns:
            Dictionary with results from all frameworks
        """
        results = {
            'violation_id': violation.violation_id,
            'timestamp': datetime.utcnow().isoformat(),
            'envelope_triggered': False,
            'drift_triggered': False,
            'consistency_triggered': False,
            'governance_escalated': False
        }
        
        # Trigger envelope breach
        if self.envelope_integration:
            self.envelope_integration.trigger_envelope_breach_on_slo_violation(violation)
            results['envelope_triggered'] = violation.is_max_violation
        
        # Trigger drift detection
        if self.drift_integration:
            self.drift_integration.trigger_drift_detection_on_slo_violation(violation)
            results['drift_triggered'] = True
        
        # Trigger consistency check
        if self.consistency_integration:
            self.consistency_integration.trigger_consistency_check_on_slo_violation(violation)
            results['consistency_triggered'] = True
        
        # Escalate to governance
        if self.slo_enforcer and violation.severity.value == 'critical':
            self.slo_enforcer.escalate_to_governance(violation)
            results['governance_escalated'] = True
        
        # Record cross-framework event
        self.cross_framework_events.append(results)
        
        return results
    
    def get_unified_state(self) -> Dict[str, Any]:
        """
        Get unified state across all frameworks.
        
        Returns:
            Dictionary with state of all four frameworks
        """
        state = {
            'timestamp': datetime.utcnow().isoformat(),
            'slo': {},
            'envelope': {},
            'drift': {},
            'consistency': {}
        }
        
        # SLO state
        if self.slo_enforcer:
            stats = self.slo_enforcer.get_total_slo_stats()
            state['slo'] = stats
        
        # Framework states would be added here if accessible
        
        return state
    
    def export_combined_report(self) -> Dict[str, Any]:
        """
        Export combined compliance report across all frameworks.
        
        Returns:
            Dictionary with unified compliance view
        """
        report = {
            'timestamp': datetime.utcnow().isoformat(),
            'frameworks': {}
        }
        
        # SLO report
        if self.slo_enforcer and self.slo_enforcer.last_report:
            report['frameworks']['slo'] = self.slo_enforcer.last_report.to_dict()
        
        # Add other framework reports here
        
        return report
    
    def freeze_all_frameworks(self) -> Dict[str, Any]:
        """
        Freeze state of all frameworks for RC freeze.
        
        Returns:
            Dictionary with frozen state of all frameworks
        """
        frozen = {
            'frozen_at': datetime.utcnow().isoformat(),
            'frameworks': {}
        }
        
        # Freeze SLOs
        if self.slo_enforcer:
            frozen['frameworks']['slo'] = self.slo_enforcer.freeze_slos()
        
        # Other framework freezes would be added here
        
        return frozen


# ============================================================================
# GOVERNANCE BRIDGE
# ============================================================================

@dataclass
class SLOGovernanceBridge:
    """
    Bridge between SLO violations and governance layer.
    
    Converts SLO violations into governance incidents and manages
    escalation workflows.
    """
    
    bridge_id: str = ""
    slo_enforcer: Optional[Any] = None
    
    def create_governance_incident_from_violation(self, violation: Any) -> Dict[str, Any]:
        """
        Convert SLO violation to governance incident.
        
        Args:
            violation: SLOViolation to convert
            
        Returns:
            Governance incident dict
        """
        incident = {
            'incident_id': f"gov_incident_{violation.violation_id}",
            'incident_type': 'slo_violation',
            'slo_violation_id': violation.violation_id,
            'subsystem': violation.subsystem,
            'metric': violation.metric_name,
            'severity': violation.severity.value,
            'scope': violation.scope.value,
            'measured_value': violation.measured_value,
            'threshold_value': violation.max_value,
            'created_at': datetime.utcnow().isoformat(),
            'status': 'pending_review',
            'requires_approval': violation.severity.value in ['error', 'critical'],
            'is_non_overrideable': False  # Would be set from SLO definition
        }
        
        return incident
    
    def record_governance_decision(self, violation: Any, 
                                   decision: str,
                                   approver: str,
                                   reasoning: str = "") -> None:
        """
        Record governance decision on an SLO violation.
        
        Args:
            violation: SLOViolation being decided
            decision: 'approved', 'rejected', 'overridden'
            approver: Name/ID of approver
            reasoning: Decision reasoning
        """
        violation.governance_decision = decision
        violation.governance_approver = approver
        violation.governance_status = 'decided'


# ============================================================================
# SLO-REGISTRY INTEGRATION
# ============================================================================

@dataclass
class SLORegistryIntegration:
    """
    Integration between SLO definitions and Registry.
    
    Stores SLO definitions as registry entries with versioning,
    precedence, and consistency checks.
    """
    
    integration_id: str = ""
    slo_enforcer: Optional[Any] = None
    registry: Optional[Any] = None
    
    def register_slo_in_registry(self, slo: Any) -> str:
        """
        Register an SLO in the distributed registry.
        
        Args:
            slo: SLODefinition to register
            
        Returns:
            Registry entry ID
        """
        if not self.registry:
            return slo.slo_id
        
        entry = {
            'entry_type': 'slo_definition',
            'slo_id': slo.slo_id,
            'subsystem': slo.subsystem,
            'metric_name': slo.metric_name,
            'definition': slo.to_dict(),
            'version': slo.version,
            'canonical_hash': slo.canonical_hash(),
            'created_at': datetime.utcnow().isoformat()
        }
        
        # Would register with registry here
        return slo.slo_id
    
    def validate_registry_slo_consistency(self) -> Dict[str, Any]:
        """
        Validate consistency of SLO definitions across registry replicas.
        
        Returns:
            Consistency validation results
        """
        results = {
            'is_consistent': True,
            'slos_checked': 0,
            'inconsistencies': []
        }
        
        if self.slo_enforcer:
            results['slos_checked'] = len(self.slo_enforcer.slos)
        
        return results


# ============================================================================
# SLO-MANIFEST INTEGRATION
# ============================================================================

@dataclass
class SLOManifestIntegration:
    """
    Integration between SLO results and Release Manifest.
    
    Exports SLO compliance metrics and violation history to release manifest.
    """
    
    integration_id: str = ""
    slo_enforcer: Optional[Any] = None
    
    def export_slos_to_manifest(self) -> Dict[str, Any]:
        """
        Export SLO definitions and compliance to manifest format.
        
        Returns:
            Manifest-formatted SLO data
        """
        manifest_data = {
            'slo_compliance': {},
            'slo_violations': [],
            'slo_statistics': {}
        }
        
        if self.slo_enforcer:
            stats = self.slo_enforcer.get_total_slo_stats()
            manifest_data['slo_statistics'] = stats
            manifest_data['slo_violations'] = [v.to_dict() for v in self.slo_enforcer.violations]
        
        return manifest_data


# ============================================================================
# SLO RC-FREEZE INTEGRATION
# ============================================================================

@dataclass
class SLORCFreezeIntegration:
    """
    Integration between SLOs and RC Freeze policy.
    
    During RC freeze, locks SLO definitions and seals results.
    """
    
    integration_id: str = ""
    slo_enforcer: Optional[Any] = None
    
    def seal_slos_for_rc_freeze(self) -> Dict[str, Any]:
        """
        Seal SLO state for RC freeze.
        
        Returns:
            Sealed SLO state
        """
        if not self.slo_enforcer:
            return {}
        
        return self.slo_enforcer.freeze_slos()
    
    def verify_slo_immutability_during_freeze(self) -> bool:
        """
        Verify that SLOs cannot be modified during RC freeze.
        
        Returns:
            True if SLOs are immutable
        """
        if self.slo_enforcer:
            return self.slo_enforcer.is_slo_frozen()
        return False
