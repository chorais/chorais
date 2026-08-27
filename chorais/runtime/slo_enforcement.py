"""
SLO Definition & Enforcement Framework for Chorais Runtime

Implements deterministic, distributed, provenance-attached SLO system with
governance enforcement. Integrates with Stability Envelope, Drift Detection,
and Distributed Consistency frameworks.

Spec: docs/spec/runtime/slo-definition-and-enforcement.md
"""

import json
import hashlib
import uuid
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple, Any
from enum import Enum
from dataclasses import dataclass, field, asdict


# ============================================================================
# ENUMERATIONS
# ============================================================================

class SLOThresholdType(str, Enum):
    """SLO threshold measurement type"""
    PERCENTILE = "percentile"      # p99, p95, etc.
    AVERAGE = "average"            # mean value
    MAXIMUM = "maximum"            # max value
    MINIMUM = "minimum"            # min value


class SLOTier(str, Enum):
    """SLO performance tier"""
    STANDARD = "standard"          # baseline
    PREMIUM = "premium"            # enhanced
    CRITICAL = "critical"          # mission-critical


class SLOSeverity(str, Enum):
    """SLO violation severity"""
    INFO = "info"                  # informational
    WARN = "warn"                  # warning (tolerance exceeded)
    ERROR = "error"                # error (max exceeded)
    CRITICAL = "critical"          # critical (multiple violations)


class SLOScope(str, Enum):
    """SLO violation scope"""
    LOCAL = "local"                # single node
    PARTITION = "partition"        # single partition
    CROSS_PARTITION = "cross_partition"  # multiple partitions
    GLOBAL = "global"              # cluster-wide


class SLOCategory(str, Enum):
    """SLO measurement category"""
    LATENCY = "latency"            # response time
    THROUGHPUT = "throughput"      # operations per second
    ERROR_RATE = "error_rate"      # failure percentage
    CACHE_BEHAVIOR = "cache_behavior"  # cache metrics
    CONSISTENCY = "consistency"    # consistency & recovery


# ============================================================================
# CORE SLO MODELS
# ============================================================================

@dataclass
class SLODefinition:
    """
    Service Level Objective definition.
    
    Canonical SLO contract for a metric in a subsystem.
    """
    slo_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    subsystem: str = ""             # routing, schema, certification, etc.
    metric_name: str = ""           # specific metric (latency, throughput, etc.)
    category: SLOCategory = SLOCategory.LATENCY
    tier: SLOTier = SLOTier.STANDARD
    
    # Thresholds
    target: float = 0.0             # desired operating point
    max_value: float = 0.0          # hard upper bound
    tolerance: float = 0.0          # allowed deviation
    threshold_type: SLOThresholdType = SLOThresholdType.AVERAGE
    
    # Classification
    severity_on_max: SLOSeverity = SLOSeverity.ERROR
    severity_on_tolerance: SLOSeverity = SLOSeverity.WARN
    
    # Measurement
    measurement_unit: str = ""      # ms, ops/sec, %, etc.
    measurement_window: int = 60    # seconds
    
    # Metadata
    enabled: bool = True
    is_non_overrideable: bool = False
    description: str = ""
    created_at: str = field(default_factory=lambda: datetime.utcnow().isoformat())
    version: int = 1
    
    # Provenance
    provenance_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    
    def to_dict(self) -> Dict[str, Any]:
        """Deterministic JSON serialization (excludes random IDs from hash)"""
        d = asdict(self)
        # Keep provenance_id and slo_id in dict (required for identity)
        return d
    
    def canonical_hash(self) -> str:
        """Canonical SHA-256 hash (excludes slo_id, provenance_id for stability)"""
        canonical_dict = self.to_dict()
        # Exclude random fields from hash
        canonical_dict.pop('slo_id', None)
        canonical_dict.pop('provenance_id', None)
        canonical_dict.pop('created_at', None)  # timestamp varies
        
        canonical_json = json.dumps(canonical_dict, sort_keys=True)
        return hashlib.sha256(canonical_json.encode()).hexdigest()


