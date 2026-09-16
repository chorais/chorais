"""OVC Failure Classifier - Orchestration failure types and severity."""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple
from enum import Enum
import uuid
from datetime import datetime


class OVCFailureType(str, Enum):
    """OVC failure types."""
    ORCHESTRATION_MISMATCH = "orchestration_mismatch"
    REPLAY_DRIFT = "replay_drift"
    ENVELOPE_MISMATCH = "envelope_mismatch"
    GATE_PROPAGATION_FAILURE = "gate_propagation_failure"
    GRAPH_ALIGNMENT_FAILURE = "graph_alignment_failure"
    DETERMINISM_FAILURE = "determinism_failure"
    ROUTING_MISMATCH = "routing_mismatch"
    SCHEDULE_MISMATCH = "schedule_mismatch"


class FailureSeverity(str, Enum):
    """Failure severity levels."""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


@dataclass
class OVCFailure:
    """Single OVC failure."""
    failure_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    failure_type: OVCFailureType = OVCFailureType.ORCHESTRATION_MISMATCH
    severity: FailureSeverity = FailureSeverity.MEDIUM
    error_code: str = "OVC_001"
    error_message: str = ""
    layer: Optional[str] = None
    subsystem: Optional[str] = None
    blocks_orchestration: bool = False
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict:
        """Convert to dictionary."""
        return {
            "failure_id": self.failure_id,
            "failure_type": self.failure_type.value,
            "severity": self.severity.value,
            "error_code": self.error_code,
            "error_message": self.error_message,
            "layer": self.layer,
            "subsystem": self.subsystem,
            "blocks_orchestration": self.blocks_orchestration,
            "timestamp": self.timestamp,
        }


@dataclass
class OVCFailureLog:
    """Log of OVC failures."""
    entries: List[OVCFailure] = field(default_factory=list)
    
    def add_failure(self, failure: OVCFailure) -> None:
        """Add failure to log."""
        self.entries.append(failure)
    
    def to_dict(self) -> Dict:
        """Convert to dictionary."""
        return {
            "failure_count": len(self.entries),
            "failures": [f.to_dict() for f in self.entries],
        }


