"""
Authentication endpoints for login, logout, and user info.

Implements Basic Auth + OAuth login flow.
"""

from __future__ import annotations

from pathlib import Path
from typing import Optional
from urllib.parse import urlencode
from datetime import datetime, timedelta

from fastapi import APIRouter, Request, HTTPException, Query, Response
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

from .password_file import PasswordManager
from .sessions import get_session_store
from .user_file import find_user_by_email, load_users
from .oauth import (
    get_oauth_state_store,
    OAuthIdentity,
    OAuthFlow,
)
from .providers import MicrosoftProvider, GoogleProvider


router = APIRouter()


class LoginRequest(BaseModel):
    """Login request body."""
    
    username: str = Field(..., description="Email or 'admin'")
    password: str = Field(..., description="Password")


class LoginResponse(BaseModel):
    """Login response body."""
    
    status: str
    user: dict
    csrf_token: str


class LogoutResponse(BaseModel):
    """Logout response body."""
    
    status: str


class UserInfo(BaseModel):
    """Current user info."""
    
    user_id: str
    email: str
    roles: list[str]


class MeResponse(BaseModel):
    """GET /auth/me response."""
    
    status: str
    user: UserInfo


class AuthService:
    """Service for authentication operations."""
    
    def __init__(
        self,
        admin_password_hash: str,
        users: list,
        password_manager: PasswordManager,
    ):
        """Initialize auth service."""
        self.admin_password_hash = admin_password_hash
        self.users = users
        self.password_manager = password_manager
    
    def authenticate_admin(self, password: str) -> bool:
        """Authenticate admin user."""
        return self.password_manager.verify(password, self.admin_password_hash)
    
    def authenticate_user(self, email: str, password: str) -> Optional[dict]:
        """Authenticate user by email."""
        # For now, we don't store user passwords - only admin password
        # This is simplified; in production, user passwords would be stored
        user = find_user_by_email(self.users, email)
        
        if not user:
            return None
        
        # Placeholder: in production, compare password hash
        # For now, reject user login (only admin works)
        return None


# Global auth service (will be set during app startup)
_auth_service: Optional[AuthService] = None


def set_auth_service(service: AuthService) -> None:
    """Set global auth service."""
    global _auth_service
    _auth_service = service


def get_auth_service() -> AuthService:
    """Get auth service."""
    if _auth_service is None:
        raise RuntimeError("Auth service not initialized")
    return _auth_service


@router.post("/login", response_model=LoginResponse)
async def login(request: Request, data: LoginRequest) -> JSONResponse:
    """
    Login endpoint.
    
    Accepts username (email or 'admin') and password.
    Returns JSON response with user info and session cookie.
    
    The session cookie is automatically set in the response with:
      - HttpOnly flag (prevents JavaScript access)
      - Secure flag (HTTPS only in production)
      - SameSite=Lax (CSRF protection)
      - 24-hour expiration
    
    Response (deterministically ordered):
      - csrf_token: CSRF token for form submissions
      - status: "ok"
      - user: User information (user_id, email, roles)
    """
    auth_service = get_auth_service()
    session_store = get_session_store()
    
    username = data.username.strip()
    password = data.password
    
    # Try admin login
    if username.lower() == "admin":
        if not auth_service.authenticate_admin(password):
            raise HTTPException(
                status_code=401,
                detail="Invalid credentials",
            )
        
        # Admin user - create session
        session = session_store.create(
            user_id="admin",
            email="admin@localhost",
            roles=["admin"],
        )
        
        # Create response with session data
        response_data = {
            "csrf_token": session.csrf_token,
            "status": "ok",
            "user": {
                "email": session.email,
                "roles": session.roles,
                "user_id": session.user_id,
            },
        }
        
        response = JSONResponse(content=response_data, status_code=200)
        
        # Set session cookie (will be set by middleware, but also set here explicitly)
        response.set_cookie(
            key="session_id",
            value=session.session_id,
            max_age=24 * 3600,
            path="/",
            httponly=True,
            samesite="lax",
            secure=False,  # Set to True in production with HTTPS
        )
        
        # Set CSRF token cookie for frontend
        response.set_cookie(
            key="csrf_token",
            value=session.csrf_token,
            max_age=24 * 3600,
            path="/",
            httponly=False,  # Frontend needs to read this
            samesite="lax",
            secure=False,  # Set to True in production with HTTPS
        )
        
        return response
    
    # Try user email login
    user = find_user_by_email(auth_service.users, username)
    
    if not user:
        raise HTTPException(
            status_code=401,
            detail="Invalid credentials",
        )
    
    # Authenticate user (placeholder)
    if not auth_service.authenticate_user(user.email, password):
        raise HTTPException(
            status_code=401,
            detail="Invalid credentials",
        )
    
    # Create session
    session = session_store.create(
        user_id=user.email,
        email=user.email,
        roles=user.roles,
    )
    
    # Create response with session data
    response_data = {
        "csrf_token": session.csrf_token,
        "status": "ok",
        "user": {
            "email": session.email,
            "roles": session.roles,
            "user_id": session.user_id,
        },
    }
    
    response = JSONResponse(content=response_data, status_code=200)
    
    # Set session cookie
    response.set_cookie(
        key="session_id",
        value=session.session_id,
        max_age=24 * 3600,
        path="/",
        httponly=True,
        samesite="lax",
        secure=False,
    )
    
    # Set CSRF token cookie for frontend
    response.set_cookie(
        key="csrf_token",
        value=session.csrf_token,
        max_age=24 * 3600,
        path="/",
        httponly=False,
        samesite="lax",
        secure=False,
    )
    
    return response