@dataclass
class SLOMeasurementWindow:
    """
    SLO measurement aggregation window.
    
    Represents a time-bounded collection of measurements for a single SLO.
    """
    window_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    slo_id: str = ""
    subsystem: str = ""
    metric_name: str = ""
    
    start_time: str = field(default_factory=lambda: datetime.utcnow().isoformat())
    end_time: str = ""
    window_duration_seconds: int = 60
    
    # Measurements
    measurements: List[float] = field(default_factory=list)
    measurement_count: int = 0
    
    # Aggregations
    minimum: float = 0.0
    maximum: float = 0.0
    average: float = 0.0
    percentile_99: float = 0.0
    percentile_95: float = 0.0
    percentile_50: float = 0.0
    
    # Status
    is_complete: bool = False
    
    def to_dict(self) -> Dict[str, Any]:
        """Deterministic JSON serialization"""
        return asdict(self)
    
    def canonical_hash(self) -> str:
        """Canonical hash (excludes window_id, provenance info)"""
        canonical_dict = self.to_dict()
        canonical_dict.pop('window_id', None)
        canonical_dict.pop('start_time', None)
        canonical_dict.pop('end_time', None)
        
        canonical_json = json.dumps(canonical_dict, sort_keys=True)
        return hashlib.sha256(canonical_json.encode()).hexdigest()


@dataclass
class SLOViolation:
    """
    SLO violation record.
    
    Documents when an SLO threshold is exceeded.
    """
    violation_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    slo_id: str = ""
    
    # Violation details
    subsystem: str = ""
    metric_name: str = ""
    measured_value: float = 0.0
    target_value: float = 0.0
    max_value: float = 0.0
    
    # Classification
    severity: SLOSeverity = SLOSeverity.WARN
    scope: SLOScope = SLOScope.LOCAL
    is_max_violation: bool = False
    is_tolerance_violation: bool = False
    
    # Affected entities
    affected_nodes: List[str] = field(default_factory=list)
    affected_partitions: List[str] = field(default_factory=list)
    
    # Timing
    violation_time: str = field(default_factory=lambda: datetime.utcnow().isoformat())
    duration_seconds: float = 0.0
    
    # Governance metadata
    governance_incident_id: Optional[str] = None
    governance_status: str = "pending"  # pending, escalated, resolved, overridden
    governance_approver: Optional[str] = None
    governance_decision: Optional[str] = None
    
    # Provenance
    provenance_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    provenance_chain_id: Optional[str] = None
    provenance_parent_entry_id: Optional[str] = None
    
    # Self-healing
    auto_remediation_attempted: bool = False
    remediation_action: Optional[str] = None
    remediation_status: str = "pending"  # pending, in_progress, success, failed
    
    def to_dict(self) -> Dict[str, Any]:
        """Deterministic JSON serialization"""
        return asdict(self)
    
    def canonical_hash(self) -> str:
        """Canonical hash (excludes violation_id, provenance_id, violation_time)"""
        canonical_dict = self.to_dict()
        canonical_dict.pop('violation_id', None)
        canonical_dict.pop('provenance_id', None)
        canonical_dict.pop('violation_time', None)
        
        canonical_json = json.dumps(canonical_dict, sort_keys=True)
        return hashlib.sha256(canonical_json.encode()).hexdigest()


@dataclass
class SLOComplianceReport:
    """
    SLO compliance report for a measurement window.
    
    Aggregates all SLO results for a reporting period.
    """
    report_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    reporting_period_start: str = field(default_factory=lambda: datetime.utcnow().isoformat())
    reporting_period_end: str = ""
    
    # Compliance metrics
    total_slos: int = 0
    compliant_slos: int = 0
    tolerance_violations: int = 0
    max_violations: int = 0
    
    # Severity distribution
    info_violations: int = 0
    warn_violations: int = 0
    error_violations: int = 0
    critical_violations: int = 0
    
    # Scope distribution
    local_violations: int = 0
    partition_violations: int = 0
    cross_partition_violations: int = 0
    global_violations: int = 0
    
    # Subsystem compliance
    subsystem_compliance: Dict[str, float] = field(default_factory=dict)
    
    # Detailed violations
    violations: List[SLOViolation] = field(default_factory=list)
    
    # Compliance rate
    compliance_rate: float = 100.0  # 0-100%
    
    def to_dict(self) -> Dict[str, Any]:
        """Deterministic JSON serialization"""
        d = asdict(self)
        d['violations'] = [v.to_dict() for v in self.violations]
        return d
    
    def canonical_hash(self) -> str:
        """Canonical hash"""
        canonical_dict = self.to_dict()
        canonical_dict.pop('report_id', None)
        canonical_dict.pop('reporting_period_start', None)
        
        canonical_json = json.dumps(canonical_dict, sort_keys=True)
        return hashlib.sha256(canonical_json.encode()).hexdigest()


# ============================================================================
# SLO ENFORCER ENGINE
# ============================================================================

