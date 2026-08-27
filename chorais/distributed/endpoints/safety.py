"""Remote safety endpoints for distributed operations.

Provides:
- GET /api/distributed/safety/posture: Evaluate safety posture
- GET /api/distributed/safety/trust: Evaluate trust-rank
- POST /api/distributed/safety/evaluate: Combined safety evaluation

Integrates with routing, schema, RBAC, governance, and safety modules.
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
    SafetyRequest,
    SafetyResponse,
)
from chorais.distributed.endpoints.rbac import (
    check_safety_rbac,
    get_user_roles_from_request,
)
from chorais.distributed.endpoints.audit import (
    log_distributed_request,
    log_distributed_response,
    log_distributed_error,
)

# Try to import safety components
try:
    from chorais.safety.distributed_posture import get_distributed_posture
    from chorais.safety.distributed_trust import get_distributed_trust
    SAFETY_AVAILABLE = True
except ImportError:
    SAFETY_AVAILABLE = False

# Create router
router = APIRouter(prefix="/api/distributed/safety", tags=["safety"])


@router.get("/posture", response_model=SafetyResponse)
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


@router.get("/trust", response_model=SafetyResponse)
async def evaluate_safety_trust(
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


@router.post("/evaluate", response_model=SafetyResponse)
async def evaluate_combined_safety(
    request: Request,
    safety_request: SafetyRequest,
) -> SafetyResponse:
    """Evaluate combined safety (posture + trust).

    Args:
        request: FastAPI Request
        safety_request: Safety evaluation request

    Returns:
        SafetyResponse with combined safety decision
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

        # Evaluate both posture and trust
        posture_eval = {}
        trust_eval = {}
        risk_factors = []

        if SAFETY_AVAILABLE:
            try:
                posture = get_distributed_posture()
                trust = get_distributed_trust()

                posture_eval = await posture.evaluate(target_node=safety_request.target_node)
                trust_eval = await trust.evaluate(target_node=safety_request.target_node)

                # Determine safety decision
                posture_safe = posture_eval.get("safe", True)
                trust_score = trust_eval.get("score", 1.0)
                posture_score = posture_eval.get("score", 1.0)

                # Check against thresholds
                threshold_posture = safety_request.threshold_scores.get("posture", 0.5)
                threshold_trust = safety_request.threshold_scores.get("trust", 0.5)

                if posture_score < threshold_posture:
                    risk_factors.append("Posture score below threshold")
                if trust_score < threshold_trust:
                    risk_factors.append("Trust score below threshold")

                safe_to_execute = (
                    posture_safe and
                    posture_score >= threshold_posture and
                    trust_score >= threshold_trust
                )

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
            combined_decision={
                "safe": len(risk_factors) == 0,
                "risk_factor_count": len(risk_factors),
            },
            safe_to_execute=len(risk_factors) == 0,
            risk_factors=risk_factors,
            execution_time_ms=int((time.time() - start_time) * 1000),
        )
        log_distributed_response(response, "/api/distributed/safety/evaluate")
        return response

    except Exception as e:
        error = DistributedError(
            code="INTERNAL_ERROR",
            message=f"Unexpected error evaluating safety: {str(e)}",
        )
        log_distributed_error(error, "/api/distributed/safety/evaluate")
        return SafetyResponse(
            request_id=request_id,
            status="failed",
            errors=[error.to_dict()],
            execution_time_ms=int((time.time() - start_time) * 1000),
        )
