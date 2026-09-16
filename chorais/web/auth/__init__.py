"""
Authentication and authorization package for Chorais Web.

Provides Basic Auth, OAuth, RBAC, session management, and CSRF protection.
"""

from .csrf import CSRFProtection, CSRFToken
from .endpoints import (
    AuthService,
    LoginRequest,
    LoginResponse,
    LogoutResponse,
    MeResponse,
    UserInfo,
    get_auth_service,
    set_auth_service,
    get_oauth_config,
    set_oauth_config,
)
from .middleware import AuthMiddleware
from .oauth import (
    OAuthFlow,
    OAuthIdentity,
    OAuthState,
    OAuthStateStore,
    get_oauth_state_store,
)
from .password_file import PasswordManager, load_admin_password
from .rbac import PERMISSIONS, Role, has_permission, require_any_role, require_permission, require_role
from .sessions import Session, SessionStore, get_session_store
from .user_file import User, UserFileValidator, find_user_by_email, load_users

__all__ = [
    "AuthMiddleware",
    "AuthService",
    "CSRFProtection",
    "CSRFToken",
    "LoginRequest",
    "LoginResponse",
    "LogoutResponse",
    "MeResponse",
    "OAuthFlow",
    "OAuthIdentity",
    "OAuthState",
    "OAuthStateStore",
    "PERMISSIONS",
    "PasswordManager",
    "Role",
    "Session",
    "SessionStore",
    "User",
    "UserFileValidator",
    "UserInfo",
    "find_user_by_email",
    "get_auth_service",
    "get_oauth_config",
    "get_oauth_state_store",
    "get_session_store",
    "has_permission",
    "load_admin_password",
    "load_users",
    "require_any_role",
    "require_permission",
    "require_role",
    "set_auth_service",
    "set_oauth_config",
    "set_auth_service",
]
