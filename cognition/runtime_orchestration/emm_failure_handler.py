"""EMM Failure Handler - EMM-specific failure management."""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any, Tuple
from enum import Enum
import uuid
from datetime import datetime
import json


class EMMFailureType(str, Enum):
    """EMM failure types."""
    INVALID_MODE = "invalid_mode"
    CONFLICTING_MODES = "conflicting_modes"
    UNSAFE_MODE_SELECTION = "unsafe_mode_selection"
    DETERMINISM_THRESHOLD_BREACH = "determinism_threshold_breach"
    PROVIDER_CERTIFICATION_FAILURE = "provider_certification_failure"
    MODE_ENFORCEMENT_FAILURE = "mode_enforcement_failure"


class FailureSeverity(str, Enum):
    """Failure severity levels."""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


@dataclass
class EMMFailure:
    """EMM failure event."""
    failure_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    execution_id: str = ""
    failure_type: EMMFailureType = EMMFailureType.INVALID_MODE
    severity: FailureSeverity = FailureSeverity.MEDIUM
    error_code: str = ""
    error_message: str = ""
    blocks_orchestration: bool = False
    affected_layers: List[str] = field(default_factory=list)  # "rol", "mes", "dre"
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
            "blocks_orchestration": self.blocks_orchestration,
            "affected_layers": self.affected_layers,
            "timestamp": self.timestamp,
        }


@dataclass
class EMMFailureLog:
    """Log for EMM failures."""
    entries: List[EMMFailure] = field(default_factory=list)
    
    def add_failure(self, failure: EMMFailure) -> None:
        """Add failure to log."""
        self.entries.append(failure)
    
    def get_blocking_failures(self) -> List[EMMFailure]:
        """Get failures that block orchestration."""
        return [f for f in self.entries if f.blocks_orchestration]
    
    def get_critical_failures(self) -> List[EMMFailure]:
        """Get critical failures."""
        return [f for f in self.entries if f.severity == FailureSeverity.CRITICAL]
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "failure_count": len(self.entries),
            "blocking_failures": len(self.get_blocking_failures()),
            "critical_failures": len(self.get_critical_failures()),
            "failures": [f.to_dict() for f in self.entries],
        }


