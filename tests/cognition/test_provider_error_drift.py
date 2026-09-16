"""
Tests for Provider Error Drift Detection

Tests error rate monitoring, drift detection, and provider stability analysis.
"""

import pytest
from datetime import datetime
from cognition.provider.error_drift import (
    ErrorRateSnapshot, DriftIndicator, DriftReport, ErrorRateMonitor,
    ProviderDriftDetector, ProviderDriftHistory, ProviderDriftValidator
)
from cognition.provider.error_envelope import (
    create_transient_error, create_permanent_error, create_safety_error,
    ProviderErrorStatus
)


class TestErrorRateSnapshot:
    """Test error rate snapshot calculation."""
    
    def test_snapshot_creation(self):
        """Create error rate snapshot."""
        snapshot = ErrorRateSnapshot(
            timestamp="2026-07-13T00:00:00Z",
            provider_name="openai",
            total_errors=100,
            transient_errors=50,
            permanent_errors=30,
            safety_errors=20,
            unique_error_codes=5
        )
        
        assert snapshot.total_errors == 100
        assert snapshot.transient_errors == 50
    
    def test_transient_error_rate(self):
        """Calculate transient error rate."""
        snapshot = ErrorRateSnapshot(
            timestamp="2026-07-13T00:00:00Z",
            provider_name="openai",
            total_errors=100,
            transient_errors=50
        )
        
        assert snapshot.transient_rate == 0.5
    
    def test_permanent_error_rate(self):
        """Calculate permanent error rate."""
        snapshot = ErrorRateSnapshot(
            timestamp="2026-07-13T00:00:00Z",
            provider_name="openai",
            total_errors=100,
            permanent_errors=30
        )
        
        assert snapshot.permanent_rate == 0.3
    
    def test_safety_error_rate(self):
        """Calculate safety error rate."""
        snapshot = ErrorRateSnapshot(
            timestamp="2026-07-13T00:00:00Z",
            provider_name="openai",
            total_errors=100,
            safety_errors=20
        )
        
        assert snapshot.safety_rate == 0.2
    
    def test_zero_errors_rate_is_zero(self):
        """Rate is zero when no errors."""
        snapshot = ErrorRateSnapshot(
            timestamp="2026-07-13T00:00:00Z",
            provider_name="openai",
            total_errors=0
        )
        
        assert snapshot.transient_rate == 0.0
        assert snapshot.permanent_rate == 0.0


class TestDriftIndicator:
    """Test drift indicator."""
    
    def test_create_drift_indicator(self):
        """Create drift indicator."""
        indicator = DriftIndicator(
            drift_type="rate_increase",
            confidence=0.95,
            details="Error rate increased by 50%",
            severity="high"
        )
        
        assert indicator.drift_type == "rate_increase"
        assert indicator.confidence == 0.95
        assert indicator.severity == "high"


class TestErrorRateMonitor:
    """Test error rate monitoring."""
    
    def test_monitor_creation(self):
        """Create error rate monitor."""
        monitor = ErrorRateMonitor("openai")
        
        assert monitor.provider_name == "openai"
        assert len(monitor.error_history) == 0
    
    def test_add_error_to_monitor(self):
        """Add error to monitor."""
        monitor = ErrorRateMonitor("openai")
        
        error = create_transient_error(
            provider_name="openai",
            provider_error_code="timeout",
            provider_error_message="Timeout"
        )
        
        monitor.add_error(error)
        
        assert len(monitor.error_history) == 1
        assert monitor.error_code_counts["PEC_TRANSIENT_001"] == 1
    
    def test_monitor_window_size_respected(self):
        """Monitor respects window size limit."""
        monitor = ErrorRateMonitor("openai", window_size=3)
        
        for i in range(5):
            error = create_transient_error(
                provider_name="openai",
                provider_error_code="timeout",
                provider_error_message="Timeout"
            )
            monitor.add_error(error)
        
        assert len(monitor.error_history) == 3
    
    def test_get_current_snapshot(self):
        """Get current error rate snapshot."""
        monitor = ErrorRateMonitor("openai")
        
        # Add different error types
        for _ in range(5):
            monitor.add_error(create_transient_error(
                provider_name="openai",
                provider_error_code="timeout",
                provider_error_message="Timeout"
            ))
        
        for _ in range(3):
            monitor.add_error(create_permanent_error(
                provider_name="openai",
                provider_error_code="auth",
                provider_error_message="Auth failed"
            ))
        
        snapshot = monitor.get_current_snapshot()
        
        assert snapshot.total_errors == 8
        assert snapshot.transient_errors == 5
        assert snapshot.permanent_errors == 3
    
    def test_record_snapshot(self):
        """Record snapshot to history."""
        monitor = ErrorRateMonitor("openai")
        
        for _ in range(3):
            monitor.add_error(create_transient_error(
                provider_name="openai",
                provider_error_code="timeout",
                provider_error_message="Timeout"
            ))
        
        snapshot = monitor.record_snapshot()
        
        assert len(monitor.snapshots) == 1
        assert monitor.snapshots[0] == snapshot


