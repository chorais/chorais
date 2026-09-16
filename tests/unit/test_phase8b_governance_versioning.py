"""Phase 8B.4 Governance Versioning Tests.

Comprehensive test suite for governance versioning integration covering:
- Version-aware drift detection
- Version-aware SLO enforcement
- Version compliance reporting
- Dashboard metrics
"""

import pytest
from datetime import datetime, timezone

from chorais.governance.versioning import (
    VersionDriftReport,
    detect_drift_for_version,
    VersionSLOCheck,
    check_slo_for_version,
    VersionComplianceReport,
    report_version_compliance,
    VersionMetrics,
    compute_version_metrics,
)


# ============================================================================
# TEST: VERSION DRIFT DETECTION
# ============================================================================

class TestVersionDriftDetection:
    """Test version-aware drift detection."""

    def test_detect_drift_v1_compliant(self):
        """Detect drift: v1 is compliant."""
        report = detect_drift_for_version(
            envelope_version=1,
            namespace="system"
        )
        
        assert report.envelope_version == 1
        assert report.deprecation_status == "compliant"
        assert len(report.version_mismatches) == 0

    def test_detect_drift_v2_compliant(self):
        """Detect drift: v2 is compliant."""
        report = detect_drift_for_version(
            envelope_version=2,
            namespace="user/alice"
        )
        
        assert report.envelope_version == 2
        assert report.deprecation_status == "compliant"

    def test_detect_drift_version_mismatch(self):
        """Detect drift: version mismatch."""
        report = detect_drift_for_version(
            envelope_version=2,
            expected_version=1,
            namespace="system"
        )
        
        assert len(report.version_mismatches) > 0
        assert report.severity == "warning"

    def test_detect_drift_missing_namespace_v2(self):
        """Detect drift: v2 without namespace."""
        report = detect_drift_for_version(
            envelope_version=2,
            namespace=""
        )
        
        assert len(report.namespace_mismatches) > 0
        assert report.severity == "error"

    def test_detect_drift_invalid_version(self):
        """Detect drift: invalid version."""
        report = detect_drift_for_version(
            envelope_version=99,
            namespace="system"
        )
        
        assert report.deprecation_status == "error"
        assert report.severity == "error"

    def test_drift_report_to_dict(self):
        """Convert drift report to dict."""
        report = detect_drift_for_version(envelope_version=1)
        result = report.to_dict()
        
        assert result["envelope_version"] == 1
        assert result["severity"] == "info"


# ============================================================================
# TEST: SLO ENFORCEMENT
# ============================================================================

class TestSLOEnforcement:
    """Test version-aware SLO enforcement."""

    def test_check_slo_v1_compliant(self):
        """SLO check: v1 compliant."""
        check = check_slo_for_version(
            envelope_version=1,
            namespace="system"
        )
        
        assert check.envelope_version == 1
        assert check.version_slo_compliant is True
        assert check.slo_compliant is True

    def test_check_slo_v2_compliant(self):
        """SLO check: v2 compliant."""
        check = check_slo_for_version(
            envelope_version=2,
            namespace="user/alice"
        )
        
        assert check.envelope_version == 2
        assert check.version_slo_compliant is True

    def test_check_slo_v2_missing_namespace(self):
        """SLO check: v2 missing namespace."""
        check = check_slo_for_version(
            envelope_version=2,
            namespace=""
        )
        
        assert check.version_slo_compliant is False
        assert len(check.slo_violations) > 0

    def test_check_slo_response_time_ok(self):
        """SLO check: response time within SLO."""
        check = check_slo_for_version(
            envelope_version=1,
            namespace="system",
            response_time_ms=2000  # Within 5s SLO
        )
        
        assert check.slo_compliant is True

    def test_check_slo_response_time_exceeded(self):
        """SLO check: response time exceeds SLO."""
        check = check_slo_for_version(
            envelope_version=1,
            namespace="system",
            response_time_ms=10000  # Exceeds 5s SLO
        )
        
        assert check.slo_compliant is False
        assert len(check.slo_violations) > 0

    def test_slo_check_to_dict(self):
        """Convert SLO check to dict."""
        check = check_slo_for_version(envelope_version=1)
        result = check.to_dict()
        
        assert result["envelope_version"] == 1
        assert result["slo_compliant"] is not None


