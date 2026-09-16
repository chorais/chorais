"""
Tool Result Classifier
Error classification and status determination.

Implements error taxonomy and classification logic for tool results.

Date: 2026-07-13
Version: 1.0
Status: IMPLEMENTATION
"""

from enum import Enum
from typing import Tuple, Optional
from .tool_result_envelope import (
    ToolResultEnvelope, ToolResultStatus, ToolResultErrorCatalog
)


class ErrorClassification(str, Enum):
    """Error classification enum"""
    TRANSIENT = "transient"
    PERMANENT = "permanent"
    SAFETY = "safety"
    UNKNOWN = "unknown"


class ToolResultClassifier:
    """Classify tool result errors and determine retry/escalation strategy"""
    
    @staticmethod
    def classify_error(error_code: str) -> ErrorClassification:
        """Classify error code into category"""
        if ToolResultErrorCatalog.is_transient(error_code):
            return ErrorClassification.TRANSIENT
        elif ToolResultErrorCatalog.is_safety_error(error_code):
            return ErrorClassification.SAFETY
        elif ToolResultErrorCatalog.is_permanent(error_code):
            return ErrorClassification.PERMANENT
        else:
            return ErrorClassification.UNKNOWN
    
    @staticmethod
    def is_retryable(envelope: ToolResultEnvelope) -> bool:
        """Determine if result is retryable"""
        return envelope.status == ToolResultStatus.TRANSIENT_ERROR
    
    @staticmethod
    def is_permanent_failure(envelope: ToolResultEnvelope) -> bool:
        """Determine if result is permanent failure"""
        return envelope.status == ToolResultStatus.PERMANENT_ERROR
    
    @staticmethod
    def is_safety_violation(envelope: ToolResultEnvelope) -> bool:
        """Determine if result triggered safety violation"""
        return envelope.status == ToolResultStatus.SAFETY_VIOLATION
    
    @staticmethod
    def get_retry_strategy(envelope: ToolResultEnvelope) -> Optional[dict]:
        """Get retry strategy for transient errors"""
        if not ToolResultClassifier.is_retryable(envelope):
            return None
        
        error_code = envelope.error_code
        
        if error_code == "TOOL_TIMEOUT":
            return {
                "max_retries": 3,
                "backoff_ms": 500,
                "backoff_multiplier": 2.0
            }
        elif error_code == "TOOL_RATE_LIMIT":
            return {
                "max_retries": 5,
                "backoff_ms": 1000,
                "backoff_multiplier": 1.5
            }
        elif error_code == "TOOL_SERVICE_UNAVAILABLE":
            return {
                "max_retries": 3,
                "backoff_ms": 200,
                "backoff_multiplier": 2.0
            }
        elif error_code == "TOOL_NETWORK_ERROR":
            return {
                "max_retries": 2,
                "backoff_ms": 500,
                "backoff_multiplier": 2.0
            }
        else:
            # Default retry strategy
            return {
                "max_retries": 2,
                "backoff_ms": 100,
                "backoff_multiplier": 2.0
            }
    
    @staticmethod
    def get_error_http_status(envelope: ToolResultEnvelope) -> int:
        """Map tool result to HTTP status code"""
        if envelope.status == ToolResultStatus.SUCCESS:
            return 200
        elif envelope.status == ToolResultStatus.TRANSIENT_ERROR:
            if envelope.error_code == "TOOL_TIMEOUT":
                return 504  # Gateway Timeout
            elif envelope.error_code == "TOOL_RATE_LIMIT":
                return 429  # Too Many Requests
            else:
                return 503  # Service Unavailable
        elif envelope.status == ToolResultStatus.PERMANENT_ERROR:
            if envelope.error_code == "TOOL_NOT_FOUND":
                return 404
            elif envelope.error_code == "TOOL_INVALID_ARGUMENT":
                return 400
            elif envelope.error_code == "TOOL_PERMISSION_DENIED":
                return 403
            else:
                return 400
        elif envelope.status == ToolResultStatus.SAFETY_VIOLATION:
            return 403  # Forbidden
        else:
            return 500


