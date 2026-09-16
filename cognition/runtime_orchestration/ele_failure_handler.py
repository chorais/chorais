"""ELE Failure Handler - ELE-specific failure classification."""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any, Tuple
from enum import Enum
import uuid
from datetime import datetime
import json


class ELEFailureType(str, Enum):
    """ELE failure types."""
    INVALID_LOOP_STATE = "invalid_loop_state"
    CYCLE_EXECUTION_FAILED = "cycle_execution_failed"
    STATE_PROPAGATION_FAILED = "state_propagation_failed"
    DRIFT_DETECTED = "drift_detected"
    DETERMINISM_MISMATCH = "determinism_mismatch"
    ENVELOPE_VIOLATION = "envelope_violation"
    CRITICAL_INVARIANT_BROKEN = "critical_invariant_broken"


class FailureSeverity(str, Enum):
    """Failure severity levels."""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


@dataclass
class ELEFailure:
    """ELE failure event."""
    failure_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    execution_id: str = ""
    failure_type: ELEFailureType = ELEFailureType.INVALID_LOOP_STATE
    severity: FailureSeverity = FailureSeverity.MEDIUM
    error_code: str = ""
    error_message: str = ""
    blocks_loop: bool = False
    affected_cycles: List[int] = field(default_factory=list)
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "failure_id": self.failure_id,
            "execution_id": self.execution_id,
            "failure_type": self.failure_type.value,
            "severity": self.severity.value,
            "error_code": self.error_code,
            "error_message": self.error_message,
            "blocks_loop": self.blocks_loop,
            "affected_cycles": self.affected_cycles,
            "timestamp": self.timestamp,
        }


@dataclass
class ELEFailureLog:
    """Log for ELE failures."""
    entries: List[ELEFailure] = field(default_factory=list)
    
    def add_failure(self, failure: ELEFailure) -> None:
        """Add failure to log."""
        self.entries.append(failure)
    
    def get_blocking_failures(self) -> List[ELEFailure]:
        """Get failures that block loop."""
        return [f for f in self.entries if f.blocks_loop]
    
    def get_critical_failures(self) -> List[ELEFailure]:
        """Get critical failures."""
        return [f for f in self.entries if f.severity == FailureSeverity.CRITICAL]
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "failure_count": len(self.entries),
            "blocking_failures": len(self.get_blocking_failures()),
            "critical_failures": len(self.get_critical_failures()),
        }


