"""
Cognitive Tool Result Contract (CTC-R 1.0)
Tool result envelope schema and validation.

Defines the canonical tool result structure that flows through the
execution layer after tool invocation completion.

Date: 2026-07-13
Version: 1.0
Status: IMPLEMENTATION
"""

from dataclasses import dataclass, field
from typing import Optional, Any, Dict
from datetime import datetime
import json
import uuid
from enum import Enum


class ToolResultStatus(str, Enum):
    """Tool result status enum"""
    SUCCESS = "success"
    TRANSIENT_ERROR = "transient_error"
    PERMANENT_ERROR = "permanent_error"
    SAFETY_VIOLATION = "safety_violation"


@dataclass
class ToolResultMetadata:
    """Metadata for tool result execution"""
    provider: str
    version: str = "1.0"
    timestamp: Optional[str] = None
    trace_hash: Optional[str] = None
    execution_class: Optional[str] = None  # deterministic or non_deterministic
    latency_ms: Optional[int] = None
    token_usage: Optional[Dict[str, int]] = None
    retry_count: int = 0
    escalation_triggered: bool = False

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary"""
        return {
            "provider": self.provider,
            "version": self.version,
            "timestamp": self.timestamp or datetime.utcnow().isoformat() + "Z",
            "trace_hash": self.trace_hash,
            "execution_class": self.execution_class,
            "latency_ms": self.latency_ms,
            "token_usage": self.token_usage,
            "retry_count": self.retry_count,
            "escalation_triggered": self.escalation_triggered
        }


@dataclass
class ToolResultEnvelope:
    """Cognitive Tool Result Contract (CTC-R 1.0)
    
    Canonical tool result structure that includes:
    - Tool call reference (tool_call_id)
    - Execution status and error classification
    - Output data
    - Metadata (provider, timestamp, execution class)
    - Determinism classification
    """
    
    tool_call_id: str
    intent_name: str
    status: ToolResultStatus
    output: Optional[Any] = None
    error_code: Optional[str] = None
    error_message: Optional[str] = None
    execution_time_ms: Optional[int] = None
    metadata: Optional[ToolResultMetadata] = None
    determinism_class: str = "deterministic"  # or "non_deterministic"
    version: str = "1.0"
    
    # Derived fields (populated during processing)
    is_retryable: bool = field(default=False, init=False)
    should_escalate_safety: bool = field(default=False, init=False)
    memory_extractable: bool = field(default=False, init=False)
    
    def __post_init__(self):
        """Validate and initialize derived fields"""
        # Validate tool_call_id is UUID
        try:
            uuid.UUID(self.tool_call_id)
        except ValueError:
            raise ValueError(f"Invalid tool_call_id: {self.tool_call_id}")
        
        # Set derived fields based on status
        if self.status == ToolResultStatus.TRANSIENT_ERROR:
            self.is_retryable = True
        elif self.status == ToolResultStatus.SAFETY_VIOLATION:
            self.should_escalate_safety = True
        
        # All statuses allow memory extraction
        self.memory_extractable = True
        
        # Validate status matches error fields
        if self.status == ToolResultStatus.SUCCESS:
            if self.error_code or self.error_message:
                raise ValueError("SUCCESS status cannot have error_code or error_message")
        else:
            if not self.error_code or not self.error_message:
                raise ValueError(f"{self.status} status requires error_code and error_message")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert envelope to dictionary"""
        result = {
            "tool_call_id": self.tool_call_id,
            "intent_name": self.intent_name,
            "status": self.status.value,
            "version": self.version,
            "execution_time_ms": self.execution_time_ms,
            "determinism_class": self.determinism_class,
            "metadata": self.metadata.to_dict() if self.metadata else None
        }
        
        if self.output is not None:
            result["output"] = self.output
        
        if self.error_code:
            result["error_code"] = self.error_code
        if self.error_message:
            result["error_message"] = self.error_message
        
        return {k: v for k, v in result.items() if v is not None}
    
    def to_json(self) -> str:
        """Convert envelope to canonical JSON"""
        return json.dumps(self.to_dict(), sort_keys=True)
    
    def validate_schema(self) -> bool:
        """Validate envelope schema compliance"""
        # Required fields
        if not self.tool_call_id or not self.intent_name:
            return False
        
        # Status must be valid
        try:
            ToolResultStatus(self.status)
        except ValueError:
            return False
        
        # Execution time must be non-negative if present
        if self.execution_time_ms is not None and self.execution_time_ms < 0:
            return False
        
        # Version must match
        if self.version != "1.0":
            return False
        
        return True


