"""
RDBC 1.0: Replay Determinism Boundaries Contract - Replay Envelope Module

Defines canonical replay envelope (RDE 1.0) schema for determinism tracking.
"""

from dataclasses import dataclass, field
from enum import Enum
from typing import Optional, List, Dict, Any
from datetime import datetime
import uuid


class ProviderDeterminismType(Enum):
    """Provider determinism classification."""
    DETERMINISTIC = "deterministic"
    NON_DETERMINISTIC = "non_deterministic"


class MismatchType(Enum):
    """Replay mismatch types."""
    NONE = "none"
    BYTE_MISMATCH = "byte_mismatch"
    SCHEMA_MISMATCH = "schema_mismatch"
    DRIFT_DETECTED = "drift_detected"


@dataclass
class DriftIndicator:
    """Single drift indicator."""
    indicator_type: str  # "latency", "token_usage", "safety_level", etc.
    original_value: float
    replay_value: float
    variance_percent: float
    exceeded_threshold: bool = False
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "indicator_type": self.indicator_type,
            "original_value": self.original_value,
            "replay_value": self.replay_value,
            "variance_percent": self.variance_percent,
            "exceeded_threshold": self.exceeded_threshold
        }


@dataclass
class ReplayEnvelope:
    """Canonical replay envelope (RDE 1.0)."""
    replay_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    original_trace_hash: str = ""
    replay_trace_hash: str = ""
    provider_type: ProviderDeterminismType = ProviderDeterminismType.DETERMINISTIC
    determinism_score: float = 1.0
    mismatch_type: MismatchType = MismatchType.NONE
    drift_indicators: List[DriftIndicator] = field(default_factory=list)
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    envelope_id: Optional[str] = None
    error_code: Optional[str] = None
    error_message: Optional[str] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "replay_id": self.replay_id,
            "original_trace_hash": self.original_trace_hash,
            "replay_trace_hash": self.replay_trace_hash,
            "provider_type": self.provider_type.value,
            "determinism_score": self.determinism_score,
            "mismatch_type": self.mismatch_type.value,
            "drift_indicators": [d.to_dict() for d in self.drift_indicators],
            "timestamp": self.timestamp,
            "envelope_id": self.envelope_id,
            "error_code": self.error_code,
            "error_message": self.error_message
        }
    
    def to_json_dict(self) -> Dict[str, Any]:
        """Convert to JSON-serializable dictionary."""
        return self.to_dict()
    
    def is_deterministic_match(self) -> bool:
        """Check if replay matches original (deterministic criteria)."""
        if self.provider_type == ProviderDeterminismType.DETERMINISTIC:
            return self.original_trace_hash == self.replay_trace_hash and self.mismatch_type == MismatchType.NONE
        return self.mismatch_type == MismatchType.NONE
    
    def has_drift(self) -> bool:
        """Check if any drift was detected."""
        return len(self.drift_indicators) > 0 or self.mismatch_type == MismatchType.DRIFT_DETECTED


class ReplayEnvelopeBuilder:
    """Builder for replay envelopes."""
    
    def __init__(self):
        self.envelope = ReplayEnvelope()
    
    def with_replay_id(self, replay_id: str) -> "ReplayEnvelopeBuilder":
        """Set replay ID."""
        self.envelope.replay_id = replay_id
        return self
    
    def with_trace_hashes(self, original: str, replay: str) -> "ReplayEnvelopeBuilder":
        """Set original and replay trace hashes."""
        self.envelope.original_trace_hash = original
        self.envelope.replay_trace_hash = replay
        return self
    
    def with_provider_type(self, provider_type: ProviderDeterminismType) -> "ReplayEnvelopeBuilder":
        """Set provider determinism type."""
        self.envelope.provider_type = provider_type
        return self
    
    def with_determinism_score(self, score: float) -> "ReplayEnvelopeBuilder":
        """Set determinism score (0.0-1.0)."""
        self.envelope.determinism_score = max(0.0, min(1.0, score))
        return self
    
    def with_mismatch_type(self, mismatch_type: MismatchType) -> "ReplayEnvelopeBuilder":
        """Set mismatch type."""
        self.envelope.mismatch_type = mismatch_type
        return self
    
    def add_drift_indicator(self, indicator: DriftIndicator) -> "ReplayEnvelopeBuilder":
        """Add drift indicator."""
        self.envelope.drift_indicators.append(indicator)
        return self
    
    def with_envelope_id(self, envelope_id: str) -> "ReplayEnvelopeBuilder":
        """Set envelope ID."""
        self.envelope.envelope_id = envelope_id
        return self
    
    def with_error(self, error_code: str, error_message: str) -> "ReplayEnvelopeBuilder":
        """Set error details."""
        self.envelope.error_code = error_code
        self.envelope.error_message = error_message
        return self
    
    def build(self) -> ReplayEnvelope:
        """Build and return envelope."""
        return self.envelope


class ReplayEnvelopeValidator:
    """Validates replay envelopes."""
    
    @staticmethod
    def validate_replay_envelope(envelope: ReplayEnvelope) -> bool:
        """Validate complete envelope."""
        if not isinstance(envelope, ReplayEnvelope):
            return False
        
        if not envelope.replay_id:
            return False
        
        if not envelope.original_trace_hash or not envelope.replay_trace_hash:
            return False
        
        if not (0.0 <= envelope.determinism_score <= 1.0):
            return False
        
        if envelope.timestamp and not isinstance(envelope.timestamp, str):
            return False
        
        return True
    
    @staticmethod
    def validate_trace_hash(trace_hash: str) -> bool:
        """Validate trace hash (64-char hex SHA-256)."""
        if not isinstance(trace_hash, str):
            return False
        
        if len(trace_hash) != 64:
            return False
        
        return all(c in '0123456789abcdef' for c in trace_hash)
    
    @staticmethod
    def validate_determinism_score(score: float) -> bool:
        """Validate determinism score (0.0-1.0)."""
        if not isinstance(score, (int, float)):
            return False
        
        return 0.0 <= score <= 1.0