class ELEFailureHandler:
    """Handler for ELE failures."""
    
    def __init__(self):
        """Initialize handler."""
        self.failures: List[ELEFailure] = []
        self.failure_log = ELEFailureLog()
    
    def check_invalid_loop_state(self, loop_id: Optional[str], execution_id: str) -> Tuple[bool, Optional[ELEFailure]]:
        """Check if loop state is invalid."""
        if not loop_id:
            failure = ELEFailure(
                execution_id=execution_id,
                failure_type=ELEFailureType.INVALID_LOOP_STATE,
                severity=FailureSeverity.CRITICAL,
                error_code="ELE_001",
                error_message="Loop ID is empty or None",
                blocks_loop=True,
            )
            self.failures.append(failure)
            self.failure_log.add_failure(failure)
            return False, failure
        return True, None
    
    def check_cycle_execution(self, cycle_success: bool, cycle_index: int, execution_id: str) -> Tuple[bool, Optional[ELEFailure]]:
        """Check cycle execution result."""
        if not cycle_success:
            failure = ELEFailure(
                execution_id=execution_id,
                failure_type=ELEFailureType.CYCLE_EXECUTION_FAILED,
                severity=FailureSeverity.HIGH,
                error_code="ELE_002",
                error_message=f"Cycle {cycle_index} execution failed",
                blocks_loop=True,
                affected_cycles=[cycle_index],
            )
            self.failures.append(failure)
            self.failure_log.add_failure(failure)
            return False, failure
        return True, None
    
    def check_state_propagation(self, propagation_success: bool, cycle_index: int, execution_id: str) -> Tuple[bool, Optional[ELEFailure]]:
        """Check state propagation."""
        if not propagation_success:
            failure = ELEFailure(
                execution_id=execution_id,
                failure_type=ELEFailureType.STATE_PROPAGATION_FAILED,
                severity=FailureSeverity.HIGH,
                error_code="ELE_003",
                error_message=f"State propagation failed at cycle {cycle_index}",
                blocks_loop=True,
                affected_cycles=[cycle_index],
            )
            self.failures.append(failure)
            self.failure_log.add_failure(failure)
            return False, failure
        return True, None
    
    def check_drift_detection(self, drift_detected: bool, drift_severity: str, execution_id: str) -> Tuple[bool, Optional[ELEFailure]]:
        """Check drift detection."""
        if drift_detected:
            failure = ELEFailure(
                execution_id=execution_id,
                failure_type=ELEFailureType.DRIFT_DETECTED,
                severity=FailureSeverity.HIGH if drift_severity != "critical" else FailureSeverity.CRITICAL,
                error_code="ELE_004",
                error_message=f"Drift detected with severity {drift_severity}",
                blocks_loop=(drift_severity == "critical"),
            )
            self.failures.append(failure)
            self.failure_log.add_failure(failure)
            return not (drift_severity == "critical"), failure
        return True, None
    
    def check_determinism_mismatch(self, determinism_score: float, threshold: float, execution_id: str) -> Tuple[bool, Optional[ELEFailure]]:
        """Check determinism mismatch."""
        if determinism_score < threshold:
            failure = ELEFailure(
                execution_id=execution_id,
                failure_type=ELEFailureType.DETERMINISM_MISMATCH,
                severity=FailureSeverity.CRITICAL,
                error_code="ELE_005",
                error_message=f"Determinism score {determinism_score:.2f} below threshold {threshold}",
                blocks_loop=True,
            )
            self.failures.append(failure)
            self.failure_log.add_failure(failure)
            return False, failure
        return True, None
    
    def check_envelope_violation(self, envelope_violation: bool, execution_id: str) -> Tuple[bool, Optional[ELEFailure]]:
        """Check envelope violation."""
        if envelope_violation:
            failure = ELEFailure(
                execution_id=execution_id,
                failure_type=ELEFailureType.ENVELOPE_VIOLATION,
                severity=FailureSeverity.CRITICAL,
                error_code="ELE_006",
                error_message="Envelope contract evolution violation",
                blocks_loop=True,
            )
            self.failures.append(failure)
            self.failure_log.add_failure(failure)
            return False, failure
        return True, None
    
    def check_critical_invariant(self, invariant_broken: bool, execution_id: str) -> Tuple[bool, Optional[ELEFailure]]:
        """Check critical invariant."""
        if invariant_broken:
            failure = ELEFailure(
                execution_id=execution_id,
                failure_type=ELEFailureType.CRITICAL_INVARIANT_BROKEN,
                severity=FailureSeverity.CRITICAL,
                error_code="ELE_007",
                error_message="Critical orchestration invariant broken",
                blocks_loop=True,
            )
            self.failures.append(failure)
            self.failure_log.add_failure(failure)
            return False, failure
        return True, None
    
    def classify_all_failures(self) -> Dict[str, int]:
        """Classify all failures by type."""
        classification = {}
        for failure_type in ELEFailureType:
            count = len([f for f in self.failures if f.failure_type == failure_type])
            classification[failure_type.value] = count
        return classification
    
    def has_blocking_failures(self) -> bool:
        """Check if there are blocking failures."""
        return any(f.blocks_loop for f in self.failures)
    
    def get_critical_failures(self) -> List[ELEFailure]:
        """Get critical failures."""
        return [f for f in self.failures if f.severity == FailureSeverity.CRITICAL]
    
    def clear_failures(self) -> None:
        """Clear failure history."""
        self.failures = []


class ELEFailureValidator:
    """Validator for ELE failures."""
    
    @staticmethod
    def validate_failure(failure: ELEFailure) -> Tuple[bool, Optional[str]]:
        """Validate failure object."""
        if not failure.failure_type:
            return False, "Failure type required"
        if not failure.error_code:
            return False, "Error code required"
        return True, None
    
    @staticmethod
    def validate_failure_log(log: ELEFailureLog) -> Tuple[bool, Optional[str]]:
        """Validate failure log."""
        for failure in log.entries:
            passed, error = ELEFailureValidator.validate_failure(failure)
            if not passed:
                return False, error
        return True, None
