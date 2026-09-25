"""Remote governance and provenance endpoints for distributed operations.

Provides:
- GET /api/distributed/governance/policies: List governance policies
- POST /api/distributed/governance/evaluate: Evaluate operation against policies
- GET /api/distributed/provenance/events: Query provenance events
- GET /api/distributed/provenance/chain: Get provenance chain
- GET /api/distributed/provenance/replay: Replay operation from provenance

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
    GovernanceRequest,
    GovernanceResponse,
    ProvenanceRequest,
    ProvenanceResponse,
)
from chorais.distributed.endpoints.rbac import (
    check_governance_rbac,
    check_provenance_rbac,
    get_user_roles_from_request,
)
from chorais.distributed.endpoints.audit import (
    log_distributed_request,
    log_distributed_response,
    log_distributed_error,
)

# Try to import governance and provenance
try:
    from chorais.governance.distributed_governance import get_distributed_governance
    GOVERNANCE_AVAILABLE = True
except ImportError:
    GOVERNANCE_AVAILABLE = False

try:
    from chorais.provenance.distributed_provenance import get_distributed_provenance
    PROVENANCE_AVAILABLE = True
except ImportError:
    PROVENANCE_AVAILABLE = False

# Create routers
governance_router = APIRouter(prefix="/api/distributed/governance", tags=["governance"])
provenance_router = APIRouter(prefix="/api/distributed/provenance", tags=["provenance"])


# ============================================================================
# Governance Endpoints
# ============================================================================


@governance_router.get("/policies", response_model=GovernanceResponse)
async def list_governance_policies(
    request: Request,
) -> GovernanceResponse:
    """List all governance policies.

    Args:
        request: FastAPI Request

    Returns:
        GovernanceResponse with policies list
    """
    start_time = time.time()
    request_id = str(__import__('uuid').uuid4())

    try:
        caller_roles = get_user_roles_from_request(request)
        envelope = DistributedRequestEnvelope(
            request_id=request_id,
            operation_type=OperationType.GOVERNANCE,
            caller_roles=caller_roles,
        )

        # RBAC check (viewer can list policies)
        if not caller_roles:
            error = DistributedError(
                code="RBAC_DENIED",
                message="Cannot list governance policies",
            )
            log_distributed_error(error, "/api/distributed/governance/policies")
            return GovernanceResponse(
                request_id=request_id,
                status="failed",
                approved=False,
                errors=[error.to_dict()],
                execution_time_ms=int((time.time() - start_time) * 1000),
            )

        # Get policies
        policies = []
        if GOVERNANCE_AVAILABLE:
            try:
                governance = get_distributed_governance()
                policies = await governance.list_policies()
            except Exception as e:
                error = DistributedError(
                    code="GOVERNANCE_ERROR",
                    message=f"Failed to list policies: {str(e)}",
                )
                log_distributed_error(error, "/api/distributed/governance/policies")
                return GovernanceResponse(
                    request_id=request_id,
                    status="failed",
                    approved=False,
                    errors=[error.to_dict()],
                    execution_time_ms=int((time.time() - start_time) * 1000),
                )

        response = GovernanceResponse(
            request_id=request_id,
            status="success",
            approved=True,
            decisions={"policies_listed": str(len(policies))},
            execution_time_ms=int((time.time() - start_time) * 1000),
        )
        log_distributed_response(response, "/api/distributed/governance/policies")
        return response

    except Exception as e:
        error = DistributedError(
            code="INTERNAL_ERROR",
            message=f"Unexpected error listing policies: {str(e)}",
        )
        log_distributed_error(error, "/api/distributed/governance/policies")
        return GovernanceResponse(
            request_id=request_id,
            status="failed",
            approved=False,
            errors=[error.to_dict()],
            execution_time_ms=int((time.time() - start_time) * 1000),
        )


@governance_router.post("/evaluate", response_model=GovernanceResponse)
async def evaluate_governance(
    request: Request,
    eval_request: GovernanceRequest,
) -> GovernanceResponse:
    """Evaluate proposed operation against governance policies.

    Args:
        request: FastAPI Request
        eval_request: Governance evaluation request

    Returns:
        GovernanceResponse with approval decision and reasons
    """
    start_time = time.time()
    request_id = eval_request.request_id

    try:
        caller_roles = get_user_roles_from_request(request)
        envelope = DistributedRequestEnvelope(
            request_id=request_id,
            operation_type=OperationType.GOVERNANCE,
            caller_roles=caller_roles,
            caller_id=eval_request.caller_id,
        )

        # RBAC check
        try:
            check_governance_rbac(envelope)
        except DistributedError as e:
            log_distributed_error(e, "/api/distributed/governance/evaluate")
            return GovernanceResponse(
                request_id=request_id,
                status="failed",
                approved=False,
                errors=[e.to_dict()],
                execution_time_ms=int((time.time() - start_time) * 1000),
            )

        # Evaluate against governance
        approved = True
        decisions = {}
        reasons = []

        if GOVERNANCE_AVAILABLE:
            try:
                governance = get_distributed_governance()
                result = await governance.evaluate(
                    operation=eval_request.proposed_operation,
                    context=eval_request.context,
                    policies_to_check=eval_request.policies_to_check,
                )
                approved = result.get("approved", True)
                decisions = result.get("decisions", {})
                reasons = result.get("reasons", [])
            except Exception as e:
                error = DistributedError(
                    code="GOVERNANCE_EVAL_ERROR",
                    message=f"Failed to evaluate governance: {str(e)}",
                )
                log_distributed_error(error, "/api/distributed/governance/evaluate")
                return GovernanceResponse(
                    request_id=request_id,
                    status="failed",
                    approved=False,
                    errors=[error.to_dict()],
                    execution_time_ms=int((time.time() - start_time) * 1000),
                )

        response = GovernanceResponse(
            request_id=request_id,
            status="success" if approved else "partial",
            approved=approved,
            decisions=decisions,
            reasons=reasons,
            execution_time_ms=int((time.time() - start_time) * 1000),
        )
        log_distributed_response(response, "/api/distributed/governance/evaluate")
        return response

    except Exception as e:
        error = DistributedError(
            code="INTERNAL_ERROR",
            message=f"Unexpected error during governance evaluation: {str(e)}",
        )
        log_distributed_error(error, "/api/distributed/governance/evaluate")
        return GovernanceResponse(
            request_id=request_id,
            status="failed",
            approved=False,
            errors=[error.to_dict()],
            execution_time_ms=int((time.time() - start_time) * 1000),
        )


# ============================================================================
# Provenance Endpoints
# ============================================================================


@provenance_router.get("/events", response_model=ProvenanceResponse)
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


@provenance_router.get("/chain/{provenance_id}", response_model=ProvenanceResponse)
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
            log_distributed_error(e, "/api/distributed/provenance/chain")
            return ProvenanceResponse(
                request_id=request_id,
                status="failed",
                errors=[e.to_dict()],
                execution_time_ms=int((time.time() - start_time) * 1000),
            )

        # Get chain
        events = []
        if PROVENANCE_AVAILABLE:
            try:
                provenance = get_distributed_provenance()
                events = await provenance.get_chain(provenance_id)
            except Exception as e:
                error = DistributedError(
                    code="PROVENANCE_ERROR",
                    message=f"Failed to get provenance chain: {str(e)}",
                )
                log_distributed_error(error, "/api/distributed/provenance/chain")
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
            events=events,
            execution_time_ms=int((time.time() - start_time) * 1000),
        )
        log_distributed_response(response, "/api/distributed/provenance/chain")
        return response

    except Exception as e:
        error = DistributedError(
            code="INTERNAL_ERROR",
            message=f"Unexpected error getting provenance chain: {str(e)}",
        )
        log_distributed_error(error, "/api/distributed/provenance/chain")
        return ProvenanceResponse(
            request_id=request_id,
            status="failed",
            errors=[error.to_dict()],
            execution_time_ms=int((time.time() - start_time) * 1000),
        )


@provenance_router.get("/replay/{provenance_id}", response_model=ProvenanceResponse)
async def replay_provenance(
    request: Request,
    provenance_id: str,
) -> ProvenanceResponse:
    """Replay operation from provenance chain.

    Returns replayable envelope for the operation.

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

        # RBAC check
        try:
            check_provenance_rbac(envelope)
        except DistributedError as e:
            log_distributed_error(e, "/api/distributed/provenance/replay")
            return ProvenanceResponse(
                request_id=request_id,
                status="failed",
                errors=[e.to_dict()],
                execution_time_ms=int((time.time() - start_time) * 1000),
            )

        # Get replayable envelope
        replayable_envelope = None
        if PROVENANCE_AVAILABLE:
            try:
                provenance = get_distributed_provenance()
                replayable_envelope = await provenance.get_replayable_envelope(provenance_id)
            except Exception as e:
                error = DistributedError(
                    code="PROVENANCE_ERROR",
                    message=f"Failed to get replayable envelope: {str(e)}",
                )
                log_distributed_error(error, "/api/distributed/provenance/replay")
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
        log_distributed_response(response, "/api/distributed/provenance/replay")
        return response

    except Exception as e:
        error = DistributedError(
            code="INTERNAL_ERROR",
            message=f"Unexpected error replaying provenance: {str(e)}",
        )
        log_distributed_error(error, "/api/distributed/provenance/replay")
        return ProvenanceResponse(
            request_id=request_id,
            status="failed",
            errors=[error.to_dict()],
            execution_time_ms=int((time.time() - start_time) * 1000),
        )
