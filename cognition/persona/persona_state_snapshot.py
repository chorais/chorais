"""
CEPS 1.0: Cross-Envelope Persona State Contract - State Snapshot Module

Defines canonical persona state snapshot with immutable versioning and
deterministic state capture across envelope boundaries.
"""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Dict, Optional, Any
import json
import uuid
import hashlib


class BehaviourMode(Enum):
    """Canonical behaviour modes for persona state."""
    REACTIVE = "REACTIVE"
    PROACTIVE = "PROACTIVE"
    DEFENSIVE = "DEFENSIVE"
    EXPLORATORY = "EXPLORATORY"


class RiskLevel(Enum):
    """Canonical risk levels for persona state."""
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"
    CRITICAL = "CRITICAL"


class ConfidenceBias(Enum):
    """Canonical confidence bias modes."""
    CONSERVATIVE = "CONSERVATIVE"
    MODERATE = "MODERATE"
    AGGRESSIVE = "AGGRESSIVE"


@dataclass
class BehaviourState:
    """Canonical behaviour state definition."""
    intent: str
    mode: BehaviourMode
    risk_level: RiskLevel
    confidence_bias: ConfidenceBias
    
    def __post_init__(self):
        if not isinstance(self.intent, str) or len(self.intent) == 0:
            raise ValueError("intent must be non-empty string")
        if len(self.intent) > 500:
            raise ValueError("intent must be <= 500 characters")
        if not isinstance(self.mode, BehaviourMode):
            raise ValueError("mode must be BehaviourMode enum")
        if not isinstance(self.risk_level, RiskLevel):
            raise ValueError("risk_level must be RiskLevel enum")
        if not isinstance(self.confidence_bias, ConfidenceBias):
            raise ValueError("confidence_bias must be ConfidenceBias enum")
    
    def to_dict(self) -> Dict[str, str]:
        """Convert to dictionary for JSON serialization."""
        return {
            "intent": self.intent,
            "mode": self.mode.value,
            "risk_level": self.risk_level.value,
            "confidence_bias": self.confidence_bias.value
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, str]) -> "BehaviourState":
        """Create from dictionary."""
        return cls(
            intent=data["intent"],
            mode=BehaviourMode(data["mode"]),
            risk_level=RiskLevel(data["risk_level"]),
            confidence_bias=ConfidenceBias(data["confidence_bias"])
        )


@dataclass
class PersonaStateSnapshot:
    """CEPS 1.0 canonical persona state snapshot."""
    persona_id: str
    persona_version: str  # semantic version or SHA-256
    behaviour_state: BehaviourState
    state_timestamp: str  # ISO-8601
    mutation_source_envelope_id: Optional[str] = None
    snapshot_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    
    def __post_init__(self):
        if not isinstance(self.persona_id, str) or len(self.persona_id) == 0:
            raise ValueError("persona_id must be non-empty string")
        if not isinstance(self.persona_version, str) or len(self.persona_version) == 0:
            raise ValueError("persona_version must be non-empty string")
        if not isinstance(self.behaviour_state, BehaviourState):
            raise ValueError("behaviour_state must be BehaviourState instance")
        if not isinstance(self.state_timestamp, str) or len(self.state_timestamp) == 0:
            raise ValueError("state_timestamp must be non-empty ISO-8601 string")
        # Validate ISO-8601 format
        try:
            datetime.fromisoformat(self.state_timestamp.replace('Z', '+00:00'))
        except ValueError:
            raise ValueError("state_timestamp must be valid ISO-8601 format")
        if self.mutation_source_envelope_id is not None:
            if not isinstance(self.mutation_source_envelope_id, str):
                raise ValueError("mutation_source_envelope_id must be string or None")
        self.snapshot_id = str(self.snapshot_id)
    
    def is_version_semantic(self) -> bool:
        """Check if version is semantic version format (x.y.z)."""
        parts = self.persona_version.split('.')
        if len(parts) != 3:
            return False
        try:
            for part in parts:
                int(part)
            return True
        except ValueError:
            return False
    
    def is_version_hash(self) -> bool:
        """Check if version is SHA-256 hash format."""
        return len(self.persona_version) == 64 and all(c in '0123456789abcdef' for c in self.persona_version.lower())
    
    def compute_snapshot_hash(self) -> str:
        """Compute SHA-256 hash of snapshot state for integrity."""
        state_dict = {
            "persona_id": self.persona_id,
            "persona_version": self.persona_version,
            "behaviour_state": self.behaviour_state.to_dict(),
            "state_timestamp": self.state_timestamp
        }
        state_json = json.dumps(state_dict, sort_keys=True)
        return hashlib.sha256(state_json.encode()).hexdigest()
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary for JSON serialization."""
        return {
            "persona_id": self.persona_id,
            "persona_version": self.persona_version,
            "behaviour_state": self.behaviour_state.to_dict(),
            "state_timestamp": self.state_timestamp,
            "mutation_source_envelope_id": self.mutation_source_envelope_id,
            "snapshot_id": self.snapshot_id
        }
    
    def to_json(self) -> str:
        """Serialize to JSON."""
        return json.dumps(self.to_dict())
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "PersonaStateSnapshot":
        """Create from dictionary."""
        return cls(
            persona_id=data["persona_id"],
            persona_version=data["persona_version"],
            behaviour_state=BehaviourState.from_dict(data["behaviour_state"]),
            state_timestamp=data["state_timestamp"],
            mutation_source_envelope_id=data.get("mutation_source_envelope_id"),
            snapshot_id=data.get("snapshot_id", str(uuid.uuid4()))
        )


class PersonaStateSnapshotValidator:
    """Validates persona state snapshots against CEPS 1.0 requirements."""
    
    @staticmethod
    def validate_snapshot_consistency(snapshot: PersonaStateSnapshot) -> bool:
        """Validate snapshot internal consistency."""
        if not isinstance(snapshot, PersonaStateSnapshot):
            return False
        if not snapshot.persona_id or not snapshot.persona_version:
            return False
        if not snapshot.is_version_semantic() and not snapshot.is_version_hash():
            return False
        return True
    
    @staticmethod
    def validate_timestamp_ordering(earlier: PersonaStateSnapshot, later: PersonaStateSnapshot) -> bool:
        """Validate that earlier snapshot timestamp <= later snapshot timestamp."""
        earlier_dt = datetime.fromisoformat(earlier.state_timestamp.replace('Z', '+00:00'))
        later_dt = datetime.fromisoformat(later.state_timestamp.replace('Z', '+00:00'))
        return earlier_dt <= later_dt
    
    @staticmethod
    def validate_version_progression(earlier_version: str, later_version: str) -> bool:
        """Validate that version progresses correctly (semantic or hash)."""
        # For semantic versions: compare numerically
        if '.' in earlier_version and '.' in later_version:
            try:
                earlier_parts = [int(x) for x in earlier_version.split('.')]
                later_parts = [int(x) for x in later_version.split('.')]
                return later_parts >= earlier_parts
            except ValueError:
                pass
        # For hash versions: must be different (represents content change)
        if len(earlier_version) == 64 and len(later_version) == 64:
            return earlier_version != later_version
        # Mixed format not allowed for progression check
        return False
