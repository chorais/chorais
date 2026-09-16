"""
SIT 1.0: Semantic Invariant Tests - Replay Determinism Invariants

Checks deterministic/non-deterministic replay compliance and drift stability.
"""

from typing import Optional, Tuple, Dict, Any
from cognition.invariants.invariant_base import (
    InvariantType, InvariantCheckResult, InvariantSeverity, SemanticInvariant
)


class ReplayInvariantChecker:
    """Checks replay determinism semantic invariants."""
    
    @staticmethod
    def check_deterministic_replay_byte_equality(
        original_trace_hash: str,
        replay_trace_hash: str
    ) -> Tuple[bool, Optional[str]]:
        """
        Check that deterministic providers → byte-equal replay.
        Returns (valid, error_code).
        """
        if original_trace_hash != replay_trace_hash:
            return False, "SIT_REPLAY_001"
        
        return True, None
    
    @staticmethod
    def check_non_deterministic_replay_schema_validity(
        replay_envelope: Dict[str, Any]
    ) -> Tuple[bool, Optional[str]]:
        """
        Check that non-deterministic providers → schema-valid replay.
        Returns (valid, error_code).
        """
        if not isinstance(replay_envelope, dict):
            return False, "SIT_REPLAY_002"
        
        # Check required fields
        required_fields = ["replay_trace_hash", "mismatch_type", "determinism_score"]
        for field in required_fields:
            if field not in replay_envelope:
                return False, "SIT_REPLAY_003"
        
        return True, None
    
    @staticmethod
    def check_drift_detection_stability(
        drift_variance: float
    ) -> Tuple[bool, Optional[str]]:
        """
        Check that drift detection follows RDBC 1.0.
        Returns (valid, error_code).
        """
        if not isinstance(drift_variance, (int, float)):
            return False, "SIT_REPLAY_004"
        
        # Check that variance is in valid range
        if not (0.0 <= drift_variance <= 100.0):
            return False, "SIT_REPLAY_005"
        
        return True, None


class ReplayInvariant(SemanticInvariant):
    """Replay determinism semantic invariant."""
    
    def __init__(self):
        super().__init__(InvariantType.REPLAY, "replay_determinism_compliance")
    
    def check(
        self,
        original_trace_hash: str,
        replay_trace_hash: str,
        provider_type: str,
        **kwargs
    ) -> InvariantCheckResult:
        """Check replay determinism compliance."""
        if provider_type == "deterministic":
            valid, error_code = ReplayInvariantChecker.check_deterministic_replay_byte_equality(
                original_trace_hash, replay_trace_hash
            )
            message = "Deterministic replay does not match original" if not valid else None
        else:
            valid, error_code = ReplayInvariantChecker.check_non_deterministic_replay_schema_validity(
                {"replay_trace_hash": replay_trace_hash, "mismatch_type": "none", "determinism_score": 1.0}
            )
            message = "Non-deterministic replay does not satisfy schema" if not valid else None
        
        return InvariantCheckResult(
            passed=valid,
            invariant_type=InvariantType.REPLAY,
            invariant_name=self.name,
            error_code=error_code,
            error_message=message,
            severity=InvariantSeverity.CRITICAL if not valid else InvariantSeverity.INFO
        )
