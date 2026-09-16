"""RBAC data models for unified role/permission enforcement (CEIT-2.8.4.8).

Defines:
- Role: 3-tier role hierarchy (viewer, operator, admin)
- Permission: Fine-grained permissions
- RBACContext: Complete RBAC context for a request
- Utilities for role/permission creation
"""

from dataclasses import dataclass, field
from enum import Enum
from typing import Dict, List, Optional, Set
from datetime import datetime, timezone


class Role(str, Enum):
    """3-tier unified role hierarchy."""
    VIEWER = "viewer"
    OPERATOR = "operator"
    ADMIN = "admin"

    @staticmethod
    def hierarchy_level(role: "Role") -> int:
        """Get numeric level for role hierarchy.

        Args:
            role: Role to get level for

        Returns:
            Integer level (higher = more privileged)
        """
        levels = {
            Role.VIEWER: 0,
            Role.OPERATOR: 1,
            Role.ADMIN: 2,
        }
        return levels.get(role, -1)

    @staticmethod
    def from_string(value: str) -> Optional["Role"]:
        """Convert string to Role enum.

        Args:
            value: String value (viewer, operator, admin)

        Returns:
            Role enum or None if invalid
        """
        for role in Role:
            if role.value == value:
                return role
        return None


class Permission(str, Enum):
    """Fine-grained permissions (role-independent)."""
    # Data permissions
    READ = "read"
    WRITE = "write"
    DELETE = "delete"

    # System permissions
    EXECUTE = "execute"
    CONFIGURE = "configure"
    MONITOR = "monitor"

    # Administrative permissions
    MANAGE_USERS = "manage_users"
    MANAGE_ROLES = "manage_roles"
    MANAGE_POLICIES = "manage_policies"
    MANAGE_AUDIT = "manage_audit"

    # Advanced permissions
    ADMIN_ACTION = "admin_action"
    BYPASS_APPROVAL = "bypass_approval"
    OVERRIDE_LIMIT = "override_limit"

    @staticmethod
    def from_string(value: str) -> Optional["Permission"]:
        """Convert string to Permission enum.

        Args:
            value: String value

        Returns:
            Permission enum or None if invalid
        """
        for perm in Permission:
            if perm.value == value:
                return perm
        return None


# Default role-to-permissions mapping
DEFAULT_ROLE_PERMISSIONS: Dict[Role, Set[Permission]] = {
    Role.VIEWER: {
        Permission.READ,
        Permission.MONITOR,
    },
    Role.OPERATOR: {
        Permission.READ,
        Permission.WRITE,
        Permission.EXECUTE,
        Permission.MONITOR,
    },
    Role.ADMIN: {
        Permission.READ,
        Permission.WRITE,
        Permission.DELETE,
        Permission.EXECUTE,
        Permission.CONFIGURE,
        Permission.MONITOR,
        Permission.MANAGE_USERS,
        Permission.MANAGE_ROLES,
        Permission.MANAGE_POLICIES,
        Permission.MANAGE_AUDIT,
        Permission.ADMIN_ACTION,
        Permission.BYPASS_APPROVAL,
        Permission.OVERRIDE_LIMIT,
    },
}


