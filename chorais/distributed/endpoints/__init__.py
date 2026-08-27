"""Distributed endpoints package for remote execution, registry, governance, and provenance.

This package provides a coherent distributed API surface for:
- Remote execution (with routing, scheduling, fallback)
- Registry operations (queries, mutations)
- Governance evaluation and policy checks
- Provenance tracking and replay
- Routing plan generation and evaluation
- Safety posture and trust assessment
- RBAC enforcement and audit logging

All endpoints are FastAPI-compatible, deterministic, and replayable.

Modules:
- base: Shared types, error models, response envelopes
- contracts: Request/response Pydantic models
- execution: Remote execution endpoints
- registry: Remote registry endpoints
- governance: Remote governance endpoints
- provenance: Remote provenance endpoints
- routing: Routing-focused endpoints
- safety: Safety posture and trust endpoints
- rbac: RBAC enforcement helpers
- audit: Endpoint-level audit helpers
"""

from chorais.distributed.endpoints.base import (
    DistributedError,
    DistributedRequestEnvelope,
    DistributedResponseEnvelope,
    OperationType,
    ResponseStatus,
)
from chorais.distributed.endpoints.contracts import (
    ExecutionRequest,
    ExecutionResponse,
    RegistryRequest,
    RegistryResponse,
    GovernanceRequest,
    GovernanceResponse,
    ProvenanceRequest,
    ProvenanceResponse,
    RoutingRequest,
    RoutingResponse,
    SafetyRequest,
    SafetyResponse,
)
from chorais.distributed.endpoints.rbac import (
    require_role,
    check_routing_rbac,
    check_registry_rbac,
    check_governance_rbac,
    check_safety_rbac,
    check_provenance_rbac,
    get_user_roles_from_request,
)
from chorais.distributed.endpoints.audit import (
    log_distributed_request,
    log_distributed_response,
    log_distributed_error,
)

__all__ = [
    # Base types
    "DistributedError",
    "DistributedRequestEnvelope",
    "DistributedResponseEnvelope",
    "OperationType",
    "ResponseStatus",
    # Contracts
    "ExecutionRequest",
    "ExecutionResponse",
    "RegistryRequest",
    "RegistryResponse",
    "GovernanceRequest",
    "GovernanceResponse",
    "ProvenanceRequest",
    "ProvenanceResponse",
    "RoutingRequest",
    "RoutingResponse",
    "SafetyRequest",
    "SafetyResponse",
    # Helpers
    "require_role",
    "check_routing_rbac",
    "check_registry_rbac",
    "check_governance_rbac",
    "check_safety_rbac",
    "check_provenance_rbac",
    "get_user_roles_from_request",
    "log_distributed_request",
    "log_distributed_response",
    "log_distributed_error",
]
