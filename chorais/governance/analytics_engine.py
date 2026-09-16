"""Governance Analytics Engine — Phase 8B.9 Implementation.

Real implementations for:
- Policy compliance checking
- Drift detection
- SLO monitoring
- Determinism auditing
"""

from dataclasses import dataclass, field, asdict
from datetime import datetime, timezone
from typing import Dict, List, Any, Optional, Set
from enum import Enum
import json
from abc import ABC, abstractmethod


# ============================================================================
# POLICY COMPLIANCE
# ============================================================================

class ComplianceLevel(str, Enum):
    """Compliance status levels."""
    COMPLIANT = "compliant"
    DEGRADED = "degraded"
    VIOLATION = "violation"


@dataclass
class ComplianceResult:
    """Result of a compliance check."""
    check_id: str
    policy_name: str
    level: ComplianceLevel
    message: str
    details: Dict[str, Any] = field(default_factory=dict)
    timestamp: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dict."""
        return {
            "check_id": self.check_id,
            "policy_name": self.policy_name,
            "level": self.level.value,
            "message": self.message,
            "details": self.details,
            "timestamp": self.timestamp,
        }


class CompliancePolicy(ABC):
    """Abstract base class for compliance policies."""
    
    def __init__(self, policy_id: str, name: str):
        """Initialize policy.
        
        Args:
            policy_id: Unique policy identifier
            name: Human-readable policy name
        """
        self.policy_id = policy_id
        self.name = name
    
    @abstractmethod
    def check(self, context: Dict[str, Any]) -> ComplianceResult:
        """Check compliance against this policy.
        
        Args:
            context: Execution context
            
        Returns:
            ComplianceResult
        """
        pass


class VersioningPolicy(CompliancePolicy):
    """Policy: All CLIs must support versioning flags."""
    
    def __init__(self):
        """Initialize versioning policy."""
        super().__init__("policy_versioning", "CLI Versioning Compliance")
    
    def check(self, context: Dict[str, Any]) -> ComplianceResult:
        """Check versioning compliance."""
        cli_info = context.get("cli_info", {})
        
        required_flags = {
            "envelope_version",
            "namespace",
            "output_format",
            "no_color",
        }
        
        available_flags = set(cli_info.get("flags", []))
        missing_flags = required_flags - available_flags
        
        if not missing_flags:
            level = ComplianceLevel.COMPLIANT
            message = "All required versioning flags present"
        else:
            level = ComplianceLevel.VIOLATION
            message = f"Missing versioning flags: {', '.join(sorted(missing_flags))}"
        
        return ComplianceResult(
            check_id="check_versioning_001",
            policy_name=self.name,
            level=level,
            message=message,
            details={
                "required_flags": list(required_flags),
                "available_flags": list(available_flags),
                "missing_flags": list(missing_flags),
            },
        )


class NatosEnvelopePolicy(CompliancePolicy):
    """Policy: All outputs must be wrapped in NatosEnvelope."""
    
    def __init__(self):
        """Initialize NatosEnvelope policy."""
        super().__init__("policy_natos", "NatosEnvelope Output Wrapping")
    
    def check(self, context: Dict[str, Any]) -> ComplianceResult:
        """Check NatosEnvelope compliance."""
        output = context.get("output", {})
        
        required_fields = {
            "envelope_version",
            "execution_id",
            "runtime_result",
        }
        
        available_fields = set(output.keys())
        missing_fields = required_fields - available_fields
        
        if not missing_fields:
            level = ComplianceLevel.COMPLIANT
            message = "Output properly wrapped in NatosEnvelope"
        else:
            level = ComplianceLevel.VIOLATION
            message = f"Missing envelope fields: {', '.join(sorted(missing_fields))}"
        
        return ComplianceResult(
            check_id="check_natos_001",
            policy_name=self.name,
            level=level,
            message=message,
            details={
                "required_fields": list(required_fields),
                "available_fields": list(available_fields),
                "missing_fields": list(missing_fields),
            },
        )


class BackwardCompatibilityPolicy(CompliancePolicy):
    """Policy: v1 must be default envelope version."""
    
    def __init__(self):
        """Initialize backward compatibility policy."""
        super().__init__("policy_backward_compat", "Backward Compatibility (v1 Default)")
    
    def check(self, context: Dict[str, Any]) -> ComplianceResult:
        """Check backward compatibility."""
        output = context.get("output", {})
        version = output.get("envelope_version", 1)
        
        if version == 1:
            level = ComplianceLevel.COMPLIANT
            message = "v1 is default envelope version"
        else:
            level = ComplianceLevel.DEGRADED
            message = f"envelope_version is {version}, expected 1 as default"
        
        return ComplianceResult(
            check_id="check_compat_001",
            policy_name=self.name,
            level=level,
            message=message,
            details={
                "expected_default": 1,
                "actual_version": version,
            },
        )


class ComplianceAuditor:
    """Auditor for checking policy compliance.
    
    Maintains registry of policies and checks against them.
    """
    
    def __init__(self):
        """Initialize compliance auditor."""
        self.policies: Dict[str, CompliancePolicy] = {}
        self.results: List[ComplianceResult] = []
        
        # Register default policies
        self._register_defaults()
    
    def _register_defaults(self) -> None:
        """Register default policies."""
        for policy in [
            VersioningPolicy(),
            NatosEnvelopePolicy(),
            BackwardCompatibilityPolicy(),
        ]:
            self.register_policy(policy)
    
    def register_policy(self, policy: CompliancePolicy) -> None:
        """Register a compliance policy.
        
        Args:
            policy: CompliancePolicy instance
        """
        self.policies[policy.policy_id] = policy
    
    def audit(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """Run compliance audit.
        
        Args:
            context: Execution context to check
            
        Returns:
            Audit report dict
        """
        self.results = []
        
        for policy in self.policies.values():
            try:
                result = policy.check(context)
                self.results.append(result)
            except Exception as e:
                # Log error but continue
                result = ComplianceResult(
                    check_id=f"check_error_{policy.policy_id}",
                    policy_name=policy.name,
                    level=ComplianceLevel.VIOLATION,
                    message=f"Policy check failed: {str(e)}",
                    details={"error": str(e)},
                )
                self.results.append(result)
        
        # Aggregate results
        levels = [r.level for r in self.results]
        
        if all(l == ComplianceLevel.COMPLIANT for l in levels):
            overall = ComplianceLevel.COMPLIANT
        elif ComplianceLevel.VIOLATION in levels:
            overall = ComplianceLevel.VIOLATION
        else:
            overall = ComplianceLevel.DEGRADED
        
        compliant_count = sum(1 for l in levels if l == ComplianceLevel.COMPLIANT)
        degraded_count = sum(1 for l in levels if l == ComplianceLevel.DEGRADED)
        violation_count = sum(1 for l in levels if l == ComplianceLevel.VIOLATION)
        
        return {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "overall_level": overall.value,
            "summary": {
                "total_checks": len(self.results),
                "compliant": compliant_count,
                "degraded": degraded_count,
                "violations": violation_count,
            },
            "results": [r.to_dict() for r in self.results],
        }


# ============================================================================
# DRIFT DETECTION
# ============================================================================

class DriftDetector:
    """Detector for policy and behavior drift.
    
    Compares current execution against baseline.
    """
    
    def __init__(self):
        """Initialize drift detector."""
        self.baselines: Dict[str, Dict[str, Any]] = {}
    
    def set_baseline(self, baseline_id: str, baseline: Dict[str, Any]) -> None:
        """Set baseline for drift comparison.
        
        Args:
            baseline_id: Identifier for baseline
            baseline: Baseline state dict
        """
        self.baselines[baseline_id] = baseline
    
    def detect_drift(
        self,
        current: Dict[str, Any],
        baseline_id: str = "default",
    ) -> Dict[str, Any]:
        """Detect drift from baseline.
        
        Args:
            current: Current execution state
            baseline_id: Baseline to compare against
            
        Returns:
            Drift report dict
        """
        baseline = self.baselines.get(baseline_id)
        
        if not baseline:
            return {
                "status": "no_baseline",
                "message": f"No baseline found for ID: {baseline_id}",
                "drifts": [],
            }
        
        drifts = []
        
        # Check for removed fields
        baseline_keys = set(baseline.keys())
        current_keys = set(current.keys())
        removed_keys = baseline_keys - current_keys
        
        for key in removed_keys:
            drifts.append({
                "type": "removed_field",
                "field": key,
                "baseline_value": baseline[key],
                "current_value": None,
            })
        
        # Check for new fields
        added_keys = current_keys - baseline_keys
        for key in added_keys:
            drifts.append({
                "type": "added_field",
                "field": key,
                "baseline_value": None,
                "current_value": current[key],
            })
        
        # Check for changed values
        for key in baseline_keys & current_keys:
            baseline_val = baseline[key]
            current_val = current[key]
            
            if isinstance(baseline_val, (dict, list)):
                # Deep comparison for complex types
                if json.dumps(baseline_val, sort_keys=True, default=str) != \
                   json.dumps(current_val, sort_keys=True, default=str):
                    drifts.append({
                        "type": "value_changed",
                        "field": key,
                        "baseline_value": baseline_val,
                        "current_value": current_val,
                    })
            else:
                # Simple comparison
                if baseline_val != current_val:
                    drifts.append({
                        "type": "value_changed",
                        "field": key,
                        "baseline_value": baseline_val,
                        "current_value": current_val,
                    })
        
        # Determine severity
        if not drifts:
            severity = "none"
        elif len(drifts) <= 2:
            severity = "low"
        elif len(drifts) <= 5:
            severity = "medium"
        else:
            severity = "high"
        
        return {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "baseline_id": baseline_id,
            "severity": severity,
            "drift_count": len(drifts),
            "drifts": drifts,
        }


# ============================================================================
# SLO MONITORING
# ============================================================================

class SLOMetric(str, Enum):
    """SLO metrics."""
    EXECUTION_LATENCY = "execution_latency"
    ERROR_RATE = "error_rate"
    AVAILABILITY = "availability"
    DETERMINISM = "determinism"
    ENVELOPE_COMPLIANCE = "envelope_compliance"


@dataclass
class SLOTarget:
    """SLO target for a metric."""
    metric: SLOMetric
    threshold: float  # Percentage or value depending on metric
    window_seconds: int = 300
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dict."""
        return {
            "metric": self.metric.value,
            "threshold": self.threshold,
            "window_seconds": self.window_seconds,
        }