class EMMFailureHandler:
    """Handler for EMM failures."""
    
    def __init__(self):
        """Initialize handler."""
        self.failures: List[EMMFailure] = []
        self.failure_log = EMMFailureLog()
    
    def check_invalid_mode(self, mode_name: Optional[str], execution_id: str) -> Tuple[bool, Optional[EMMFailure]]:
        """Check if mode is invalid."""
        if mode_name is None or mode_name == "":
            failure = EMMFailure(
                execution_id=execution_id,
                failure_type=EMMFailureType.INVALID_MODE,
                severity=FailureSeverity.CRITICAL,
                error_code="EMM_001",
                error_message="Mode name is empty or None",
                blocks_orchestration=True,
            )
            self.failures.append(failure)
            self.failure_log.add_failure(failure)
            return False, failure
        return True, None
    
    def check_conflicting_modes(self, modes: List[str], execution_id: str) -> Tuple[bool, Optional[EMMFailure]]:
        """Check for conflicting modes."""
        # Different modes generally conflict
        unique_modes = set(modes)
        if len(unique_modes) > 1:
            failure = EMMFailure(
                execution_id=execution_id,
                failure_type=EMMFailureType.CONFLICTING_MODES,
                severity=FailureSeverity.HIGH,
                error_code="EMM_002",
                error_message=f"Conflicting modes detected: {', '.join(unique_modes)}",
                blocks_orchestration=True,
            )
            self.failures.append(failure)
            self.failure_log.add_failure(failure)
            return False, failure
        return True, None
    
    def check_unsafe_mode_selection(self, mode_name: str, safety_level: int, execution_id: str) -> Tuple[bool, Optional[EMMFailure]]:
        """Check if mode selection is unsafe."""
        # High-risk modes require minimum safety level
        high_risk_modes = ["fault_injection", "stress_test"]
        
        if mode_name in high_risk_modes and safety_level < 3:
            failure = EMMFailure(
                execution_id=execution_id,
                failure_type=EMMFailureType.UNSAFE_MODE_SELECTION,
                severity=FailureSeverity.HIGH,
                error_code="EMM_003",
                error_message=f"Mode {mode_name} requires safety level >= 3, got {safety_level}",
                blocks_orchestration=True,
            )
            self.failures.append(failure)
            self.failure_log.add_failure(failure)
            return False, failure
        return True, None
    
    def check_determinism_threshold(self, mode_name: str, determinism_score: float, execution_id: str) -> Tuple[bool, Optional[EMMFailure]]:
        """Check determinism threshold."""
        # Certification and replay modes require high determinism
        deterministic_modes = {
            "certification": 0.95,
            "replay_determinism": 0.80,
        }
        
        if mode_name in deterministic_modes:
            threshold = deterministic_modes[mode_name]
            if determinism_score < threshold:
                failure = EMMFailure(
                    execution_id=execution_id,
                    failure_type=EMMFailureType.DETERMINISM_THRESHOLD_BREACH,
                    severity=FailureSeverity.CRITICAL if determinism_score < 0.50 else FailureSeverity.HIGH,
                    error_code="EMM_004",
                    error_message=f"Determinism score {determinism_score:.2f} below {mode_name} threshold {threshold}",
                    blocks_orchestration=(determinism_score < 0.50),
                )
                self.failures.append(failure)
                self.failure_log.add_failure(failure)
                return False, failure
        return True, None
    
    def check_provider_certification(self, mode_name: str, provider_certified: bool, execution_id: str) -> Tuple[bool, Optional[EMMFailure]]:
        """Check provider certification requirement."""
        if mode_name == "provider_certification" and not provider_certified:
            failure = EMMFailure(
                execution_id=execution_id,
                failure_type=EMMFailureType.PROVIDER_CERTIFICATION_FAILURE,
                severity=FailureSeverity.HIGH,
                error_code="EMM_005",
                error_message="Provider certification mode requires certified provider",
                blocks_orchestration=True,
            )
            self.failures.append(failure)
            self.failure_log.add_failure(failure)
            return False, failure
        return True, None
    
    def check_mode_enforcement(self, enforcement_success: bool, mode_name: str, execution_id: str) -> Tuple[bool, Optional[EMMFailure]]:
        """Check mode enforcement result."""
        if not enforcement_success:
            failure = EMMFailure(
                execution_id=execution_id,
                failure_type=EMMFailureType.MODE_ENFORCEMENT_FAILURE,
                severity=FailureSeverity.CRITICAL,
                error_code="EMM_006",
                error_message=f"Failed to enforce mode {mode_name} on orchestration stack",
                blocks_orchestration=True,
                affected_layers=["rol", "mes", "dre"],
            )
            self.failures.append(failure)
            self.failure_log.add_failure(failure)
            return False, failure
        return True, None
    
    def classify_all_failures(self) -> Dict[str, int]:
        """Classify all failures by type."""
        classification = {}
        for failure_type in EMMFailureType:
            count = len([f for f in self.failures if f.failure_type == failure_type])
            classification[failure_type.value] = count
        return classification
    
    def has_blocking_failures(self) -> bool:
        """Check if there are blocking failures."""
        return any(f.blocks_orchestration for f in self.failures)
    
    def should_stop_orchestration(self) -> bool:
        """Check if orchestration should stop."""
        return self.has_blocking_failures()
    
    def get_critical_failures(self) -> List[EMMFailure]:
        """Get critical failures."""
        return [f for f in self.failures if f.severity == FailureSeverity.CRITICAL]
    
    def clear_failures(self) -> None:
        """Clear failure history."""
        self.failures = []


class EMMFailureValidator:
    """Validator for EMM failures."""
    
    @staticmethod
    def validate_failure(failure: EMMFailure) -> Tuple[bool, Optional[str]]:
        """Validate failure object."""
        if not failure.failure_type:
            return False, "Failure type required"
        if not failure.error_code:
            return False, "Error code required"
        if not failure.error_message:
            return False, "Error message required"
        return True, None
    
    @staticmethod
    def validate_failure_log(log: EMMFailureLog) -> Tuple[bool, Optional[str]]:
        """Validate failure log."""
        for failure in log.entries:
            passed, error = EMMFailureValidator.validate_failure(failure)
            if not passed:
                return False, error
        return True, None
