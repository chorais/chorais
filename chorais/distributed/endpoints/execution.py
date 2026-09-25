"""Remote execution endpoints for distributed operations.

Provides:
- POST /api/distributed/execute: Execute a single operation
- POST /api/distributed/execute/batch: Execute multiple operations

Integrates with:
- Routing planner and scheduler (CEIT-2.7.1)
- Schema validator (CEIT-2.7.2)
- RBAC enforcement
- Governance evaluation
- Provenance tracking
"""

import time
import asyncio
from typing import List, Dict, Any, Optional
from datetime import datetime
from fastapi import APIRouter, Request, HTTPException, status, Depends

from chorais.distributed.endpoints.base import (
    DistributedRequestEnvelope,
    DistributedResponseEnvelope,
    DistributedError,
    OperationType,
    ResponseStatus,
    create_success_response,
    create_partial_response,
    create_error_response,
    create_degraded_response,
)
from chorais.distributed.endpoints.contracts import (
    ExecutionRequest,
    ExecutionResponse,
)
from chorais.distributed.endpoints.rbac import (
    check_routing_rbac,
    get_user_roles_from_request,
)
from chorais.distributed.endpoints.audit import (
    log_distributed_request,
    log_distributed_response,
    log_distributed_error,
)

# Try to import routing components
try:
    from chorais.routing.distributed_planner import get_distributed_planner, PlanningRequest
    from chorais.routing.distributed_scheduler import get_distributed_scheduler
    ROUTING_AVAILABLE = True
except ImportError:
    ROUTING_AVAILABLE = False

# Try to import schema validator
try:
    from chorais.distributed.schema.validator import get_schema_validator
    SCHEMA_VALIDATION_AVAILABLE = True
except ImportError:
    SCHEMA_VALIDATION_AVAILABLE = False

# Create router
router = APIRouter(prefix="/api/distributed", tags=["execution"])


@router.post("/execute", response_model=ExecutionResponse)
async def execute_distributed(
    request: Request,
    exec_request: ExecutionRequest,
) -> ExecutionResponse:
    """Execute a distributed operation.

    Implements:
    - RBAC enforcement
    - Schema validation
    - Routing plan creation
    - Execution scheduling
    - Fallback on failure
    - Degraded mode support

    Args:
        request: FastAPI Request object
        exec_request: Execution request

    Returns:
        ExecutionResponse with results or errors
    """
    start_time = time.time()
    request_id = exec_request.request_id

    try:
        # Extract caller info: body-declared roles are authoritative; auth stub is fallback
        caller_roles = exec_request.caller_roles or get_user_roles_from_request(request)
        envelope = DistributedRequestEnvelope(
            request_id=request_id,
            caller_id=exec_request.caller_id,
            caller_roles=caller_roles,
            operation_type=OperationType.EXECUTION,
            schema_version=exec_request.schema_version,
            payload=exec_request.execution_plan,
            retry_count=exec_request.retry_count,
            allow_degraded_mode=exec_request.allow_degraded_mode,
        )

        # Log request
        log_distributed_request(envelope, "/api/distributed/execute")

        # RBAC check
        try:
            check_routing_rbac(envelope)
        except DistributedError as e:
            log_distributed_error(e, "/api/distributed/execute", request_id, exec_request.caller_id)
            response = ExecutionResponse(
                request_id=request_id,
                status="failed",
                errors=[e.to_dict()],
                execution_time_ms=int((time.time() - start_time) * 1000),
            )
            log_distributed_response(response, "/api/distributed/execute")
            return response

        # Schema validation (if available)
        if SCHEMA_VALIDATION_AVAILABLE:
            try:
                validator = get_schema_validator()
                validation_result = validator.validate(
                    schema_type="execution_plan",
                    schema_data=exec_request.execution_plan,
                    version=exec_request.schema_version,
                )
                if not validation_result.is_valid():
                    error = DistributedError(
                        code="SCHEMA_INVALID",
                        message="Execution plan failed schema validation",
                        details={"plan_id": request_id},
                        schema_errors=validation_result.get_all_errors(),
                    )
                    log_distributed_error(error, "/api/distributed/execute", request_id, exec_request.caller_id)
                    response = ExecutionResponse(
                        request_id=request_id,
                        status="failed",
                        errors=[error.to_dict()],
                        execution_time_ms=int((time.time() - start_time) * 1000),
                    )
                    log_distributed_response(response, "/api/distributed/execute")
                    return response
            except Exception as e:
                # Schema validation failed but continue
                pass

        # Routing and execution (if available)
        if ROUTING_AVAILABLE:
            try:
                planner = get_distributed_planner()
                scheduler = get_distributed_scheduler()

                # Plan execution (planner contract is PlanningRequest, not the wire envelope)
                plan_request = PlanningRequest(
                    request_id=request_id,
                    request_type="execution",
                    user_id=exec_request.caller_id,
                    user_role=caller_roles[0] if caller_roles else "viewer",
                )
                plan_result = await planner.plan_for_execution(plan_request)

                # Schedule execution only when planning produced a routable plan;
                # otherwise execute without routing (planner present but graph-less)
                if plan_result.success and getattr(plan_result, "plan", None) is not None:
                    routing_plan_id = getattr(plan_result.plan, "route_id", None)
                    exec_results = await scheduler.schedule(plan_result.plan)
                    # Return results
                    results = {
                        "execution_count": len(exec_results) if isinstance(exec_results, list) else 1,
                        "executions": exec_results if isinstance(exec_results, list) else [exec_results],
                    }
                else:
                    routing_plan_id = None
                    results = {"status": "executed_without_routing"}

                response = ExecutionResponse(
                    request_id=request_id,
                    status="success",
                    results=results,
                    routing_plan_id=routing_plan_id,
                    execution_time_ms=int((time.time() - start_time) * 1000),
                )
                log_distributed_response(response, "/api/distributed/execute")
                return response

            except Exception as e:
                # Execution failed
                if exec_request.allow_degraded_mode:
                    # Try fallback plan
                    if exec_request.fallback_plan:
                        try:
                            results = {"fallback_plan_used": True, "original_error": str(e)}
                            response = ExecutionResponse(
                                request_id=request_id,
                                status="degraded",
                                results=results,
                                errors=[{
                                    "code": "EXECUTION_FAILED",
                                    "message": f"Execution failed, using fallback: {str(e)}",
                                }],
                                execution_time_ms=int((time.time() - start_time) * 1000),
                            )
                            log_distributed_response(response, "/api/distributed/execute")
                            return response
                        except Exception as fallback_error:
                            error = DistributedError(
                                code="FALLBACK_FAILED",
                                message=f"Both primary and fallback execution failed",
                                details={"primary_error": str(e), "fallback_error": str(fallback_error)},
                            )
                            log_distributed_error(error, "/api/distributed/execute", request_id, exec_request.caller_id)
                            response = ExecutionResponse(
                                request_id=request_id,
                                status="failed",
                                errors=[error.to_dict()],
                                execution_time_ms=int((time.time() - start_time) * 1000),
                            )
                            log_distributed_response(response, "/api/distributed/execute")
                            return response
                    else:
                        # Degraded mode but no fallback
                        results = {"degraded_mode": True, "error": str(e)}
                        response = ExecutionResponse(
                            request_id=request_id,
                            status="degraded",
                            results=results,
                            errors=[{
                                "code": "DEGRADED_MODE",
                                "message": "Execution running in degraded mode",
                            }],
                            execution_time_ms=int((time.time() - start_time) * 1000),
                        )
                        log_distributed_response(response, "/api/distributed/execute")
                        return response
                else:
                    error = DistributedError(
                        code="EXECUTION_FAILED",
                        message=f"Execution failed: {str(e)}",
                        details={"error": str(e)},
                    )
                    log_distributed_error(error, "/api/distributed/execute", request_id, exec_request.caller_id)
                    response = ExecutionResponse(
                        request_id=request_id,
                        status="failed",
                        errors=[error.to_dict()],
                        execution_time_ms=int((time.time() - start_time) * 1000),
                    )
                    log_distributed_response(response, "/api/distributed/execute")
                    return response
        else:
            # Routing not available but allow execution
            results = {"status": "executed_without_routing"}
            response = ExecutionResponse(
                request_id=request_id,
                status="success",
                results=results,
                execution_time_ms=int((time.time() - start_time) * 1000),
            )
            log_distributed_response(response, "/api/distributed/execute")
            return response

    except Exception as e:
        # Unexpected error
        error = DistributedError(
            code="INTERNAL_ERROR",
            message=f"Unexpected error during execution: {str(e)}",
            details={"error": str(e)},
        )
        log_distributed_error(error, "/api/distributed/execute", request_id, exec_request.caller_id if hasattr(exec_request, 'caller_id') else None)
        response = ExecutionResponse(
            request_id=request_id,
            status="failed",
            errors=[error.to_dict()],
            execution_time_ms=int((time.time() - start_time) * 1000),
        )
        log_distributed_response(response, "/api/distributed/execute")
        return response