class TestProviderDriftDetector:
    """Test provider drift detection."""
    
    def test_detector_creation(self):
        """Create drift detector."""
        detector = ProviderDriftDetector("openai")
        
        assert detector.provider_name == "openai"
        assert detector.baseline_snapshot is None
    
    def test_set_baseline(self):
        """Set baseline snapshot."""
        detector = ProviderDriftDetector("openai")
        
        baseline = ErrorRateSnapshot(
            timestamp="2026-07-13T00:00:00Z",
            provider_name="openai",
            total_errors=100,
            transient_errors=50
        )
        
        detector.set_baseline(baseline)
        
        assert detector.baseline_snapshot == baseline
    
    def test_detect_no_drift_with_no_baseline(self):
        """Detect no drift when baseline not set."""
        detector = ProviderDriftDetector("openai")
        
        current = ErrorRateSnapshot(
            timestamp="2026-07-13T01:00:00Z",
            provider_name="openai",
            total_errors=100
        )
        
        report = detector.detect_drift(current)
        
        assert report.is_drifting is False
        assert len(report.drift_indicators) == 0
    
    def test_detect_error_rate_increase(self):
        """Detect error rate increase."""
        detector = ProviderDriftDetector("openai")
        
        baseline = ErrorRateSnapshot(
            timestamp="2026-07-13T00:00:00Z",
            provider_name="openai",
            total_errors=100,
            transient_errors=50
        )
        detector.set_baseline(baseline)
        
        # 50% increase
        current = ErrorRateSnapshot(
            timestamp="2026-07-13T01:00:00Z",
            provider_name="openai",
            total_errors=150,
            transient_errors=75
        )
        
        report = detector.detect_drift(current)
        
        assert report.is_drifting is True
        assert any(ind.drift_type == "rate_increase" for ind in report.drift_indicators)
    
    def test_detect_pattern_shift(self):
        """Detect shift in error distribution."""
        detector = ProviderDriftDetector("openai")
        
        baseline = ErrorRateSnapshot(
            timestamp="2026-07-13T00:00:00Z",
            provider_name="openai",
            total_errors=100,
            transient_errors=70,  # 70%
            permanent_errors=20,  # 20%
            safety_errors=10      # 10%
        )
        detector.set_baseline(baseline)
        
        # Shift to more safety errors
        current = ErrorRateSnapshot(
            timestamp="2026-07-13T01:00:00Z",
            provider_name="openai",
            total_errors=100,
            transient_errors=40,  # 40% (shifted down)
            permanent_errors=20,  # 20%
            safety_errors=40      # 40% (shifted up)
        )
        
        report = detector.detect_drift(current)
        
        assert report.is_drifting is True
        assert any(ind.drift_type == "pattern_shift" for ind in report.drift_indicators)
    
    def test_no_drift_small_variation(self):
        """No drift detected for small variations."""
        detector = ProviderDriftDetector("openai")
        
        baseline = ErrorRateSnapshot(
            timestamp="2026-07-13T00:00:00Z",
            provider_name="openai",
            total_errors=100,
            transient_errors=50
        )
        detector.set_baseline(baseline)
        
        # Small variation (5%)
        current = ErrorRateSnapshot(
            timestamp="2026-07-13T01:00:00Z",
            provider_name="openai",
            total_errors=105,
            transient_errors=52
        )
        
        report = detector.detect_drift(current)
        
        assert report.is_drifting is False


class TestDriftReport:
    """Test drift report."""
    
    def test_report_creation(self):
        """Create drift report."""
        report = DriftReport(
            provider_name="openai",
            timestamp="2026-07-13T00:00:00Z",
            is_drifting=True
        )
        
        assert report.provider_name == "openai"
        assert report.is_drifting is True
    
    def test_report_to_dict(self):
        """Serialize report to dict."""
        indicator = DriftIndicator(
            drift_type="rate_increase",
            confidence=0.95,
            details="Rate up 50%",
            severity="high"
        )
        
        report = DriftReport(
            provider_name="openai",
            timestamp="2026-07-13T00:00:00Z",
            is_drifting=True,
            drift_indicators=[indicator],
            recommendation="Check provider status"
        )
        
        result = report.to_dict()
        
        assert result["provider_name"] == "openai"
        assert result["is_drifting"] is True
        assert len(result["drift_indicators"]) == 1


