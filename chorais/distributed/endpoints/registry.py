"""Remote registry endpoints for distributed operations.

Provides:
- GET /api/distributed/registry/nodes: Query registry nodes
- GET /api/distributed/registry/entries: Query registry entries
- POST /api/distributed/registry/mutate: Apply registry mutations

Integrates with routing, schema, RBAC, governance, and provenance.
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
    RegistryRequest,
    RegistryResponse,
)
from chorais.distributed.endpoints.rbac import (
    check_registry_rbac,
    get_user_roles_from_request,
)
from chorais.distributed.endpoints.audit import (
    log_distributed_request,
    log_distributed_response,
    log_distributed_error,
)

# Try to import registry
try:
    from chorais.registry.distributed_registry import get_distributed_registry
    REGISTRY_AVAILABLE = True
except ImportError:
    REGISTRY_AVAILABLE = False

router = APIRouter(prefix="/api/distributed/registry", tags=["registry"])


@router.get("/nodes", response_model=RegistryResponse)
async def list_registry_nodes(
    request: Request,
    filter_type: Optional[str] = None,
) -> RegistryResponse:
    """Query registry nodes with optional filtering.

    Args:
        request: FastAPI Request
        filter_type: Optional filter by node type

    Returns:
        RegistryResponse with nodes list
    """
    start_time = time.time()
    request_id = __import__('uuid').uuid4()

    try:
        caller_roles = get_user_roles_from_request(request)
        envelope = DistributedRequestEnvelope(
            request_id=str(request_id),
            operation_type=OperationType.REGISTRY,
            caller_roles=caller_roles,
        )

        # RBAC check
        try:
            check_registry_rbac(envelope, "query_nodes")
        except DistributedError as e:
            log_distributed_error(e, "/api/distributed/registry/nodes")
            return RegistryResponse(
                request_id=str(request_id),
                status="failed",
                errors=[e.to_dict()],
                execution_time_ms=int((time.time() - start_time) * 1000),
            )

        # Get nodes from registry
        nodes = []
        if REGISTRY_AVAILABLE:
            try:
                registry = get_distributed_registry()
                nodes = await registry.get_nodes(filter_type=filter_type)
            except Exception as e:
                error = DistributedError(
                    code="REGISTRY_ERROR",
                    message=f"Failed to query registry nodes: {str(e)}",
                )
                log_distributed_error(error, "/api/distributed/registry/nodes")
                return RegistryResponse(
                    request_id=str(request_id),
                    status="failed",
                    errors=[error.to_dict()],
                    execution_time_ms=int((time.time() - start_time) * 1000),
                )

        response = RegistryResponse(
            request_id=str(request_id),
            status="success",
            nodes=nodes,
            execution_time_ms=int((time.time() - start_time) * 1000),
        )
        log_distributed_response(response, "/api/distributed/registry/nodes")
        return response

    except Exception as e:
        error = DistributedError(
            code="INTERNAL_ERROR",
            message=f"Unexpected error querying nodes: {str(e)}",
        )
        log_distributed_error(error, "/api/distributed/registry/nodes")
        return RegistryResponse(
            request_id=str(request_id),
            status="failed",
            errors=[error.to_dict()],
            execution_time_ms=int((time.time() - start_time) * 1000),
        )


@router.get("/entries", response_model=RegistryResponse)
async def list_registry_entries(
    request: Request,
    filter_type: Optional[str] = None,
    filter_node: Optional[str] = None,
) -> RegistryResponse:
    """Query registry entries with optional filtering.

    Args:
        request: FastAPI Request
        filter_type: Optional filter by entry type
        filter_node: Optional filter by node

    Returns:
        RegistryResponse with entries list
    """
    start_time = time.time()
    request_id = str(__import__('uuid').uuid4())

    try:
        caller_roles = get_user_roles_from_request(request)
        envelope = DistributedRequestEnvelope(
            request_id=request_id,
            operation_type=OperationType.REGISTRY,
            caller_roles=caller_roles,
        )

        # RBAC check
        try:
            check_registry_rbac(envelope, "query_entries")
        except DistributedError as e:
            log_distributed_error(e, "/api/distributed/registry/entries")
            return RegistryResponse(
                request_id=request_id,
                status="failed",
                errors=[e.to_dict()],
                execution_time_ms=int((time.time() - start_time) * 1000),
            )

        # Get entries from registry
        entries = []
        if REGISTRY_AVAILABLE:
            try:
                registry = get_distributed_registry()
                entries = await registry.get_entries(
                    filter_type=filter_type,
                    filter_node=filter_node,
                )
            except Exception as e:
                error = DistributedError(
                    code="REGISTRY_ERROR",
                    message=f"Failed to query registry entries: {str(e)}",
                )
                log_distributed_error(error, "/api/distributed/registry/entries")
                return RegistryResponse(
                    request_id=request_id,
                    status="failed",
                    errors=[error.to_dict()],
                    execution_time_ms=int((time.time() - start_time) * 1000),
                )

        response = RegistryResponse(
            request_id=request_id,
            status="success",
            entries=entries,
            execution_time_ms=int((time.time() - start_time) * 1000),
        )
        log_distributed_response(response, "/api/distributed/registry/entries")
        return response

    except Exception as e:
        error = DistributedError(
            code="INTERNAL_ERROR",
            message=f"Unexpected error querying entries: {str(e)}",
        )
        log_distributed_error(error, "/api/distributed/registry/entries")
        return RegistryResponse(
            request_id=request_id,
            status="failed",
            errors=[error.to_dict()],
            execution_time_ms=int((time.time() - start_time) * 1000),
        )


@router.post("/mutate", response_model=RegistryResponse)
async def mutate_registry(
    request: Request,
    mutation_request: RegistryRequest,
) -> RegistryResponse:
    """Apply registry mutations.

    Requires operator role or higher.

    Args:
        request: FastAPI Request
        mutation_request: Registry mutation request

    Returns:
        RegistryResponse with mutation result
    """
    start_time = time.time()
    request_id = mutation_request.request_id

    try:
        caller_roles = get_user_roles_from_request(request)
        envelope = DistributedRequestEnvelope(
            request_id=request_id,
            operation_type=OperationType.REGISTRY,
            caller_roles=caller_roles,
            caller_id=mutation_request.caller_id,
        )

        # RBAC check
        try:
            check_registry_rbac(envelope, "mutate")
        except DistributedError as e:
            log_distributed_error(e, "/api/distributed/registry/mutate")
            return RegistryResponse(
                request_id=request_id,
                status="failed",
                errors=[e.to_dict()],
                execution_time_ms=int((time.time() - start_time) * 1000),
            )

        # Apply mutation
        mutation_result = {}
        if REGISTRY_AVAILABLE:
            try:
                registry = get_distributed_registry()
                mutation_result = await registry.apply_mutation(
                    mutation_payload=mutation_request.mutation_payload,
                )
            except Exception as e:
                error = DistributedError(
                    code="MUTATION_FAILED",
                    message=f"Failed to apply mutation: {str(e)}",
                )
                log_distributed_error(error, "/api/distributed/registry/mutate")
                return RegistryResponse(
                    request_id=request_id,
                    status="failed",
                    errors=[error.to_dict()],
                    execution_time_ms=int((time.time() - start_time) * 1000),
                )

        response = RegistryResponse(
            request_id=request_id,
            status="success",
            mutation_result=mutation_result,
            execution_time_ms=int((time.time() - start_time) * 1000),
        )
        log_distributed_response(response, "/api/distributed/registry/mutate")
        return response

    except Exception as e:
        error = DistributedError(
            code="INTERNAL_ERROR",
            message=f"Unexpected error during mutation: {str(e)}",
        )
        log_distributed_error(error, "/api/distributed/registry/mutate")
        return RegistryResponse(
            request_id=request_id,
            status="failed",
            errors=[error.to_dict()],
            execution_time_ms=int((time.time() - start_time) * 1000),
        )
