"""Endpoint-level audit logging helpers for distributed operations.

Provides:
- log_distributed_request: Log incoming distributed request
- log_distributed_response: Log outgoing distributed response
- log_distributed_error: Log error encountered
"""

import logging
from datetime import datetime
from typing import Any, Dict, Optional
from chorais.distributed.endpoints.base import (
    DistributedRequestEnvelope,
    DistributedResponseEnvelope,
    DistributedError,
)

# Get logger
logger = logging.getLogger("chorais.distributed.endpoints.audit")


def log_distributed_request(
    envelope: DistributedRequestEnvelope,
    endpoint: str,
) -> None:
    """Log incoming distributed request.

    Args:
        envelope: DistributedRequestEnvelope
        endpoint: Endpoint path (e.g., "/api/distributed/execute")
    """
    log_entry = {
        "timestamp_utc": datetime.utcnow().isoformat(),
        "event_type": "distributed_request",
        "endpoint": endpoint,
        "request_id": envelope.request_id,
        "caller_id": envelope.caller_id,
        "caller_roles": envelope.caller_roles,
        "operation_type": envelope.operation_type.value,
        "target_nodes": envelope.target_nodes,
        "retry_count": envelope.retry_count,
    }

    logger.info(f"Distributed request: {log_entry}")


def log_distributed_response(
    envelope: DistributedResponseEnvelope,
    endpoint: str,
) -> None:
    """Log outgoing distributed response.

    Args:
        envelope: DistributedResponseEnvelope
        endpoint: Endpoint path (e.g., "/api/distributed/execute")
    """
    # Callers pass either the dataclass DistributedResponseEnvelope (which has
    # error_count()) or pydantic response models (which do not; SafetyResponse
    # even carries error_count as an int field). Access defensively so audit
    # logging never breaks response handling.
    errors = getattr(envelope, "errors", None)
    if not isinstance(errors, (list, tuple)):
        errors = []
    log_entry = {
        "timestamp_utc": datetime.utcnow().isoformat(),
        "event_type": "distributed_response",
        "endpoint": endpoint,
        "request_id": getattr(envelope, "request_id", None),
        "status": envelope.status.value if hasattr(envelope.status, 'value') else envelope.status,
        "error_count": len(errors),
        "execution_time_ms": getattr(envelope, "execution_time_ms", None),
        "provenance_id": getattr(envelope, "provenance_id", None),
        "routing_plan_id": getattr(envelope, "routing_plan_id", None),
    }

    logger.info(f"Distributed response: {log_entry}")


def log_distributed_error(
    error: DistributedError,
    endpoint: str,
    request_id: Optional[str] = None,
    caller_id: Optional[str] = None,
) -> None:
    """Log error encountered in distributed operation.

    Args:
        error: DistributedError
        endpoint: Endpoint path (e.g., "/api/distributed/execute")
        request_id: Optional request ID
        caller_id: Optional caller ID
    """
    log_entry = {
        "timestamp_utc": datetime.utcnow().isoformat(),
        "event_type": "distributed_error",
        "endpoint": endpoint,
        "request_id": request_id,
        "caller_id": caller_id,
        "error_code": error.code,
        "error_message": error.message,
        "error_details": error.details,
        "schema_errors": error.schema_errors,
        "governance_reason": error.governance_reason,
    }

    if error.code == "RBAC_DENIED":
        logger.warning(f"RBAC denial: {log_entry}")
    elif error.code == "GOVERNANCE_DENIED":
        logger.warning(f"Governance denial: {log_entry}")
    elif error.code == "SCHEMA_INVALID":
        logger.warning(f"Schema validation error: {log_entry}")
    else:
        logger.error(f"Distributed error: {log_entry}")


def log_audit_event(
    event_type: str,
    details: Dict[str, Any],
) -> None:
    """Log generic audit event.

    Args:
        event_type: Type of audit event
        details: Event details
    """
    log_entry = {
        "timestamp_utc": datetime.utcnow().isoformat(),
        "event_type": event_type,
        **details,
    }

    logger.info(f"Audit event: {log_entry}")