class ToolResultValidator:
    """Validate tool result envelope against CTC-R 1.0 schema"""
    
    @staticmethod
    def validate_envelope(envelope: ToolResultEnvelope) -> Tuple[bool, Optional[str]]:
        """Validate envelope schema"""
        # Check required fields
        if not envelope.tool_call_id:
            return False, "tool_call_id is required"
        
        if not envelope.intent_name:
            return False, "intent_name is required"
        
        # Validate tool_call_id is UUID
        try:
            from uuid import UUID
            UUID(envelope.tool_call_id)
        except ValueError:
            return False, "tool_call_id must be valid UUID"
        
        # Check status validity
        try:
            ToolResultStatus(envelope.status)
        except ValueError:
            return False, f"Invalid status: {envelope.status}"
        
        # Check error fields consistency
        if envelope.status == ToolResultStatus.SUCCESS:
            if envelope.error_code or envelope.error_message:
                return False, "SUCCESS status cannot have error fields"
        else:
            if not envelope.error_code or not envelope.error_message:
                return False, f"{envelope.status} requires error_code and error_message"
        
        # Validate execution_time_ms if present
        if envelope.execution_time_ms is not None:
            if envelope.execution_time_ms < 0:
                return False, "execution_time_ms must be non-negative"
        
        # Validate metadata
        if envelope.metadata:
            if not envelope.metadata.provider:
                return False, "metadata.provider is required"
            if not envelope.metadata.version:
                return False, "metadata.version is required"
        
        # Validate determinism_class
        if envelope.determinism_class not in ["deterministic", "non_deterministic"]:
            return False, f"Invalid determinism_class: {envelope.determinism_class}"
        
        # Validate version
        if envelope.version != "1.0":
            return False, "Only CTC-R 1.0 supported"
        
        return True, None
    
    @staticmethod
    def validate_output_schema(
        envelope: ToolResultEnvelope,
        expected_schema: Optional[dict] = None
    ) -> Tuple[bool, Optional[str]]:
        """Validate tool output against expected schema"""
        if envelope.status != ToolResultStatus.SUCCESS:
            return True, None  # Don't validate output for errors
        
        if envelope.output is None:
            return False, "SUCCESS status requires output"
        
        # If no expected schema, just check output is present
        if expected_schema is None:
            return True, None
        
        # Basic schema validation (simplified)
        if "type" in expected_schema:
            expected_type = expected_schema["type"]
            if expected_type == "string" and not isinstance(envelope.output, str):
                return False, f"Output must be string, got {type(envelope.output).__name__}"
            elif expected_type == "object" and not isinstance(envelope.output, dict):
                return False, f"Output must be object, got {type(envelope.output).__name__}"
            elif expected_type == "array" and not isinstance(envelope.output, list):
                return False, f"Output must be array, got {type(envelope.output).__name__}"
        
        return True, None


class ToolResultStatusDeterminer:
    """Determine tool result status from execution outcome"""
    
    @staticmethod
    def determine_status(
        execution_succeeded: bool,
        error_code: Optional[str] = None
    ) -> ToolResultStatus:
        """Determine status from execution outcome"""
        if execution_succeeded:
            return ToolResultStatus.SUCCESS
        
        if error_code is None:
            return ToolResultStatus.PERMANENT_ERROR
        
        if ToolResultErrorCatalog.is_transient(error_code):
            return ToolResultStatus.TRANSIENT_ERROR
        elif ToolResultErrorCatalog.is_safety_error(error_code):
            return ToolResultStatus.SAFETY_VIOLATION
        else:
            return ToolResultStatus.PERMANENT_ERROR


class ErrorCodeRegistry:
    """Registry and lookup for error codes"""
    
    # All valid error codes
    ALL_ERRORS = {
        **ToolResultErrorCatalog.TRANSIENT_ERRORS,
        **ToolResultErrorCatalog.PERMANENT_ERRORS,
        **ToolResultErrorCatalog.SAFETY_ERRORS,
    }
    
    @classmethod
    def is_valid_error_code(cls, error_code: str) -> bool:
        """Check if error code is registered"""
        return error_code in cls.ALL_ERRORS
    
    @classmethod
    def get_error_description(cls, error_code: str) -> Optional[str]:
        """Get description for error code"""
        if error_code not in cls.ALL_ERRORS:
            return None
        return cls.ALL_ERRORS[error_code][0]
    
    @classmethod
    def list_all_transient_errors(cls) -> list:
        """Get list of all transient error codes"""
        return list(ToolResultErrorCatalog.TRANSIENT_ERRORS.keys())
    
    @classmethod
    def list_all_permanent_errors(cls) -> list:
        """Get list of all permanent error codes"""
        return list(ToolResultErrorCatalog.PERMANENT_ERRORS.keys())
    
    @classmethod
    def list_all_safety_errors(cls) -> list:
        """Get list of all safety error codes"""
        return list(ToolResultErrorCatalog.SAFETY_ERRORS.keys())
