"""Stability Envelope SLO Definition & Enforcement.

This module implements SLO (Service Level Objective) enforcement with:

- SLO definition per subsystem and metric
- Violation detection
- Severity classification
- Governance escalation
- Provenance recording
- Historical tracking

Follows specifications:
- docs/spec/runtime/slo-definition-and-enforcement.md

Architecture:
- SLODefinition: SLO target for single metric
- SLOViolation: Detected SLO violation
- SLOEnforcer: Monitors and enforces SLOs
"""

from dataclasses import dataclass, field
from datetime import datetime, timezone, timedelta
from typing import Dict, List, Optional, Callable
from enum import Enum
import json


# ============================================================================
# SLO DEFINITIONS
# ============================================================================

class SLOViolationSeverity(Enum):
    """Severity classification for SLO violations."""
    INFORMATIONAL = "informational"  # Minor miss
    WARNING = "warning"  # Noticeable miss
    ERROR = "error"  # Significant miss
    CRITICAL = "critical"  # Service-impacting miss


class SLOThresholdType(Enum):
    """Type of SLO threshold."""
    PERCENTILE = "percentile"  # p50, p95, p99 style
    AVERAGE = "average"  # Average/mean
    MAXIMUM = "maximum"  # Hard cap
    MINIMUM = "minimum"  # Hard floor


@dataclass
class SLODefinition:
    """Single SLO definition."""
    subsystem: str
    metric_name: str
    
    # Threshold definition
    threshold_type: SLOThresholdType = SLOThresholdType.PERCENTILE
    threshold_value: float = 0.0
    unit: str = ""
    
    # Time window for measurement
    window_seconds: int = 60  # 1 minute
    
    # Violation tolerance
    allowed_violation_rate: float = 0.01  # 1% of samples can violate
    
    # Governance
    violation_requires_escalation: bool = False  # Escalate to governance on violation
    slo_tier: str = "standard"  # standard, premium, critical
    
    # Metadata
    description: str = ""
    owner: str = ""
    created_at: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    
    def to_dict(self) -> dict:
        """Return dict."""
        return {
            "subsystem": self.subsystem,
            "metric_name": self.metric_name,
            "threshold_type": self.threshold_type.value,
            "threshold_value": self.threshold_value,
            "unit": self.unit,
            "window_seconds": self.window_seconds,
            "allowed_violation_rate": self.allowed_violation_rate,
            "violation_requires_escalation": self.violation_requires_escalation,
            "slo_tier": self.slo_tier,
            "description": self.description,
            "owner": self.owner,
            "created_at": self.created_at,
        }


@dataclass
class SLOViolation:
    """Recorded SLO violation."""
    violation_id: str = ""
    timestamp: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    
    subsystem: str = ""
    metric_name: str = ""
    
    # Measured vs threshold
    measured_value: float = 0.0
    threshold_value: float = 0.0
    violation_amount: float = 0.0  # How much it exceeded
    
    # Classification
    severity: SLOViolationSeverity = SLOViolationSeverity.WARNING
    violation_window_samples: int = 0
    violation_count: int = 0
    violation_rate: float = 0.0
    
    # Response
    governance_escalated: bool = False
    escalation_reason: str = ""
    
    # Recovery
    resolved: bool = False
    resolution_timestamp: Optional[str] = None
    
    def to_dict(self) -> dict:
        """Return dict for logging."""
        return {
            "violation_id": self.violation_id,
            "timestamp": self.timestamp,
            "subsystem": self.subsystem,
            "metric_name": self.metric_name,
            "measured_value": self.measured_value,
            "threshold_value": self.threshold_value,
            "violation_amount": self.violation_amount,
            "severity": self.severity.value,
            "violation_window_samples": self.violation_window_samples,
            "violation_count": self.violation_count,
            "violation_rate": self.violation_rate,
            "governance_escalated": self.governance_escalated,
            "escalation_reason": self.escalation_reason,
            "resolved": self.resolved,
            "resolution_timestamp": self.resolution_timestamp,
        }


# ============================================================================
# SLO MEASUREMENT WINDOW
# ============================================================================

@dataclass
class SLOMeasurementWindow:
    """Sliding window for SLO measurements."""
    slo_id: str = ""
    window_start: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    window_end: str = ""
    
    # Measurements in this window
    samples: List[float] = field(default_factory=list)
    violation_count: int = 0
    
    def add_sample(self, value: float, threshold: float):
        """Add sample and track violations."""
        self.samples.append(value)
        if value > threshold:
            self.violation_count += 1
    
    def get_violation_rate(self) -> float:
        """Get violation rate for window."""
        if not self.samples:
            return 0.0
        return self.violation_count / len(self.samples)


# ============================================================================
# SLO ENFORCER
# ============================================================================

