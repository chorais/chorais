"""
SIT 1.0: Semantic Invariant Tests - Provider Error Invariants

Checks provider error envelope compliance, retry schedules, and drift stability.
"""

from typing import Optional, Tuple, Dict, Any, List
from cognition.invariants.invariant_base import (
    InvariantType, InvariantCheckResult, InvariantSeverity, SemanticInvariant
)


class ProviderInvariantChecker:
    """Checks provider error semantic invariants."""
    
    @staticmethod
    def check_provider_error_envelope_compliance(
        error_envelope: Dict[str, Any]
    ) -> Tuple[bool, Optional[str]]:
        """
        Check that provider error envelope satisfies PEC 1.0.
        Returns (valid, error_code).
        """
        if not isinstance(error_envelope, dict):
            return False, "SIT_PROVIDER_001"
        
        # Check required PEC 1.0 fields
        required_fields = ["error_code", "error_type", "provider_name", "timestamp"]
        for field in required_fields:
            if field not in error_envelope:
                return False, "SIT_PROVIDER_002"
        
        # Check error_type is valid
        valid_types = ["transient", "permanent", "safety"]
        if error_envelope["error_type"] not in valid_types:
            return False, "SIT_PROVIDER_003"
        
        return True, None
    
    @staticmethod
    def check_retry_schedule_determinism(
        retry_schedule: List[int]
    ) -> Tuple[bool, Optional[str]]:
        """
        Check that retry schedule is deterministic.
        Returns (valid, error_code).
        """
        if not isinstance(retry_schedule, list):
            return False, "SIT_PROVIDER_004"
        
        # Check that retry delays are non-decreasing (exponential backoff)
        for i in range(1, len(retry_schedule)):
            if retry_schedule[i] < retry_schedule[i-1]:
                return False, "SIT_PROVIDER_005"
        
        # Check that all delays are positive
        for delay in retry_schedule:
            if delay <= 0:
                return False, "SIT_PROVIDER_006"
        
        return True, None
    
    @staticmethod
    def check_drift_detection_stability(
        drift_metrics: Dict[str, float]
    ) -> Tuple[bool, Optional[str]]:
        """
        Check that drift detection is stable.
        Returns (valid, error_code).
        """
        if not isinstance(drift_metrics, dict):
            return False, "SIT_PROVIDER_007"
        
        # Check that all metrics are valid percentages
        for metric_name, value in drift_metrics.items():
            if not isinstance(value, (int, float)):
                return False, "SIT_PROVIDER_008"
            if not (0.0 <= value <= 100.0):
                return False, "SIT_PROVIDER_009"
        
        return True, None


class ProviderInvariant(SemanticInvariant):
    """Provider error semantic invariant."""
    
    def __init__(self):
        super().__init__(InvariantType.PROVIDER, "provider_error_compliance")
    
    def check(
        self,
        error_envelope: Dict[str, Any],
        **kwargs
    ) -> InvariantCheckResult:
        """Check provider error envelope compliance."""
        valid, error_code = ProviderInvariantChecker.check_provider_error_envelope_compliance(
            error_envelope
        )
        
        return InvariantCheckResult(
            passed=valid,
            invariant_type=InvariantType.PROVIDER,
            invariant_name=self.name,
            error_code=error_code,
            error_message="Provider error envelope does not satisfy PEC 1.0" if not valid else None,
            severity=InvariantSeverity.HIGH if not valid else InvariantSeverity.INFO
        )