@router.post("/logout", response_model=LogoutResponse)
async def logout(request: Request) -> JSONResponse:
    """
    Logout endpoint.
    
    Clears session cookie and removes session from server.
    
    Response (deterministically ordered):
      - status: "ok"
    """
    session_store = get_session_store()
    session_id = request.cookies.get("session_id")
    
    if session_id:
        session_store.delete(session_id)
    
    response = JSONResponse(content={"status": "ok"}, status_code=200)
    
    # Clear session cookie
    response.delete_cookie(
        key="session_id",
        path="/",
        samesite="lax",
    )
    
    # Clear CSRF token cookie
    response.delete_cookie(
        key="csrf_token",
        path="/",
        samesite="lax",
    )
    
    return response


@router.get("/me", response_model=MeResponse)
async def get_me(request: Request) -> JSONResponse:
    """
    Get current user info.
    
    Returns authenticated user details with deterministically ordered response.
    
    Response (deterministically ordered):
      - status: "ok"
      - user: User information (email, roles, user_id)
    """
    user = getattr(request.state, 'user', None)
    
    if not user:
        raise HTTPException(
            status_code=401,
            detail="Unauthorized",
        )
    
    # Return deterministically ordered response
    response_data = {
        "status": "ok",
        "user": {
            "email": user["email"],
            "roles": user["roles"],
            "user_id": user["user_id"],
        },
    }
    
    return JSONResponse(content=response_data, status_code=200)


# Global OAuth config
_oauth_config: Optional[Any] = None


def set_oauth_config(config: Any) -> None:
    """Set global OAuth config."""
    global _oauth_config
    _oauth_config = config


def get_oauth_config() -> Optional[Any]:
    """Get OAuth config."""
    return _oauth_config


# OAuth Endpoints


@router.get("/login/microsoft")
async def login_microsoft(request: Request) -> dict:
    """
    Initiate Microsoft 365 OAuth login.
    
    Redirects to Microsoft authorization endpoint.
    """
    oauth_config = get_oauth_config()
    
    if not oauth_config or not oauth_config.enabled:
        raise HTTPException(status_code=501, detail="OAuth not enabled")
    
    if "microsoft" not in oauth_config.providers:
        raise HTTPException(status_code=501, detail="Microsoft OAuth not configured")
    
    provider_config = oauth_config.providers["microsoft"]
    
    # Create state token for CSRF protection
    state_store = get_oauth_state_store()
    state = state_store.create()
    
    # Build Microsoft auth URL
    provider = MicrosoftProvider(
        client_id=provider_config.client_id,
        client_secret=provider_config.client_secret,
        redirect_uri=provider_config.redirect_uri,
    )
    
    auth_url = provider.build_authorize_url(state.state_token)
    
    return {
        "status": "redirect",
        "redirect_url": auth_url,
    }


@router.get("/login/google")
async def login_google(request: Request) -> dict:
    """
    Initiate Google OAuth login.
    
    Redirects to Google authorization endpoint.
    """
    oauth_config = get_oauth_config()
    
    if not oauth_config or not oauth_config.enabled:
        raise HTTPException(status_code=501, detail="OAuth not enabled")
    
    if "google" not in oauth_config.providers:
        raise HTTPException(status_code=501, detail="Google OAuth not configured")
    
    provider_config = oauth_config.providers["google"]
    
    # Create state token for CSRF protection
    state_store = get_oauth_state_store()
    state = state_store.create()
    
    # Build Google auth URL
    provider = GoogleProvider(
        client_id=provider_config.client_id,
        client_secret=provider_config.client_secret,
        redirect_uri=provider_config.redirect_uri,
    )
    
    auth_url = provider.build_authorize_url(state.state_token)
    
    return {
        "status": "redirect",
        "redirect_url": auth_url,
    }


