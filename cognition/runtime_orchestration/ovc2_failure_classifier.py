"""OVC 2.0 Failure Classifier - OVC2 failure types and classification."""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any, Tuple
from enum import Enum
import uuid
from datetime import datetime


class OVC2FailureType(str, Enum):
    """OVC2 failure types."""
    EMM_VERIFICATION_FAILED = "emm_verification_failed"
    ELE_VERIFICATION_FAILED = "ele_verification_failed"
    ODE_VERIFICATION_FAILED = "ode_verification_failed"
    DETERMINISM_THRESHOLD_FAILED = "determinism_threshold_failed"
    DRIFT_THRESHOLD_FAILED = "drift_threshold_failed"
    INVARIANT_CHECK_FAILED = "invariant_check_failed"
    ENVELOPE_EVOLUTION_FAILED = "envelope_evolution_failed"


class OVC2FailureSeverity(str, Enum):
    """Failure severity levels."""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


@dataclass
class OVC2Failure:
    """OVC2 failure record."""
    failure_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    failure_type: str = ""
    severity: str = "medium"
    error_code: str = ""
    error_message: str = ""
    blocks_verification: bool = False
    cycle_detected: int = 0
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "failure_id": self.failure_id,
            "failure_type": self.failure_type,
            "severity": self.severity,
            "error_code": self.error_code,
            "error_message": self.error_message,
            "blocks_verification": self.blocks_verification,
            "cycle_detected": self.cycle_detected,
            "timestamp": self.timestamp,
        }


@dataclass
class OVC2FailureLog:
    """Log of OVC2 failures."""
    entries: List[OVC2Failure] = field(default_factory=list)
    entry_count: int = 0
    
    def add_failure(self, failure: OVC2Failure) -> None:
        """Add failure entry."""
        self.entries.append(failure)
        self.entry_count = len(self.entries)
    
    def get_blocking_failures(self) -> List[OVC2Failure]:
        """Get blocking failures."""
        return [f for f in self.entries if f.blocks_verification]
    
    def get_critical_failures(self) -> List[OVC2Failure]:
        """Get critical failures."""
        return [f for f in self.entries if f.severity == "critical"]


class OVC2FailureClassifier:
    """Classifier for OVC2 failures."""
    
    def __init__(self):
        """Initialize classifier."""
        self.failures = []
    
    def classify_emm_failure(self, reason: str, cycle: int) -> Tuple[bool, Optional[OVC2Failure]]:
        """Classify EMM verification failure."""
        failure = OVC2Failure(
            failure_type=OVC2FailureType.EMM_VERIFICATION_FAILED.value,
            severity=OVC2FailureSeverity.CRITICAL.value,
            error_code="OVC2_EMM_001",
            error_message=reason,
            blocks_verification=True,
            cycle_detected=cycle
        )
        self.failures.append(failure)
        return False, failure
    
    def classify_ele_failure(self, reason: str, cycle: int) -> Tuple[bool, Optional[OVC2Failure]]:
        """Classify ELE verification failure."""
        failure = OVC2Failure(
            failure_type=OVC2FailureType.ELE_VERIFICATION_FAILED.value,
            severity=OVC2FailureSeverity.CRITICAL.value,
            error_code="OVC2_ELE_001",
            error_message=reason,
            blocks_verification=True,
            cycle_detected=cycle
        )
        self.failures.append(failure)
        return False, failure
    
    def classify_ode_failure(self, reason: str, cycle: int) -> Tuple[bool, Optional[OVC2Failure]]:
        """Classify ODE verification failure."""
        failure = OVC2Failure(
            failure_type=OVC2FailureType.ODE_VERIFICATION_FAILED.value,
            severity=OVC2FailureSeverity.CRITICAL.value,
            error_code="OVC2_ODE_001",
            error_message=reason,
            blocks_verification=True,
            cycle_detected=cycle
        )
        self.failures.append(failure)
        return False, failure
    
    def classify_determinism_failure(self, score: float, cycle: int) -> Tuple[bool, Optional[OVC2Failure]]:
        """Classify determinism threshold failure."""
        failure = OVC2Failure(
            failure_type=OVC2FailureType.DETERMINISM_THRESHOLD_FAILED.value,
            severity=OVC2FailureSeverity.CRITICAL.value if score < 0.75 else OVC2FailureSeverity.HIGH.value,
            error_code="OVC2_DET_001",
            error_message=f"Determinism score {score} below threshold",
            blocks_verification=score < 0.75,
            cycle_detected=cycle
        )
        self.failures.append(failure)
        return False, failure
    
    def classify_drift_failure(self, drift: float, cycle: int) -> Tuple[bool, Optional[OVC2Failure]]:
        """Classify drift threshold failure."""
        failure = OVC2Failure(
            failure_type=OVC2FailureType.DRIFT_THRESHOLD_FAILED.value,
            severity=OVC2FailureSeverity.CRITICAL.value if drift > 0.60 else OVC2FailureSeverity.HIGH.value,
            error_code="OVC2_DRF_001",
            error_message=f"Drift score {drift} exceeds threshold",
            blocks_verification=drift > 0.60,
            cycle_detected=cycle
        )
        self.failures.append(failure)
        return False, failure
    
    def classify_invariant_failure(self, invariant_type: str, cycle: int) -> Tuple[bool, Optional[OVC2Failure]]:
        """Classify invariant check failure."""
        failure = OVC2Failure(
            failure_type=OVC2FailureType.INVARIANT_CHECK_FAILED.value,
            severity=OVC2FailureSeverity.CRITICAL.value,
            error_code="OVC2_INV_001",
            error_message=f"Invariant violation: {invariant_type}",
            blocks_verification=True,
            cycle_detected=cycle
        )
        self.failures.append(failure)
        return False, failure
    
    def classify_envelope_failure(self, reason: str, cycle: int) -> Tuple[bool, Optional[OVC2Failure]]:
        """Classify envelope evolution failure."""
        failure = OVC2Failure(
            failure_type=OVC2FailureType.ENVELOPE_EVOLUTION_FAILED.value,
            severity=OVC2FailureSeverity.CRITICAL.value,
            error_code="OVC2_ENV_001",
            error_message=reason,
            blocks_verification=True,
            cycle_detected=cycle
        )
        self.failures.append(failure)
        return False, failure
    
    def has_blocking_failures(self) -> bool:
        """Check if any blocking failures."""
        return any(f.blocks_verification for f in self.failures)


class OVC2FailureClassifierValidator:
    """Validator for failure classifier."""
    
    @staticmethod
    def validate_failure(failure: OVC2Failure) -> Tuple[bool, Optional[str]]:
        """Validate failure record."""
        if not failure.failure_type:
            return False, "Failure type required"
        if not failure.error_code:
            return False, "Error code required"
        return True, None
    
    @staticmethod
    def validate_log(log: OVC2FailureLog) -> Tuple[bool, Optional[str]]:
        """Validate failure log."""
        if len(log.entries) != log.entry_count:
            return False, "Entry count mismatch"
        return True, None
