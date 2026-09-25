"""Shared types, error models, and response envelopes for distributed endpoints.

Defines:
- DistributedError: Structured error representation
- DistributedRequestEnvelope: Request wrapper with routing, RBAC, schema info
- DistributedResponseEnvelope: Response wrapper with status, results, provenance
- OperationType: Enumeration of operation types
- ResponseStatus: Enumeration of response statuses
"""

import hashlib
import json
import uuid
from dataclasses import dataclass, field, asdict
from datetime import datetime
from enum import Enum
from typing import Any, Dict, List, Optional


class OperationType(str, Enum):
    """Enumeration of distributed operation types."""

    EXECUTION = "execution"
    REGISTRY = "registry"
    GOVERNANCE = "governance"
    PROVENANCE = "provenance"
    ROUTING = "routing"
    SAFETY = "safety"


class ResponseStatus(str, Enum):
    """Enumeration of distributed response statuses."""

    SUCCESS = "success"
    PARTIAL = "partial"
    FAILED = "failed"
    DEGRADED = "degraded"


@dataclass(frozen=True)
class DistributedError(Exception):
    """Structured error representation for distributed operations.

    Inherits from Exception so RBAC/governance checks can raise it and
    endpoint handlers can catch it with standard try/except semantics.

    Attributes:
        code: Error code (e.g., "RBAC_DENIED", "SCHEMA_INVALID", "ROUTING_FAILED")
        message: Human-readable error message
        details: Detailed error information (dict)
        schema_errors: Schema validation errors (if applicable)
        governance_reason: Governance denial reason (if applicable)
    """

    code: str
    message: str
    details: Dict[str, Any] = field(default_factory=dict)
    schema_errors: List[str] = field(default_factory=list)
    governance_reason: Optional[str] = None

    def to_dict(self) -> Dict[str, Any]:
        """Convert to deterministic dict."""
        return {
            "code": self.code,
            "message": self.message,
            "details": self.details or {},
            "schema_errors": self.schema_errors or [],
            "governance_reason": self.governance_reason,
        }

    def to_json(self) -> str:
        """Convert to deterministic JSON with sorted keys."""
        return json.dumps(self.to_dict(), sort_keys=True, default=str)

    def integrity_hash(self) -> str:
        """Compute SHA-256 hash for integrity verification."""
        return hashlib.sha256(self.to_json().encode()).hexdigest()


@dataclass(frozen=True)
class DistributedRequestEnvelope:
    """Request envelope for distributed operations.

    Wraps a distributed request with routing, RBAC, schema, and provenance info.

    Attributes:
        request_id: Unique request identifier
        caller_id: Identity of the caller
        caller_roles: Roles of the caller (e.g., ["operator", "admin"])
        operation_type: Type of operation (execution, registry, governance, etc.)
        target_nodes: Target node IDs (optional)
        schema_version: Schema version(s) for request/response
        timestamp_utc: Request timestamp (ISO 8601)
        payload: Operation-specific payload (dict)
        governance_context: Governance evaluation context (optional)
        provenance_chain_id: Chain ID for provenance tracking (optional)
        retry_count: Number of retries (default 0)
        allow_degraded_mode: Allow execution in degraded mode (default False)
    """

    request_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    caller_id: str = ""
    caller_roles: List[str] = field(default_factory=list)
    operation_type: OperationType = OperationType.EXECUTION
    target_nodes: Optional[List[str]] = None
    schema_version: str = "1.0.0"
    timestamp_utc: str = field(default_factory=lambda: datetime.utcnow().isoformat())
    payload: Dict[str, Any] = field(default_factory=dict)
    governance_context: Optional[Dict[str, Any]] = None
    provenance_chain_id: Optional[str] = None
    retry_count: int = 0
    allow_degraded_mode: bool = False

    def to_dict(self) -> Dict[str, Any]:
        """Convert to deterministic dict."""
        d = asdict(self)
        # Convert enums to strings
        if isinstance(d["operation_type"], OperationType):
            d["operation_type"] = d["operation_type"].value
        return d

    def to_json(self) -> str:
        """Convert to deterministic JSON with sorted keys."""
        return json.dumps(self.to_dict(), sort_keys=True, default=str)

    def integrity_hash(self) -> str:
        """Compute SHA-256 hash for integrity verification."""
        return hashlib.sha256(self.to_json().encode()).hexdigest()

    def get_routing_context(self) -> Dict[str, Any]:
        """Extract routing context from envelope."""
        return {
            "target_nodes": self.target_nodes,
            "operation_type": self.operation_type.value,
            "retry_count": self.retry_count,
            "allow_degraded_mode": self.allow_degraded_mode,
        }

    def get_governance_context(self) -> Dict[str, Any]:
        """Extract governance context from envelope."""
        context = self.governance_context or {}
        context.update({
            "caller_id": self.caller_id,
            "caller_roles": self.caller_roles,
            "operation_type": self.operation_type.value,
        })
        return context