# ============================================================================
# TEST: COMPLIANCE REPORTING
# ============================================================================

class TestComplianceReporting:
    """Test version compliance reporting."""

    def test_compliance_all_v1(self):
        """Compliance: all v1 executions."""
        report = report_version_compliance(v1_count=100, v2_count=0)
        
        assert report.total_executions == 100
        assert report.v1_percentage == 100.0
        assert report.v2_percentage == 0.0

    def test_compliance_all_v2(self):
        """Compliance: all v2 executions."""
        report = report_version_compliance(v1_count=0, v2_count=100)
        
        assert report.total_executions == 100
        assert report.v1_percentage == 0.0
        assert report.v2_percentage == 100.0

    def test_compliance_mixed(self):
        """Compliance: mixed v1/v2."""
        report = report_version_compliance(v1_count=30, v2_count=70)
        
        assert report.total_executions == 100
        assert report.v1_percentage == 30.0
        assert report.v2_percentage == 70.0
        assert report.migration_progress == 70.0

    def test_compliance_high_adoption(self):
        """Compliance: high v2 adoption (>80%)."""
        report = report_version_compliance(v1_count=10, v2_count=90)
        
        assert report.version_compliance_status == "compliant"

    def test_compliance_medium_adoption(self):
        """Compliance: medium v2 adoption (50-80%)."""
        report = report_version_compliance(v1_count=30, v2_count=70)
        
        assert report.version_compliance_status == "compliant"

    def test_compliance_low_adoption(self):
        """Compliance: low v2 adoption (<50%)."""
        report = report_version_compliance(v1_count=70, v2_count=30)
        
        assert report.version_compliance_status == "error"
        assert len(report.deprecation_warnings) > 0

    def test_compliance_with_namespaces(self):
        """Compliance: with namespace tracking."""
        namespaces = {"user": 50, "system": 30, "team-ml": 20}
        report = report_version_compliance(
            v1_count=50,
            v2_count=50,
            namespace_usage=namespaces
        )
        
        assert report.namespace_coverage == namespaces

    def test_compliance_to_dict(self):
        """Convert compliance report to dict."""
        report = report_version_compliance(v1_count=50, v2_count=50)
        result = report.to_dict()
        
        assert result["v1_execution_count"] == 50
        assert result["v2_execution_count"] == 50
        assert result["migration_progress"] == 50.0


# ============================================================================
# TEST: DASHBOARD METRICS
# ============================================================================

class TestDashboardMetrics:
    """Test version metrics for dashboard."""

    def test_compute_metrics_v1_only(self):
        """Compute metrics: v1 only."""
        metrics = compute_version_metrics(v1_count=100, v2_count=0)
        
        assert metrics.v1_count == 100
        assert metrics.v2_count == 0
        assert metrics.total_count == 100
        assert metrics.v1_percentage == 100.0
        assert metrics.v2_percentage == 0.0

    def test_compute_metrics_mixed(self):
        """Compute metrics: mixed versions."""
        metrics = compute_version_metrics(v1_count=40, v2_count=60)
        
        assert metrics.total_count == 100
        assert metrics.v1_percentage == 40.0
        assert metrics.v2_percentage == 60.0

    def test_compute_metrics_with_namespaces(self):
        """Compute metrics: with namespaces."""
        namespaces = ["user/alice", "user/bob", "system"]
        metrics = compute_version_metrics(
            v1_count=30,
            v2_count=70,
            namespaces=namespaces
        )
        
        assert metrics.namespace_count == 3
        assert "user/alice" in metrics.namespaces_in_use

    def test_compute_metrics_compliance(self):
        """Compute metrics: compliance percentage."""
        metrics = compute_version_metrics(
            v1_count=50,
            v2_count=50,
            compliant_count=90
        )
        
        assert metrics.compliant_count == 90
        assert metrics.non_compliant_count == 10
        assert metrics.compliance_percentage == 90.0

    def test_compute_metrics_migration_eta(self):
        """Compute metrics: migration ETA."""
        metrics = compute_version_metrics(v1_count=50, v2_count=50)
        
        # With 50% adoption, ETA should be computed
        assert metrics.migration_eta_days is not None or metrics.v2_percentage == 100.0

    def test_compute_metrics_to_dict(self):
        """Convert metrics to dict."""
        metrics = compute_version_metrics(v1_count=40, v2_count=60)
        result = metrics.to_dict()
        
        assert result["v1_count"] == 40
        assert result["v2_count"] == 60
        assert result["v1_percentage"] == 40.0


