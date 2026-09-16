"""Phase 8B.4 Governance Versioning Integration.

Adds version-aware governance enforcement to the governance layer, enabling:
- Version-aware drift detection
- Version-aware SLO enforcement
- Version-aware compliance reporting
- Version-aware dashboard metrics
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any
from datetime import datetime, timezone


# ============================================================================
# VERSION-AWARE DRIFT DETECTION
# ============================================================================

@dataclass
class VersionDriftReport:
    """Report of version-related drift."""
    
    execution_id: str
    timestamp: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    envelope_version: int = 1
    expected_version: Optional[int] = None
    namespace: str = ""
    deprecation_status: str = "compliant"  # compliant, deprecated, error
    version_mismatches: List[str] = field(default_factory=list)
    namespace_mismatches: List[str] = field(default_factory=list)
    abyss_ref_issues: List[str] = field(default_factory=list)
    severity: str = "info"  # info, warning, error
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dict."""
        return {
            "execution_id": self.execution_id,
            "timestamp": self.timestamp,
            "envelope_version": self.envelope_version,
            "expected_version": self.expected_version,
            "namespace": self.namespace,
            "deprecation_status": self.deprecation_status,
            "version_mismatches": self.version_mismatches,
            "namespace_mismatches": self.namespace_mismatches,
            "abyss_ref_issues": self.abyss_ref_issues,
            "severity": self.severity,
        }


def detect_drift_for_version(
    envelope_version: int,
    expected_version: Optional[int] = None,
    namespace: str = "system",
) -> VersionDriftReport:
    """Detect version-related drift.
    
    Args:
        envelope_version: Actual envelope version
        expected_version: Expected version (or None if no expectation)
        namespace: Abyss namespace
        
    Returns:
        VersionDriftReport with findings
    """
    report = VersionDriftReport(
        execution_id="drift_check",
        envelope_version=envelope_version,
        expected_version=expected_version,
        namespace=namespace,
    )
    
    # Check for version mismatch
    if expected_version is not None:
        if envelope_version != expected_version:
            report.version_mismatches.append(
                f"Version mismatch: expected {expected_version}, got {envelope_version}"
            )
            report.severity = "warning"
    
    # Check for deprecated versions or invalid versions
    if envelope_version == 1:
        report.deprecation_status = "compliant"
    elif envelope_version == 2:
        report.deprecation_status = "compliant"
    else:
        report.deprecation_status = "error"
        report.severity = "error"
        report.version_mismatches.append(f"Unsupported version: {envelope_version}")
    
    # Check for namespace issues
    if envelope_version >= 2 and not namespace:
        report.namespace_mismatches.append("v2 envelope requires namespace")
        report.severity = "error"
    
    return report


# ============================================================================
# VERSION-AWARE SLO ENFORCEMENT
# ============================================================================

@dataclass
class VersionSLOCheck:
    """SLO check result for versioned execution."""
    
    execution_id: str
    envelope_version: int = 1
    namespace: str = ""
    slo_rules_checked: List[str] = field(default_factory=list)
    slo_violations: List[str] = field(default_factory=list)
    slo_compliant: bool = True
    version_slo_compliant: bool = True
    timestamp: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dict."""
        return {
            "execution_id": self.execution_id,
            "envelope_version": self.envelope_version,
            "namespace": self.namespace,
            "slo_rules_checked": self.slo_rules_checked,
            "slo_violations": self.slo_violations,
            "slo_compliant": self.slo_compliant,
            "version_slo_compliant": self.version_slo_compliant,
            "timestamp": self.timestamp,
        }


def check_slo_for_version(
    envelope_version: int,
    namespace: str = "system",
    response_time_ms: Optional[float] = None,
) -> VersionSLOCheck:
    """Check SLO compliance for versioned execution.
    
    Args:
        envelope_version: Envelope version
        namespace: Abyss namespace
        response_time_ms: Response time in milliseconds
        
    Returns:
        VersionSLOCheck with compliance results
    """
    check = VersionSLOCheck(
        execution_id="slo_check",
        envelope_version=envelope_version,
        namespace=namespace,
    )
    
    # SLO rule 1: Version consistency
    check.slo_rules_checked.append("version_consistency")
    if envelope_version < 1 or envelope_version > 2:
        check.slo_violations.append(f"Unsupported version: {envelope_version}")
        check.version_slo_compliant = False
    
    # SLO rule 2: Namespace validation (v2+)
    check.slo_rules_checked.append("namespace_validation")
    if envelope_version >= 2 and not namespace:
        check.slo_violations.append("v2 envelope requires namespace")
        check.version_slo_compliant = False
    
    # SLO rule 3: Response time (if provided)
    if response_time_ms is not None:
        check.slo_rules_checked.append("response_time")
        if response_time_ms > 5000:  # 5 second SLO
            check.slo_violations.append(f"Response time exceeded: {response_time_ms}ms > 5000ms")
            check.slo_compliant = False
    
    # Overall compliance
    check.slo_compliant = (
        check.version_slo_compliant and
        len(check.slo_violations) == 0
    )
    
    return check


# ============================================================================
# VERSION-AWARE COMPLIANCE REPORTING
# ============================================================================

@dataclass
class VersionComplianceReport:
    """Compliance report with version tracking."""
    
    report_id: str
    timestamp: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    v1_execution_count: int = 0
    v2_execution_count: int = 0
    total_executions: int = 0
    v1_percentage: float = 0.0
    v2_percentage: float = 0.0
    migration_progress: float = 0.0  # 0-100%
    namespace_coverage: Dict[str, int] = field(default_factory=dict)
    version_compliance_status: str = "compliant"  # compliant, warning, error
    deprecation_warnings: List[str] = field(default_factory=list)
    migration_recommendations: List[str] = field(default_factory=list)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dict."""
        return {
            "report_id": self.report_id,
            "timestamp": self.timestamp,
            "v1_execution_count": self.v1_execution_count,
            "v2_execution_count": self.v2_execution_count,
            "total_executions": self.total_executions,
            "v1_percentage": self.v1_percentage,
            "v2_percentage": self.v2_percentage,
            "migration_progress": self.migration_progress,
            "namespace_coverage": self.namespace_coverage,
            "version_compliance_status": self.version_compliance_status,
            "deprecation_warnings": self.deprecation_warnings,
            "migration_recommendations": self.migration_recommendations,
        }