@dataclass(frozen=True)
class DistributedResponseEnvelope:
    """Response envelope for distributed operations.

    Wraps distributed operation results with status, errors, provenance, and audit info.

    Attributes:
        request_id: Original request ID
        status: Response status (success, partial, failed, degraded)
        results: Typed operation results (dict)
        errors: List of errors encountered
        provenance_id: Provenance chain ID for this operation
        governance_decisions: Governance approvals/denials
        routing_plan_id: Routing plan used (if applicable)
        audit_log_id: Audit log entry ID
        execution_time_ms: Execution duration in milliseconds
        timestamp_utc: Response timestamp (ISO 8601)
        schema_version: Schema version for response
    """

    request_id: str = ""
    status: ResponseStatus = ResponseStatus.SUCCESS
    results: Dict[str, Any] = field(default_factory=dict)
    errors: List[DistributedError] = field(default_factory=list)
    provenance_id: Optional[str] = None
    governance_decisions: Dict[str, Any] = field(default_factory=dict)
    routing_plan_id: Optional[str] = None
    audit_log_id: Optional[str] = None
    execution_time_ms: int = 0
    timestamp_utc: str = field(default_factory=lambda: datetime.utcnow().isoformat())
    schema_version: str = "1.0.0"

    def to_dict(self) -> Dict[str, Any]:
        """Convert to deterministic dict."""
        d = {
            "request_id": self.request_id,
            "status": self.status.value if isinstance(self.status, ResponseStatus) else self.status,
            "results": self.results or {},
            "errors": [e.to_dict() if isinstance(e, DistributedError) else e for e in self.errors],
            "provenance_id": self.provenance_id,
            "governance_decisions": self.governance_decisions or {},
            "routing_plan_id": self.routing_plan_id,
            "audit_log_id": self.audit_log_id,
            "execution_time_ms": self.execution_time_ms,
            "timestamp_utc": self.timestamp_utc,
            "schema_version": self.schema_version,
        }
        return d

    def to_json(self) -> str:
        """Convert to deterministic JSON with sorted keys."""
        return json.dumps(self.to_dict(), sort_keys=True, default=str)

    def integrity_hash(self) -> str:
        """Compute SHA-256 hash for integrity verification."""
        return hashlib.sha256(self.to_json().encode()).hexdigest()

    def is_success(self) -> bool:
        """Check if response indicates success."""
        return self.status == ResponseStatus.SUCCESS

    def is_partial(self) -> bool:
        """Check if response indicates partial success."""
        return self.status == ResponseStatus.PARTIAL

    def is_failed(self) -> bool:
        """Check if response indicates failure."""
        return self.status == ResponseStatus.FAILED

    def error_count(self) -> int:
        """Get count of errors."""
        return len(self.errors)

    def get_critical_errors(self) -> List[DistributedError]:
        """Get only critical errors."""
        critical_codes = {"RBAC_DENIED", "GOVERNANCE_DENIED", "SCHEMA_INVALID"}
        return [e for e in self.errors if e.code in critical_codes]


def create_success_response(
    request_id: str,
    results: Dict[str, Any],
    provenance_id: Optional[str] = None,
    routing_plan_id: Optional[str] = None,
    execution_time_ms: int = 0,
) -> DistributedResponseEnvelope:
    """Create a success response envelope.

    Args:
        request_id: Original request ID
        results: Operation results
        provenance_id: Provenance chain ID
        routing_plan_id: Routing plan ID
        execution_time_ms: Execution time in milliseconds

    Returns:
        DistributedResponseEnvelope with SUCCESS status
    """
    return DistributedResponseEnvelope(
        request_id=request_id,
        status=ResponseStatus.SUCCESS,
        results=results,
        errors=[],
        provenance_id=provenance_id,
        routing_plan_id=routing_plan_id,
        execution_time_ms=execution_time_ms,
    )


def create_partial_response(
    request_id: str,
    results: Dict[str, Any],
    errors: List[DistributedError],
    provenance_id: Optional[str] = None,
    execution_time_ms: int = 0,
) -> DistributedResponseEnvelope:
    """Create a partial success response envelope.

    Args:
        request_id: Original request ID
        results: Partial operation results
        errors: Errors encountered
        provenance_id: Provenance chain ID
        execution_time_ms: Execution time in milliseconds

    Returns:
        DistributedResponseEnvelope with PARTIAL status
    """
    return DistributedResponseEnvelope(
        request_id=request_id,
        status=ResponseStatus.PARTIAL,
        results=results,
        errors=errors,
        provenance_id=provenance_id,
        execution_time_ms=execution_time_ms,
    )


def create_error_response(
    request_id: str,
    error: DistributedError,
    provenance_id: Optional[str] = None,
) -> DistributedResponseEnvelope:
    """Create an error response envelope.

    Args:
        request_id: Original request ID
        error: Error encountered
        provenance_id: Provenance chain ID

    Returns:
        DistributedResponseEnvelope with FAILED status
    """
    return DistributedResponseEnvelope(
        request_id=request_id,
        status=ResponseStatus.FAILED,
        results={},
        errors=[error],
        provenance_id=provenance_id,
    )


def create_degraded_response(
    request_id: str,
    results: Dict[str, Any],
    errors: List[DistributedError],
    provenance_id: Optional[str] = None,
    execution_time_ms: int = 0,
) -> DistributedResponseEnvelope:
    """Create a degraded mode response envelope.

    Args:
        request_id: Original request ID
        results: Degraded results
        errors: Errors encountered
        provenance_id: Provenance chain ID
        execution_time_ms: Execution time in milliseconds

    Returns:
        DistributedResponseEnvelope with DEGRADED status
    """
    return DistributedResponseEnvelope(
        request_id=request_id,
        status=ResponseStatus.DEGRADED,
        results=results,
        errors=errors,
        provenance_id=provenance_id,
        execution_time_ms=execution_time_ms,
    )