@router.get("/callback/microsoft")
async def callback_microsoft(
    request: Request,
    code: Optional[str] = Query(None),
    state: Optional[str] = Query(None),
    error: Optional[str] = Query(None),
) -> dict:
    """
    Microsoft OAuth callback endpoint.
    
    Processes authorization code and creates session.
    """
    oauth_config = get_oauth_config()
    
    if not oauth_config or not oauth_config.enabled:
        raise HTTPException(status_code=501, detail="OAuth not enabled")
    
    # Check for OAuth errors
    if error:
        raise HTTPException(status_code=400, detail=f"OAuth error: {error}")
    
    # Validate state
    if not state:
        raise HTTPException(status_code=400, detail="Missing state parameter")
    
    state_store = get_oauth_state_store()
    if not state_store.validate(state):
        raise HTTPException(status_code=403, detail="Invalid or expired state")
    
    # Exchange code for token
    if not code:
        raise HTTPException(status_code=400, detail="Missing authorization code")
    
    provider_config = oauth_config.providers.get("microsoft")
    if not provider_config:
        raise HTTPException(status_code=501, detail="Microsoft OAuth not configured")
    
    provider = MicrosoftProvider(
        client_id=provider_config.client_id,
        client_secret=provider_config.client_secret,
        redirect_uri=provider_config.redirect_uri,
    )
    
    # Exchange code for token
    token = provider.exchange_code_for_token(code)
    
    # Validate ID token
    claims = provider.validate_id_token(token.id_token, provider_config.client_id)
    if not claims:
        raise HTTPException(status_code=401, detail="Invalid ID token")
    
    # Extract identity
    email = provider.get_email_from_claims(claims)
    subject = provider.get_subject_from_claims(claims)
    name = provider.get_name_from_claims(claims)
    
    if not email:
        raise HTTPException(status_code=401, detail="No email in token")
    
    identity = OAuthIdentity(
        email=email,
        subject=subject or "unknown",
        issuer="microsoft",
        id_token=token.id_token,
        name=name,
    )
    
    # Map identity to roles via user file
    auth_service = get_auth_service()
    roles = OAuthFlow.map_identity_to_roles(identity, auth_service.users)
    
    if not roles:
        # User not found in user file
        raise HTTPException(status_code=403, detail="User not provisioned")
    
    # Create session
    session = OAuthFlow.create_session_from_identity(identity, roles)
    
    return {
        "status": "ok",
        "user": {
            "user_id": session.user_id,
            "email": session.email,
            "roles": session.roles,
        },
        "csrf_token": session.csrf_token,
    }


@router.get("/callback/google")
async def callback_google(
    request: Request,
    code: Optional[str] = Query(None),
    state: Optional[str] = Query(None),
    error: Optional[str] = Query(None),
) -> dict:
    """
    Google OAuth callback endpoint.
    
    Processes authorization code and creates session.
    """
    oauth_config = get_oauth_config()
    
    if not oauth_config or not oauth_config.enabled:
        raise HTTPException(status_code=501, detail="OAuth not enabled")
    
    # Check for OAuth errors
    if error:
        raise HTTPException(status_code=400, detail=f"OAuth error: {error}")
    
    # Validate state
    if not state:
        raise HTTPException(status_code=400, detail="Missing state parameter")
    
    state_store = get_oauth_state_store()
    if not state_store.validate(state):
        raise HTTPException(status_code=403, detail="Invalid or expired state")
    
    # Exchange code for token
    if not code:
        raise HTTPException(status_code=400, detail="Missing authorization code")
    
    provider_config = oauth_config.providers.get("google")
    if not provider_config:
        raise HTTPException(status_code=501, detail="Google OAuth not configured")
    
    provider = GoogleProvider(
        client_id=provider_config.client_id,
        client_secret=provider_config.client_secret,
        redirect_uri=provider_config.redirect_uri,
    )
    
    # Exchange code for token
    token = provider.exchange_code_for_token(code)
    
    # Validate ID token
    claims = provider.validate_id_token(token.id_token, provider_config.client_id)
    if not claims:
        raise HTTPException(status_code=401, detail="Invalid ID token")
    
    # Extract identity
    email = provider.get_email_from_claims(claims)
    subject = provider.get_subject_from_claims(claims)
    name = provider.get_name_from_claims(claims)
    
    if not email:
        raise HTTPException(status_code=401, detail="No email in token")
    
    identity = OAuthIdentity(
        email=email,
        subject=subject or "unknown",
        issuer="google",
        id_token=token.id_token,
        name=name,
    )
    
    # Map identity to roles via user file
    auth_service = get_auth_service()
    roles = OAuthFlow.map_identity_to_roles(identity, auth_service.users)
    
    if not roles:
        # User not found in user file
        raise HTTPException(status_code=403, detail="User not provisioned")
    
    # Create session
    session = OAuthFlow.create_session_from_identity(identity, roles)
    
    return {
        "status": "ok",
        "user": {
            "user_id": session.user_id,
            "email": session.email,
            "roles": session.roles,
        },
        "csrf_token": session.csrf_token,
    }
