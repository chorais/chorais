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
from chorais.web.rbac.roles import (
    DEFAULT_SUBJECT_ROLES,
    FileRoleManager,
    RoleManager,
    canonical_role_values,
    permissions_for_role_strings,
)
from chorais.web.rbac.vocabulary import (
    PERMISSION_ALIASES,
    describe_vocabulary,
    resolve_permission,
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
    # WS-3 (CAND-0146 P3): unified role resolution + vocabulary map
    "DEFAULT_SUBJECT_ROLES",
    "FileRoleManager",
    "RoleManager",
    "canonical_role_values",
    "permissions_for_role_strings",
    "PERMISSION_ALIASES",
    "describe_vocabulary",
    "resolve_permission",
]
