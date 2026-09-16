"""ODE Determinism Model - Determinism scoring and tracking."""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any
from enum import Enum
import uuid
from datetime import datetime
import json


@dataclass
class DeterminismInvariant:
    """Determinism invariant tracking."""
    invariant_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    invariant_type: str = ""
    violated: bool = False
    violation_message: str = ""
    cycle_detected: int = 0
    severity: str = "low"
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "invariant_id": self.invariant_id,
            "invariant_type": self.invariant_type,
            "violated": self.violated,
            "violation_message": self.violation_message,
            "cycle_detected": self.cycle_detected,
            "severity": self.severity,
            "timestamp": self.timestamp,
        }


@dataclass
class DeterminismEnvelope:
    """Determinism envelope state."""
    envelope_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    cycle_range_start: int = 0
    cycle_range_end: int = 0
    envelope_hash: str = ""
    determinism_scores: List[float] = field(default_factory=list)
    drift_history: List[float] = field(default_factory=list)
    replay_alignment_history: List[float] = field(default_factory=list)
    invariant_violations: List[str] = field(default_factory=list)
    certified: bool = False
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "envelope_id": self.envelope_id,
            "cycle_range_start": self.cycle_range_start,
            "cycle_range_end": self.cycle_range_end,
            "envelope_hash": self.envelope_hash,
            "determinism_scores_count": len(self.determinism_scores),
            "drift_history_count": len(self.drift_history),
            "replay_alignment_history_count": len(self.replay_alignment_history),
            "invariant_violations_count": len(self.invariant_violations),
            "certified": self.certified,
            "timestamp": self.timestamp,
        }


@dataclass
class DeterminismScore:
    """Multi-cycle determinism score."""
    determinism_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    cycle_index: int = 0
    determinism_score: float = 0.0
    routing_score: float = 0.0
    scheduling_score: float = 0.0
    envelope_score: float = 0.0
    replay_alignment_score: float = 0.0
    drift_score: float = 0.0
    invariants_satisfied: bool = True
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "determinism_id": self.determinism_id,
            "cycle_index": self.cycle_index,
            "determinism_score": self.determinism_score,
            "routing_score": self.routing_score,
            "scheduling_score": self.scheduling_score,
            "envelope_score": self.envelope_score,
            "replay_alignment_score": self.replay_alignment_score,
            "drift_score": self.drift_score,
            "invariants_satisfied": self.invariants_satisfied,
            "timestamp": self.timestamp,
        }
    
    def to_json(self) -> str:
        """Convert to JSON."""
        return json.dumps(self.to_dict(), sort_keys=True, separators=(',', ':'))


class DeterminismModelValidator:
    """Validator for determinism models."""
    
    @staticmethod
    def validate_determinism_score(score: DeterminismScore) -> tuple:
        """Validate determinism score."""
        if not 0.0 <= score.determinism_score <= 1.0:
            return False, f"Invalid determinism score: {score.determinism_score}"
        if not 0.0 <= score.routing_score <= 1.0:
            return False, f"Invalid routing score: {score.routing_score}"
        if not 0.0 <= score.scheduling_score <= 1.0:
            return False, f"Invalid scheduling score: {score.scheduling_score}"
        if not 0.0 <= score.envelope_score <= 1.0:
            return False, f"Invalid envelope score: {score.envelope_score}"
        if not 0.0 <= score.replay_alignment_score <= 1.0:
            return False, f"Invalid replay alignment score: {score.replay_alignment_score}"
        if not 0.0 <= score.drift_score <= 1.0:
            return False, f"Invalid drift score: {score.drift_score}"
        return True, None
    
    @staticmethod
    def validate_envelope(envelope: DeterminismEnvelope) -> tuple:
        """Validate determinism envelope."""
        if envelope.cycle_range_end < envelope.cycle_range_start:
            return False, "Cycle range end before start"
        return True, None
    
    @staticmethod
    def validate_invariant(invariant: DeterminismInvariant) -> tuple:
        """Validate determinism invariant."""
        if not invariant.invariant_type:
            return False, "Invariant type required"
        return True, None
