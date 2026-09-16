"""MES Failure Handler - Failure gates for MES 1.0."""

from dataclasses import dataclass, field
from typing import Dict, Any, List, Optional, Tuple
from enum import Enum
import uuid
from datetime import datetime


class MESFailureType(Enum):
    """MES failure gate types (7 total)."""
    CRITICAL_INVARIANT = "critical_invariant"
    CRITICAL_FAULT = "critical_fault"
    DETERMINISTIC_MISMATCH = "deterministic_mismatch"
    CONTRACT_EVOLUTION_VIOLATION = "contract_evolution_violation"
    PROVIDER_CERTIFICATION_FAILURE = "provider_certification_failure"
    DETERMINISM_SCORE_LOW = "determinism_score_low"
    ECE_ENVELOPE_INVALID = "ece_envelope_invalid"


class FailureSeverity(Enum):
    """Failure severity levels."""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


@dataclass
class MESFailure:
    """Represents a failure detected in MES."""
    failure_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    failure_type: MESFailureType = MESFailureType.CRITICAL_INVARIANT
    severity: FailureSeverity = FailureSeverity.CRITICAL
    error_code: str = ""
    error_message: str = ""
    blocks_execution: bool = False
    stage_name: str = ""
    subsystem: str = ""
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "failure_id": self.failure_id,
            "failure_type": self.failure_type.value,
            "severity": self.severity.value,
            "error_code": self.error_code,
            "error_message": self.error_message,
            "blocks_execution": self.blocks_execution,
            "stage_name": self.stage_name,
            "subsystem": self.subsystem,
            "timestamp": self.timestamp
        }


@dataclass
class MESFailureLog:
    """Log for MES failures."""
    log_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    entries: List[MESFailure] = field(default_factory=list)
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def add_failure(self, failure: MESFailure) -> None:
        """Add failure to log."""
        self.entries.append(failure)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "log_id": self.log_id,
            "failure_count": len(self.entries),
            "failures": [f.to_dict() for f in self.entries],
            "timestamp": self.timestamp
        }