class SLOMonitor:
    """Monitor for SLO compliance.
    
    Tracks metrics and determines if SLOs are being met.
    """
    
    def __init__(self):
        """Initialize SLO monitor."""
        self.targets: Dict[str, SLOTarget] = {}
        self.measurements: Dict[str, List[float]] = {}
        
        # Set default SLO targets
        self._set_defaults()
    
    def _set_defaults(self) -> None:
        """Set default SLO targets."""
        self.set_target(SLOTarget(
            metric=SLOMetric.EXECUTION_LATENCY,
            threshold=5.0,  # 5 seconds
        ))
        self.set_target(SLOTarget(
            metric=SLOMetric.ERROR_RATE,
            threshold=0.1,  # 0.1%
        ))
        self.set_target(SLOTarget(
            metric=SLOMetric.AVAILABILITY,
            threshold=99.9,  # 99.9%
        ))
        self.set_target(SLOTarget(
            metric=SLOMetric.DETERMINISM,
            threshold=100.0,  # 100%
        ))
        self.set_target(SLOTarget(
            metric=SLOMetric.ENVELOPE_COMPLIANCE,
            threshold=100.0,  # 100%
        ))
    
    def set_target(self, target: SLOTarget) -> None:
        """Set SLO target.
        
        Args:
            target: SLOTarget instance
        """
        self.targets[target.metric.value] = target
    
    def record_measurement(self, metric: SLOMetric, value: float) -> None:
        """Record a measurement.
        
        Args:
            metric: SLOMetric
            value: Measurement value
        """
        key = metric.value
        if key not in self.measurements:
            self.measurements[key] = []
        
        self.measurements[key].append(value)
    
    def check_slo(self, metric: SLOMetric) -> Dict[str, Any]:
        """Check if SLO is being met.
        
        Args:
            metric: SLOMetric to check
            
        Returns:
            SLO check result dict
        """
        target = self.targets.get(metric.value)
        measurements = self.measurements.get(metric.value, [])
        
        if not target:
            return {
                "metric": metric.value,
                "status": "no_target",
                "message": f"No SLO target for metric: {metric.value}",
            }
        
        if not measurements:
            return {
                "metric": metric.value,
                "status": "no_data",
                "message": "No measurements recorded",
            }
        
        # Calculate current value
        if metric == SLOMetric.EXECUTION_LATENCY:
            # Average latency
            current = sum(measurements) / len(measurements)
        elif metric in [SLOMetric.ERROR_RATE, SLOMetric.ENVELOPE_COMPLIANCE]:
            # Percentage (average)
            current = sum(measurements) / len(measurements)
        else:
            # Just average
            current = sum(measurements) / len(measurements)
        
        # Check against target
        if metric in [SLOMetric.ERROR_RATE]:
            # Lower is better
            met = current <= target.threshold
        else:
            # Higher is better
            met = current >= target.threshold
        
        return {
            "metric": metric.value,
            "target": target.to_dict(),
            "current_value": current,
            "met": met,
            "status": "met" if met else "violated",
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }
    
    def check_all_slos(self) -> Dict[str, Any]:
        """Check all SLOs.
        
        Returns:
            Comprehensive SLO report
        """
        checks = []
        violations = []
        
        for metric in SLOMetric:
            check = self.check_slo(metric)
            checks.append(check)
            
            if check.get("status") == "violated":
                violations.append(metric.value)
        
        return {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "total_slos": len(self.targets),
            "checks": checks,
            "violations": violations,
            "overall_status": "met" if not violations else "violated",
        }


