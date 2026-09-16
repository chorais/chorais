"""
RDBC 1.0: Replay Determinism Boundaries Contract - Runtime Integration Module

Orchestrates replay determinism pipeline with three-tier audit logging.
"""

from dataclasses import dataclass, field
from enum import Enum
from typing import Optional, Tuple, List, Dict, Any
from datetime import datetime
import hashlib
import json

from cognition.replay.replay_envelope import (
    ReplayEnvelope, ReplayEnvelopeBuilder, ProviderDeterminismType, MismatchType
)
from cognition.replay.replay_classifier import ReplayClassifier
from cognition.replay.replay_validator import ReplayValidator, ComprehensiveReplayValidator
from cognition.replay.replay_drift import ComprehensiveDriftDetector


class ReplayLogEventType(Enum):
    """Replay determinism log event types."""
    REPLAY_STARTED = "REPLAY_STARTED"
    REPLAY_CLASSIFIED = "REPLAY_CLASSIFIED"
    REPLAY_VALIDATED = "REPLAY_VALIDATED"
    MISMATCH_DETECTED = "MISMATCH_DETECTED"
    DRIFT_DETECTED = "DRIFT_DETECTED"
    REPLAY_SUCCESS = "REPLAY_SUCCESS"


@dataclass
class ReplayDeterminismLogEntry:
    """Replay determinism log entry."""
    memory_id: str
    envelope_id: str
    event_type: ReplayLogEventType
    replay_id: str
    provider_type: str
    determinism_score: float
    success: bool
    error_code: Optional[str] = None
    error_message: Optional[str] = None
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "memory_id": self.memory_id,
            "envelope_id": self.envelope_id,
            "event_type": self.event_type.value,
            "replay_id": self.replay_id,
            "provider_type": self.provider_type,
            "determinism_score": self.determinism_score,
            "success": self.success,
            "error_code": self.error_code,
            "error_message": self.error_message,
            "timestamp": self.timestamp
        }


@dataclass
class ReplayMismatchLogEntry:
    """Replay mismatch detection log entry."""
    memory_id: str
    envelope_id: str
    replay_id: str
    mismatch_type: str
    original_trace_hash: str
    replay_trace_hash: str
    error_code: Optional[str] = None
    error_message: Optional[str] = None
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "memory_id": self.memory_id,
            "envelope_id": self.envelope_id,
            "replay_id": self.replay_id,
            "mismatch_type": self.mismatch_type,
            "original_trace_hash": self.original_trace_hash,
            "replay_trace_hash": self.replay_trace_hash,
            "error_code": self.error_code,
            "error_message": self.error_message,
            "timestamp": self.timestamp
        }


@dataclass
class ReplayDriftLogEntry:
    """Replay drift detection log entry."""
    memory_id: str
    envelope_id: str
    replay_id: str
    drift_indicators: List[Dict[str, Any]] = field(default_factory=list)
    combined_variance_percent: float = 0.0
    error_codes: List[str] = field(default_factory=list)
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "memory_id": self.memory_id,
            "envelope_id": self.envelope_id,
            "replay_id": self.replay_id,
            "drift_indicators": self.drift_indicators,
            "combined_variance_percent": self.combined_variance_percent,
            "error_codes": self.error_codes,
            "timestamp": self.timestamp
        }


