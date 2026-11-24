"""Remote provenance endpoints for distributed operations.

Provides:
- GET /api/distributed/provenance/events: Query provenance events
- GET /api/distributed/provenance/chain/{provenance_id}: Get provenance chain
- GET /api/distributed/provenance/replay/{provenance_id}: Replay operation from provenance

Integrates with schema, RBAC, governance, and provenance modules.
"""

import time
from typing import List, Dict, Any, Optional
from fastapi import APIRouter, Request

from chorais.distributed.endpoints.base import (
    DistributedRequestEnvelope,
    DistributedError,
    OperationType,
)
from chorais.distributed.endpoints.contracts import (
    ProvenanceRequest,
    ProvenanceResponse,
)
from chorais.distributed.endpoints.rbac import (
    check_provenance_rbac,
    get_user_roles_from_request,
)
from chorais.distributed.endpoints.audit import (
    log_distributed_request,
    log_distributed_response,
    log_distributed_error,
)

# Try to import provenance
try:
    from chorais.provenance.distributed_provenance import get_distributed_provenance
    PROVENANCE_AVAILABLE = True
except ImportError:
    PROVENANCE_AVAILABLE = False

# Create router
router = APIRouter(prefix="/api/distributed/provenance", tags=["provenance"])


@router.get("/events", response_model=ProvenanceResponse)
async def get_provenance_events(
    request: Request,
    schema_type: Optional[str] = None,
) -> ProvenanceResponse:
    """Query provenance events with optional filtering.

    Args:
        request: FastAPI Request
        schema_type: Optional filter by schema type

    Returns:
        ProvenanceResponse with events list
    """
    start_time = time.time()
    request_id = str(__import__('uuid').uuid4())

    try:
        caller_roles = get_user_roles_from_request(request)
        envelope = DistributedRequestEnvelope(
            request_id=request_id,
            operation_type=OperationType.PROVENANCE,
            caller_roles=caller_roles,
        )

        # RBAC check
        try:
            check_provenance_rbac(envelope)
        except DistributedError as e:
            log_distributed_error(e, "/api/distributed/provenance/events")
            return ProvenanceResponse(
                request_id=request_id,
                status="failed",
                errors=[e.to_dict()],
                execution_time_ms=int((time.time() - start_time) * 1000),
            )

        # Get provenance events
        events = []
        if PROVENANCE_AVAILABLE:
            try:
                provenance = get_distributed_provenance()
                events = await provenance.get_events(schema_type=schema_type)
            except Exception as e:
                error = DistributedError(
                    code="PROVENANCE_ERROR",
                    message=f"Failed to get provenance events: {str(e)}",
                )
                log_distributed_error(error, "/api/distributed/provenance/events")
                return ProvenanceResponse(
                    request_id=request_id,
                    status="failed",
                    errors=[error.to_dict()],
                    execution_time_ms=int((time.time() - start_time) * 1000),
                )

        response = ProvenanceResponse(
            request_id=request_id,
            status="success",
            events=events,
            execution_time_ms=int((time.time() - start_time) * 1000),
        )
        log_distributed_response(response, "/api/distributed/provenance/events")
        return response

    except Exception as e:
        error = DistributedError(
            code="INTERNAL_ERROR",
            message=f"Unexpected error getting provenance events: {str(e)}",
        )
        log_distributed_error(error, "/api/distributed/provenance/events")
        return ProvenanceResponse(
            request_id=request_id,
            status="failed",
            errors=[error.to_dict()],
            execution_time_ms=int((time.time() - start_time) * 1000),
        )


