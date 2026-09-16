"""
Provider Error Drift Detection - Monitor and detect provider error pattern changes

Tracks provider error rates and detects shifts in error distribution that may
indicate provider degradation, configuration changes, or API drift.
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple
from datetime import datetime, timedelta
from collections import defaultdict
from .error_envelope import ProviderErrorEnvelope


@dataclass
class ErrorRateSnapshot:
    """Snapshot of error rates at a point in time."""
    timestamp: str  # ISO-8601
    provider_name: str
    total_errors: int = 0
    transient_errors: int = 0
    permanent_errors: int = 0
    safety_errors: int = 0
    unique_error_codes: int = 0
    
    @property
    def transient_rate(self) -> float:
        """Transient error rate (0.0-1.0)."""
        if self.total_errors == 0:
            return 0.0
        return self.transient_errors / self.total_errors
    
    @property
    def permanent_rate(self) -> float:
        """Permanent error rate (0.0-1.0)."""
        if self.total_errors == 0:
            return 0.0
        return self.permanent_errors / self.total_errors
    
    @property
    def safety_rate(self) -> float:
        """Safety error rate (0.0-1.0)."""
        if self.total_errors == 0:
            return 0.0
        return self.safety_errors / self.total_errors


@dataclass
class DriftIndicator:
    """Indicator of provider drift."""
    drift_type: str  # "rate_increase", "pattern_shift", "new_error_code", "stability_loss"
    confidence: float  # 0.0-1.0
    details: str
    severity: str  # "low", "medium", "high", "critical"


@dataclass
class DriftReport:
    """Report of detected provider drift."""
    provider_name: str
    timestamp: str  # ISO-8601
    is_drifting: bool
    drift_indicators: List[DriftIndicator] = field(default_factory=list)
    baseline_snapshot: Optional[ErrorRateSnapshot] = None
    current_snapshot: Optional[ErrorRateSnapshot] = None
    recommendation: Optional[str] = None
    
    def to_dict(self) -> Dict:
        """Serialize report to dictionary."""
        return {
            "provider_name": self.provider_name,
            "timestamp": self.timestamp,
            "is_drifting": self.is_drifting,
            "drift_indicators": [
                {
                    "type": ind.drift_type,
                    "confidence": ind.confidence,
                    "severity": ind.severity,
                    "details": ind.details,
                }
                for ind in self.drift_indicators
            ],
            "recommendation": self.recommendation,
        }


class ErrorRateMonitor:
    """Monitor error rates for a provider."""
    
    def __init__(self, provider_name: str, window_size: int = 100):
        """
        Initialize monitor.
        
        Args:
            provider_name: Name of provider
            window_size: Number of recent errors to track
        """
        self.provider_name = provider_name
        self.window_size = window_size
        self.error_history: List[ProviderErrorEnvelope] = []
        self.error_code_counts: Dict[str, int] = defaultdict(int)
        self.snapshots: List[ErrorRateSnapshot] = []
    
    def add_error(self, envelope: ProviderErrorEnvelope) -> None:
        """Add error to monitoring window."""
        self.error_history.append(envelope)
        self.error_code_counts[envelope.error_code] += 1
        
        # Maintain window size
        if len(self.error_history) > self.window_size:
            old_envelope = self.error_history.pop(0)
            self.error_code_counts[old_envelope.error_code] -= 1
            if self.error_code_counts[old_envelope.error_code] == 0:
                del self.error_code_counts[old_envelope.error_code]
    
    def get_current_snapshot(self) -> ErrorRateSnapshot:
        """Get current error rate snapshot."""
        transient_count = sum(
            1 for e in self.error_history
            if e.error_category.value == "transient"
        )
        permanent_count = sum(
            1 for e in self.error_history
            if e.error_category.value == "permanent"
        )
        safety_count = sum(
            1 for e in self.error_history
            if e.error_category.value == "safety_violation"
        )
        
        return ErrorRateSnapshot(
            timestamp=datetime.utcnow().isoformat() + "Z",
            provider_name=self.provider_name,
            total_errors=len(self.error_history),
            transient_errors=transient_count,
            permanent_errors=permanent_count,
            safety_errors=safety_count,
            unique_error_codes=len(self.error_code_counts)
        )
    
    def record_snapshot(self) -> ErrorRateSnapshot:
        """Record and return current snapshot."""
        snapshot = self.get_current_snapshot()
        self.snapshots.append(snapshot)
        return snapshot


class ProviderDriftDetector:
    """Detect provider drift from error patterns."""
    
    # Thresholds for drift detection
    ERROR_RATE_INCREASE_THRESHOLD = 0.3  # 30% increase triggers drift
    NEW_ERROR_CODE_CONFIDENCE = 0.8
    STABILITY_LOSS_THRESHOLD = 0.15  # 15% change in distribution
    
    def __init__(self, provider_name: str):
        """Initialize drift detector."""
        self.provider_name = provider_name
        self.baseline_snapshot: Optional[ErrorRateSnapshot] = None
        self.monitor = ErrorRateMonitor(provider_name)
    
    def set_baseline(self, snapshot: ErrorRateSnapshot) -> None:
        """Set baseline error distribution."""
        self.baseline_snapshot = snapshot
    
    def detect_drift(self, current_snapshot: ErrorRateSnapshot) -> DriftReport:
        """
        Detect drift from current snapshot.
        
        Args:
            current_snapshot: Current error rate snapshot
        
        Returns: DriftReport with indicators
        """
        report = DriftReport(
            provider_name=self.provider_name,
            timestamp=current_snapshot.timestamp,
            is_drifting=False,
            baseline_snapshot=self.baseline_snapshot,
            current_snapshot=current_snapshot
        )
        
        # If no baseline, just record snapshot
        if not self.baseline_snapshot:
            return report
        
        # Check for error rate increase
        if current_snapshot.total_errors > self.baseline_snapshot.total_errors:
            rate_increase = (
                (current_snapshot.total_errors - self.baseline_snapshot.total_errors) /
                self.baseline_snapshot.total_errors
            )
            
            if rate_increase > self.ERROR_RATE_INCREASE_THRESHOLD:
                report.drift_indicators.append(DriftIndicator(
                    drift_type="rate_increase",
                    confidence=min(rate_increase, 1.0),
                    severity="high" if rate_increase > 0.5 else "medium",
                    details=f"Error rate increased by {rate_increase*100:.1f}%"
                ))
                report.is_drifting = True
        
        # Check for pattern shift
        pattern_shift = self._detect_pattern_shift(
            self.baseline_snapshot,
            current_snapshot
        )
        if pattern_shift:
            report.drift_indicators.append(pattern_shift)
            report.is_drifting = True
        
        # Check for stability loss
        stability_loss = self._detect_stability_loss(
            self.baseline_snapshot,
            current_snapshot
        )
        if stability_loss:
            report.drift_indicators.append(stability_loss)
            report.is_drifting = True
        
        # Set recommendation
        if report.is_drifting:
            report.recommendation = self._get_recommendation(report)
        
        return report
    
    def _detect_pattern_shift(
        self,
        baseline: ErrorRateSnapshot,
        current: ErrorRateSnapshot
    ) -> Optional[DriftIndicator]:
        """Detect shift in error distribution pattern."""
        transient_shift = abs(current.transient_rate - baseline.transient_rate)
        permanent_shift = abs(current.permanent_rate - baseline.permanent_rate)
        safety_shift = abs(current.safety_rate - baseline.safety_rate)
        
        max_shift = max(transient_shift, permanent_shift, safety_shift)
        
        if max_shift > self.STABILITY_LOSS_THRESHOLD:
            shift_type = "transient" if max_shift == transient_shift else \
                        "permanent" if max_shift == permanent_shift else "safety"
            
            return DriftIndicator(
                drift_type="pattern_shift",
                confidence=min(max_shift, 1.0),
                severity="high" if max_shift > 0.3 else "medium",
                details=f"Error distribution shifted: {shift_type} rate changed by {max_shift*100:.1f}%"
            )
        
        return None
    
    def _detect_stability_loss(
        self,
        baseline: ErrorRateSnapshot,
        current: ErrorRateSnapshot
    ) -> Optional[DriftIndicator]:
        """Detect loss of stability in error patterns."""
        # Check if unique error codes are increasing
        code_increase = (
            (current.unique_error_codes - baseline.unique_error_codes) /
            max(baseline.unique_error_codes, 1)
        )
        
        if code_increase > 0.5:  # More than 50% increase in error types
            return DriftIndicator(
                drift_type="new_error_code",
                confidence=0.9,
                severity="medium",
                details=f"New error codes appearing ({baseline.unique_error_codes} → {current.unique_error_codes})"
            )
        
        return None
    
    def _get_recommendation(self, report: DriftReport) -> str:
        """Generate recommendation for drift."""
        if not report.drift_indicators:
            return ""
        
        high_severity = [i for i in report.drift_indicators if i.severity in ("high", "critical")]
        
        if high_severity:
            return (
                "High-severity drift detected. Recommend checking provider status, "
                "reviewing API configuration, and monitoring response latency."
            )
        else:
            return (
                "Moderate drift detected. Monitor provider stability and error patterns. "
                "Consider adjusting retry policies if needed."
            )


class ProviderDriftHistory:
    """Track drift history for a provider."""
    
    def __init__(self, provider_name: str):
        """Initialize drift history."""
        self.provider_name = provider_name
        self.drift_reports: List[DriftReport] = []
        self.detector = ProviderDriftDetector(provider_name)
    
    def add_report(self, report: DriftReport) -> None:
        """Add drift report to history."""
        self.drift_reports.append(report)
    
    def get_drift_count(self, hours: int = 24) -> int:
        """Get number of drift detections in past N hours."""
        if not self.drift_reports:
            return 0
        
        cutoff_time = datetime.utcnow() - timedelta(hours=hours)
        cutoff_iso = cutoff_time.isoformat() + "Z"
        
        return sum(
            1 for report in self.drift_reports
            if report.is_drifting and report.timestamp > cutoff_iso
        )
    
    def is_currently_drifting(self) -> bool:
        """Check if provider is currently drifting."""
        if not self.drift_reports:
            return False
        
        return self.drift_reports[-1].is_drifting
    
    def get_drift_severity_trend(self, num_reports: int = 10) -> str:
        """Get trend of drift severity."""
        recent = self.drift_reports[-num_reports:]
        if not recent:
            return "unknown"
        
        severe_count = sum(
            1 for r in recent
            if r.is_drifting and any(i.severity == "critical" for i in r.drift_indicators)
        )
        
        if severe_count > len(recent) * 0.5:
            return "degrading"
        elif severe_count > 0:
            return "unstable"
        else:
            return "stable"


class ProviderDriftValidator:
    """Validate drift detection logic."""
    
    def validate_drift_report(self, report: DriftReport) -> Tuple[bool, Optional[str]]:
        """Validate drift report correctness."""
        if not report.provider_name:
            return False, "Provider name not set"
        
        if report.baseline_snapshot and report.current_snapshot:
            if report.baseline_snapshot.provider_name != report.provider_name:
                return False, "Baseline provider name mismatch"
            
            if report.current_snapshot.provider_name != report.provider_name:
                return False, "Current snapshot provider name mismatch"
        
        for indicator in report.drift_indicators:
            if indicator.confidence < 0.0 or indicator.confidence > 1.0:
                return False, f"Invalid confidence: {indicator.confidence}"
            
            if indicator.severity not in ("low", "medium", "high", "critical"):
                return False, f"Invalid severity: {indicator.severity}"
        
        return True, None