@dataclass(frozen=True)
class RBACContext:
    """Complete RBAC context for a request.

    Represents all role and permission information for a single user/session.

    Attributes:
        user_id: Unique user identifier
        session_id: Session identifier
        roles: Set of roles assigned to user
        permissions: Computed set of permissions (from roles)
        effective_role: Highest role in role set
        role_source: Where roles came from (auth, ldap, oauth, envelope, etc)
        assigned_at: When roles were assigned
        expires_at: When roles expire (optional)
        restrictions: Additional restrictions (optional)
    """

    user_id: str
    session_id: str
    roles: frozenset  # frozenset[Role]
    permissions: frozenset  # frozenset[Permission]
    effective_role: Role
    role_source: str = "auth"  # auth, ldap, oauth, envelope, etc
    assigned_at: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    expires_at: Optional[str] = None
    restrictions: Optional[Dict[str, str]] = None

    @property
    def has_roles(self) -> bool:
        """Check if any roles assigned."""
        return len(self.roles) > 0

    @property
    def has_permissions(self) -> bool:
        """Check if any permissions assigned."""
        return len(self.permissions) > 0

    def has_role(self, role: Role) -> bool:
        """Check if context has specific role.

        Args:
            role: Role to check

        Returns:
            True if role present
        """
        return role in self.roles

    def has_any_role(self, roles: List[Role]) -> bool:
        """Check if context has any of specified roles.

        Args:
            roles: Roles to check

        Returns:
            True if any role present
        """
        return any(r in self.roles for r in roles)

    def has_all_roles(self, roles: List[Role]) -> bool:
        """Check if context has all specified roles.

        Args:
            roles: Roles to check

        Returns:
            True if all roles present
        """
        return all(r in self.roles for r in roles)

    def has_permission(self, permission: Permission) -> bool:
        """Check if context has specific permission.

        Args:
            permission: Permission to check

        Returns:
            True if permission present
        """
        return permission in self.permissions

    def has_any_permission(self, permissions: List[Permission]) -> bool:
        """Check if context has any of specified permissions.

        Args:
            permissions: Permissions to check

        Returns:
            True if any permission present
        """
        return any(p in self.permissions for p in permissions)

    def has_all_permissions(self, permissions: List[Permission]) -> bool:
        """Check if context has all specified permissions.

        Args:
            permissions: Permissions to check

        Returns:
            True if all permissions present
        """
        return all(p in self.permissions for p in permissions)

    def min_role_for_permission(self, permission: Permission) -> Optional[Role]:
        """Get minimum role required for permission.

        Args:
            permission: Permission to check

        Returns:
            Minimum role required, or None if permission not found
        """
        for role in [Role.VIEWER, Role.OPERATOR, Role.ADMIN]:
            if permission in DEFAULT_ROLE_PERMISSIONS.get(role, set()):
                return role
        return None

    def to_dict(self) -> Dict[str, any]:
        """Convert context to dict.

        Returns:
            Dictionary representation
        """
        return {
            "user_id": self.user_id,
            "session_id": self.session_id,
            "roles": sorted([r.value for r in self.roles]),
            "permissions": sorted([p.value for p in self.permissions]),
            "effective_role": self.effective_role.value,
            "role_source": self.role_source,
            "assigned_at": self.assigned_at,
            "expires_at": self.expires_at,
            "restrictions": self.restrictions or {},
        }


def create_rbac_context(
    user_id: str,
    session_id: str,
    roles: List[Role],
    role_source: str = "auth",
    expires_at: Optional[str] = None,
    restrictions: Optional[Dict[str, str]] = None,
) -> RBACContext:
    """Create RBAC context from role list.

    Automatically computes permissions from roles using DEFAULT_ROLE_PERMISSIONS.

    Args:
        user_id: User identifier
        session_id: Session identifier
        roles: List of roles to assign
        role_source: Source of roles (default: auth)
        expires_at: Optional expiration timestamp
        restrictions: Optional additional restrictions

    Returns:
        RBACContext with computed permissions
    """
    # Deduplicate and convert roles
    unique_roles = {Role.from_string(r.value if isinstance(r, Role) else r) for r in roles}
    unique_roles.discard(None)
    role_set = frozenset(unique_roles)

    # Compute permissions from roles
    permissions = set()
    for role in role_set:
        permissions.update(DEFAULT_ROLE_PERMISSIONS.get(role, set()))
    perm_set = frozenset(permissions)

    # Determine effective role (highest in hierarchy)
    effective_role = max(
        (r for r in role_set),
        key=lambda r: Role.hierarchy_level(r),
        default=Role.VIEWER,
    )

    return RBACContext(
        user_id=user_id,
        session_id=session_id,
        roles=role_set,
        permissions=perm_set,
        effective_role=effective_role,
        role_source=role_source,
        expires_at=expires_at,
        restrictions=restrictions,
    )