def report_version_compliance(
    v1_count: int = 0,
    v2_count: int = 0,
    namespace_usage: Optional[Dict[str, int]] = None,
) -> VersionComplianceReport:
    """Generate version compliance report.
    
    Args:
        v1_count: Number of v1 executions
        v2_count: Number of v2 executions
        namespace_usage: Dict of namespace -> usage count
        
    Returns:
        VersionComplianceReport
    """
    report = VersionComplianceReport(
        report_id="compliance_report",
        v1_execution_count=v1_count,
        v2_execution_count=v2_count,
        namespace_coverage=namespace_usage or {},
    )
    
    # Calculate totals
    report.total_executions = v1_count + v2_count
    
    if report.total_executions > 0:
        report.v1_percentage = (v1_count / report.total_executions) * 100
        report.v2_percentage = (v2_count / report.total_executions) * 100
        report.migration_progress = report.v2_percentage
    
    # Determine compliance status
    if report.v2_percentage >= 50:
        report.version_compliance_status = "compliant"
    else:
        report.version_compliance_status = "error"
        report.deprecation_warnings.append("Less than 50% v2 adoption")
    
    # Add recommendations
    if report.v2_percentage < 100:
        report.migration_recommendations.append(
            f"Migrate remaining {v1_count} v1 envelopes to v2"
        )
    
    if not namespace_usage or len(namespace_usage) < 3:
        report.migration_recommendations.append(
            "Consider adopting more specific namespaces for better tracking"
        )
    
    return report


# ============================================================================
# VERSION-AWARE DASHBOARD METRICS
# ============================================================================

@dataclass
class VersionMetrics:
    """Version-related metrics for dashboard."""
    
    timestamp: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    
    # Distribution metrics
    v1_count: int = 0
    v2_count: int = 0
    total_count: int = 0
    v1_percentage: float = 0.0
    v2_percentage: float = 0.0
    
    # Namespace metrics
    namespaces_in_use: List[str] = field(default_factory=list)
    namespace_count: int = 0
    
    # Migration metrics
    migration_velocity: float = 0.0  # executions/hour to v2
    migration_eta_days: Optional[float] = None
    
    # Compliance metrics
    compliant_count: int = 0
    non_compliant_count: int = 0
    compliance_percentage: float = 0.0
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dict."""
        return {
            "timestamp": self.timestamp,
            "v1_count": self.v1_count,
            "v2_count": self.v2_count,
            "total_count": self.total_count,
            "v1_percentage": self.v1_percentage,
            "v2_percentage": self.v2_percentage,
            "namespaces_in_use": self.namespaces_in_use,
            "namespace_count": self.namespace_count,
            "migration_velocity": self.migration_velocity,
            "migration_eta_days": self.migration_eta_days,
            "compliant_count": self.compliant_count,
            "non_compliant_count": self.non_compliant_count,
            "compliance_percentage": self.compliance_percentage,
        }


def compute_version_metrics(
    v1_count: int,
    v2_count: int,
    namespaces: Optional[List[str]] = None,
    compliant_count: int = 0,
) -> VersionMetrics:
    """Compute version metrics for dashboard display.
    
    Args:
        v1_count: Count of v1 executions
        v2_count: Count of v2 executions
        namespaces: List of namespaces in use
        compliant_count: Count of compliant executions
        
    Returns:
        VersionMetrics with computed values
    """
    metrics = VersionMetrics(
        v1_count=v1_count,
        v2_count=v2_count,
        total_count=v1_count + v2_count,
        namespaces_in_use=namespaces or [],
        namespace_count=len(namespaces) if namespaces else 0,
    )
    
    # Calculate percentages
    if metrics.total_count > 0:
        metrics.v1_percentage = (v1_count / metrics.total_count) * 100
        metrics.v2_percentage = (v2_count / metrics.total_count) * 100
        metrics.compliance_percentage = (
            (compliant_count / metrics.total_count) * 100
        )
    
    metrics.compliant_count = compliant_count
    metrics.non_compliant_count = metrics.total_count - compliant_count
    
    # Estimate migration ETA (simple linear extrapolation)
    if metrics.v2_percentage < 100 and v2_count > 0:
        remaining = v1_count
        if remaining > 0:
            # Assume 10% migration per day (this is configurable)
            migration_rate = metrics.v2_percentage / 100.0
            if migration_rate > 0:
                days_to_100 = (1.0 - migration_rate) / (migration_rate / 10.0)
                metrics.migration_eta_days = max(0.0, days_to_100)
    
    return metrics


__all__ = [
    "VersionDriftReport",
    "detect_drift_for_version",
    "VersionSLOCheck",
    "check_slo_for_version",
    "VersionComplianceReport",
    "report_version_compliance",
    "VersionMetrics",
    "compute_version_metrics",
]