class SLOEnforcer:
    """Enforces SLOs across subsystems."""
    
    def __init__(self):
        """Initialize SLO enforcer."""
        # SLO definitions keyed by (subsystem, metric_name)
        self.slos: Dict[tuple, SLODefinition] = {}
        
        # Measurement windows per SLO
        self.measurement_windows: Dict[tuple, SLOMeasurementWindow] = {}
        
        # Violations
        self.violations: List[SLOViolation] = []
        
        # Escalation handlers
        self.escalation_handlers: List[Callable[[SLOViolation], None]] = []
    
    def register_slo(self, slo: SLODefinition) -> bool:
        """Register new SLO.
        
        Args:
            slo: SLODefinition
        
        Returns:
            True if registered
        """
        key = (slo.subsystem, slo.metric_name)
        self.slos[key] = slo
        self.measurement_windows[key] = SLOMeasurementWindow(slo_id=f"{slo.subsystem}:{slo.metric_name}")
        return True
    
    def record_measurement(self, subsystem: str, metric_name: str, value: float) -> Optional[SLOViolation]:
        """Record metric measurement and check for SLO violation.
        
        Args:
            subsystem: Subsystem name
            metric_name: Metric name
            value: Measured value
        
        Returns:
            SLOViolation if SLO was violated, None otherwise
        """
        key = (subsystem, metric_name)
        
        if key not in self.slos:
            return None  # No SLO for this metric
        
        slo = self.slos[key]
        window = self.measurement_windows[key]
        
        # Add sample to window
        window.add_sample(value, slo.threshold_value)
        
        # Check if measurement violates SLO
        violation = None
        
        if self._check_violation(value, slo):
            violation = SLOViolation(
                subsystem=subsystem,
                metric_name=metric_name,
                measured_value=value,
                threshold_value=slo.threshold_value,
                violation_amount=value - slo.threshold_value,
                severity=self._classify_severity(value, slo),
                violation_window_samples=len(window.samples),
                violation_count=window.violation_count,
                violation_rate=window.get_violation_rate(),
            )
            
            self.violations.append(violation)
            
            # Check if should escalate to governance
            if slo.violation_requires_escalation:
                violation.governance_escalated = True
                violation.escalation_reason = f"SLO violation: {subsystem}.{metric_name}"
                self._trigger_escalation(violation)
        
        return violation
    
    def _check_violation(self, value: float, slo: SLODefinition) -> bool:
        """Check if value violates SLO threshold.
        
        Args:
            value: Measured value
            slo: SLODefinition
        
        Returns:
            True if violated
        """
        if slo.threshold_type == SLOThresholdType.MAXIMUM:
            return value > slo.threshold_value
        elif slo.threshold_type == SLOThresholdType.MINIMUM:
            return value < slo.threshold_value
        elif slo.threshold_type == SLOThresholdType.PERCENTILE:
            return value > slo.threshold_value
        elif slo.threshold_type == SLOThresholdType.AVERAGE:
            return value > slo.threshold_value
        
        return False
    
    def _classify_severity(self, value: float, slo: SLODefinition) -> SLOViolationSeverity:
        """Classify SLO violation severity.
        
        Args:
            value: Measured value
            slo: SLODefinition
        
        Returns:
            SLOViolationSeverity
        """
        excess_ratio = (value - slo.threshold_value) / slo.threshold_value
        
        if slo.slo_tier == "critical":
            if excess_ratio > 0.5:
                return SLOViolationSeverity.CRITICAL
            elif excess_ratio > 0.2:
                return SLOViolationSeverity.ERROR
            else:
                return SLOViolationSeverity.WARNING
        
        elif slo.slo_tier == "premium":
            if excess_ratio > 1.0:
                return SLOViolationSeverity.ERROR
            elif excess_ratio > 0.5:
                return SLOViolationSeverity.WARNING
            else:
                return SLOViolationSeverity.INFORMATIONAL
        
        else:  # standard
            if excess_ratio > 1.0:
                return SLOViolationSeverity.WARNING
            else:
                return SLOViolationSeverity.INFORMATIONAL
    
    def register_escalation_handler(self, handler: Callable[[SLOViolation], None]):
        """Register handler for SLO escalations.
        
        Args:
            handler: Callable that handles escalation
        """
        self.escalation_handlers.append(handler)
    
    def _trigger_escalation(self, violation: SLOViolation):
        """Trigger escalation handlers.
        
        Args:
            violation: SLOViolation
        """
        for handler in self.escalation_handlers:
            try:
                handler(violation)
            except Exception:
                pass  # Swallow handler errors
    
    def resolve_violation(self, violation_id: str):
        """Mark violation as resolved.
        
        Args:
            violation_id: ID of violation to resolve
        """
        for violation in self.violations:
            if violation.violation_id == violation_id:
                violation.resolved = True
                violation.resolution_timestamp = datetime.now(timezone.utc).isoformat()
                break
    
    def get_slo_compliance(self, subsystem: str) -> dict:
        """Get SLO compliance status for subsystem.
        
        Args:
            subsystem: Subsystem name
        
        Returns:
            Dict with compliance metrics
        """
        subsystem_slos = [slo for (s, m), slo in self.slos.items() if s == subsystem]
        subsystem_violations = [v for v in self.violations if v.subsystem == subsystem]
        
        total_metrics = len(subsystem_slos)
        violated_metrics = len(set(v.metric_name for v in subsystem_violations))
        
        return {
            "subsystem": subsystem,
            "total_slos": total_metrics,
            "violated_slos": violated_metrics,
            "compliance_rate": (total_metrics - violated_metrics) / total_metrics if total_metrics > 0 else 1.0,
            "total_violations": len(subsystem_violations),
            "unresolved_violations": sum(1 for v in subsystem_violations if not v.resolved),
            "critical_violations": sum(1 for v in subsystem_violations if v.severity == SLOViolationSeverity.CRITICAL),
        }
    
    def get_overall_slo_compliance(self) -> dict:
        """Get overall SLO compliance across all subsystems.
        
        Returns:
            Dict with overall compliance metrics
        """
        subsystems = set(s for s, m in self.slos.keys())
        
        compliance_by_subsystem = {}
        for subsystem in subsystems:
            compliance_by_subsystem[subsystem] = self.get_slo_compliance(subsystem)
        
        total_slos = sum(c["total_slos"] for c in compliance_by_subsystem.values())
        total_violations = sum(c["total_violations"] for c in compliance_by_subsystem.values())
        critical_violations = sum(c["critical_violations"] for c in compliance_by_subsystem.values())
        
        return {
            "subsystems": len(subsystems),
            "total_slos": total_slos,
            "total_violations": total_violations,
            "critical_violations": critical_violations,
            "overall_compliance": 1.0 - (total_violations / total_slos) if total_slos > 0 else 1.0,
            "compliance_by_subsystem": compliance_by_subsystem,
        }
    
    def export_slo_report(self) -> dict:
        """Export comprehensive SLO report."""
        return {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "total_slos": len(self.slos),
            "total_violations": len(self.violations),
            "unresolved_violations": sum(1 for v in self.violations if not v.resolved),
            "violations": [v.to_dict() for v in self.violations],
            "compliance": self.get_overall_slo_compliance(),
        }


