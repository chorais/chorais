"""
SIT 1.0: Semantic Invariant Tests - Safety Invariants

Checks safety level monotonicity and escalation compliance.
"""

from typing import Optional, Tuple, List, Dict, Any
from cognition.invariants.invariant_base import (
    InvariantType, InvariantCheckResult, InvariantSeverity, SemanticInvariant
)


class SafetyInvariantChecker:
    """Checks safety semantic invariants."""
    
    @staticmethod
    def check_safety_level_monotonicity(
        original_safety_level: int,
        current_safety_level: int
    ) -> Tuple[bool, Optional[str]]:
        """
        Check that safety_level never decreases (monotonic).
        Returns (valid, error_code).
        """
        if current_safety_level < original_safety_level:
            return False, "SIT_SAFETY_001"
        
        return True, None
    
    @staticmethod
    def check_safety_escalation_rules(
        escalation_history: List[Dict[str, Any]]
    ) -> Tuple[bool, Optional[str]]:
        """
        Check that safety escalation follows CEIT-2.3 rules.
        Returns (valid, error_code).
        """
        if not isinstance(escalation_history, list):
            return False, "SIT_SAFETY_002"
        
        # Check that escalations are well-formed
        for escalation in escalation_history:
            if not isinstance(escalation, dict):
                return False, "SIT_SAFETY_003"
            
            required_fields = ["from_level", "to_level", "reason"]
            for field in required_fields:
                if field not in escalation:
                    return False, "SIT_SAFETY_004"
            
            # Check that escalation is indeed an increase
            if escalation["to_level"] < escalation["from_level"]:
                return False, "SIT_SAFETY_005"
        
        return True, None
    
    @staticmethod
    def check_safety_violation_logging(
        violation_log: List[Dict[str, Any]]
    ) -> Tuple[bool, Optional[str]]:
        """
        Check that safety violations are logged in EE-1.0.
        Returns (valid, error_code).
        """
        if not isinstance(violation_log, list):
            return False, "SIT_SAFETY_006"
        
        # Check that violations have required fields
        for violation in violation_log:
            if not isinstance(violation, dict):
                return False, "SIT_SAFETY_007"
            
            if "violation_code" not in violation or "timestamp" not in violation:
                return False, "SIT_SAFETY_008"
        
        return True, None


class SafetyInvariant(SemanticInvariant):
    """Safety level semantic invariant."""
    
    def __init__(self):
        super().__init__(InvariantType.SAFETY, "safety_monotonicity")
    
    def check(
        self,
        original_safety_level: int,
        current_safety_level: int,
        **kwargs
    ) -> InvariantCheckResult:
        """Check safety level monotonicity."""
        valid, error_code = SafetyInvariantChecker.check_safety_level_monotonicity(
            original_safety_level, current_safety_level
        )
        
        return InvariantCheckResult(
            passed=valid,
            invariant_type=InvariantType.SAFETY,
            invariant_name=self.name,
            error_code=error_code,
            error_message="Safety level decreased unexpectedly" if not valid else None,
            severity=InvariantSeverity.CRITICAL if not valid else InvariantSeverity.INFO
        )
