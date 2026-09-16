"""RBAC enforcement utilities (CEIT-2.8.4.8).

Provides:
- RBACEnforcer: Central enforcement engine
- Global enforcer singleton
- Helper functions for common checks
- Integration with security envelope
"""

from typing import Optional, List, Callable
import logging

from chorais.web.rbac.models import (
    Role,
    Permission,
    RBACContext,
    create_rbac_context,
)

logger = logging.getLogger(__name__)

# Global RBAC enforcer instance
_current_enforcer: Optional["RBACEnforcer"] = None


class RBACEnforcer:
    """Central RBAC enforcement engine.

    Provides unified interface for role/permission enforcement across subsystems.
    """

    def __init__(self):
        """Initialize enforcer."""
        self.context: Optional[RBACContext] = None

    def set_context(self, context: RBACContext) -> None:
        """Set current RBAC context.

        Args:
            context: RBAC context to enforce
        """
        self.context = context

    def get_context(self) -> Optional[RBACContext]:
        """Get current RBAC context.

        Returns:
            Current context or None
        """
        return self.context

    def clear_context(self) -> None:
        """Clear current RBAC context."""
        self.context = None

    def enforce_role(
        self,
        required_role: Role,
        context: Optional[RBACContext] = None,
        raise_on_failure: bool = True,
    ) -> bool:
        """Enforce that context has required role.

        Args:
            required_role: Role to require
            context: RBAC context (uses current if not provided)
            raise_on_failure: Whether to raise exception on failure

        Returns:
            True if requirement met

        Raises:
            PermissionError if raise_on_failure=True and check fails
        """
        ctx = context or self.context
        if not ctx:
            if raise_on_failure:
                raise PermissionError("No RBAC context set")
            return False

        if not ctx.has_role(required_role):
            if raise_on_failure:
                raise PermissionError(
                    f"User {ctx.user_id} missing required role: {required_role.value}"
                )
            return False

        logger.debug(
            f"Role enforcement succeeded: {ctx.user_id} has {required_role.value}"
        )
        return True

    def enforce_permission(
        self,
        required_permission: Permission,
        context: Optional[RBACContext] = None,
        raise_on_failure: bool = True,
    ) -> bool:
        """Enforce that context has required permission.

        Args:
            required_permission: Permission to require
            context: RBAC context (uses current if not provided)
            raise_on_failure: Whether to raise exception on failure

        Returns:
            True if requirement met

        Raises:
            PermissionError if raise_on_failure=True and check fails
        """
        ctx = context or self.context
        if not ctx:
            if raise_on_failure:
                raise PermissionError("No RBAC context set")
            return False

        if not ctx.has_permission(required_permission):
            if raise_on_failure:
                raise PermissionError(
                    f"User {ctx.user_id} missing required permission: {required_permission.value}"
                )
            return False

        logger.debug(
            f"Permission enforcement succeeded: {ctx.user_id} has {required_permission.value}"
        )
        return True

    def enforce_any_role(
        self,
        required_roles: List[Role],
        context: Optional[RBACContext] = None,
        raise_on_failure: bool = True,
    ) -> bool:
        """Enforce that context has any of required roles.

        Args:
            required_roles: Roles to require (any one)
            context: RBAC context (uses current if not provided)
            raise_on_failure: Whether to raise exception on failure

        Returns:
            True if requirement met
        """
        ctx = context or self.context
        if not ctx:
            if raise_on_failure:
                raise PermissionError("No RBAC context set")
            return False

        if not ctx.has_any_role(required_roles):
            if raise_on_failure:
                raise PermissionError(
                    f"User {ctx.user_id} missing any of required roles: {[r.value for r in required_roles]}"
                )
            return False

        return True

    def enforce_all_roles(
        self,
        required_roles: List[Role],
        context: Optional[RBACContext] = None,
        raise_on_failure: bool = True,
    ) -> bool:
        """Enforce that context has all required roles.

        Args:
            required_roles: Roles to require (all)
            context: RBAC context (uses current if not provided)
            raise_on_failure: Whether to raise exception on failure

        Returns:
            True if requirement met
        """
        ctx = context or self.context
        if not ctx:
            if raise_on_failure:
                raise PermissionError("No RBAC context set")
            return False

        if not ctx.has_all_roles(required_roles):
            if raise_on_failure:
                raise PermissionError(
                    f"User {ctx.user_id} missing all required roles: {[r.value for r in required_roles]}"
                )
            return False

        return True

    def enforce_permission_via_envelope(
        self,
        permission: Permission,
        envelope_roles: List[str],
        raise_on_failure: bool = True,
    ) -> bool:
        """Enforce permission directly from envelope roles (no context needed).

        Args:
            permission: Permission to check
            envelope_roles: Roles from security envelope (as strings)
            raise_on_failure: Whether to raise exception on failure

        Returns:
            True if permission granted

        Raises:
            PermissionError if raise_on_failure=True and check fails
        """
        # Convert string roles to Role enums
        roles = [Role.from_string(r) for r in envelope_roles]
        roles = [r for r in roles if r is not None]

        # Create temporary context
        temp_context = create_rbac_context(
            user_id="envelope_user",
            session_id="envelope_session",
            roles=roles,
            role_source="envelope",
        )

        return self.enforce_permission(
            permission,
            context=temp_context,
            raise_on_failure=raise_on_failure,
        )


def get_rbac_enforcer() -> RBACEnforcer:
    """Get global RBAC enforcer instance.

    Returns:
        Global enforcer singleton
    """
    global _current_enforcer
    if _current_enforcer is None:
        _current_enforcer = RBACEnforcer()
    return _current_enforcer


def reset_rbac_enforcer() -> None:
    """Reset global RBAC enforcer (useful for testing)."""
    global _current_enforcer
    _current_enforcer = None


def enforce_role(
    required_role: Role,
    raise_on_failure: bool = True,
) -> bool:
    """Global helper: enforce required role.

    Uses global enforcer's current context.

    Args:
        required_role: Role to require
        raise_on_failure: Whether to raise on failure

    Returns:
        True if requirement met
    """
    return get_rbac_enforcer().enforce_role(
        required_role,
        raise_on_failure=raise_on_failure,
    )


def enforce_permission(
    required_permission: Permission,
    raise_on_failure: bool = True,
) -> bool:
    """Global helper: enforce required permission.

    Uses global enforcer's current context.

    Args:
        required_permission: Permission to require
        raise_on_failure: Whether to raise on failure

    Returns:
        True if requirement met
    """
    return get_rbac_enforcer().enforce_permission(
        required_permission,
        raise_on_failure=raise_on_failure,
    )


def has_any_role(roles: List[Role]) -> bool:
    """Global helper: check if context has any role.

    Uses global enforcer's current context.

    Args:
        roles: Roles to check

    Returns:
        True if any role present
    """
    ctx = get_rbac_enforcer().get_context()
    return ctx.has_any_role(roles) if ctx else False


def has_all_roles(roles: List[Role]) -> bool:
    """Global helper: check if context has all roles.

    Uses global enforcer's current context.

    Args:
        roles: Roles to check

    Returns:
        True if all roles present
    """
    ctx = get_rbac_enforcer().get_context()
    return ctx.has_all_roles(roles) if ctx else False