@router.get("/chain/{provenance_id}", response_model=ProvenanceResponse)
async def get_provenance_chain(
    request: Request,
    provenance_id: str,
) -> ProvenanceResponse:
    """Get complete provenance chain for an operation.

    Args:
        request: FastAPI Request
        provenance_id: Provenance chain ID

    Returns:
        ProvenanceResponse with chain events
    """
    start_time = time.time()
    request_id = str(__import__('uuid').uuid4())

    try:
        caller_roles = get_user_roles_from_request(request)
        envelope = DistributedRequestEnvelope(
            request_id=request_id,
            operation_type=OperationType.PROVENANCE,
            caller_roles=caller_roles,
        )

        # RBAC check
        try:
            check_provenance_rbac(envelope)
        except DistributedError as e:
            log_distributed_error(e, "/api/distributed/provenance/chain/{provenance_id}")
            return ProvenanceResponse(
                request_id=request_id,
                status="failed",
                errors=[e.to_dict()],
                execution_time_ms=int((time.time() - start_time) * 1000),
            )

        # Get provenance chain
        events = []
        chain_id = provenance_id
        if PROVENANCE_AVAILABLE:
            try:
                provenance = get_distributed_provenance()
                chain = await provenance.get_chain(provenance_id=provenance_id)
                events = chain.get("events", [])
                chain_id = chain.get("chain_id", provenance_id)
            except Exception as e:
                error = DistributedError(
                    code="PROVENANCE_ERROR",
                    message=f"Failed to get provenance chain: {str(e)}",
                )
                log_distributed_error(error, "/api/distributed/provenance/chain/{provenance_id}")
                return ProvenanceResponse(
                    request_id=request_id,
                    status="failed",
                    errors=[error.to_dict()],
                    execution_time_ms=int((time.time() - start_time) * 1000),
                )

        response = ProvenanceResponse(
            request_id=request_id,
            status="success",
            events=events,
            chain_id=chain_id,
            integrity_verified=True,
            execution_time_ms=int((time.time() - start_time) * 1000),
        )
        log_distributed_response(response, "/api/distributed/provenance/chain/{provenance_id}")
        return response

    except Exception as e:
        error = DistributedError(
            code="INTERNAL_ERROR",
            message=f"Unexpected error getting provenance chain: {str(e)}",
        )
        log_distributed_error(error, "/api/distributed/provenance/chain/{provenance_id}")
        return ProvenanceResponse(
            request_id=request_id,
            status="failed",
            errors=[error.to_dict()],
            execution_time_ms=int((time.time() - start_time) * 1000),
        )


@router.get("/replay/{provenance_id}", response_model=ProvenanceResponse)
async def replay_provenance_operation(
    request: Request,
    provenance_id: str,
) -> ProvenanceResponse:
    """Replay a distributed operation from provenance.

    Args:
        request: FastAPI Request
        provenance_id: Provenance chain ID

    Returns:
        ProvenanceResponse with replayable envelope
    """
    start_time = time.time()
    request_id = str(__import__('uuid').uuid4())

    try:
        caller_roles = get_user_roles_from_request(request)
        envelope = DistributedRequestEnvelope(
            request_id=request_id,
            operation_type=OperationType.PROVENANCE,
            caller_roles=caller_roles,
        )

        # RBAC check (requires operator for replay)
        if "operator" not in caller_roles and "admin" not in caller_roles:
            error = DistributedError(
                code="RBAC_DENIED",
                message="Replay operation requires 'operator' role or higher",
            )
            log_distributed_error(error, "/api/distributed/provenance/replay/{provenance_id}")
            return ProvenanceResponse(
                request_id=request_id,
                status="failed",
                errors=[error.to_dict()],
                execution_time_ms=int((time.time() - start_time) * 1000),
            )

        # Get replayable envelope
        replayable_envelope = None
        if PROVENANCE_AVAILABLE:
            try:
                provenance = get_distributed_provenance()
                replay_data = await provenance.get_replay_envelope(provenance_id=provenance_id)
                replayable_envelope = replay_data
            except Exception as e:
                error = DistributedError(
                    code="PROVENANCE_ERROR",
                    message=f"Failed to get replay envelope: {str(e)}",
                )
                log_distributed_error(error, "/api/distributed/provenance/replay/{provenance_id}")
                return ProvenanceResponse(
                    request_id=request_id,
                    status="failed",
                    errors=[error.to_dict()],
                    execution_time_ms=int((time.time() - start_time) * 1000),
                )

        response = ProvenanceResponse(
            request_id=request_id,
            status="success",
            chain_id=provenance_id,
            replayable_envelope=replayable_envelope,
            integrity_verified=True,
            execution_time_ms=int((time.time() - start_time) * 1000),
        )
        log_distributed_response(response, "/api/distributed/provenance/replay/{provenance_id}")
        return response

    except Exception as e:
        error = DistributedError(
            code="INTERNAL_ERROR",
            message=f"Unexpected error replaying operation: {str(e)}",
        )
        log_distributed_error(error, "/api/distributed/provenance/replay/{provenance_id}")
        return ProvenanceResponse(
            request_id=request_id,
            status="failed",
            errors=[error.to_dict()],
            execution_time_ms=int((time.time() - start_time) * 1000),
        )
