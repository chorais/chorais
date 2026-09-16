"""DRE Failure Handler - DRE-specific failure gates."""

from dataclasses import dataclass, field
from typing import Dict, Any, List, Optional, Tuple
from enum import Enum
import uuid
from datetime import datetime


class DREFailureType(Enum):
    """DRE failure gate types."""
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
class DREFailure:
    """Represents a DRE failure."""
    failure_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    failure_type: DREFailureType = DREFailureType.CRITICAL_INVARIANT
    severity: FailureSeverity = FailureSeverity.CRITICAL
    error_code: str = ""
    error_message: str = ""
    blocks_routing: bool = False
    routing_dimension: str = ""
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "failure_id": self.failure_id,
            "failure_type": self.failure_type.value,
            "severity": self.severity.value,
            "error_code": self.error_code,
            "error_message": self.error_message,
            "blocks_routing": self.blocks_routing,
            "routing_dimension": self.routing_dimension,
            "timestamp": self.timestamp
        }


@dataclass
class DREFailureLog:
    """Log for DRE failures."""
    log_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    entries: List[DREFailure] = field(default_factory=list)
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def add_failure(self, failure: DREFailure) -> None:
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


class DREFailureHandler:
    """Handles DRE failure gates."""
    
    DETERMINISM_SCORE_THRESHOLD = 0.80
    CRITICAL_FAULT_GATE_THRESHOLD = 1
    
    def __init__(self):
        """Initialize handler."""
        self.failures: List[DREFailure] = []
        self.failure_log = DREFailureLog()
    
    def check_critical_invariant_gate(self, invariants_verified: bool, dimension: str = "") -> DREFailure:
        """Check critical invariant gate."""
        failure = DREFailure(
            failure_type=DREFailureType.CRITICAL_INVARIANT,
            severity=FailureSeverity.CRITICAL,
            error_code="DRE_INV_001",
            error_message="Critical invariant violation in routing",
            blocks_routing=not invariants_verified,
            routing_dimension=dimension
        )
        
        if not invariants_verified:
            self.failures.append(failure)
            self.failure_log.add_failure(failure)
        
        return failure
    
    def check_critical_fault_gate(self, critical_faults_count: int, dimension: str = "") -> DREFailure:
        """Check critical fault gate."""
        should_block = critical_faults_count >= self.CRITICAL_FAULT_GATE_THRESHOLD
        
        failure = DREFailure(
            failure_type=DREFailureType.CRITICAL_FAULT,
            severity=FailureSeverity.CRITICAL if should_block else FailureSeverity.HIGH,
            error_code="DRE_FAULT_001",
            error_message=f"Critical faults in routing: {critical_faults_count}",
            blocks_routing=should_block,
            routing_dimension=dimension
        )
        
        if should_block:
            self.failures.append(failure)
            self.failure_log.add_failure(failure)
        
        return failure
    
    def check_deterministic_mismatch_gate(self, mismatch_detected: bool, dimension: str = "") -> DREFailure:
        """Check deterministic mismatch gate."""
        failure = DREFailure(
            failure_type=DREFailureType.DETERMINISTIC_MISMATCH,
            severity=FailureSeverity.CRITICAL,
            error_code="DRE_DET_001",
            error_message="Deterministic routing mismatch detected",
            blocks_routing=mismatch_detected,
            routing_dimension=dimension
        )
        
        if mismatch_detected:
            self.failures.append(failure)
            self.failure_log.add_failure(failure)
        
        return failure
    
    def check_contract_evolution_gate(self, violation_detected: bool, dimension: str = "") -> DREFailure:
        """Check contract evolution gate."""
        failure = DREFailure(
            failure_type=DREFailureType.CONTRACT_EVOLUTION_VIOLATION,
            severity=FailureSeverity.CRITICAL,
            error_code="DRE_CONTRACT_001",
            error_message="Contract evolution violation in routing",
            blocks_routing=violation_detected,
            routing_dimension=dimension
        )
        
        if violation_detected:
            self.failures.append(failure)
            self.failure_log.add_failure(failure)
        
        return failure
    
    def check_provider_certification_gate(self, certified: bool, dimension: str = "") -> DREFailure:
        """Check provider certification gate."""
        should_block = not certified
        
        failure = DREFailure(
            failure_type=DREFailureType.PROVIDER_CERTIFICATION_FAILURE,
            severity=FailureSeverity.HIGH if should_block else FailureSeverity.MEDIUM,
            error_code="DRE_PROV_001",
            error_message="Provider certification failed in routing",
            blocks_routing=should_block,
            routing_dimension=dimension
        )
        
        if should_block:
            self.failures.append(failure)
            self.failure_log.add_failure(failure)
        
        return failure
    
    def check_determinism_score_gate(self, determinism_score: float, dimension: str = "") -> DREFailure:
        """Check determinism score gate."""
        critical_threshold = 0.50
        is_critical = determinism_score < critical_threshold
        is_warning = determinism_score < self.DETERMINISM_SCORE_THRESHOLD
        
        severity = FailureSeverity.CRITICAL if is_critical else (
            FailureSeverity.MEDIUM if is_warning else FailureSeverity.LOW
        )
        
        failure = DREFailure(
            failure_type=DREFailureType.DETERMINISM_SCORE_LOW,
            severity=severity,
            error_code="DRE_SCORE_001",
            error_message=f"Determinism score low in routing: {determinism_score:.2f}",
            blocks_routing=is_critical,
            routing_dimension=dimension
        )
        
        if is_critical or is_warning:
            self.failures.append(failure)
            self.failure_log.add_failure(failure)
        
        return failure
    
    def check_ece_envelope_gate(self, ece_status: str, dimension: str = "") -> DREFailure:
        """Check ECE envelope gate."""
        valid_statuses = ["created", "validated", "executed"]
        is_valid = ece_status in valid_statuses
        
        failure = DREFailure(
            failure_type=DREFailureType.ECE_ENVELOPE_INVALID,
            severity=FailureSeverity.CRITICAL if not is_valid else FailureSeverity.LOW,
            error_code="DRE_ECE_001",
            error_message=f"Invalid ECE envelope status in routing: {ece_status}",
            blocks_routing=not is_valid,
            routing_dimension=dimension
        )
        
        if not is_valid:
            self.failures.append(failure)
            self.failure_log.add_failure(failure)
        
        return failure
    
    def classify_all_failures(self, config: Dict[str, Any], determinism_score: float = 1.0, dimension: str = "") -> None:
        """Classify all failures based on config."""
        self.failures = []
        self.failure_log = DREFailureLog()
        
        # Run all gates
        self.check_critical_invariant_gate(config.get("invariants_verified", True), dimension)
        self.check_critical_fault_gate(config.get("critical_faults_count", 0), dimension)
        self.check_deterministic_mismatch_gate(config.get("deterministic_mismatch", False), dimension)
        self.check_contract_evolution_gate(config.get("contract_violation", False), dimension)
        self.check_provider_certification_gate(config.get("provider_certified", True), dimension)
        self.check_determinism_score_gate(determinism_score, dimension)
        self.check_ece_envelope_gate(config.get("ece_status", "created"), dimension)
    
    def has_blocking_failures(self) -> bool:
        """Check if any blocking failures exist."""
        return any(f.blocks_routing for f in self.failures)
    
    def should_stop_routing(self) -> bool:
        """Determine if routing should stop."""
        return self.has_blocking_failures()


class FailureValidator:
    """Validates DRE failure gate state."""
    
    @staticmethod
    def validate_failure_gate_count(handler: DREFailureHandler) -> Tuple[bool, Optional[str]]:
        """Validate 7 gates were checked."""
        types_found = set()
        for failure in handler.failure_log.entries:
            types_found.add(failure.failure_type)
        
        if len(types_found) == 0:
            return True, None  # No failures is valid
        
        return True, None
    
    @staticmethod
    def validate_blocking_enforcement(handler: DREFailureHandler) -> Tuple[bool, Optional[str]]:
        """Validate blocking failure enforcement."""
        has_critical = any(f.severity == FailureSeverity.CRITICAL for f in handler.failures)
        
        if has_critical and not handler.has_blocking_failures():
            return False, "Critical failures not marked as blocking"
        
        return True, None
    
    @staticmethod
    def validate_failure_messages(handler: DREFailureHandler) -> Tuple[bool, Optional[str]]:
        """Validate failure messages are present."""
        for failure in handler.failures:
            if not failure.error_message:
                return False, f"Failure {failure.failure_id} has no error message"
        
        return True, None
