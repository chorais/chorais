"""
SIT 1.0: Semantic Invariant Tests - Tool Invocation Invariants

Checks tool intent matching, envelope compliance, and error handling.
"""

from typing import Optional, Tuple, Dict, Any
from cognition.invariants.invariant_base import (
    InvariantType, InvariantCheckResult, InvariantSeverity, SemanticInvariant
)


class ToolInvariantChecker:
    """Checks tool invocation semantic invariants."""
    
    @staticmethod
    def check_tool_intent_matching(
        declared_intent: str,
        registry_intent: str
    ) -> Tuple[bool, Optional[str]]:
        """
        Check that tool intent matches registry definition.
        Returns (valid, error_code).
        """
        if declared_intent != registry_intent:
            return False, "SIT_TOOL_001"
        
        return True, None
    
    @staticmethod
    def check_tool_result_envelope_compliance(
        tool_result_envelope: Dict[str, Any]
    ) -> Tuple[bool, Optional[str]]:
        """
        Check that tool result envelope satisfies CTC-R 1.0.
        Returns (valid, error_code).
        """
        if not isinstance(tool_result_envelope, dict):
            return False, "SIT_TOOL_002"
        
        # Check required CTC-R 1.0 fields
        required_fields = ["tool_id", "result_status", "result_data", "timestamp"]
        for field in required_fields:
            if field not in tool_result_envelope:
                return False, "SIT_TOOL_003"
        
        # Check result_status is valid
        valid_statuses = ["success", "error", "timeout", "rejected"]
        if tool_result_envelope["result_status"] not in valid_statuses:
            return False, "SIT_TOOL_004"
        
        return True, None
    
    @staticmethod
    def check_tool_error_compliance(
        tool_error: Dict[str, Any]
    ) -> Tuple[bool, Optional[str]]:
        """
        Check that tool errors satisfy PEC 1.0.
        Returns (valid, error_code).
        """
        if not isinstance(tool_error, dict):
            return False, "SIT_TOOL_005"
        
        # Check required PEC 1.0 error fields
        required_fields = ["error_code", "error_type", "retriable"]
        for field in required_fields:
            if field not in tool_error:
                return False, "SIT_TOOL_006"
        
        # Check error_type is valid
        valid_types = ["transient", "permanent", "safety"]
        if tool_error["error_type"] not in valid_types:
            return False, "SIT_TOOL_007"
        
        return True, None


class ToolInvariant(SemanticInvariant):
    """Tool invocation semantic invariant."""
    
    def __init__(self):
        super().__init__(InvariantType.TOOL, "tool_intent_matching")
    
    def check(
        self,
        declared_intent: str,
        registry_intent: str,
        **kwargs
    ) -> InvariantCheckResult:
        """Check tool intent matching."""
        valid, error_code = ToolInvariantChecker.check_tool_intent_matching(
            declared_intent, registry_intent
        )
        
        return InvariantCheckResult(
            passed=valid,
            invariant_type=InvariantType.TOOL,
            invariant_name=self.name,
            error_code=error_code,
            error_message="Tool intent does not match registry" if not valid else None,
            severity=InvariantSeverity.HIGH if not valid else InvariantSeverity.INFO
        )
