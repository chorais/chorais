"""RBAC enforcement helpers for distributed endpoints.

Provides:
- require_role: Dependency for FastAPI endpoints
- check_routing_rbac: RBAC check for routing operations
- check_registry_rbac: RBAC check for registry operations
- check_governance_rbac: RBAC check for governance operations
- get_user_roles_from_request: Extract roles from HTTP request
"""

from typing import List, Optional
from fastapi import HTTPException, status, Request
from chorais.distributed.endpoints.base import DistributedError, DistributedRequestEnvelope


# Role hierarchy: viewer < operator < admin
ROLE_HIERARCHY = {
    "viewer": 0,
    "operator": 1,
    "admin": 2,
}


def get_user_roles_from_request(request: Request) -> List[str]:
    """Extract user roles from HTTP request.

    Currently returns viewer role by default.
    In production, integrate with auth system (JWT, OAuth, SAML, etc.).

    Args:
        request: FastAPI Request object

    Returns:
        List of user roles
    """
    # TODO: Integrate with auth system
    # For now, return viewer role
    return ["viewer"]


def require_role(min_role: str = "viewer"):
    """FastAPI dependency to require minimum role.

    Args:
        min_role: Minimum required role (viewer, operator, admin)

    Returns:
        Dependency function

    Raises:
        HTTPException: If user doesn't have required role
    """

    async def role_check(request: Request):
        user_roles = get_user_roles_from_request(request)
        min_role_level = ROLE_HIERARCHY.get(min_role, 0)

        # Check if user has required role level
        user_level = max(
            [ROLE_HIERARCHY.get(role, 0) for role in user_roles],
            default=0,
        )

        if user_level < min_role_level:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Insufficient permissions. Required: {min_role}, got: {user_roles}",
            )

        return user_roles

    return role_check


def check_routing_rbac(envelope: DistributedRequestEnvelope) -> bool:
    """Check RBAC for routing operations.

    Routing operations require at least 'operator' role.

    Args:
        envelope: DistributedRequestEnvelope

    Returns:
        True if RBAC check passes

    Raises:
        DistributedError: If RBAC check fails
    """
    required_level = ROLE_HIERARCHY.get("operator", 1)
    user_level = max(
        [ROLE_HIERARCHY.get(role, 0) for role in envelope.caller_roles],
        default=-1,
    )

    if user_level < required_level:
        raise DistributedError(
            code="RBAC_DENIED",
            message=f"Routing operation requires 'operator' role or higher",
            details={
                "required_role": "operator",
                "caller_roles": envelope.caller_roles,
                "operation_type": envelope.operation_type.value,
            },
            governance_reason="Insufficient routing permissions",
        )

    return True


def check_registry_rbac(envelope: DistributedRequestEnvelope, operation: str) -> bool:
    """Check RBAC for registry operations.

    - Query operations (GET nodes, GET entries) require 'viewer' role
    - Mutation operations (POST mutate) require 'operator' role

    Args:
        envelope: DistributedRequestEnvelope
        operation: Registry operation type (query_nodes, query_entries, mutate)

    Returns:
        True if RBAC check passes

    Raises:
        DistributedError: If RBAC check fails
    """
    required_role = "viewer"
    if operation == "mutate":
        required_role = "operator"

    required_level = ROLE_HIERARCHY.get(required_role, 0)
    user_level = max(
        [ROLE_HIERARCHY.get(role, 0) for role in envelope.caller_roles],
        default=-1,
    )

    if user_level < required_level:
        raise DistributedError(
            code="RBAC_DENIED",
            message=f"Registry {operation} requires '{required_role}' role or higher",
            details={
                "required_role": required_role,
                "caller_roles": envelope.caller_roles,
                "operation": operation,
            },
            governance_reason=f"Insufficient registry permissions for {operation}",
        )

    return True


def check_governance_rbac(envelope: DistributedRequestEnvelope) -> bool:
    """Check RBAC for governance operations.

    Governance evaluation requires 'operator' role or higher.

    Args:
        envelope: DistributedRequestEnvelope

    Returns:
        True if RBAC check passes

    Raises:
        DistributedError: If RBAC check fails
    """
    required_level = ROLE_HIERARCHY.get("operator", 1)
    user_level = max(
        [ROLE_HIERARCHY.get(role, 0) for role in envelope.caller_roles],
        default=-1,
    )

    if user_level < required_level:
        raise DistributedError(
            code="RBAC_DENIED",
            message="Governance evaluation requires 'operator' role or higher",
            details={
                "required_role": "operator",
                "caller_roles": envelope.caller_roles,
            },
            governance_reason="Insufficient governance permissions",
        )

    return True


def check_safety_rbac(envelope: DistributedRequestEnvelope) -> bool:
    """Check RBAC for safety operations.

    Safety evaluation requires 'viewer' role (read-only).

    Args:
        envelope: DistributedRequestEnvelope

    Returns:
        True if RBAC check passes

    Raises:
        DistributedError: If RBAC check fails
    """
    required_level = ROLE_HIERARCHY.get("viewer", 0)
    user_level = max(
        [ROLE_HIERARCHY.get(role, 0) for role in envelope.caller_roles],
        default=-1,
    )

    if user_level < required_level:
        raise DistributedError(
            code="RBAC_DENIED",
            message="Safety evaluation requires at least 'viewer' role",
            details={
                "required_role": "viewer",
                "caller_roles": envelope.caller_roles,
            },
            governance_reason="Insufficient safety permissions",
        )

    return True


def check_provenance_rbac(envelope: DistributedRequestEnvelope) -> bool:
    """Check RBAC for provenance operations.

    Provenance read requires 'viewer' role.

    Args:
        envelope: DistributedRequestEnvelope

    Returns:
        True if RBAC check passes

    Raises:
        DistributedError: If RBAC check fails
    """
    required_level = ROLE_HIERARCHY.get("viewer", 0)
    user_level = max(
        [ROLE_HIERARCHY.get(role, 0) for role in envelope.caller_roles],
        default=-1,
    )

    if user_level < required_level:
        raise DistributedError(
            code="RBAC_DENIED",
            message="Provenance access requires at least 'viewer' role",
            details={
                "required_role": "viewer",
                "caller_roles": envelope.caller_roles,
            },
            governance_reason="Insufficient provenance permissions",
        )

    return True
