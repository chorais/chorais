"""
MPDC 1.0: Multi-Provider Determinism Certification - Failure Classifier

Implements MPDC failure gates and classification.
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any, Tuple
from enum import Enum


class FailureSeverity(Enum):
    """Failure severity levels."""
    CRITICAL = "critical"
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"


class MPDCFailureGate(Enum):
    """MPDC failure gates."""
    CRITICAL_PROVIDER_FAILURE = "critical_provider_failure"
    MULTIPLE_HIGH_FAILURES = "multiple_high_failures"
    DETERMINISTIC_MISMATCH = "deterministic_mismatch"
    REPLAY_MISMATCH = "replay_mismatch"
    DRIFT_VIOLATION = "drift_violation"


@dataclass
class ProviderFailure:
    """Represents a provider failure."""
    failure_id: str
    failure_gate: MPDCFailureGate
    severity: FailureSeverity
    provider_pair: str
    error_code: str
    error_message: str
    blocks_certification: bool = False
    context: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "failure_id": self.failure_id,
            "failure_gate": self.failure_gate.value,
            "severity": self.severity.value,
            "provider_pair": self.provider_pair,
            "error_code": self.error_code,
            "error_message": self.error_message,
            "blocks_certification": self.blocks_certification
        }


@dataclass
class FailureClassification:
    """Classification of all provider failures."""
    critical_count: int = 0
    high_count: int = 0
    medium_count: int = 0
    low_count: int = 0
    failures: List[ProviderFailure] = field(default_factory=list)
    certification_blocked: bool = False
    blocking_reasons: List[str] = field(default_factory=list)
    deterministic_mismatch_detected: bool = False
    replay_mismatch_detected: bool = False
    drift_violation_detected: bool = False
    
    def add_failure(self, failure: ProviderFailure):
        """Add a failure."""
        self.failures.append(failure)
        
        if failure.severity == FailureSeverity.CRITICAL:
            self.critical_count += 1
        elif failure.severity == FailureSeverity.HIGH:
            self.high_count += 1
        elif failure.severity == FailureSeverity.MEDIUM:
            self.medium_count += 1
        else:
            self.low_count += 1
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "critical_count": self.critical_count,
            "high_count": self.high_count,
            "medium_count": self.medium_count,
            "low_count": self.low_count,
            "certification_blocked": self.certification_blocked,
            "blocking_reasons": self.blocking_reasons,
            "deterministic_mismatch_detected": self.deterministic_mismatch_detected,
            "replay_mismatch_detected": self.replay_mismatch_detected,
            "drift_violation_detected": self.drift_violation_detected,
            "failures": [f.to_dict() for f in self.failures]
        }


class FailureClassifier:
    """Classifies provider failures against MPDC gates."""
    
    # Gate thresholds
    CRITICAL_GATE_THRESHOLD = 1
    HIGH_GATE_THRESHOLD = 3
    
    def __init__(self):
        """Initialize classifier."""
        self.classification = FailureClassification()
    
    def check_critical_failure_gate(self, critical_count: int) -> Tuple[bool, Optional[str]]:
        """Check critical provider failure gate."""
        if critical_count >= self.CRITICAL_GATE_THRESHOLD:
            return False, "CRITICAL_PROVIDER_FAILURE"
        return True, None
    
    def check_high_failure_gate(self, high_count: int) -> Tuple[bool, Optional[str]]:
        """Check multiple high failures gate."""
        if high_count > self.HIGH_GATE_THRESHOLD:
            return False, "MULTIPLE_HIGH_FAILURES"
        return True, None
    
    def check_deterministic_mismatch_gate(self, mismatch_detected: bool) -> Tuple[bool, Optional[str]]:
        """Check deterministic mismatch gate."""
        if mismatch_detected:
            return False, "DETERMINISTIC_MISMATCH_DETECTED"
        return True, None
    
    def check_replay_mismatch_gate(self, replay_mismatch: bool) -> Tuple[bool, Optional[str]]:
        """Check replay mismatch gate."""
        if replay_mismatch:
            return False, "REPLAY_MISMATCH_DETECTED"
        return True, None
    
    def check_drift_violation_gate(self, drift_violation: bool) -> Tuple[bool, Optional[str]]:
        """Check drift violation gate."""
        if drift_violation:
            return False, "DRIFT_VIOLATION_DETECTED"
        return True, None
    
    def classify_failures(self, provider_pair: str, metrics: Dict[str, Any]) -> FailureClassification:
        """Classify all failures for provider pair."""
        self.classification = FailureClassification()
        self.classification.deterministic_mismatch_detected = metrics.get("deterministic_mismatch", False)
        self.classification.replay_mismatch_detected = metrics.get("replay_mismatch", False)
        self.classification.drift_violation_detected = metrics.get("drift_violation", False)
        
        gates_passed = 0
        gates_failed = 0
        
        # Gate 1: Critical failure
        critical_ok, critical_err = self.check_critical_failure_gate(metrics.get("critical_count", 0))
        if not critical_ok:
            failure = ProviderFailure(
                failure_id="MPDC_CRITICAL_001",
                failure_gate=MPDCFailureGate.CRITICAL_PROVIDER_FAILURE,
                severity=FailureSeverity.CRITICAL,
                provider_pair=provider_pair,
                error_code=critical_err or "UNKNOWN",
                error_message="Critical provider failure detected",
                blocks_certification=True
            )
            self.classification.add_failure(failure)
            self.classification.blocking_reasons.append(critical_err or "UNKNOWN")
            gates_failed += 1
        else:
            gates_passed += 1
        
        # Gate 2: High failures
        high_ok, high_err = self.check_high_failure_gate(metrics.get("high_count", 0))
        if not high_ok:
            failure = ProviderFailure(
                failure_id="MPDC_HIGH_001",
                failure_gate=MPDCFailureGate.MULTIPLE_HIGH_FAILURES,
                severity=FailureSeverity.HIGH,
                provider_pair=provider_pair,
                error_code=high_err or "UNKNOWN",
                error_message="Multiple high failures detected",
                blocks_certification=True
            )
            self.classification.add_failure(failure)
            self.classification.blocking_reasons.append(high_err or "UNKNOWN")
            gates_failed += 1
        else:
            gates_passed += 1
        
        # Gate 3: Deterministic mismatch
        det_ok, det_err = self.check_deterministic_mismatch_gate(self.classification.deterministic_mismatch_detected)
        if not det_ok:
            failure = ProviderFailure(
                failure_id="MPDC_DET_001",
                failure_gate=MPDCFailureGate.DETERMINISTIC_MISMATCH,
                severity=FailureSeverity.HIGH,
                provider_pair=provider_pair,
                error_code=det_err or "UNKNOWN",
                error_message="Deterministic provider mismatch detected",
                blocks_certification=True
            )
            self.classification.add_failure(failure)
            self.classification.blocking_reasons.append(det_err or "UNKNOWN")
            gates_failed += 1
        else:
            gates_passed += 1
        
        # Gate 4: Replay mismatch
        replay_ok, replay_err = self.check_replay_mismatch_gate(self.classification.replay_mismatch_detected)
        if not replay_ok:
            failure = ProviderFailure(
                failure_id="MPDC_REPLAY_001",
                failure_gate=MPDCFailureGate.REPLAY_MISMATCH,
                severity=FailureSeverity.HIGH,
                provider_pair=provider_pair,
                error_code=replay_err or "UNKNOWN",
                error_message="Replay mismatch detected",
                blocks_certification=True
            )
            self.classification.add_failure(failure)
            self.classification.blocking_reasons.append(replay_err or "UNKNOWN")
            gates_failed += 1
        else:
            gates_passed += 1
        
        # Gate 5: Drift violation
        drift_ok, drift_err = self.check_drift_violation_gate(self.classification.drift_violation_detected)
        if not drift_ok:
            failure = ProviderFailure(
                failure_id="MPDC_DRIFT_001",
                failure_gate=MPDCFailureGate.DRIFT_VIOLATION,
                severity=FailureSeverity.MEDIUM,
                provider_pair=provider_pair,
                error_code=drift_err or "UNKNOWN",
                error_message="Drift violation detected",
                blocks_certification=True
            )
            self.classification.add_failure(failure)
            self.classification.blocking_reasons.append(drift_err or "UNKNOWN")
            gates_failed += 1
        else:
            gates_passed += 1
        
        # Determine if certification is blocked
        self.classification.certification_blocked = gates_failed > 0
        
        return self.classification
    
    def get_classification(self) -> FailureClassification:
        """Get current classification."""
        return self.classification
