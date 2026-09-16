"""
SIT 1.0: Semantic Invariant Tests - Memory Invariants

Checks memory extraction safety, visibility rules, and compliance.
"""

from typing import Optional, Tuple, Dict, Any, List
from cognition.invariants.invariant_base import (
    InvariantType, InvariantCheckResult, InvariantSeverity, SemanticInvariant
)


class MemoryInvariantChecker:
    """Checks memory semantic invariants."""
    
    @staticmethod
    def check_extraction_safety_stability(
        original_safety_level: int,
        current_safety_level: int
    ) -> Tuple[bool, Optional[str]]:
        """
        Check that extraction_safety_level never changes after extraction.
        Returns (valid, error_code).
        """
        if original_safety_level != current_safety_level:
            return False, "SIT_MEMORY_001"
        
        return True, None
    
    @staticmethod
    def check_visibility_rules(
        memory_item: Dict[str, Any]
    ) -> Tuple[bool, Optional[str]]:
        """
        Check that visibility obeys MESC 1.0 rules.
        Returns (valid, error_code).
        """
        if not isinstance(memory_item, dict):
            return False, "SIT_MEMORY_002"
        
        # Check required fields
        if "visibility_level" not in memory_item or "safety_level" not in memory_item:
            return False, "SIT_MEMORY_003"
        
        # Check that visibility_level is valid
        valid_levels = [0, 1, 2, 3]  # Private, Protected, Internal, Public
        if memory_item["visibility_level"] not in valid_levels:
            return False, "SIT_MEMORY_004"
        
        return True, None
    
    @staticmethod
    def check_persona_private_isolation(
        persona_private_memory: List[Dict[str, Any]],
        public_memory: List[Dict[str, Any]]
    ) -> Tuple[bool, Optional[str]]:
        """
        Check that persona_private memory does not leak into public visibility.
        Returns (valid, error_code).
        """
        if not isinstance(persona_private_memory, list) or not isinstance(public_memory, list):
            return False, "SIT_MEMORY_005"
        
        # Get IDs of private memory items
        private_ids = {item.get("item_id") for item in persona_private_memory if "item_id" in item}
        
        # Check that no private items appear in public memory
        public_ids = {item.get("item_id") for item in public_memory if "item_id" in item}
        
        if private_ids & public_ids:  # Intersection indicates leak
            return False, "SIT_MEMORY_006"
        
        return True, None
    
    @staticmethod
    def check_compliance_flag_stability(
        compliance_flags: Dict[str, bool]
    ) -> Tuple[bool, Optional[str]]:
        """
        Check that compliance flags remain stable.
        Returns (valid, error_code).
        """
        if not isinstance(compliance_flags, dict):
            return False, "SIT_MEMORY_007"
        
        # Check that all required compliance flags are present
        required_flags = ["gdpr_compliant", "ccpa_compliant", "hipaa_compliant"]
        for flag in required_flags:
            if flag not in compliance_flags:
                return False, "SIT_MEMORY_008"
            if not isinstance(compliance_flags[flag], bool):
                return False, "SIT_MEMORY_009"
        
        return True, None


class MemoryInvariant(SemanticInvariant):
    """Memory extraction semantic invariant."""
    
    def __init__(self):
        super().__init__(InvariantType.MEMORY, "memory_extraction_safety")
    
    def check(
        self,
        original_safety_level: int,
        current_safety_level: int,
        **kwargs
    ) -> InvariantCheckResult:
        """Check memory extraction safety stability."""
        valid, error_code = MemoryInvariantChecker.check_extraction_safety_stability(
            original_safety_level, current_safety_level
        )
        
        return InvariantCheckResult(
            passed=valid,
            invariant_type=InvariantType.MEMORY,
            invariant_name=self.name,
            error_code=error_code,
            error_message="Memory safety level changed after extraction" if not valid else None,
            severity=InvariantSeverity.CRITICAL if not valid else InvariantSeverity.INFO
        )