class SLOEnforcer:
    """
    Main SLO enforcement engine.
    
    Orchestrates SLO registration, measurement collection, threshold evaluation,
    violation classification, governance escalation, and compliance reporting.
    """
    
    def __init__(self):
        """Initialize enforcer"""
        self.slos: Dict[str, SLODefinition] = {}
        self.measurement_windows: Dict[str, SLOMeasurementWindow] = {}
        self.violations: List[SLOViolation] = []
        self.governance_escalation_handlers: List[callable] = []
        self.is_frozen: bool = False
        self.frozen_state: Optional[Dict[str, Any]] = None
        self.last_report: Optional[SLOComplianceReport] = None
    
    def register_slo(self, slo: SLODefinition) -> None:
        """
        Register an SLO definition.
        
        Args:
            slo: SLODefinition to register
        """
        self.slos[slo.slo_id] = slo
    
    def register_slos_bulk(self, slos: List[SLODefinition]) -> None:
        """Register multiple SLOs"""
        for slo in slos:
            self.register_slo(slo)
    
    def record_measurement(self, slo_id: str, measured_value: float, 
                          node_id: str = "") -> None:
        """
        Record a measurement for an SLO.
        
        Args:
            slo_id: SLO ID
            measured_value: The measurement value
            node_id: Source node ID
        """
        if slo_id not in self.slos:
            return
        
        slo = self.slos[slo_id]
        window_key = f"{slo_id}_{datetime.utcnow().minute}"
        
        if window_key not in self.measurement_windows:
            self.measurement_windows[window_key] = SLOMeasurementWindow(
                slo_id=slo_id,
                subsystem=slo.subsystem,
                metric_name=slo.metric_name,
                window_duration_seconds=slo.measurement_window
            )
        
        window = self.measurement_windows[window_key]
        window.measurements.append(measured_value)
        window.measurement_count += 1
    
    def evaluate_slo(self, slo_id: str) -> Tuple[bool, Optional[SLOViolation]]:
        """
        Evaluate an SLO and detect violations.
        
        Args:
            slo_id: SLO ID to evaluate
            
        Returns:
            (is_compliant, violation_or_none)
        """
        if slo_id not in self.slos or not self.slos[slo_id].enabled:
            return (True, None)
        
        slo = self.slos[slo_id]
        window_key = f"{slo_id}_{datetime.utcnow().minute}"
        
        if window_key not in self.measurement_windows:
            return (True, None)
        
        window = self.measurement_windows[window_key]
        if not window.measurements:
            return (True, None)
        
        # Compute aggregates
        measurements = window.measurements
        if slo.threshold_type == SLOThresholdType.PERCENTILE:
            measurements_sorted = sorted(measurements)
            idx = int(len(measurements_sorted) * 0.99)
            measured = measurements_sorted[min(idx, len(measurements_sorted) - 1)]
        elif slo.threshold_type == SLOThresholdType.AVERAGE:
            measured = sum(measurements) / len(measurements)
        elif slo.threshold_type == SLOThresholdType.MAXIMUM:
            measured = max(measurements)
        elif slo.threshold_type == SLOThresholdType.MINIMUM:
            measured = min(measurements)
        else:
            measured = sum(measurements) / len(measurements)
        
        # Check thresholds
        deviation = abs(measured - slo.target)
        is_max_violation = measured > slo.max_value
        is_tolerance_violation = deviation > slo.tolerance and not is_max_violation
        
        if not (is_max_violation or is_tolerance_violation):
            return (True, None)
        
        # Create violation record
        violation = SLOViolation(
            slo_id=slo_id,
            subsystem=slo.subsystem,
            metric_name=slo.metric_name,
            measured_value=measured,
            target_value=slo.target,
            max_value=slo.max_value,
            severity=slo.severity_on_max if is_max_violation else slo.severity_on_tolerance,
            is_max_violation=is_max_violation,
            is_tolerance_violation=is_tolerance_violation
        )
        
        self.violations.append(violation)
        return (False, violation)
    
    def evaluate_all_slos(self) -> List[SLOViolation]:
        """
        Evaluate all registered SLOs.
        
        Returns:
            List of violations detected
        """
        violations = []
        for slo_id in self.slos.keys():
            compliant, violation = self.evaluate_slo(slo_id)
            if not compliant and violation:
                violations.append(violation)
        return violations
    
    def classify_violation(self, violation: SLOViolation) -> SLOViolation:
        """
        Classify violation scope and severity.
        
        Args:
            violation: Violation to classify
            
        Returns:
            Classified violation
        """
        # Determine scope
        if len(violation.affected_nodes) > 3:
            if len(violation.affected_partitions) > 1:
                violation.scope = SLOScope.CROSS_PARTITION
            else:
                violation.scope = SLOScope.PARTITION
        else:
            violation.scope = SLOScope.LOCAL
        
        # Adjust severity based on scope
        if violation.scope == SLOScope.GLOBAL or violation.scope == SLOScope.CROSS_PARTITION:
            if violation.severity in [SLOSeverity.WARN, SLOSeverity.ERROR]:
                violation.severity = SLOSeverity.CRITICAL
        
        return violation
    
    def register_governance_escalation_handler(self, handler: callable) -> None:
        """
        Register a governance escalation handler.
        
        Args:
            handler: Callable that accepts (violation, slo_enforcer)
        """
        self.governance_escalation_handlers.append(handler)
    
    def escalate_to_governance(self, violation: SLOViolation) -> None:
        """
        Escalate an SLO violation to governance.
        
        Args:
            violation: Violation to escalate
        """
        for handler in self.governance_escalation_handlers:
            try:
                handler(violation, self)
            except Exception as e:
                pass  # Continue with next handler
    
    def handle_critical_violation(self, violation: SLOViolation) -> None:
        """
        Handle a critical SLO violation.
        
        Args:
            violation: Critical violation
        """
        if violation.severity == SLOSeverity.CRITICAL:
            violation.governance_status = "escalated"
            self.escalate_to_governance(violation)
    
    def get_total_slo_stats(self) -> Dict[str, Any]:
        """
        Get overall SLO statistics.
        
        Returns:
            Dictionary with stats
        """
        total = len(self.slos)
        enabled = sum(1 for s in self.slos.values() if s.enabled)
        violations_by_severity = {
            'info': sum(1 for v in self.violations if v.severity == SLOSeverity.INFO),
            'warn': sum(1 for v in self.violations if v.severity == SLOSeverity.WARN),
            'error': sum(1 for v in self.violations if v.severity == SLOSeverity.ERROR),
            'critical': sum(1 for v in self.violations if v.severity == SLOSeverity.CRITICAL),
        }
        
        return {
            'total_slos': total,
            'enabled_slos': enabled,
            'total_violations': len(self.violations),
            'violations_by_severity': violations_by_severity,
            'compliance_rate': (total - len(self.violations)) / max(total, 1) * 100
        }
    
    def get_critical_violations(self) -> List[SLOViolation]:
        """
        Get all critical SLO violations.
        
        Returns:
            List of critical violations
        """
        return [v for v in self.violations if v.severity == SLOSeverity.CRITICAL]
    
    def export_compliance_report(self, 
                                start_time: Optional[datetime] = None,
                                end_time: Optional[datetime] = None) -> SLOComplianceReport:
        """
        Export an SLO compliance report.
        
        Args:
            start_time: Report start time
            end_time: Report end time
            
        Returns:
            SLOComplianceReport
        """
        start = start_time or (datetime.utcnow() - timedelta(hours=1))
        end = end_time or datetime.utcnow()
        
        report = SLOComplianceReport(
            reporting_period_start=start.isoformat(),
            reporting_period_end=end.isoformat(),
            total_slos=len(self.slos),
            compliant_slos=len(self.slos) - len(self.violations),
            violations=self.violations.copy()
        )
        
        # Aggregate violations by severity
        for v in self.violations:
            if v.severity == SLOSeverity.INFO:
                report.info_violations += 1
            elif v.severity == SLOSeverity.WARN:
                report.warn_violations += 1
            elif v.severity == SLOSeverity.ERROR:
                report.error_violations += 1
            elif v.severity == SLOSeverity.CRITICAL:
                report.critical_violations += 1
        
        # Aggregate violations by scope
        for v in self.violations:
            if v.scope == SLOScope.LOCAL:
                report.local_violations += 1
            elif v.scope == SLOScope.PARTITION:
                report.partition_violations += 1
            elif v.scope == SLOScope.CROSS_PARTITION:
                report.cross_partition_violations += 1
            elif v.scope == SLOScope.GLOBAL:
                report.global_violations += 1
        
        # Subsystem compliance
        subsystems = {}
        for slo in self.slos.values():
            if slo.subsystem not in subsystems:
                subsystems[slo.subsystem] = {'total': 0, 'compliant': 0}
            subsystems[slo.subsystem]['total'] += 1
        
        for v in self.violations:
            if v.subsystem in subsystems:
                subsystems[v.subsystem]['compliant'] -= 1
        
        for subsystem, counts in subsystems.items():
            if counts['total'] > 0:
                report.subsystem_compliance[subsystem] = (
                    (counts['total'] + counts['compliant']) / counts['total'] * 100
                )
        
        # Overall compliance rate
        if len(self.slos) > 0:
            report.compliance_rate = (
                (len(self.slos) - len(self.violations)) / len(self.slos) * 100
            )
        
        self.last_report = report
        return report
    
    def freeze_slos(self) -> Dict[str, Any]:
        """
        Freeze SLO state for RC freeze.
        
        Returns:
            Frozen state dict
        """
        self.is_frozen = True
        self.frozen_state = {
            'slos': {k: v.to_dict() for k, v in self.slos.items()},
            'violations': [v.to_dict() for v in self.violations],
            'last_report': self.last_report.to_dict() if self.last_report else None,
            'frozen_at': datetime.utcnow().isoformat()
        }
        return self.frozen_state
    
    def is_slo_frozen(self) -> bool:
        """Check if SLOs are frozen"""
        return self.is_frozen
    
    def get_frozen_slo_state(self) -> Optional[Dict[str, Any]]:
        """Get frozen SLO state"""
        return self.frozen_state