class TestProviderDriftHistory:
    """Test drift history tracking."""
    
    def test_drift_history_creation(self):
        """Create drift history."""
        history = ProviderDriftHistory("openai")
        
        assert history.provider_name == "openai"
        assert len(history.drift_reports) == 0
    
    def test_add_report_to_history(self):
        """Add drift report to history."""
        history = ProviderDriftHistory("openai")
        
        report = DriftReport(
            provider_name="openai",
            timestamp="2026-07-13T00:00:00Z",
            is_drifting=True
        )
        
        history.add_report(report)
        
        assert len(history.drift_reports) == 1
    
    def test_get_drift_count(self):
        """Count drifts in time window."""
        history = ProviderDriftHistory("openai")
        
        # Add recent drift
        report1 = DriftReport(
            provider_name="openai",
            timestamp=datetime.utcnow().isoformat() + "Z",
            is_drifting=True
        )
        history.add_report(report1)
        
        # Add non-drift
        report2 = DriftReport(
            provider_name="openai",
            timestamp=datetime.utcnow().isoformat() + "Z",
            is_drifting=False
        )
        history.add_report(report2)
        
        drift_count = history.get_drift_count(hours=24)
        
        assert drift_count == 1
    
    def test_is_currently_drifting(self):
        """Check current drift status."""
        history = ProviderDriftHistory("openai")
        
        report = DriftReport(
            provider_name="openai",
            timestamp="2026-07-13T00:00:00Z",
            is_drifting=True
        )
        
        history.add_report(report)
        
        assert history.is_currently_drifting() is True
    
    def test_get_drift_severity_trend_stable(self):
        """Get drift severity trend."""
        history = ProviderDriftHistory("openai")
        
        # Add stable reports
        for _ in range(5):
            report = DriftReport(
                provider_name="openai",
                timestamp="2026-07-13T00:00:00Z",
                is_drifting=False
            )
            history.add_report(report)
        
        trend = history.get_drift_severity_trend(num_reports=5)
        
        assert trend == "stable"
    
    def test_get_drift_severity_trend_degrading(self):
        """Get degrading drift trend."""
        history = ProviderDriftHistory("openai")
        
        # Add critical drift reports
        for _ in range(3):
            indicator = DriftIndicator(
                drift_type="rate_increase",
                confidence=0.95,
                details="Critical",
                severity="critical"
            )
            
            report = DriftReport(
                provider_name="openai",
                timestamp="2026-07-13T00:00:00Z",
                is_drifting=True,
                drift_indicators=[indicator]
            )
            history.add_report(report)
        
        trend = history.get_drift_severity_trend(num_reports=3)
        
        assert trend == "degrading"


class TestProviderDriftValidator:
    """Test drift report validation."""
    
    def test_validate_valid_report(self):
        """Validate correct drift report."""
        report = DriftReport(
            provider_name="openai",
            timestamp="2026-07-13T00:00:00Z",
            is_drifting=False
        )
        
        validator = ProviderDriftValidator()
        is_valid, error_msg = validator.validate_drift_report(report)
        
        assert is_valid is True
        assert error_msg is None
    
    def test_validate_requires_provider_name(self):
        """Validator requires provider name."""
        report = DriftReport(
            provider_name="",
            timestamp="2026-07-13T00:00:00Z",
            is_drifting=False
        )
        
        validator = ProviderDriftValidator()
        is_valid, error_msg = validator.validate_drift_report(report)
        
        assert is_valid is False
        assert "Provider name" in error_msg or "provider_name" in error_msg
    
    def test_validate_detects_invalid_confidence(self):
        """Validator detects invalid confidence."""
        indicator = DriftIndicator(
            drift_type="rate_increase",
            confidence=1.5,  # Invalid
            details="Test",
            severity="high"
        )
        
        report = DriftReport(
            provider_name="openai",
            timestamp="2026-07-13T00:00:00Z",
            is_drifting=True,
            drift_indicators=[indicator]
        )
        
        validator = ProviderDriftValidator()
        is_valid, error_msg = validator.validate_drift_report(report)
        
        assert is_valid is False
        assert "confidence" in error_msg
    
    def test_validate_detects_invalid_severity(self):
        """Validator detects invalid severity level."""
        indicator = DriftIndicator(
            drift_type="rate_increase",
            confidence=0.9,
            details="Test",
            severity="invalid_level"
        )
        
        report = DriftReport(
            provider_name="openai",
            timestamp="2026-07-13T00:00:00Z",
            is_drifting=True,
            drift_indicators=[indicator]
        )
        
        validator = ProviderDriftValidator()
        is_valid, error_msg = validator.validate_drift_report(report)
        
        assert is_valid is False
        assert "severity" in error_msg