class ReplayDeterminismExecutor:
    """Orchestrates replay determinism pipeline."""
    
    def __init__(self):
        self.replay_determinism_log: List[ReplayDeterminismLogEntry] = []
        self.replay_mismatch_log: List[ReplayMismatchLogEntry] = []
        self.replay_drift_log: List[ReplayDriftLogEntry] = []
    
    def classify_provider(
        self,
        provider_name: str,
        temperature: Optional[float] = None,
        seed: Optional[int] = None
    ) -> Tuple[bool, ProviderDeterminismType, Optional[str]]:
        """Classify provider and return determinism type."""
        return ReplayClassifier.classify_provider(provider_name, temperature, seed)
    
    def compute_trace_hash(self, trace_content: str) -> str:
        """Compute SHA-256 trace hash."""
        if isinstance(trace_content, str):
            trace_bytes = trace_content.encode('utf-8')
        else:
            trace_bytes = trace_content
        
        return hashlib.sha256(trace_bytes).hexdigest()
    
    def validate_replay_complete(
        self,
        original_trace: str,
        replay_trace: str,
        provider_name: str,
        envelope_id: str,
        temperature: Optional[float] = None,
        seed: Optional[int] = None
    ) -> Tuple[bool, ReplayEnvelope, Optional[str]]:
        """
        Complete replay validation pipeline.
        Returns (success, envelope, error_code).
        """
        # Step 1: Classify provider
        success, determinism_type, error_code = self.classify_provider(
            provider_name, temperature, seed
        )
        
        if not success:
            envelope = ReplayEnvelopeBuilder().with_provider_type(determinism_type).build()
            envelope.envelope_id = envelope_id
            envelope.error_code = error_code
            return False, envelope, error_code
        
        # Step 2: Compute trace hashes
        original_hash = self.compute_trace_hash(original_trace)
        replay_hash = self.compute_trace_hash(replay_trace)
        
        # Step 3: Create envelope
        envelope = (ReplayEnvelopeBuilder()
                   .with_trace_hashes(original_hash, replay_hash)
                   .with_provider_type(determinism_type)
                   .with_envelope_id(envelope_id)
                   .build())
        
        # Step 4: Validate envelope
        validation_result = ComprehensiveReplayValidator.validate_complete_replay(
            envelope, determinism_type
        )
        
        # Log determinism event
        log_entry = ReplayDeterminismLogEntry(
            memory_id=f"replay_determinism_{envelope_id}",
            envelope_id=envelope_id,
            event_type=ReplayLogEventType.REPLAY_VALIDATED,
            replay_id=envelope.replay_id,
            provider_type=determinism_type.value,
            determinism_score=envelope.determinism_score,
            success=validation_result.valid,
            error_code=validation_result.error_code
        )
        self.replay_determinism_log.append(log_entry)
        
        # Log mismatch if present
        if not validation_result.valid and validation_result.mismatch_type != MismatchType.NONE:
            mismatch_entry = ReplayMismatchLogEntry(
                memory_id=f"replay_mismatch_{envelope_id}",
                envelope_id=envelope_id,
                replay_id=envelope.replay_id,
                mismatch_type=validation_result.mismatch_type.value,
                original_trace_hash=original_hash,
                replay_trace_hash=replay_hash,
                error_code=validation_result.error_code
            )
            self.replay_mismatch_log.append(mismatch_entry)
        
        return validation_result.valid, envelope, validation_result.error_code
    
    def detect_drift_complete(
        self,
        envelope_id: str,
        replay_id: str,
        original_latency_ms: Optional[float] = None,
        replay_latency_ms: Optional[float] = None,
        original_tokens: Optional[int] = None,
        replay_tokens: Optional[int] = None,
        original_safety_level: Optional[int] = None,
        replay_safety_level: Optional[int] = None,
        original_memory_count: Optional[int] = None,
        replay_memory_count: Optional[int] = None,
        original_tool_status: Optional[str] = None,
        replay_tool_status: Optional[str] = None
    ) -> Tuple[bool, List[str], float]:
        """
        Detect all drift indicators.
        Returns (has_drift, error_codes, combined_variance).
        """
        has_drift, error_codes, combined_variance = ComprehensiveDriftDetector.detect_all_drift(
            original_latency_ms, replay_latency_ms,
            original_tokens, replay_tokens,
            original_safety_level, replay_safety_level,
            original_memory_count, replay_memory_count,
            original_tool_status, replay_tool_status
        )
        
        # Log drift if detected
        if has_drift:
            drift_entry = ReplayDriftLogEntry(
                memory_id=f"replay_drift_{envelope_id}",
                envelope_id=envelope_id,
                replay_id=replay_id,
                combined_variance_percent=combined_variance,
                error_codes=error_codes
            )
            self.replay_drift_log.append(drift_entry)
        
        return has_drift, error_codes, combined_variance
    
    def get_replay_determinism_log(self) -> List[Dict[str, Any]]:
        """Get determinism log entries as dicts."""
        return [entry.to_dict() for entry in self.replay_determinism_log]
    
    def get_replay_mismatch_log(self) -> List[Dict[str, Any]]:
        """Get mismatch log entries as dicts."""
        return [entry.to_dict() for entry in self.replay_mismatch_log]
    
    def get_replay_drift_log(self) -> List[Dict[str, Any]]:
        """Get drift log entries as dicts."""
        return [entry.to_dict() for entry in self.replay_drift_log]
    
    def get_envelope_audit_trail(self, envelope_id: str) -> Dict[str, Any]:
        """Get complete audit trail for envelope."""
        return {
            "envelope_id": envelope_id,
            "determinism_events": [e.to_dict() for e in self.replay_determinism_log if e.envelope_id == envelope_id],
            "mismatches": [e.to_dict() for e in self.replay_mismatch_log if e.envelope_id == envelope_id],
            "drift_indicators": [e.to_dict() for e in self.replay_drift_log if e.envelope_id == envelope_id]
        }


class RuntimeIntegrationValidator:
    """Validates runtime integration components."""
    
    @staticmethod
    def validate_determinism_log_entry(entry: ReplayDeterminismLogEntry) -> bool:
        """Validate determinism log entry."""
        if not isinstance(entry, ReplayDeterminismLogEntry):
            return False
        
        if not entry.envelope_id or not entry.replay_id:
            return False
        
        if not (0.0 <= entry.determinism_score <= 1.0):
            return False
        
        return True
    
    @staticmethod
    def validate_mismatch_log_entry(entry: ReplayMismatchLogEntry) -> bool:
        """Validate mismatch log entry."""
        if not isinstance(entry, ReplayMismatchLogEntry):
            return False
        
        if not entry.envelope_id or not entry.replay_id:
            return False
        
        if not entry.original_trace_hash or not entry.replay_trace_hash:
            return False
        
        return True
    
    @staticmethod
    def validate_drift_log_entry(entry: ReplayDriftLogEntry) -> bool:
        """Validate drift log entry."""
        if not isinstance(entry, ReplayDriftLogEntry):
            return False
        
        if not entry.envelope_id or not entry.replay_id:
            return False
        
        if not (0.0 <= entry.combined_variance_percent <= 100.0):
            return False
        
        return True
