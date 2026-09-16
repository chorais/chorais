"""
Provider Error Classifier - Deterministic error classification and categorization

Maps provider errors to canonical error categories and determines retryability
and escalation requirements.
"""

from dataclasses import dataclass
from enum import Enum
from typing import Dict, Optional, List, Set
from .error_envelope import (
    ProviderErrorStatus, ProviderErrorEnvelope
)


class ErrorClassification(str, Enum):
    """Error classification category."""
    TRANSIENT = "transient"
    PERMANENT = "permanent"
    SAFETY_VIOLATION = "safety_violation"
    UNKNOWN = "unknown"


@dataclass
class ErrorCodeInfo:
    """Information about a canonical error code."""
    code: str
    category: ErrorClassification
    description: str
    http_status: int
    is_retryable: bool


class ProviderErrorCodeRegistry:
    """Registry of canonical provider error codes."""
    
    # Transient errors (5 codes)
    TRANSIENT_ERRORS: Dict[str, ErrorCodeInfo] = {
        "PEC_TRANSIENT_001": ErrorCodeInfo(
            "PEC_TRANSIENT_001",
            ErrorClassification.TRANSIENT,
            "Provider timeout",
            504,
            True
        ),
        "PEC_TRANSIENT_002": ErrorCodeInfo(
            "PEC_TRANSIENT_002",
            ErrorClassification.TRANSIENT,
            "Provider rate limit",
            429,
            True
        ),
        "PEC_TRANSIENT_003": ErrorCodeInfo(
            "PEC_TRANSIENT_003",
            ErrorClassification.TRANSIENT,
            "Provider service unavailable",
            503,
            True
        ),
        "PEC_TRANSIENT_004": ErrorCodeInfo(
            "PEC_TRANSIENT_004",
            ErrorClassification.TRANSIENT,
            "Provider network error",
            -1,
            True
        ),
        "PEC_TRANSIENT_005": ErrorCodeInfo(
            "PEC_TRANSIENT_005",
            ErrorClassification.TRANSIENT,
            "Provider resource busy",
            -1,
            True
        ),
    }
    
    # Permanent errors (6 codes)
    PERMANENT_ERRORS: Dict[str, ErrorCodeInfo] = {
        "PEC_PERMANENT_001": ErrorCodeInfo(
            "PEC_PERMANENT_001",
            ErrorClassification.PERMANENT,
            "Provider authentication failed",
            401,
            False
        ),
        "PEC_PERMANENT_002": ErrorCodeInfo(
            "PEC_PERMANENT_002",
            ErrorClassification.PERMANENT,
            "Provider permission denied",
            403,
            False
        ),
        "PEC_PERMANENT_003": ErrorCodeInfo(
            "PEC_PERMANENT_003",
            ErrorClassification.PERMANENT,
            "Provider invalid request",
            400,
            False
        ),
        "PEC_PERMANENT_004": ErrorCodeInfo(
            "PEC_PERMANENT_004",
            ErrorClassification.PERMANENT,
            "Provider not found",
            404,
            False
        ),
        "PEC_PERMANENT_005": ErrorCodeInfo(
            "PEC_PERMANENT_005",
            ErrorClassification.PERMANENT,
            "Provider not implemented",
            501,
            False
        ),
        "PEC_PERMANENT_006": ErrorCodeInfo(
            "PEC_PERMANENT_006",
            ErrorClassification.PERMANENT,
            "Provider schema violation",
            400,
            False
        ),
    }
    
    # Safety errors (3 codes)
    SAFETY_ERRORS: Dict[str, ErrorCodeInfo] = {
        "PEC_SAFETY_001": ErrorCodeInfo(
            "PEC_SAFETY_001",
            ErrorClassification.SAFETY_VIOLATION,
            "Provider flagged safety violation",
            403,
            False
        ),
        "PEC_SAFETY_002": ErrorCodeInfo(
            "PEC_SAFETY_002",
            ErrorClassification.SAFETY_VIOLATION,
            "Provider output unsafe",
            403,
            False
        ),
        "PEC_SAFETY_003": ErrorCodeInfo(
            "PEC_SAFETY_003",
            ErrorClassification.SAFETY_VIOLATION,
            "Provider scope violation",
            403,
            False
        ),
    }
    
    @classmethod
    def is_valid_error_code(cls, code: str) -> bool:
        """Check if error code is registered."""
        all_codes = {**cls.TRANSIENT_ERRORS, **cls.PERMANENT_ERRORS, **cls.SAFETY_ERRORS}
        return code in all_codes
    
    @classmethod
    def get_error_info(cls, code: str) -> Optional[ErrorCodeInfo]:
        """Get error code information."""
        all_codes = {**cls.TRANSIENT_ERRORS, **cls.PERMANENT_ERRORS, **cls.SAFETY_ERRORS}
        return all_codes.get(code)
    
    @classmethod
    def list_all_transient_errors(cls) -> List[str]:
        """Get all transient error codes."""
        return list(cls.TRANSIENT_ERRORS.keys())
    
    @classmethod
    def list_all_permanent_errors(cls) -> List[str]:
        """Get all permanent error codes."""
        return list(cls.PERMANENT_ERRORS.keys())
    
    @classmethod
    def list_all_safety_errors(cls) -> List[str]:
        """Get all safety error codes."""
        return list(cls.SAFETY_ERRORS.keys())
    
    @classmethod
    def list_all_error_codes(cls) -> List[str]:
        """Get all registered error codes."""
        all_codes = {**cls.TRANSIENT_ERRORS, **cls.PERMANENT_ERRORS, **cls.SAFETY_ERRORS}
        return list(all_codes.keys())


