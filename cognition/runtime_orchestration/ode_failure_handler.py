"""ODE Failure Handler - Failure detection and classification for determinism."""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any, Tuple
from enum import Enum
import uuid
from datetime import datetime
import json


class ODEFailureType(str, Enum):
    """ODE-specific failure types."""
    DETERMINISM_BELOW_THRESHOLD = "determinism_below_threshold"
    REPLAY_ALIGNMENT_FAILED = "replay_alignment_failed"
    DRIFT_EXCEEDS_THRESHOLD = "drift_exceeds_threshold"
    INVARIANT_VIOLATION = "invariant_violation"
    ENVELOPE_MISMATCH = "envelope_mismatch"
    ROUTING_DETERMINISM_FAILURE = "routing_determinism_failure"
    SCHEDULING_DETERMINISM_FAILURE = "scheduling_determinism_failure"


class FailureSeverity(str, Enum):
    """Failure severity levels."""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


@dataclass
class ODEFailure:
    """ODE failure record."""
    failure_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    execution_id: str = ""
    failure_type: ODEFailureType = ODEFailureType.DETERMINISM_BELOW_THRESHOLD
    severity: FailureSeverity = FailureSeverity.MEDIUM
    error_code: str = ""
    error_message: str = ""
    blocks_pipeline: bool = False
    cycle_detected: int = 0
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
            "blocks_pipeline": self.blocks_pipeline,
            "cycle_detected": self.cycle_detected,
            "timestamp": self.timestamp,
        }


@dataclass
class ODEFailureLog:
    """Log of ODE failures."""
    entries: List[ODEFailure] = field(default_factory=list)
    entry_count: int = 0
    
    def add_failure(self, failure: ODEFailure) -> None:
        """Add failure entry."""
        self.entries.append(failure)
        self.entry_count += 1
    
    def get_blocking_failures(self) -> List[ODEFailure]:
        """Get failures that block pipeline."""
        return [f for f in self.entries if f.blocks_pipeline]
    
    def get_critical_failures(self) -> List[ODEFailure]:
        """Get critical severity failures."""
        return [f for f in self.entries if f.severity == FailureSeverity.CRITICAL]
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "entries": [f.to_dict() for f in self.entries],
            "entry_count": self.entry_count,
        }