class OVCFailureClassifier:
    """Classifier for OVC failures."""
    
    CRITICAL_THRESHOLD = 0.80
    
    def __init__(self):
        """Initialize classifier."""
        self.failures: List[OVCFailure] = []
        self.failure_log = OVCFailureLog()
    
    def check_orchestration_alignment(
        self,
        rol_aligned: bool,
        mes_aligned: bool,
        dre_aligned: bool,
        layer: str = "",
        subsystem: str = "",
    ) -> OVCFailure:
        """Check orchestration layer alignment."""
        is_failure = not (rol_aligned and mes_aligned and dre_aligned)
        
        failure = OVCFailure(
            failure_type=OVCFailureType.ORCHESTRATION_MISMATCH,
            severity=FailureSeverity.CRITICAL if is_failure else FailureSeverity.LOW,
            error_code="OVC_ALIGN_001",
            error_message=f"Orchestration alignment check: ROL={rol_aligned}, MES={mes_aligned}, DRE={dre_aligned}",
            layer=layer,
            subsystem=subsystem,
            blocks_orchestration=is_failure,
        )
        
        if is_failure:
            self.failures.append(failure)
            self.failure_log.add_failure(failure)
        
        return failure
    
    def check_replay_determinism(
        self,
        determinism_score: float,
        cycle: int = 0,
    ) -> OVCFailure:
        """Check replay determinism score."""
        is_critical = determinism_score < 0.50
        is_warning = determinism_score < self.CRITICAL_THRESHOLD
        
        severity = FailureSeverity.CRITICAL if is_critical else (
            FailureSeverity.MEDIUM if is_warning else FailureSeverity.LOW
        )
        
        failure = OVCFailure(
            failure_type=OVCFailureType.REPLAY_DRIFT,
            severity=severity,
            error_code="OVC_REPLAY_001",
            error_message=f"Replay determinism score: {determinism_score:.2f} (cycle {cycle})",
            blocks_orchestration=is_critical,
        )
        
        if is_critical or is_warning:
            self.failures.append(failure)
            self.failure_log.add_failure(failure)
        
        return failure
    
    def check_envelope_consistency(
        self,
        rol_envelope_type: Optional[str],
        mes_envelope_type: Optional[str],
        dre_envelope_type: Optional[str],
    ) -> OVCFailure:
        """Check envelope consistency across layers."""
        envelopes = [rol_envelope_type, mes_envelope_type, dre_envelope_type]
        all_same = all(e == envelopes[0] for e in envelopes)
        
        failure = OVCFailure(
            failure_type=OVCFailureType.ENVELOPE_MISMATCH,
            severity=FailureSeverity.CRITICAL if not all_same else FailureSeverity.LOW,
            error_code="OVC_ENV_001",
            error_message=f"Envelope types: ROL={rol_envelope_type}, MES={mes_envelope_type}, DRE={dre_envelope_type}",
            blocks_orchestration=not all_same,
        )
        
        if not all_same:
            self.failures.append(failure)
            self.failure_log.add_failure(failure)
        
        return failure
    
    def check_failure_gate_propagation(
        self,
        rol_gates_propagated: bool,
        mes_gates_propagated: bool,
        dre_gates_propagated: bool,
    ) -> OVCFailure:
        """Check failure gate propagation."""
        all_propagated = rol_gates_propagated and mes_gates_propagated and dre_gates_propagated
        
        failure = OVCFailure(
            failure_type=OVCFailureType.GATE_PROPAGATION_FAILURE,
            severity=FailureSeverity.CRITICAL if not all_propagated else FailureSeverity.LOW,
            error_code="OVC_GATE_001",
            error_message=f"Gate propagation: ROL={rol_gates_propagated}, MES={mes_gates_propagated}, DRE={dre_gates_propagated}",
            blocks_orchestration=not all_propagated,
        )
        
        if not all_propagated:
            self.failures.append(failure)
            self.failure_log.add_failure(failure)
        
        return failure
    
    def check_graph_alignment(
        self,
        rol_graph_valid: bool,
        mes_graph_valid: bool,
        dre_graph_valid: bool,
    ) -> OVCFailure:
        """Check graph/schedule/routing alignment."""
        all_valid = rol_graph_valid and mes_graph_valid and dre_graph_valid
        
        failure = OVCFailure(
            failure_type=OVCFailureType.GRAPH_ALIGNMENT_FAILURE,
            severity=FailureSeverity.CRITICAL if not all_valid else FailureSeverity.LOW,
            error_code="OVC_GRAPH_001",
            error_message=f"Graph alignment: ROL={rol_graph_valid}, MES={mes_graph_valid}, DRE={dre_graph_valid}",
            blocks_orchestration=not all_valid,
        )
        
        if not all_valid:
            self.failures.append(failure)
            self.failure_log.add_failure(failure)
        
        return failure
    
    def check_determinism_verification(
        self,
        rol_deterministic: bool,
        mes_deterministic: bool,
        dre_deterministic: bool,
    ) -> OVCFailure:
        """Check determinism verification."""
        all_deterministic = rol_deterministic and mes_deterministic and dre_deterministic
        
        failure = OVCFailure(
            failure_type=OVCFailureType.DETERMINISM_FAILURE,
            severity=FailureSeverity.CRITICAL if not all_deterministic else FailureSeverity.LOW,
            error_code="OVC_DET_001",
            error_message=f"Determinism check: ROL={rol_deterministic}, MES={mes_deterministic}, DRE={dre_deterministic}",
            blocks_orchestration=not all_deterministic,
        )
        
        if not all_deterministic:
            self.failures.append(failure)
            self.failure_log.add_failure(failure)
        
        return failure
    
    def has_blocking_failures(self) -> bool:
        """Check if there are blocking failures."""
        return any(f.blocks_orchestration for f in self.failures)
    
    def should_stop_orchestration(self) -> bool:
        """Check if orchestration should stop."""
        return self.has_blocking_failures()
    
    def get_critical_failures(self) -> List[OVCFailure]:
        """Get all critical failures."""
        return [f for f in self.failures if f.severity == FailureSeverity.CRITICAL]
    
    def get_failure_summary(self) -> Dict:
        """Get failure summary."""
        critical = len(self.get_critical_failures())
        total = len(self.failures)
        
        return {
            "total_failures": total,
            "critical_failures": critical,
            "blocking_failures": sum(1 for f in self.failures if f.blocks_orchestration),
            "failure_types": list(set(f.failure_type.value for f in self.failures)),
        }


class OVCFailureValidator:
    """Validator for OVC failures."""
    
    @staticmethod
    def validate_failure_gate_count(classifier: OVCFailureClassifier) -> Tuple[bool, Optional[str]]:
        """Validate failure count is non-negative."""
        if len(classifier.failures) < 0:
            return False, "Negative failure count"
        return True, None
    
    @staticmethod
    def validate_blocking_enforcement(classifier: OVCFailureClassifier) -> Tuple[bool, Optional[str]]:
        """Validate blocking failures are marked correctly."""
        for failure in classifier.failures:
            if failure.severity == FailureSeverity.CRITICAL and not failure.blocks_orchestration:
                return False, f"Critical failure not marked as blocking: {failure.failure_id}"
        return True, None
    
    @staticmethod
    def validate_failure_messages(classifier: OVCFailureClassifier) -> Tuple[bool, Optional[str]]:
        """Validate all failures have messages."""
        for failure in classifier.failures:
            if not failure.error_message or len(failure.error_message) == 0:
                return False, f"Failure missing error message: {failure.failure_id}"
        return True, None