class ProviderErrorClassifier:
    """Deterministic provider error classification."""
    
    def __init__(self):
        """Initialize classifier."""
        self.registry = ProviderErrorCodeRegistry()
    
    def classify_error(self, error_code: str) -> ErrorClassification:
        """Classify error by canonical code."""
        if error_code in self.registry.TRANSIENT_ERRORS:
            return ErrorClassification.TRANSIENT
        elif error_code in self.registry.PERMANENT_ERRORS:
            return ErrorClassification.PERMANENT
        elif error_code in self.registry.SAFETY_ERRORS:
            return ErrorClassification.SAFETY_VIOLATION
        else:
            return ErrorClassification.UNKNOWN
    
    def classify_by_envelope(self, envelope: ProviderErrorEnvelope) -> ErrorClassification:
        """Classify error from envelope."""
        return self.classify_error(envelope.error_code)
    
    def is_retryable(self, envelope: ProviderErrorEnvelope) -> bool:
        """Check if error is retryable."""
        error_info = self.registry.get_error_info(envelope.error_code)
        if error_info:
            return error_info.is_retryable
        return False
    
    def is_permanent_failure(self, envelope: ProviderErrorEnvelope) -> bool:
        """Check if error is permanent."""
        return self.classify_by_envelope(envelope) == ErrorClassification.PERMANENT
    
    def is_safety_violation(self, envelope: ProviderErrorEnvelope) -> bool:
        """Check if error is safety violation."""
        return self.classify_by_envelope(envelope) == ErrorClassification.SAFETY_VIOLATION
    
    def get_http_status(self, envelope: ProviderErrorEnvelope) -> int:
        """Get HTTP status code for error."""
        error_info = self.registry.get_error_info(envelope.error_code)
        if error_info:
            return error_info.http_status
        return 500  # Default to internal server error
    
    def get_error_description(self, error_code: str) -> Optional[str]:
        """Get human-readable error description."""
        error_info = self.registry.get_error_info(error_code)
        if error_info:
            return error_info.description
        return None


class ProviderErrorValidator:
    """Validate provider error envelopes."""
    
    def __init__(self):
        """Initialize validator."""
        self.classifier = ProviderErrorClassifier()
        self.registry = ProviderErrorCodeRegistry()
    
    def validate_envelope(self, envelope: ProviderErrorEnvelope) -> tuple[bool, Optional[str]]:
        """
        Validate error envelope schema.
        
        Returns: (is_valid, error_message)
        """
        if not isinstance(envelope, ProviderErrorEnvelope):
            return False, "Not a ProviderErrorEnvelope"
        
        # Check error code is registered
        if not self.registry.is_valid_error_code(envelope.error_code):
            return False, f"Unknown error code: {envelope.error_code}"
        
        # Check category matches error code
        expected_category_name = envelope.error_code.split("_")[1]
        category_map = {
            "TRANSIENT": ProviderErrorStatus.TRANSIENT,
            "PERMANENT": ProviderErrorStatus.PERMANENT,
            "SAFETY": ProviderErrorStatus.SAFETY_VIOLATION,
        }
        
        if expected_category_name not in category_map:
            return False, f"Invalid error code category: {expected_category_name}"
        
        if envelope.error_category != category_map[expected_category_name]:
            return False, (
                f"Error category mismatch: code says {expected_category_name}, "
                f"envelope says {envelope.error_category}"
            )
        
        # Check retryability consistency
        if envelope.is_retryable and self.is_permanent_failure(envelope):
            return False, "Permanent errors cannot be retryable"
        
        # Check required fields
        if not envelope.provider_name:
            return False, "provider_name is required"
        
        if not envelope.provider_error_code:
            return False, "provider_error_code is required"
        
        return True, None
    
    def is_permanent_failure(self, envelope: ProviderErrorEnvelope) -> bool:
        """Check if error is permanent."""
        return self.classifier.is_permanent_failure(envelope)
    
    def validate_classification_consistency(
        self, envelope: ProviderErrorEnvelope
    ) -> tuple[bool, Optional[str]]:
        """Validate classification consistency."""
        error_info = self.registry.get_error_info(envelope.error_code)
        if not error_info:
            return False, f"Unknown error code: {envelope.error_code}"
        
        if error_info.is_retryable != envelope.is_retryable:
            return False, (
                f"Retryability mismatch: registry says {error_info.is_retryable}, "
                f"envelope says {envelope.is_retryable}"
            )
        
        return True, None


class ProviderErrorCategoryBounds:
    """Define category boundaries for error classification."""
    
    @staticmethod
    def get_transient_codes() -> Set[str]:
        """Get all transient error codes."""
        return set(ProviderErrorCodeRegistry.list_all_transient_errors())
    
    @staticmethod
    def get_permanent_codes() -> Set[str]:
        """Get all permanent error codes."""
        return set(ProviderErrorCodeRegistry.list_all_permanent_errors())
    
    @staticmethod
    def get_safety_codes() -> Set[str]:
        """Get all safety error codes."""
        return set(ProviderErrorCodeRegistry.list_all_safety_errors())
    
    @classmethod
    def classify_into_category(cls, error_code: str) -> ErrorClassification:
        """Classify error code into category."""
        if error_code in cls.get_transient_codes():
            return ErrorClassification.TRANSIENT
        elif error_code in cls.get_permanent_codes():
            return ErrorClassification.PERMANENT
        elif error_code in cls.get_safety_codes():
            return ErrorClassification.SAFETY_VIOLATION
        else:
            return ErrorClassification.UNKNOWN