class ODEFailureHandler:
    """Handle ODE-specific failures."""
    
    def __init__(self):
        """Initialize failure handler."""
        self.failures: List[ODEFailure] = []
        self.failure_log = ODEFailureLog()
    
    def check_determinism_threshold(self, determinism_score: float, threshold: float, 
                                   execution_id: str, cycle_index: int) -> Tuple[bool, Optional[ODEFailure]]:
        """Check if determinism score meets threshold."""
        if determinism_score < threshold:
            failure = ODEFailure(
                execution_id=execution_id,
                failure_type=ODEFailureType.DETERMINISM_BELOW_THRESHOLD,
                severity=FailureSeverity.CRITICAL if determinism_score < 0.5 else FailureSeverity.HIGH,
                error_code="ODE_001",
                error_message=f"Determinism {determinism_score:.2f} below threshold {threshold}",
                blocks_pipeline=True,
                cycle_detected=cycle_index,
            )
            self.failures.append(failure)
            self.failure_log.add_failure(failure)
            return False, failure
        return True, None
    
    def check_replay_alignment(self, alignment_score: float, threshold: float,
                              execution_id: str, cycle_index: int) -> Tuple[bool, Optional[ODEFailure]]:
        """Check replay alignment meets threshold."""
        if alignment_score < threshold:
            failure = ODEFailure(
                execution_id=execution_id,
                failure_type=ODEFailureType.REPLAY_ALIGNMENT_FAILED,
                severity=FailureSeverity.HIGH,
                error_code="ODE_002",
                error_message=f"Replay alignment {alignment_score:.2f} below threshold {threshold}",
                blocks_pipeline=True,
                cycle_detected=cycle_index,
            )
            self.failures.append(failure)
            self.failure_log.add_failure(failure)
            return False, failure
        return True, None
    
    def check_drift_threshold(self, drift_score: float, threshold: float,
                             execution_id: str, cycle_index: int) -> Tuple[bool, Optional[ODEFailure]]:
        """Check if drift exceeds threshold."""
        if drift_score > threshold:
            failure = ODEFailure(
                execution_id=execution_id,
                failure_type=ODEFailureType.DRIFT_EXCEEDS_THRESHOLD,
                severity=FailureSeverity.HIGH,
                error_code="ODE_003",
                error_message=f"Drift {drift_score:.2f} exceeds threshold {threshold}",
                blocks_pipeline=True,
                cycle_detected=cycle_index,
            )
            self.failures.append(failure)
            self.failure_log.add_failure(failure)
            return False, failure
        return True, None
    
    def check_invariant_violation(self, violated: bool, invariant_type: str,
                                 execution_id: str, cycle_index: int) -> Tuple[bool, Optional[ODEFailure]]:
        """Check for invariant violation."""
        if violated:
            failure = ODEFailure(
                execution_id=execution_id,
                failure_type=ODEFailureType.INVARIANT_VIOLATION,
                severity=FailureSeverity.CRITICAL,
                error_code="ODE_004",
                error_message=f"Invariant violation: {invariant_type}",
                blocks_pipeline=True,
                cycle_detected=cycle_index,
            )
            self.failures.append(failure)
            self.failure_log.add_failure(failure)
            return False, failure
        return True, None
    
    def check_envelope_mismatch(self, envelope_matches: bool, execution_id: str,
                               cycle_index: int) -> Tuple[bool, Optional[ODEFailure]]:
        """Check for envelope mismatch."""
        if not envelope_matches:
            failure = ODEFailure(
                execution_id=execution_id,
                failure_type=ODEFailureType.ENVELOPE_MISMATCH,
                severity=FailureSeverity.CRITICAL,
                error_code="ODE_005",
                error_message="Envelope hash mismatch detected",
                blocks_pipeline=True,
                cycle_detected=cycle_index,
            )
            self.failures.append(failure)
            self.failure_log.add_failure(failure)
            return False, failure
        return True, None
    
    def check_routing_determinism(self, routing_deterministic: bool, execution_id: str,
                                 cycle_index: int) -> Tuple[bool, Optional[ODEFailure]]:
        """Check routing determinism."""
        if not routing_deterministic:
            failure = ODEFailure(
                execution_id=execution_id,
                failure_type=ODEFailureType.ROUTING_DETERMINISM_FAILURE,
                severity=FailureSeverity.HIGH,
                error_code="ODE_006",
                error_message="Routing determinism compromised",
                blocks_pipeline=False,
                cycle_detected=cycle_index,
            )
            self.failures.append(failure)
            self.failure_log.add_failure(failure)
            return False, failure
        return True, None
    
    def check_scheduling_determinism(self, scheduling_deterministic: bool, execution_id: str,
                                    cycle_index: int) -> Tuple[bool, Optional[ODEFailure]]:
        """Check scheduling determinism."""
        if not scheduling_deterministic:
            failure = ODEFailure(
                execution_id=execution_id,
                failure_type=ODEFailureType.SCHEDULING_DETERMINISM_FAILURE,
                severity=FailureSeverity.HIGH,
                error_code="ODE_007",
                error_message="Scheduling determinism compromised",
                blocks_pipeline=False,
                cycle_detected=cycle_index,
            )
            self.failures.append(failure)
            self.failure_log.add_failure(failure)
            return False, failure
        return True, None
    
    def has_blocking_failures(self) -> bool:
        """Check if any blocking failures exist."""
        return len(self.failure_log.get_blocking_failures()) > 0
    
    def get_critical_failures(self) -> List[ODEFailure]:
        """Get critical failures."""
        return self.failure_log.get_critical_failures()
    
    def clear_failures(self) -> None:
        """Clear failure log."""
        self.failures = []
        self.failure_log = ODEFailureLog()


class ODEFailureValidator:
    """Validator for ODE failures."""
    
    @staticmethod
    def validate_failure(failure: ODEFailure) -> tuple:
        """Validate ODE failure."""
        if not failure.failure_type:
            return False, "Failure type required"
        if not failure.error_code:
            return False, "Error code required"
        return True, None
    
    @staticmethod
    def validate_failure_log(log: ODEFailureLog) -> tuple:
        """Validate failure log."""
        for entry in log.entries:
            passed, error = ODEFailureValidator.validate_failure(entry)
            if not passed:
                return False, error
        return True, None
