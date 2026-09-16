"""
Provider Error Handling Contract (PEC 1.0) - Canonical Error Envelope

Defines the canonical provider error envelope for deterministic provider error
classification, retry scheduling, and replay validation.
"""

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Optional, Dict, Any
from uuid import UUID
import json


class ProviderErrorStatus(str, Enum):
    """Provider error status classification."""
    TRANSIENT = "transient"
    PERMANENT = "permanent"
    SAFETY_VIOLATION = "safety_violation"


class ProviderTokenUsageStatus(str, Enum):
    """Token usage availability status."""
    AVAILABLE = "available"
    ESTIMATED = "estimated"
    UNAVAILABLE = "unavailable"


@dataclass
class ProviderErrorMetadata:
    """Metadata about provider-specific error details."""
    provider_name: str
    provider_version: str
    provider_error_code: str
    provider_error_message: str
    timestamp: str  # ISO-8601 UTC
    request_id: Optional[str] = None
    retry_after_seconds: Optional[int] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """Serialize metadata to dictionary."""
        return {
            "provider_name": self.provider_name,
            "provider_version": self.provider_version,
            "provider_error_code": self.provider_error_code,
            "provider_error_message": self.provider_error_message,
            "timestamp": self.timestamp,
            "request_id": self.request_id,
            "retry_after_seconds": self.retry_after_seconds,
        }


@dataclass
class TokenUsageNormalized:
    """Normalized token usage (handles unavailable data)."""
    input_tokens: int = 0
    output_tokens: int = 0
    total_tokens: int = 0
    status: ProviderTokenUsageStatus = ProviderTokenUsageStatus.UNAVAILABLE
    
    def to_dict(self) -> Dict[str, Any]:
        """Serialize to dictionary."""
        return {
            "input_tokens": self.input_tokens,
            "output_tokens": self.output_tokens,
            "total_tokens": self.total_tokens,
            "status": self.status.value,
        }


@dataclass
class ProviderErrorEnvelope:
    """
    Canonical provider error envelope (PEC 1.0).
    
    Encapsulates provider-specific error details in a deterministic,
    canonical format for retry scheduling, memory extraction, and replay.
    """
    
    error_code: str  # PEC_TRANSIENT_001, PEC_PERMANENT_001, etc.
    error_category: ProviderErrorStatus
    message: str  # Canonical error message
    provider_name: str
    provider_error_code: str
    provider_error_message: str
    timestamp: str  # ISO-8601 UTC
    is_retryable: bool
    retry_count: int = 0
    retry_backoff_ms: int = 0
    
    # Optional fields
    request_id: Optional[str] = None
    tool_call_id: Optional[str] = None
    trace_hash: Optional[str] = None
    execution_time_ms: Optional[int] = None
    token_usage: TokenUsageNormalized = field(default_factory=TokenUsageNormalized)
    provider_version: Optional[str] = None
    version: str = "1.0"
    
    def __post_init__(self):
        """Validate envelope after initialization."""
        self._validate_error_code()
        self._validate_category_consistency()
        self._validate_retry_fields()
    
    def _validate_error_code(self):
        """Validate error code format."""
        if not isinstance(self.error_code, str):
            raise ValueError(f"error_code must be string, got {type(self.error_code)}")
        if not self.error_code.startswith("PEC_"):
            raise ValueError(f"error_code must start with 'PEC_', got {self.error_code}")
    
    def _validate_category_consistency(self):
        """Validate error category matches error code."""
        category_prefix = self.error_code.split("_")[1]  # TRANSIENT, PERMANENT, SAFETY
        
        category_map = {
            "TRANSIENT": ProviderErrorStatus.TRANSIENT,
            "PERMANENT": ProviderErrorStatus.PERMANENT,
            "SAFETY": ProviderErrorStatus.SAFETY_VIOLATION,
        }
        
        if category_prefix not in category_map:
            raise ValueError(f"Unknown category prefix: {category_prefix}")
        
        if self.error_category != category_map[category_prefix]:
            raise ValueError(
                f"error_code prefix ({category_prefix}) does not match "
                f"error_category ({self.error_category})"
            )
    
    def _validate_retry_fields(self):
        """Validate retry-related fields."""
        if self.retry_count < 0:
            raise ValueError(f"retry_count must be >= 0, got {self.retry_count}")
        if self.retry_backoff_ms < 0:
            raise ValueError(f"retry_backoff_ms must be >= 0, got {self.retry_backoff_ms}")
        
        if self.is_retryable and self.error_category == ProviderErrorStatus.PERMANENT:
            raise ValueError("Permanent errors cannot be retryable")
        
        if not self.is_retryable and self.retry_count > 0:
            raise ValueError("Non-retryable errors cannot have retry_count > 0")
    
    def to_dict(self) -> Dict[str, Any]:
        """Serialize envelope to dictionary."""
        return {
            "error_code": self.error_code,
            "error_category": self.error_category.value,
            "message": self.message,
            "provider_name": self.provider_name,
            "provider_error_code": self.provider_error_code,
            "provider_error_message": self.provider_error_message,
            "timestamp": self.timestamp,
            "is_retryable": self.is_retryable,
            "retry_count": self.retry_count,
            "retry_backoff_ms": self.retry_backoff_ms,
            "request_id": self.request_id,
            "tool_call_id": self.tool_call_id,
            "trace_hash": self.trace_hash,
            "execution_time_ms": self.execution_time_ms,
            "token_usage": self.token_usage.to_dict(),
            "provider_version": self.provider_version,
            "version": self.version,
        }
    
    def to_json(self) -> str:
        """Serialize envelope to JSON."""
        return json.dumps(self.to_dict(), sort_keys=True)


