"""Unified RBAC module for backend, Presence, and distributed subsystems (CEIT-2.8.4.8 Step 3).

Provides:
- Unified role hierarchy (viewer, operator, admin)
- Permission-based access control
- Cross-subsystem role enforcement
- Integration with security envelope
"""

from chorais.web.rbac.models import (
    Role,
    Permission,
    RBACContext,
    create_rbac_context,
)
from chorais.web.rbac.enforcer import (
    RBACEnforcer,
    get_rbac_enforcer,
    enforce_role,
    enforce_permission,
    has_any_role,
    has_all_roles,
)

__all__ = [
    "Role",
    "Permission",
    "RBACContext",
    "create_rbac_context",
    "RBACEnforcer",
    "get_rbac_enforcer",
    "enforce_role",
    "enforce_permission",
    "has_any_role",
    "has_all_roles",
]