# ============================================================================
# GOVERNANCE INSPECTOR (UNIFIED)
# ============================================================================

class GovernanceInspector:
    """Unified inspector for compliance, drift, and SLO.
    
    Provides consolidated governance checks.
    """
    
    def __init__(self):
        """Initialize governance inspector."""
        self.auditor = ComplianceAuditor()
        self.drift_detector = DriftDetector()
        self.slo_monitor = SLOMonitor()
    
    def inspect(
        self,
        context: Dict[str, Any],
        include_compliance: bool = True,
        include_drift: bool = True,
        include_slo: bool = True,
    ) -> Dict[str, Any]:
        """Run comprehensive governance inspection.
        
        Args:
            context: Execution context
            include_compliance: Include compliance check
            include_drift: Include drift detection
            include_slo: Include SLO check
            
        Returns:
            Comprehensive governance report
        """
        report = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "inspection_type": "comprehensive_governance",
        }
        
        if include_compliance:
            report["compliance"] = self.auditor.audit(context)
        
        if include_drift:
            report["drift"] = self.drift_detector.detect_drift(context)
        
        if include_slo:
            report["slo"] = self.slo_monitor.check_all_slos()
        
        return report


# Global instance
_inspector = None


def get_governance_inspector() -> GovernanceInspector:
    """Get global governance inspector singleton.
    
    Returns:
        GovernanceInspector instance
    """
    global _inspector
    
    if _inspector is None:
        _inspector = GovernanceInspector()
    
    return _inspector
