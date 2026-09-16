"""ODE Invariant Engine - Evaluate determinism invariants."""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any, Tuple
from enum import Enum
import uuid
from datetime import datetime
import json


class InvariantType(str, Enum):
    """Types of determinism invariants."""
    ROUTING_DETERMINISM = "routing_determinism"
    SCHEDULING_DETERMINISM = "scheduling_determinism"
    ENVELOPE_DETERMINISM = "envelope_determinism"
    REPLAY_DETERMINISM = "replay_determinism"
    CYCLE_TO_CYCLE = "cycle_to_cycle"


@dataclass
class InvariantViolation:
    """Record of invariant violation."""
    violation_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    invariant_type: str = ""
    cycle_index: int = 0
    violation_message: str = ""
    severity: str = "low"
    blocking: bool = False
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "violation_id": self.violation_id,
            "invariant_type": self.invariant_type,
            "cycle_index": self.cycle_index,
            "violation_message": self.violation_message,
            "severity": self.severity,
            "blocking": self.blocking,
            "timestamp": self.timestamp,
        }


@dataclass
class InvariantLog:
    """Log of invariant violations."""
    entries: List[InvariantViolation] = field(default_factory=list)
    entry_count: int = 0
    
    def add_violation(self, violation: InvariantViolation) -> None:
        """Add violation entry."""
        self.entries.append(violation)
        self.entry_count += 1
    
    def get_blocking_violations(self) -> List[InvariantViolation]:
        """Get blocking violations."""
        return [v for v in self.entries if v.blocking]
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "entries": [v.to_dict() for v in self.entries],
            "entry_count": self.entry_count,
        }


class ODEInvariantEngine:
    """Evaluate determinism invariants."""
    
    def __init__(self):
        """Initialize invariant engine."""
        self.invariant_log = InvariantLog()
        self.routing_baseline = None
        self.scheduling_baseline = None
        self.envelope_baseline = None
        self.replay_baseline = None
        self.previous_cycle_determinism = None
    
    def check_routing_determinism_invariant(self, routing_strategy: str, cycle_index: int) -> Tuple[bool, Optional[InvariantViolation]]:
        """Check routing determinism invariant."""
        if self.routing_baseline is None:
            self.routing_baseline = routing_strategy
            return True, None
        
        if self.routing_baseline != routing_strategy:
            violation = InvariantViolation(
                invariant_type=InvariantType.ROUTING_DETERMINISM.value,
                cycle_index=cycle_index,
                violation_message=f"Routing strategy changed from {self.routing_baseline} to {routing_strategy}",
                severity="high",
                blocking=True,
            )
            self.invariant_log.add_violation(violation)
            return False, violation
        
        return True, None
    
    def check_scheduling_determinism_invariant(self, stage_index: int, cycle_index: int) -> Tuple[bool, Optional[InvariantViolation]]:
        """Check scheduling determinism invariant."""
        if self.scheduling_baseline is None:
            self.scheduling_baseline = stage_index
            return True, None
        
        if stage_index < self.scheduling_baseline:
            violation = InvariantViolation(
                invariant_type=InvariantType.SCHEDULING_DETERMINISM.value,
                cycle_index=cycle_index,
                violation_message=f"Stage index regressed from {self.scheduling_baseline} to {stage_index}",
                severity="critical",
                blocking=True,
            )
            self.invariant_log.add_violation(violation)
            return False, violation
        
        return True, None
    
    def check_envelope_determinism_invariant(self, envelope_hash: str, cycle_index: int) -> Tuple[bool, Optional[InvariantViolation]]:
        """Check envelope determinism invariant."""
        if self.envelope_baseline is None:
            self.envelope_baseline = envelope_hash
            return True, None
        
        if self.envelope_baseline != envelope_hash:
            violation = InvariantViolation(
                invariant_type=InvariantType.ENVELOPE_DETERMINISM.value,
                cycle_index=cycle_index,
                violation_message="Envelope hash mismatch detected",
                severity="critical",
                blocking=True,
            )
            self.invariant_log.add_violation(violation)
            return False, violation
        
        return True, None
    
    def check_replay_determinism_invariant(self, replay_aligned: bool, cycle_index: int) -> Tuple[bool, Optional[InvariantViolation]]:
        """Check replay determinism invariant."""
        if self.replay_baseline is None:
            self.replay_baseline = replay_aligned
            return True, None
        
        if self.replay_baseline != replay_aligned:
            violation = InvariantViolation(
                invariant_type=InvariantType.REPLAY_DETERMINISM.value,
                cycle_index=cycle_index,
                violation_message="Replay alignment status changed",
                severity="high",
                blocking=True,
            )
            self.invariant_log.add_violation(violation)
            return False, violation
        
        return True, None
    
    def check_cycle_to_cycle_invariant(self, determinism_score: float, cycle_index: int) -> Tuple[bool, Optional[InvariantViolation]]:
        """Check cycle-to-cycle determinism invariant."""
        if self.previous_cycle_determinism is None:
            self.previous_cycle_determinism = determinism_score
            return True, None
        
        score_delta = abs(determinism_score - self.previous_cycle_determinism)
        
        if score_delta > 0.25:
            violation = InvariantViolation(
                invariant_type=InvariantType.CYCLE_TO_CYCLE.value,
                cycle_index=cycle_index,
                violation_message=f"Determinism score dropped by {score_delta:.2f}",
                severity="high",
                blocking=False,
            )
            self.invariant_log.add_violation(violation)
            self.previous_cycle_determinism = determinism_score
            return False, violation
        
        self.previous_cycle_determinism = determinism_score
        return True, None
    
    def check_all_invariants(self, routing_strategy: str, stage_index: int, envelope_hash: str, 
                            replay_aligned: bool, determinism_score: float, cycle_index: int) -> List[InvariantViolation]:
        """Check all invariants."""
        violations = []
        
        _, v1 = self.check_routing_determinism_invariant(routing_strategy, cycle_index)
        if v1:
            violations.append(v1)
        
        _, v2 = self.check_scheduling_determinism_invariant(stage_index, cycle_index)
        if v2:
            violations.append(v2)
        
        _, v3 = self.check_envelope_determinism_invariant(envelope_hash, cycle_index)
        if v3:
            violations.append(v3)
        
        _, v4 = self.check_replay_determinism_invariant(replay_aligned, cycle_index)
        if v4:
            violations.append(v4)
        
        _, v5 = self.check_cycle_to_cycle_invariant(determinism_score, cycle_index)
        if v5:
            violations.append(v5)
        
        return violations
    
    def has_blocking_violations(self) -> bool:
        """Check if any blocking violations exist."""
        return len(self.invariant_log.get_blocking_violations()) > 0


class ODEInvariantEngineValidator:
    """Validator for invariant engine."""
    
    @staticmethod
    def validate_violation(violation: InvariantViolation) -> tuple:
        """Validate invariant violation."""
        if not violation.invariant_type:
            return False, "Invariant type required"
        if violation.severity not in ["low", "medium", "high", "critical"]:
            return False, f"Invalid severity: {violation.severity}"
        return True, None
    
    @staticmethod
    def validate_invariant_log(log: InvariantLog) -> tuple:
        """Validate invariant log."""
        for entry in log.entries:
            passed, error = ODEInvariantEngineValidator.validate_violation(entry)
            if not passed:
                return False, error
        return True, None