# ============================================================================
# FACTORY: CREATE DEFAULT SLOS
# ============================================================================

def create_default_slos() -> List[SLODefinition]:
    """Create default SLO definitions for all subsystems.
    
    Returns:
        List of SLODefinition objects
    """
    slos = [
        # Routing SLOs
        SLODefinition(
            subsystem="routing",
            metric_name="routing_latency_p99",
            threshold_type=SLOThresholdType.PERCENTILE,
            threshold_value=500.0,
            unit="ms",
            window_seconds=60,
            allowed_violation_rate=0.01,
            violation_requires_escalation=True,
            slo_tier="critical",
            description="Routing p99 latency must be below 500ms",
            owner="routing-team",
        ),
        
        # Schema SLOs
        SLODefinition(
            subsystem="schema",
            metric_name="schema_validation_latency",
            threshold_type=SLOThresholdType.PERCENTILE,
            threshold_value=50.0,
            unit="ms",
            window_seconds=60,
            allowed_violation_rate=0.01,
            violation_requires_escalation=False,
            slo_tier="standard",
            description="Schema validation must be below 50ms p99",
            owner="schema-team",
        ),
        
        # Certification SLOs
        SLODefinition(
            subsystem="certification",
            metric_name="cert_revocation_propagation_time",
            threshold_type=SLOThresholdType.MAXIMUM,
            threshold_value=5.0,
            unit="sec",
            window_seconds=300,
            allowed_violation_rate=0.001,
            violation_requires_escalation=True,
            slo_tier="critical",
            description="Cert revocation must propagate within 5 seconds globally",
            owner="cert-team",
        ),
        
        # Fastlane SLOs
        SLODefinition(
            subsystem="fastlane",
            metric_name="fastlane_hit_rate",
            threshold_type=SLOThresholdType.MINIMUM,
            threshold_value=95.0,
            unit="%",
            window_seconds=120,
            allowed_violation_rate=0.01,
            violation_requires_escalation=False,
            slo_tier="premium",
            description="Fastlane cache hit rate must be at least 95%",
            owner="fastlane-team",
        ),
        
        # Chaos SLOs
        SLODefinition(
            subsystem="chaos",
            metric_name="chaos_recovery_time",
            threshold_type=SLOThresholdType.MAXIMUM,
            threshold_value=30.0,
            unit="sec",
            window_seconds=300,
            allowed_violation_rate=0.005,
            violation_requires_escalation=True,
            slo_tier="critical",
            description="System must recover from chaos within 30 seconds",
            owner="chaos-team",
        ),
        
        # Distributed consistency SLOs
        SLODefinition(
            subsystem="distributed_consistency",
            metric_name="distributed_sync_latency",
            threshold_type=SLOThresholdType.PERCENTILE,
            threshold_value=200.0,
            unit="ms",
            window_seconds=120,
            allowed_violation_rate=0.01,
            violation_requires_escalation=False,
            slo_tier="premium",
            description="Distributed sync must be below 200ms p99",
            owner="distributed-team",
        ),
    ]
    
    return slos