# ============================================================================
# TEST: DRIFT REPORT STRUCTURE
# ============================================================================

class TestDriftReportStructure:
    """Test drift report data structure."""

    def test_drift_report_fields(self):
        """Drift report has all required fields."""
        report = detect_drift_for_version(
            envelope_version=1,
            namespace="system"
        )
        
        assert hasattr(report, "execution_id")
        assert hasattr(report, "timestamp")
        assert hasattr(report, "envelope_version")
        assert hasattr(report, "deprecation_status")
        assert hasattr(report, "severity")

    def test_drift_report_timestamp(self):
        """Drift report includes timestamp."""
        report = detect_drift_for_version(envelope_version=1)
        
        assert report.timestamp is not None
        assert len(report.timestamp) > 0
        # Should be ISO format
        assert "T" in report.timestamp or "-" in report.timestamp


# ============================================================================
# TEST: INTEGRATION
# ============================================================================

class TestGovernanceVersioningIntegration:
    """Integration tests for governance versioning."""

    def test_drift_detection_workflow(self):
        """Full drift detection workflow."""
        # Detect drift
        report = detect_drift_for_version(
            envelope_version=1,
            namespace="user/alice"
        )
        
        assert report.envelope_version == 1
        
        # Convert to dict for reporting
        data = report.to_dict()
        assert data["envelope_version"] == 1

    def test_slo_enforcement_workflow(self):
        """Full SLO enforcement workflow."""
        # Check SLO
        check = check_slo_for_version(
            envelope_version=2,
            namespace="system",
            response_time_ms=3000
        )
        
        assert check.slo_compliant is True
        
        # Get compliance status
        compliance = report_version_compliance(v1_count=50, v2_count=50)
        assert compliance.total_executions == 100

    def test_compliance_and_metrics_workflow(self):
        """Full compliance and metrics workflow."""
        # Generate compliance report
        compliance = report_version_compliance(
            v1_count=40,
            v2_count=60,
            namespace_usage={"user": 60, "system": 40}
        )
        
        assert compliance.v2_percentage == 60.0
        
        # Generate metrics
        metrics = compute_version_metrics(
            v1_count=40,
            v2_count=60,
            namespaces=["user", "system"],
            compliant_count=90
        )
        
        assert metrics.v2_percentage == 60.0
        assert metrics.namespace_count == 2

    def test_full_governance_reporting(self):
        """Full governance reporting workflow."""
        # Detect drift
        drift = detect_drift_for_version(envelope_version=2)
        assert drift.deprecation_status == "compliant"
        
        # Check SLO
        slo = check_slo_for_version(envelope_version=2, namespace="system")
        assert slo.version_slo_compliant is True
        
        # Generate compliance report
        report = report_version_compliance(v1_count=30, v2_count=70)
        assert report.migration_progress == 70.0
        
        # Compute metrics
        metrics = compute_version_metrics(v1_count=30, v2_count=70)
        assert metrics.v2_percentage == 70.0

    def test_backward_compatibility_v1(self):
        """Backward compatibility: v1 governance checks."""
        # Drift
        drift = detect_drift_for_version(envelope_version=1, namespace="system")
        assert drift.deprecation_status == "compliant"
        
        # SLO
        slo = check_slo_for_version(envelope_version=1, namespace="system")
        assert slo.version_slo_compliant is True
        
        # Should work without namespace requirement
        assert slo.slo_compliant is True


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