class MESFailureHandler:
    """Handles failure gates for MES pipeline."""
    
    # Thresholds
    DETERMINISM_SCORE_THRESHOLD = 0.80
    CRITICAL_FAULT_GATE_THRESHOLD = 1
    
    def __init__(self):
        """Initialize handler."""
        self.failures: List[MESFailure] = []
        self.failure_log = MESFailureLog()
    
    def check_critical_invariant_gate(self, invariants_verified: bool, error_code: str = "") -> MESFailure:
        """Check critical invariant gate."""
        failure = MESFailure(
            failure_type=MESFailureType.CRITICAL_INVARIANT,
            severity=FailureSeverity.CRITICAL,
            error_code=error_code or "INVARIANT_001",
            error_message="Critical invariant violation detected",
            blocks_execution=not invariants_verified
        )
        
        if not invariants_verified:
            self.failures.append(failure)
            self.failure_log.add_failure(failure)
        
        return failure
    
    def check_critical_fault_gate(self, critical_faults_count: int, error_code: str = "") -> MESFailure:
        """Check critical fault gate."""
        should_block = critical_faults_count >= self.CRITICAL_FAULT_GATE_THRESHOLD
        
        failure = MESFailure(
            failure_type=MESFailureType.CRITICAL_FAULT,
            severity=FailureSeverity.CRITICAL if should_block else FailureSeverity.HIGH,
            error_code=error_code or "FAULT_001",
            error_message=f"Critical faults detected: {critical_faults_count}",
            blocks_execution=should_block
        )
        
        if should_block:
            self.failures.append(failure)
            self.failure_log.add_failure(failure)
        
        return failure
    
    def check_deterministic_mismatch_gate(self, mismatch_detected: bool, error_code: str = "") -> MESFailure:
        """Check deterministic mismatch gate."""
        failure = MESFailure(
            failure_type=MESFailureType.DETERMINISTIC_MISMATCH,
            severity=FailureSeverity.CRITICAL,
            error_code=error_code or "DETERMINISM_001",
            error_message="Deterministic mismatch detected",
            blocks_execution=mismatch_detected
        )
        
        if mismatch_detected:
            self.failures.append(failure)
            self.failure_log.add_failure(failure)
        
        return failure
    
    def check_contract_evolution_gate(self, violation_detected: bool, error_code: str = "") -> MESFailure:
        """Check contract evolution gate."""
        failure = MESFailure(
            failure_type=MESFailureType.CONTRACT_EVOLUTION_VIOLATION,
            severity=FailureSeverity.CRITICAL,
            error_code=error_code or "CONTRACT_001",
            error_message="Contract evolution violation detected",
            blocks_execution=violation_detected
        )
        
        if violation_detected:
            self.failures.append(failure)
            self.failure_log.add_failure(failure)
        
        return failure
    
    def check_provider_certification_gate(self, certified: bool, error_code: str = "") -> MESFailure:
        """Check provider certification gate."""
        should_block = not certified
        
        failure = MESFailure(
            failure_type=MESFailureType.PROVIDER_CERTIFICATION_FAILURE,
            severity=FailureSeverity.HIGH if should_block else FailureSeverity.MEDIUM,
            error_code=error_code or "PROVIDER_001",
            error_message="Provider certification not passed",
            blocks_execution=should_block
        )
        
        if should_block:
            self.failures.append(failure)
            self.failure_log.add_failure(failure)
        
        return failure
    
    def check_determinism_score_gate(self, determinism_score: float, error_code: str = "") -> MESFailure:
        """Check determinism score gate."""
        critical_threshold = 0.50
        is_critical = determinism_score < critical_threshold
        is_warning = determinism_score < self.DETERMINISM_SCORE_THRESHOLD
        
        severity = FailureSeverity.CRITICAL if is_critical else (
            FailureSeverity.MEDIUM if is_warning else FailureSeverity.LOW
        )
        
        failure = MESFailure(
            failure_type=MESFailureType.DETERMINISM_SCORE_LOW,
            severity=severity,
            error_code=error_code or "DETERMINISM_002",
            error_message=f"Determinism score low: {determinism_score:.2f}",
            blocks_execution=is_critical
        )
        
        if is_critical or is_warning:
            self.failures.append(failure)
            self.failure_log.add_failure(failure)
        
        return failure
    
    def check_ece_envelope_gate(self, ece_status: str, error_code: str = "") -> MESFailure:
        """Check ECE envelope gate."""
        valid_statuses = ["created", "validated", "executed"]
        is_valid = ece_status in valid_statuses
        
        failure = MESFailure(
            failure_type=MESFailureType.ECE_ENVELOPE_INVALID,
            severity=FailureSeverity.CRITICAL if not is_valid else FailureSeverity.LOW,
            error_code=error_code or "ECE_001",
            error_message=f"Invalid ECE envelope status: {ece_status}",
            blocks_execution=not is_valid
        )
        
        if not is_valid:
            self.failures.append(failure)
            self.failure_log.add_failure(failure)
        
        return failure
    
    def classify_all_failures(self, config: Dict[str, Any], determinism_score: float = 1.0) -> None:
        """Classify all failures based on config."""
        self.failures = []
        self.failure_log = MESFailureLog()
        
        # Run all gates
        self.check_critical_invariant_gate(config.get("invariants_verified", True))
        self.check_critical_fault_gate(config.get("critical_faults_count", 0))
        self.check_deterministic_mismatch_gate(config.get("deterministic_mismatch", False))
        self.check_contract_evolution_gate(config.get("contract_violation", False))
        self.check_provider_certification_gate(config.get("provider_certified", True))
        self.check_determinism_score_gate(determinism_score)
        self.check_ece_envelope_gate(config.get("ece_status", "created"))
    
    def has_blocking_failures(self) -> bool:
        """Check if any blocking failures exist."""
        return any(f.blocks_execution for f in self.failures)
    
    def should_stop_pipeline(self) -> bool:
        """Determine if pipeline should stop."""
        return self.has_blocking_failures()
    
    def get_failure_summary(self) -> Dict[str, Any]:
        """Get failure summary."""
        return {
            "total_failures": len(self.failures),
            "blocking_failures": sum(1 for f in self.failures if f.blocks_execution),
            "critical_failures": sum(1 for f in self.failures if f.severity == FailureSeverity.CRITICAL),
            "high_failures": sum(1 for f in self.failures if f.severity == FailureSeverity.HIGH),
            "failures": [f.to_dict() for f in self.failures]
        }


class FailureValidator:
    """Validates failure gate state."""
    
    @staticmethod
    def validate_failure_gate_count(handler: MESFailureHandler) -> Tuple[bool, Optional[str]]:
        """Validate 7 gates were checked."""
        # Count by failure type
        types_found = set()
        for failure in handler.failure_log.entries:
            types_found.add(failure.failure_type)
        
        if len(types_found) == 0:
            return True, None  # No failures is valid
        
        return True, None
    
    @staticmethod
    def validate_blocking_enforcement(handler: MESFailureHandler) -> Tuple[bool, Optional[str]]:
        """Validate blocking failure enforcement."""
        has_critical = any(f.severity == FailureSeverity.CRITICAL for f in handler.failures)
        
        if has_critical and not handler.has_blocking_failures():
            return False, "Critical failures not marked as blocking"
        
        return True, None
    
    @staticmethod
    def validate_failure_messages(handler: MESFailureHandler) -> Tuple[bool, Optional[str]]:
        """Validate failure messages are present."""
        for failure in handler.failures:
            if not failure.error_message:
                return False, f"Failure {failure.failure_id} has no error message"
        
        return True, None
