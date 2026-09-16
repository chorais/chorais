"""
RDBC 1.0: Replay Determinism Boundaries Contract - Replay Validator Module

Validates replay determinism boundaries and mismatch detection.
"""

from dataclasses import dataclass
from enum import Enum
from typing import Optional, Tuple, Dict, Any
from cognition.replay.replay_envelope import (
    ReplayEnvelope, ProviderDeterminismType, MismatchType
)


class MismatchErrorCode(Enum):
    """Mismatch error codes."""
    DETERMINISTIC_BYTE_MISMATCH = "RDBC_MISMATCH_001"
    NON_DETERMINISTIC_SCHEMA_MISMATCH = "RDBC_MISMATCH_002"
    DETERMINISM_VALIDATION_ERROR = "RDBC_VALIDATION_001"
    ENVELOPE_VALIDATION_ERROR = "RDBC_VALIDATION_002"


@dataclass
class ReplayValidationResult:
    """Result of replay validation."""
    valid: bool
    error_code: Optional[str] = None
    error_message: Optional[str] = None
    mismatch_type: MismatchType = MismatchType.NONE
    
    def __bool__(self) -> bool:
        """Support bool() operator."""
        return self.valid
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "valid": self.valid,
            "error_code": self.error_code,
            "error_message": self.error_message,
            "mismatch_type": self.mismatch_type.value
        }


class ReplayValidator:
    """Validates replay determinism boundaries."""
    
    @staticmethod
    def validate_deterministic_boundary(
        original_trace_hash: str,
        replay_trace_hash: str
    ) -> Tuple[bool, Optional[str]]:
        """
        Validate deterministic replay boundary (byte-equal requirement).
        Returns (valid, error_code).
        """
        if original_trace_hash != replay_trace_hash:
            return False, MismatchErrorCode.DETERMINISTIC_BYTE_MISMATCH.value
        
        return True, None
    
    @staticmethod
    def validate_non_deterministic_boundary(
        replay_envelope: ReplayEnvelope
    ) -> Tuple[bool, Optional[str]]:
        """
        Validate non-deterministic replay boundary (schema-valid requirement).
        Returns (valid, error_code).
        """
        # For non-deterministic, we check if envelope is schema-valid
        if not isinstance(replay_envelope, ReplayEnvelope):
            return False, MismatchErrorCode.NON_DETERMINISTIC_SCHEMA_MISMATCH.value
        
        # Check required fields
        if not replay_envelope.replay_trace_hash:
            return False, MismatchErrorCode.NON_DETERMINISTIC_SCHEMA_MISMATCH.value
        
        return True, None
    
    @staticmethod
    def validate_replay_envelope(envelope: ReplayEnvelope) -> ReplayValidationResult:
        """
        Comprehensive replay envelope validation.
        Returns ReplayValidationResult.
        """
        if not isinstance(envelope, ReplayEnvelope):
            return ReplayValidationResult(
                valid=False,
                error_code=MismatchErrorCode.ENVELOPE_VALIDATION_ERROR.value,
                error_message="Invalid envelope type"
            )
        
        # Validate envelope fields
        if not envelope.replay_id:
            return ReplayValidationResult(
                valid=False,
                error_code=MismatchErrorCode.ENVELOPE_VALIDATION_ERROR.value,
                error_message="Missing replay_id"
            )
        
        if not envelope.original_trace_hash or not envelope.replay_trace_hash:
            return ReplayValidationResult(
                valid=False,
                error_code=MismatchErrorCode.ENVELOPE_VALIDATION_ERROR.value,
                error_message="Missing trace hashes"
            )
        
        if not (0.0 <= envelope.determinism_score <= 1.0):
            return ReplayValidationResult(
                valid=False,
                error_code=MismatchErrorCode.ENVELOPE_VALIDATION_ERROR.value,
                error_message="Invalid determinism score"
            )
        
        # Validate based on provider type
        if envelope.provider_type == ProviderDeterminismType.DETERMINISTIC:
            valid, error_code = ReplayValidator.validate_deterministic_boundary(
                envelope.original_trace_hash,
                envelope.replay_trace_hash
            )
            if not valid:
                envelope.mismatch_type = MismatchType.BYTE_MISMATCH
                return ReplayValidationResult(
                    valid=False,
                    error_code=error_code,
                    mismatch_type=MismatchType.BYTE_MISMATCH
                )
        else:
            valid, error_code = ReplayValidator.validate_non_deterministic_boundary(envelope)
            if not valid:
                envelope.mismatch_type = MismatchType.SCHEMA_MISMATCH
                return ReplayValidationResult(
                    valid=False,
                    error_code=error_code,
                    mismatch_type=MismatchType.SCHEMA_MISMATCH
                )
        
        # Check for drift
        if envelope.has_drift() and envelope.mismatch_type == MismatchType.NONE:
            envelope.mismatch_type = MismatchType.DRIFT_DETECTED
        
        return ReplayValidationResult(valid=True, mismatch_type=envelope.mismatch_type)
    
    @staticmethod
    def detect_mismatch(
        envelope: ReplayEnvelope,
        provider_type: ProviderDeterminismType
    ) -> Tuple[bool, Optional[str]]:
        """
        Detect determinism mismatch based on provider type.
        Returns (has_mismatch, error_code).
        """
        if provider_type == ProviderDeterminismType.DETERMINISTIC:
            if envelope.original_trace_hash != envelope.replay_trace_hash:
                return True, MismatchErrorCode.DETERMINISTIC_BYTE_MISMATCH.value
        else:
            # Non-deterministic: just check schema validity
            if not envelope.replay_trace_hash:
                return True, MismatchErrorCode.NON_DETERMINISTIC_SCHEMA_MISMATCH.value
        
        return False, None
    
    @staticmethod
    def compute_determinism_score_from_mismatch(
        has_mismatch: bool,
        drift_count: int = 0
    ) -> float:
        """
        Compute determinism score (0.0-1.0) from mismatch and drift.
        1.0 = perfect determinism
        <1.0 = drift or mismatch detected
        """
        if has_mismatch:
            return 0.0
        
        if drift_count == 0:
            return 1.0
        
        # Reduce score for each drift indicator (0.1 per indicator, min 0.1)
        reduction = drift_count * 0.1
        return max(0.1, 1.0 - reduction)


class ComprehensiveReplayValidator:
    """Comprehensive replay validation with full workflow."""
    
    @staticmethod
    def validate_complete_replay(
        envelope: ReplayEnvelope,
        provider_type: ProviderDeterminismType
    ) -> ReplayValidationResult:
        """
        Complete replay validation including envelope and determinism checks.
        Returns ReplayValidationResult.
        """
        # Validate envelope structure
        result = ReplayValidator.validate_replay_envelope(envelope)
        if not result.valid:
            return result
        
        # Detect mismatch based on provider type
        has_mismatch, error_code = ReplayValidator.detect_mismatch(envelope, provider_type)
        
        if has_mismatch:
            return ReplayValidationResult(
                valid=False,
                error_code=error_code,
                mismatch_type=MismatchType.BYTE_MISMATCH if provider_type == ProviderDeterminismType.DETERMINISTIC else MismatchType.SCHEMA_MISMATCH
            )
        
        # Compute final determinism score
        envelope.determinism_score = ReplayValidator.compute_determinism_score_from_mismatch(
            has_mismatch,
            len(envelope.drift_indicators)
        )
        
        return ReplayValidationResult(valid=True, mismatch_type=MismatchType.NONE)