# ============================================================================
# DEFAULT SLO SETS
# ============================================================================

def create_default_slos() -> List[SLODefinition]:
    """
    Create default SLO set for all subsystems.
    
    Returns:
        List of default SLODefinitions
    """
    slos = []
    
    # LATENCY SLOs
    slos.append(SLODefinition(
        subsystem='routing',
        metric_name='latency_p99',
        category=SLOCategory.LATENCY,
        tier=SLOTier.STANDARD,
        target=250.0,
        max_value=500.0,
        tolerance=50.0,
        severity_on_max=SLOSeverity.ERROR,
        severity_on_tolerance=SLOSeverity.WARN,
        measurement_unit='ms',
        description='Routing latency p99'
    ))
    
    slos.append(SLODefinition(
        subsystem='schema',
        metric_name='validation_latency',
        category=SLOCategory.LATENCY,
        tier=SLOTier.STANDARD,
        target=25.0,
        max_value=50.0,
        tolerance=10.0,
        measurement_unit='ms',
        description='Schema validation latency'
    ))
    
    slos.append(SLODefinition(
        subsystem='certification',
        metric_name='validation_latency',
        category=SLOCategory.LATENCY,
        tier=SLOTier.STANDARD,
        target=50.0,
        max_value=100.0,
        tolerance=20.0,
        measurement_unit='ms',
        description='Certification validation latency'
    ))
    
    slos.append(SLODefinition(
        subsystem='provenance',
        metric_name='replay_latency',
        category=SLOCategory.LATENCY,
        tier=SLOTier.STANDARD,
        target=100.0,
        max_value=200.0,
        tolerance=30.0,
        measurement_unit='ms',
        description='Provenance replay latency'
    ))
    
    slos.append(SLODefinition(
        subsystem='fastlane',
        metric_name='lookup_latency',
        category=SLOCategory.LATENCY,
        tier=SLOTier.PREMIUM,
        target=5.0,
        max_value=10.0,
        tolerance=2.0,
        measurement_unit='ms',
        description='Fastlane lookup latency'
    ))
    
    slos.append(SLODefinition(
        subsystem='distributed',
        metric_name='sync_latency',
        category=SLOCategory.LATENCY,
        tier=SLOTier.STANDARD,
        target=100.0,
        max_value=200.0,
        tolerance=30.0,
        measurement_unit='ms',
        description='Distributed sync latency'
    ))
    
    slos.append(SLODefinition(
        subsystem='chaos',
        metric_name='recovery_latency',
        category=SLOCategory.LATENCY,
        tier=SLOTier.CRITICAL,
        target=15.0,
        max_value=30.0,
        tolerance=5.0,
        is_non_overrideable=True,
        measurement_unit='s',
        description='Chaos recovery latency'
    ))
    
    # THROUGHPUT SLOs
    slos.append(SLODefinition(
        subsystem='routing',
        metric_name='throughput',
        category=SLOCategory.THROUGHPUT,
        tier=SLOTier.STANDARD,
        target=1000.0,
        max_value=1500.0,  # inverted: lower is worse
        tolerance=100.0,
        threshold_type=SLOThresholdType.MINIMUM,
        measurement_unit='ops/sec',
        description='Routing throughput'
    ))
    
    slos.append(SLODefinition(
        subsystem='certification',
        metric_name='throughput',
        category=SLOCategory.THROUGHPUT,
        tier=SLOTier.STANDARD,
        target=500.0,
        max_value=750.0,  # inverted
        tolerance=50.0,
        threshold_type=SLOThresholdType.MINIMUM,
        measurement_unit='chains/sec',
        description='Certification chain throughput'
    ))
    
    # ERROR RATE SLOs
    slos.append(SLODefinition(
        subsystem='routing',
        metric_name='failure_rate',
        category=SLOCategory.ERROR_RATE,
        tier=SLOTier.STANDARD,
        target=0.1,
        max_value=1.0,
        tolerance=0.3,
        is_non_overrideable=True,
        measurement_unit='%',
        description='Routing plan failure rate'
    ))
    
    slos.append(SLODefinition(
        subsystem='schema',
        metric_name='failure_rate',
        category=SLOCategory.ERROR_RATE,
        tier=SLOTier.STANDARD,
        target=0.05,
        max_value=0.5,
        tolerance=0.2,
        is_non_overrideable=True,
        measurement_unit='%',
        description='Schema validation failure rate'
    ))
    
    slos.append(SLODefinition(
        subsystem='certification',
        metric_name='failure_rate',
        category=SLOCategory.ERROR_RATE,
        tier=SLOTier.STANDARD,
        target=0.1,
        max_value=1.0,
        tolerance=0.3,
        is_non_overrideable=True,
        measurement_unit='%',
        description='Certification validation failure rate'
    ))
    
    # CACHE BEHAVIOR SLOs
    slos.append(SLODefinition(
        subsystem='fastlane',
        metric_name='routing_cache_hit_rate',
        category=SLOCategory.CACHE_BEHAVIOR,
        tier=SLOTier.PREMIUM,
        target=95.0,
        max_value=85.0,  # inverted: lower is worse
        tolerance=5.0,
        threshold_type=SLOThresholdType.MINIMUM,
        measurement_unit='%',
        description='Fastlane routing cache hit rate'
    ))
    
    slos.append(SLODefinition(
        subsystem='fastlane',
        metric_name='schema_cache_hit_rate',
        category=SLOCategory.CACHE_BEHAVIOR,
        tier=SLOTier.PREMIUM,
        target=90.0,
        max_value=80.0,  # inverted
        tolerance=5.0,
        threshold_type=SLOThresholdType.MINIMUM,
        measurement_unit='%',
        description='Fastlane schema cache hit rate'
    ))
    
    slos.append(SLODefinition(
        subsystem='fastlane',
        metric_name='certification_cache_hit_rate',
        category=SLOCategory.CACHE_BEHAVIOR,
        tier=SLOTier.PREMIUM,
        target=85.0,
        max_value=75.0,  # inverted
        tolerance=5.0,
        threshold_type=SLOThresholdType.MINIMUM,
        measurement_unit='%',
        description='Fastlane certification cache hit rate'
    ))
    
    # CONSISTENCY & RECOVERY SLOs
    slos.append(SLODefinition(
        subsystem='certification',
        metric_name='revocation_propagation_time',
        category=SLOCategory.CONSISTENCY,
        tier=SLOTier.CRITICAL,
        target=2.0,
        max_value=5.0,
        tolerance=1.0,
        is_non_overrideable=True,
        measurement_unit='s',
        description='Cert revocation propagation time'
    ))
    
    slos.append(SLODefinition(
        subsystem='schema',
        metric_name='compatibility_check_latency',
        category=SLOCategory.CONSISTENCY,
        tier=SLOTier.STANDARD,
        target=25.0,
        max_value=50.0,
        tolerance=10.0,
        measurement_unit='ms',
        description='Schema compatibility check latency'
    ))
    
    slos.append(SLODefinition(
        subsystem='distributed',
        metric_name='consistency_skew',
        category=SLOCategory.CONSISTENCY,
        tier=SLOTier.STANDARD,
        target=50.0,
        max_value=100.0,
        tolerance=20.0,
        measurement_unit='ms',
        description='Distributed consistency skew'
    ))
    
    slos.append(SLODefinition(
        subsystem='drift',
        metric_name='detection_latency',
        category=SLOCategory.CONSISTENCY,
        tier=SLOTier.STANDARD,
        target=1.0,
        max_value=2.0,
        tolerance=0.5,
        measurement_unit='s',
        description='Drift detection latency'
    ))
    
    return slos
