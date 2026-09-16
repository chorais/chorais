"""
Role-Based Access Control (RBAC).

Defines roles and implements RBAC enforcement via FastAPI dependencies.
"""

from __future__ import annotations

from enum import Enum
from typing import Callable

from fastapi import Depends, HTTPException, Request


class Role(str, Enum):
    """Role definitions."""
    
    ADMIN = "admin"
    OPERATOR = "operator"
    VIEWER = "viewer"


# Permission matrix
PERMISSIONS = {
    Role.ADMIN: {
        "runtime.read",
        "runtime.write",
        "plugins.read",
        "plugins.write",
        "background.read",
        "background.write",
        "settings.read",
        "settings.write",
    },
    Role.OPERATOR: {
        "runtime.read",
        "runtime.write",
        "plugins.read",
        "background.read",
        "background.write",
    },
    Role.VIEWER: {
        "runtime.read",
        "plugins.read",
        "background.read",
    },
}


def get_required_permissions(resource: str, action: str) -> str:
    """Get required permission."""
    return f"{resource}.{action}"


async def require_role(required_role: Role) -> Callable:
    """
    Dependency for requiring a specific role.
    
    Usage:
        @app.get("/admin-only")
        async def admin_endpoint(user = Depends(require_role(Role.ADMIN))):
            ...
    """
    async def check_role(request: Request) -> dict:
        user = getattr(request.state, 'user', None)
        
        if not user:
            raise HTTPException(status_code=401, detail="Unauthorized")
        
        user_roles = user.get('roles', [])
        
        if required_role.value not in user_roles:
            raise HTTPException(status_code=403, detail="Forbidden")
        
        return user
    
    return check_role


async def require_any_role(required_roles: list[str | Role]) -> Callable:
    """
    Dependency for requiring any of multiple roles.
    
    Usage:
        @app.get("/operator-or-admin")
        async def op_endpoint(user = Depends(require_any_role([Role.ADMIN, Role.OPERATOR]))):
            ...
    """
    role_values = [r.value if isinstance(r, Role) else r for r in required_roles]
    
    async def check_roles(request: Request) -> dict:
        user = getattr(request.state, 'user', None)
        
        if not user:
            raise HTTPException(status_code=401, detail="Unauthorized")
        
        user_roles = user.get('roles', [])
        
        if not any(r in user_roles for r in role_values):
            raise HTTPException(status_code=403, detail="Forbidden")
        
        return user
    
    return check_roles


def has_permission(user: dict, permission: str) -> bool:
    """Check if user has permission."""
    user_roles = user.get('roles', [])
    
    for role_str in user_roles:
        try:
            role = Role(role_str)
            if permission in PERMISSIONS.get(role, set()):
                return True
        except ValueError:
            continue
    
    return False


def require_permission(permission: str) -> Callable:
    """Dependency for requiring a specific permission."""
    async def check_permission(request: Request) -> dict:
        user = getattr(request.state, 'user', None)
        
        if not user:
            raise HTTPException(status_code=401, detail="Unauthorized")
        
        if not has_permission(user, permission):
            raise HTTPException(status_code=403, detail="Forbidden")
        
        return user
    
    return check_permission
