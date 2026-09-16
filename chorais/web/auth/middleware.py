"""
FastAPI middleware for authentication and CSRF protection.

Implements session loading, CSRF validation, and user attachment.
"""

from __future__ import annotations

from typing import Callable

from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import JSONResponse

from .csrf import CSRFProtection
from .sessions import get_session_store


class AuthMiddleware(BaseHTTPMiddleware):
    """Middleware for session and CSRF validation."""
    
    SESSION_COOKIE_NAME = "session_id"
    
    # Endpoints that don't require CSRF (e.g., login/logout)
    CSRF_EXEMPT_PATHS = {"/auth/login", "/auth/logout"}
    
    async def dispatch(self, request: Request, call_next: Callable) -> JSONResponse:
        """Process request through auth middleware."""
        # Load session from cookie
        session_id = request.cookies.get(self.SESSION_COOKIE_NAME)
        session = None
        
        if session_id:
            session_store = get_session_store()
            session = session_store.get(session_id)
            
            if session:
                # Renew session on activity
                session_store.renew(session_id)
        
        # Attach user to request state
        if session:
            request.state.user = {
                'user_id': session.user_id,
                'email': session.email,
                'roles': session.roles,
            }
            request.state.session = session
        else:
            request.state.user = None
            request.state.session = None
        
        # Validate CSRF for mutating requests (except exempt paths)
        if CSRFProtection.is_protected_method(request.method):
            is_csrf_exempt = request.url.path in self.CSRF_EXEMPT_PATHS
            
            if not is_csrf_exempt:
                if not session:
                    # Mutating request without session (and not exempt)
                    return JSONResponse(
                        status_code=401,
                        content={"detail": "Unauthorized"},
                    )
                
                # Check CSRF token
                csrf_header = request.headers.get(CSRFProtection.HEADER_NAME)
                csrf_session = session.csrf_token
                
                is_valid, error_msg = CSRFProtection.validate_request_csrf(
                    request.method,
                    csrf_header,
                    csrf_session,
                )
                
                if not is_valid:
                    return JSONResponse(
                        status_code=403,
                        content={"detail": error_msg or "CSRF validation failed"},
                    )
        
        # Continue request
        response = await call_next(request)
        
        # Set session cookie if session exists
        if session:
            response.set_cookie(
                key=self.SESSION_COOKIE_NAME,
                value=session.session_id,
                max_age=24 * 3600,  # 24 hours
                secure=True,
                httponly=True,
                samesite="strict",
            )
            
            # Set CSRF token cookie for frontend
            response.set_cookie(
                key=CSRFProtection.COOKIE_NAME,
                value=session.csrf_token,
                max_age=24 * 3600,  # 24 hours
                secure=True,
                samesite="strict",
                # NOT httponly - frontend needs to read this
            )
        
        return response