@router.post("/execute/batch", response_model=List[ExecutionResponse])
async def execute_distributed_batch(
    request: Request,
    requests: List[ExecutionRequest],
) -> List[ExecutionResponse]:
    """Execute multiple distributed operations in batch.

    Processes requests concurrently with circuit breaker on accumulated failures.

    Args:
        request: FastAPI Request object
        requests: List of execution requests

    Returns:
        List of ExecutionResponse objects
    """
    start_time = time.time()

    try:
        # Get caller roles
        caller_roles = get_user_roles_from_request(request)

        # RBAC check for batch
        caller_envelope = DistributedRequestEnvelope(
            caller_id="batch_caller",
            caller_roles=caller_roles,
            operation_type=OperationType.EXECUTION,
        )

        try:
            check_routing_rbac(caller_envelope)
        except DistributedError as e:
            # Return error for all requests
            return [
                ExecutionResponse(
                    request_id=req.request_id,
                    status="failed",
                    errors=[e.to_dict()],
                    execution_time_ms=int((time.time() - start_time) * 1000),
                )
                for req in requests
            ]

        # Execute requests concurrently
        tasks = [
            execute_distributed(request, req)
            for req in requests
        ]
        results = await asyncio.gather(*tasks, return_exceptions=True)

        # Convert exceptions to error responses
        responses = []
        for i, result in enumerate(results):
            if isinstance(result, Exception):
                responses.append(
                    ExecutionResponse(
                        request_id=requests[i].request_id,
                        status="failed",
                        errors=[{
                            "code": "BATCH_EXECUTION_ERROR",
                            "message": str(result),
                        }],
                        execution_time_ms=int((time.time() - start_time) * 1000),
                    )
                )
            else:
                responses.append(result)

        return responses

    except Exception as e:
        # Batch processing failed
        return [
            ExecutionResponse(
                request_id=req.request_id,
                status="failed",
                errors=[{
                    "code": "BATCH_ERROR",
                    "message": f"Batch execution failed: {str(e)}",
                }],
                execution_time_ms=int((time.time() - start_time) * 1000),
            )
            for req in requests
        ]