class ProviderErrorEnvelopeBuilder:
    """Builder pattern for constructing ProviderErrorEnvelopes."""
    
    def __init__(self):
        """Initialize builder with defaults."""
        self.error_code = "PEC_TRANSIENT_001"
        self.error_category = ProviderErrorStatus.TRANSIENT
        self.message = ""
        self.provider_name = ""
        self.provider_error_code = ""
        self.provider_error_message = ""
        self.timestamp = datetime.utcnow().isoformat() + "Z"
        self.is_retryable = True
        self.retry_count = 0
        self.retry_backoff_ms = 0
        self.request_id = None
        self.tool_call_id = None
        self.trace_hash = None
        self.execution_time_ms = None
        self.token_usage = TokenUsageNormalized()
        self.provider_version = None
    
    def with_error_code(self, code: str) -> "ProviderErrorEnvelopeBuilder":
        """Set error code."""
        self.error_code = code
        return self
    
    def with_category(self, category: ProviderErrorStatus) -> "ProviderErrorEnvelopeBuilder":
        """Set error category."""
        self.error_category = category
        return self
    
    def with_message(self, message: str) -> "ProviderErrorEnvelopeBuilder":
        """Set canonical error message."""
        self.message = message
        return self
    
    def with_provider(self, name: str, version: Optional[str] = None) -> "ProviderErrorEnvelopeBuilder":
        """Set provider name and version."""
        self.provider_name = name
        self.provider_version = version
        return self
    
    def with_provider_error(self, code: str, message: str) -> "ProviderErrorEnvelopeBuilder":
        """Set provider-specific error details."""
        self.provider_error_code = code
        self.provider_error_message = message
        return self
    
    def with_retry_info(self, is_retryable: bool, count: int = 0, backoff_ms: int = 0) -> "ProviderErrorEnvelopeBuilder":
        """Set retry information."""
        self.is_retryable = is_retryable
        self.retry_count = count
        self.retry_backoff_ms = backoff_ms
        return self
    
    def with_trace_hash(self, trace_hash: str) -> "ProviderErrorEnvelopeBuilder":
        """Set trace hash."""
        self.trace_hash = trace_hash
        return self
    
    def with_tool_call_id(self, tool_call_id: str) -> "ProviderErrorEnvelopeBuilder":
        """Set tool call ID."""
        self.tool_call_id = tool_call_id
        return self
    
    def with_token_usage(self, token_usage: TokenUsageNormalized) -> "ProviderErrorEnvelopeBuilder":
        """Set token usage."""
        self.token_usage = token_usage
        return self
    
    def build(self) -> ProviderErrorEnvelope:
        """Build the envelope."""
        return ProviderErrorEnvelope(
            error_code=self.error_code,
            error_category=self.error_category,
            message=self.message,
            provider_name=self.provider_name,
            provider_error_code=self.provider_error_code,
            provider_error_message=self.provider_error_message,
            timestamp=self.timestamp,
            is_retryable=self.is_retryable,
            retry_count=self.retry_count,
            retry_backoff_ms=self.retry_backoff_ms,
            request_id=self.request_id,
            tool_call_id=self.tool_call_id,
            trace_hash=self.trace_hash,
            execution_time_ms=self.execution_time_ms,
            token_usage=self.token_usage,
            provider_version=self.provider_version,
        )


def create_transient_error(
    provider_name: str,
    provider_error_code: str,
    provider_error_message: str,
    error_code: str = "PEC_TRANSIENT_001",
    message: Optional[str] = None,
) -> ProviderErrorEnvelope:
    """Factory function for transient provider errors."""
    return ProviderErrorEnvelopeBuilder() \
        .with_error_code(error_code) \
        .with_category(ProviderErrorStatus.TRANSIENT) \
        .with_message(message or provider_error_message) \
        .with_provider(provider_name) \
        .with_provider_error(provider_error_code, provider_error_message) \
        .with_retry_info(True, 0, 0) \
        .build()


def create_permanent_error(
    provider_name: str,
    provider_error_code: str,
    provider_error_message: str,
    error_code: str = "PEC_PERMANENT_001",
    message: Optional[str] = None,
) -> ProviderErrorEnvelope:
    """Factory function for permanent provider errors."""
    return ProviderErrorEnvelopeBuilder() \
        .with_error_code(error_code) \
        .with_category(ProviderErrorStatus.PERMANENT) \
        .with_message(message or provider_error_message) \
        .with_provider(provider_name) \
        .with_provider_error(provider_error_code, provider_error_message) \
        .with_retry_info(False, 0, 0) \
        .build()


def create_safety_error(
    provider_name: str,
    provider_error_code: str,
    provider_error_message: str,
    error_code: str = "PEC_SAFETY_001",
    message: Optional[str] = None,
) -> ProviderErrorEnvelope:
    """Factory function for safety violation errors."""
    return ProviderErrorEnvelopeBuilder() \
        .with_error_code(error_code) \
        .with_category(ProviderErrorStatus.SAFETY_VIOLATION) \
        .with_message(message or provider_error_message) \
        .with_provider(provider_name) \
        .with_provider_error(provider_error_code, provider_error_message) \
        .with_retry_info(False, 0, 0) \
        .build()