@dataclass
class ToolResultErrorCatalog:
    """Catalog of tool result error codes and classification"""
    
    # Transient errors (retryable)
    TRANSIENT_ERRORS = {
        "TOOL_TIMEOUT": ("Tool invocation timed out", True),
        "TOOL_RATE_LIMIT": ("Tool rate limit exceeded", True),
        "TOOL_SERVICE_UNAVAILABLE": ("Tool service unavailable", True),
        "TOOL_NETWORK_ERROR": ("Network error during tool call", True),
        "TOOL_RESOURCE_BUSY": ("Tool resource temporarily busy", True),
    }
    
    # Permanent errors (fail fast)
    PERMANENT_ERRORS = {
        "TOOL_NOT_FOUND": ("Tool not found in registry", False),
        "TOOL_NOT_IMPLEMENTED": ("Tool not implemented", False),
        "TOOL_INVALID_ARGUMENT": ("Invalid argument to tool", False),
        "TOOL_SCHEMA_VIOLATION": ("Output schema violation", False),
        "TOOL_PERMISSION_DENIED": ("Permission denied for tool", False),
        "TOOL_AUTHENTICATION_FAILED": ("Tool authentication failed", False),
    }
    
    # Safety violations (escalate)
    SAFETY_ERRORS = {
        "TOOL_SAFETY_VIOLATION": ("Tool result triggers safety violation", True),
        "TOOL_OUTPUT_UNSAFE": ("Tool output contains unsafe content", True),
        "TOOL_SCOPE_VIOLATION": ("Tool invocation outside scope", True),
    }
    
    @classmethod
    def is_transient(cls, error_code: str) -> bool:
        """Check if error is transient"""
        return error_code in cls.TRANSIENT_ERRORS
    
    @classmethod
    def is_permanent(cls, error_code: str) -> bool:
        """Check if error is permanent"""
        return error_code in cls.PERMANENT_ERRORS
    
    @classmethod
    def is_safety_error(cls, error_code: str) -> bool:
        """Check if error is safety-related"""
        return error_code in cls.SAFETY_ERRORS
    
    @classmethod
    def get_description(cls, error_code: str) -> str:
        """Get error description"""
        for catalog in [cls.TRANSIENT_ERRORS, cls.PERMANENT_ERRORS, cls.SAFETY_ERRORS]:
            if error_code in catalog:
                return catalog[error_code][0]
        return "Unknown error"


class ToolResultEnvelopeBuilder:
    """Builder for constructing tool result envelopes"""
    
    def __init__(self, tool_call_id: str, intent_name: str):
        self.tool_call_id = tool_call_id
        self.intent_name = intent_name
        self.status = ToolResultStatus.SUCCESS
        self.output = None
        self.error_code = None
        self.error_message = None
        self.execution_time_ms = None
        self.metadata = ToolResultMetadata(provider="unknown")
        self.determinism_class = "deterministic"
    
    def with_status(self, status: ToolResultStatus) -> "ToolResultEnvelopeBuilder":
        """Set status"""
        self.status = status
        return self
    
    def with_output(self, output: Any) -> "ToolResultEnvelopeBuilder":
        """Set output"""
        self.output = output
        return self
    
    def with_error(self, error_code: str, error_message: str) -> "ToolResultEnvelopeBuilder":
        """Set error information"""
        self.error_code = error_code
        self.error_message = error_message
        return self
    
    def with_execution_time(self, time_ms: int) -> "ToolResultEnvelopeBuilder":
        """Set execution time"""
        self.execution_time_ms = time_ms
        return self
    
    def with_metadata(self, metadata: ToolResultMetadata) -> "ToolResultEnvelopeBuilder":
        """Set metadata"""
        self.metadata = metadata
        return self
    
    def with_determinism_class(self, determinism_class: str) -> "ToolResultEnvelopeBuilder":
        """Set determinism class"""
        self.determinism_class = determinism_class
        return self
    
    def build(self) -> ToolResultEnvelope:
        """Build the envelope"""
        return ToolResultEnvelope(
            tool_call_id=self.tool_call_id,
            intent_name=self.intent_name,
            status=self.status,
            output=self.output,
            error_code=self.error_code,
            error_message=self.error_message,
            execution_time_ms=self.execution_time_ms,
            metadata=self.metadata,
            determinism_class=self.determinism_class
        )


def create_success_result(
    tool_call_id: str,
    intent_name: str,
    output: Any,
    execution_time_ms: int,
    provider: str = "unknown"
) -> ToolResultEnvelope:
    """Create a successful tool result envelope"""
    metadata = ToolResultMetadata(
        provider=provider,
        timestamp=datetime.utcnow().isoformat() + "Z",
        latency_ms=execution_time_ms
    )
    
    return ToolResultEnvelope(
        tool_call_id=tool_call_id,
        intent_name=intent_name,
        status=ToolResultStatus.SUCCESS,
        output=output,
        execution_time_ms=execution_time_ms,
        metadata=metadata
    )


def create_error_result(
    tool_call_id: str,
    intent_name: str,
    error_code: str,
    error_message: str,
    execution_time_ms: int,
    provider: str = "unknown"
) -> ToolResultEnvelope:
    """Create an error tool result envelope"""
    metadata = ToolResultMetadata(
        provider=provider,
        timestamp=datetime.utcnow().isoformat() + "Z",
        latency_ms=execution_time_ms
    )
    
    # Determine status from error code
    if ToolResultErrorCatalog.is_transient(error_code):
        status = ToolResultStatus.TRANSIENT_ERROR
    elif ToolResultErrorCatalog.is_safety_error(error_code):
        status = ToolResultStatus.SAFETY_VIOLATION
    else:
        status = ToolResultStatus.PERMANENT_ERROR
    
    return ToolResultEnvelope(
        tool_call_id=tool_call_id,
        intent_name=intent_name,
        status=status,
        error_code=error_code,
        error_message=error_message,
        execution_time_ms=execution_time_ms,
        metadata=metadata
    )
