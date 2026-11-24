"""Routing and safety endpoints for distributed operations.

Routing endpoints:
- GET /api/distributed/routing/nodes: Query available routing nodes
- GET /api/distributed/routing/plan: Generate routing plan (dry-run)

Safety endpoints:
- GET /api/distributed/safety/posture: Evaluate safety posture
- GET /api/distributed/safety/trust: Evaluate trust-rank
- POST /api/distributed/safety/evaluate: Combined safety evaluation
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
    RoutingRequest,
    RoutingResponse,
    SafetyRequest,
    SafetyResponse,
)
from chorais.distributed.endpoints.rbac import (
    check_routing_rbac,
    check_safety_rbac,
    get_user_roles_from_request,
)
from chorais.distributed.endpoints.audit import (
    log_distributed_request,
    log_distributed_response,
    log_distributed_error,
)

# Try to import routing components
try:
    from chorais.routing.distributed_planner import get_distributed_planner
    from chorais.routing.distributed_scheduler import get_distributed_scheduler
    ROUTING_AVAILABLE = True
except ImportError:
    ROUTING_AVAILABLE = False

# Try to import safety components
try:
    from chorais.safety.distributed_posture import get_distributed_posture
    from chorais.safety.distributed_trust import get_distributed_trust
    SAFETY_AVAILABLE = True
except ImportError:
    SAFETY_AVAILABLE = False

# Create routers
routing_router = APIRouter(prefix="/api/distributed/routing", tags=["routing"])
safety_router = APIRouter(prefix="/api/distributed/safety", tags=["safety"])


# ============================================================================
# Routing Endpoints
# ============================================================================


@routing_router.get("/nodes", response_model=RoutingResponse)
async def list_routing_nodes(
    request: Request,
) -> RoutingResponse:
    """List available routing nodes with schema and governance metadata.

    Args:
        request: FastAPI Request

    Returns:
        RoutingResponse with nodes list
    """
    start_time = time.time()
    request_id = str(__import__('uuid').uuid4())

    try:
        caller_roles = get_user_roles_from_request(request)
        envelope = DistributedRequestEnvelope(
            request_id=request_id,
            operation_type=OperationType.ROUTING,
            caller_roles=caller_roles,
        )

        # RBAC check
        try:
            check_routing_rbac(envelope)
        except DistributedError as e:
            log_distributed_error(e, "/api/distributed/routing/nodes")
            return RoutingResponse(
                request_id=request_id,
                status="failed",
                errors=[e.to_dict()],
                execution_time_ms=int((time.time() - start_time) * 1000),
            )

        # Get nodes from routing
        nodes = []
        if ROUTING_AVAILABLE:
            try:
                planner = get_distributed_planner()
                # Get available nodes from planner
                nodes = await planner.get_available_nodes()
            except Exception as e:
                error = DistributedError(
                    code="ROUTING_ERROR",
                    message=f"Failed to get routing nodes: {str(e)}",
                )
                log_distributed_error(error, "/api/distributed/routing/nodes")
                return RoutingResponse(
                    request_id=request_id,
                    status="failed",
                    errors=[error.to_dict()],
                    execution_time_ms=int((time.time() - start_time) * 1000),
                )

        response = RoutingResponse(
            request_id=request_id,
            status="success",
            nodes=nodes,
            execution_time_ms=int((time.time() - start_time) * 1000),
        )
        log_distributed_response(response, "/api/distributed/routing/nodes")
        return response

    except Exception as e:
        error = DistributedError(
            code="INTERNAL_ERROR",
            message=f"Unexpected error getting routing nodes: {str(e)}",
        )
        log_distributed_error(error, "/api/distributed/routing/nodes")
        return RoutingResponse(
            request_id=request_id,
            status="failed",
            errors=[error.to_dict()],
            execution_time_ms=int((time.time() - start_time) * 1000),
        )


@routing_router.post("/plan", response_model=RoutingResponse)
async def get_routing_plan(
    request: Request,
    plan_request: RoutingRequest,
) -> RoutingResponse:
    """Generate routing plan for hypothetical request (dry-run).

    Args:
        request: FastAPI Request
        plan_request: Routing plan request

    Returns:
        RoutingResponse with plan
    """
    start_time = time.time()
    request_id = plan_request.request_id

    try:
        caller_roles = get_user_roles_from_request(request)
        envelope = DistributedRequestEnvelope(
            request_id=request_id,
            operation_type=OperationType.ROUTING,
            caller_roles=caller_roles,
            caller_id=plan_request.caller_id,
        )

        # RBAC check
        try:
            check_routing_rbac(envelope)
        except DistributedError as e:
            log_distributed_error(e, "/api/distributed/routing/plan")
            return RoutingResponse(
                request_id=request_id,
                status="failed",
                errors=[e.to_dict()],
                execution_time_ms=int((time.time() - start_time) * 1000),
            )

        # Generate plan
        plan = {}
        if ROUTING_AVAILABLE:
            try:
                planner = get_distributed_planner()
                plan = await planner.plan_route(
                    source=plan_request.source_partition,
                    target=plan_request.target_partition,
                    context=plan_request.query_params,
                )
            except Exception as e:
                error = DistributedError(
                    code="PLANNING_ERROR",
                    message=f"Failed to generate routing plan: {str(e)}",
                )
                log_distributed_error(error, "/api/distributed/routing/plan")
                return RoutingResponse(
                    request_id=request_id,
                    status="failed",
                    errors=[error.to_dict()],
                    execution_time_ms=int((time.time() - start_time) * 1000),
                )

        response = RoutingResponse(
            request_id=request_id,
            status="success",
            plan=plan,
            execution_time_ms=int((time.time() - start_time) * 1000),
        )
        log_distributed_response(response, "/api/distributed/routing/plan")
        return response

    except Exception as e:
        error = DistributedError(
            code="INTERNAL_ERROR",
            message=f"Unexpected error generating plan: {str(e)}",
        )
        log_distributed_error(error, "/api/distributed/routing/plan")
        return RoutingResponse(
            request_id=request_id,
            status="failed",
            errors=[error.to_dict()],
            execution_time_ms=int((time.time() - start_time) * 1000),
        )


# ============================================================================
# Safety Endpoints
# ============================================================================


@safety_router.get("/posture", response_model=SafetyResponse)
async def evaluate_safety_posture(
    request: Request,
    target_node: Optional[str] = None,
) -> SafetyResponse:
    """Evaluate safety posture for target node.

    Args:
        request: FastAPI Request
        target_node: Target node ID

    Returns:
        SafetyResponse with posture evaluation
    """
    start_time = time.time()
    request_id = str(__import__('uuid').uuid4())

    try:
        caller_roles = get_user_roles_from_request(request)
        envelope = DistributedRequestEnvelope(
            request_id=request_id,
            operation_type=OperationType.SAFETY,
            caller_roles=caller_roles,
        )

        # RBAC check
        try:
            check_safety_rbac(envelope)
        except DistributedError as e:
            log_distributed_error(e, "/api/distributed/safety/posture")
            return SafetyResponse(
                request_id=request_id,
                status="failed",
                errors=[e.to_dict()],
                execution_time_ms=int((time.time() - start_time) * 1000),
            )

        # Evaluate posture
        posture_eval = {}
        if SAFETY_AVAILABLE:
            try:
                posture = get_distributed_posture()
                posture_eval = await posture.evaluate(target_node=target_node)
            except Exception as e:
                error = DistributedError(
                    code="SAFETY_ERROR",
                    message=f"Failed to evaluate posture: {str(e)}",
                )
                log_distributed_error(error, "/api/distributed/safety/posture")
                return SafetyResponse(
                    request_id=request_id,
                    status="failed",
                    errors=[error.to_dict()],
                    execution_time_ms=int((time.time() - start_time) * 1000),
                )

        response = SafetyResponse(
            request_id=request_id,
            status="success",
            posture=posture_eval,
            safe_to_execute=posture_eval.get("safe", True),
            execution_time_ms=int((time.time() - start_time) * 1000),
        )
        log_distributed_response(response, "/api/distributed/safety/posture")
        return response

    except Exception as e:
        error = DistributedError(
            code="INTERNAL_ERROR",
            message=f"Unexpected error evaluating posture: {str(e)}",
        )
        log_distributed_error(error, "/api/distributed/safety/posture")
        return SafetyResponse(
            request_id=request_id,
            status="failed",
            errors=[error.to_dict()],
            execution_time_ms=int((time.time() - start_time) * 1000),
        )


@safety_router.get("/trust", response_model=SafetyResponse)
async def evaluate_trust_rank(
    request: Request,
    target_node: Optional[str] = None,
) -> SafetyResponse:
    """Evaluate trust-rank for target node.

    Args:
        request: FastAPI Request
        target_node: Target node ID

    Returns:
        SafetyResponse with trust evaluation
    """
    start_time = time.time()
    request_id = str(__import__('uuid').uuid4())

    try:
        caller_roles = get_user_roles_from_request(request)
        envelope = DistributedRequestEnvelope(
            request_id=request_id,
            operation_type=OperationType.SAFETY,
            caller_roles=caller_roles,
        )

        # RBAC check
        try:
            check_safety_rbac(envelope)
        except DistributedError as e:
            log_distributed_error(e, "/api/distributed/safety/trust")
            return SafetyResponse(
                request_id=request_id,
                status="failed",
                errors=[e.to_dict()],
                execution_time_ms=int((time.time() - start_time) * 1000),
            )

        # Evaluate trust
        trust_eval = {}
        if SAFETY_AVAILABLE:
            try:
                trust = get_distributed_trust()
                trust_eval = await trust.evaluate(target_node=target_node)
            except Exception as e:
                error = DistributedError(
                    code="SAFETY_ERROR",
                    message=f"Failed to evaluate trust: {str(e)}",
                )
                log_distributed_error(error, "/api/distributed/safety/trust")
                return SafetyResponse(
                    request_id=request_id,
                    status="failed",
                    errors=[error.to_dict()],
                    execution_time_ms=int((time.time() - start_time) * 1000),
                )

        response = SafetyResponse(
            request_id=request_id,
            status="success",
            trust=trust_eval,
            safe_to_execute=trust_eval.get("trusted", True),
            execution_time_ms=int((time.time() - start_time) * 1000),
        )
        log_distributed_response(response, "/api/distributed/safety/trust")
        return response

    except Exception as e:
        error = DistributedError(
            code="INTERNAL_ERROR",
            message=f"Unexpected error evaluating trust: {str(e)}",
        )
        log_distributed_error(error, "/api/distributed/safety/trust")
        return SafetyResponse(
            request_id=request_id,
            status="failed",
            errors=[error.to_dict()],
            execution_time_ms=int((time.time() - start_time) * 1000),
        )


@safety_router.post("/evaluate", response_model=SafetyResponse)
async def evaluate_combined_safety(
    request: Request,
    safety_request: SafetyRequest,
) -> SafetyResponse:
    """Combined safety evaluation (posture + trust + context).

    Args:
        request: FastAPI Request
        safety_request: Safety evaluation request

    Returns:
        SafetyResponse with combined decision
    """
    start_time = time.time()
    request_id = safety_request.request_id

    try:
        caller_roles = get_user_roles_from_request(request)
        envelope = DistributedRequestEnvelope(
            request_id=request_id,
            operation_type=OperationType.SAFETY,
            caller_roles=caller_roles,
            caller_id=safety_request.caller_id,
        )

        # RBAC check
        try:
            check_safety_rbac(envelope)
        except DistributedError as e:
            log_distributed_error(e, "/api/distributed/safety/evaluate")
            return SafetyResponse(
                request_id=request_id,
                status="failed",
                errors=[e.to_dict()],
                execution_time_ms=int((time.time() - start_time) * 1000),
            )

        # Combined evaluation
        posture_eval = {}
        trust_eval = {}
        combined_decision = {"safe": True, "risk_factors": []}

        if SAFETY_AVAILABLE:
            try:
                posture = get_distributed_posture()
                trust = get_distributed_trust()

                posture_eval = await posture.evaluate(
                    target_node=safety_request.target_node,
                    context=safety_request.operation_context,
                )
                trust_eval = await trust.evaluate(
                    target_node=safety_request.target_node,
                    context=safety_request.operation_context,
                )

                # Combine results
                safe = posture_eval.get("safe", True) and trust_eval.get("trusted", True)
                combined_decision = {
                    "safe": safe,
                    "risk_factors": (
                        posture_eval.get("risk_factors", []) +
                        trust_eval.get("risk_factors", [])
                    ),
                }
            except Exception as e:
                error = DistributedError(
                    code="SAFETY_ERROR",
                    message=f"Failed to evaluate safety: {str(e)}",
                )
                log_distributed_error(error, "/api/distributed/safety/evaluate")
                return SafetyResponse(
                    request_id=request_id,
                    status="failed",
                    errors=[error.to_dict()],
                    execution_time_ms=int((time.time() - start_time) * 1000),
                )

        response = SafetyResponse(
            request_id=request_id,
            status="success",
            posture=posture_eval,
            trust=trust_eval,
            combined_decision=combined_decision,
            safe_to_execute=combined_decision.get("safe", True),
            risk_factors=combined_decision.get("risk_factors", []),
            execution_time_ms=int((time.time() - start_time) * 1000),
        )
        log_distributed_response(response, "/api/distributed/safety/evaluate")
        return response

    except Exception as e:
        error = DistributedError(
            code="INTERNAL_ERROR",
            message=f"Unexpected error during safety evaluation: {str(e)}",
        )
        log_distributed_error(error, "/api/distributed/safety/evaluate")
        return SafetyResponse(
            request_id=request_id,
            status="failed",
            errors=[error.to_dict()],
            execution_time_ms=int((time.time() - start_time) * 1000),
        )
