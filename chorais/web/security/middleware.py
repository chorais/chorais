"""Security middleware for Chorais Web API (CEIT-2.8.4.8 — Unified Envelope)."""

from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import JSONResponse
import logging
import hashlib
import time
import secrets
from typing import Callable, Optional, Dict
from datetime import datetime, timedelta

from chorais.web.security.rate_limit import get_rate_limiter, RateLimitConfig
from chorais.web.security.audit import get_audit_logger, AuditEventType
from chorais.web.security.envelope import (
    set_current_envelope,
    clear_current_envelope,
    get_current_envelope,
)
from chorais.web.security.envelope_adapter import (
    extract_security_envelope_from_request,
    inject_security_envelope_to_response,
)

logger = logging.getLogger(__name__)


class EnvelopeMiddleware(BaseHTTPMiddleware):
    """Unified security envelope middleware (CEIT-2.8.4.8).

    Creates and manages SecurityEnvelopeRequest for all incoming requests.
    Sets envelope in global context for downstream access.

    Responsibilities:
    - Extract envelope from X-Security-Envelope header (if present)
    - Create new envelope from request context (user_id, roles, CSRF, IP, etc.)
    - Compute deterministic hash for integrity
    - Set envelope in global context
    - Clear envelope after response
    - Inject response envelope into response headers
    """

    def __init__(self, app):
        super().__init__(app)
        self.audit_logger = get_audit_logger()

    async def dispatch(self, request: Request, call_next: Callable) -> object:
        """Create and manage security envelope for request/response."""
        try:
            # Extract user context from request state (set by auth middleware)
            user_id = getattr(request.state, "user_id", "")
            session_id = request.cookies.get("session", "")
            caller_roles = getattr(request.state, "caller_roles", [])

            # Extract security envelope from request headers or create new
            envelope = extract_security_envelope_from_request(
                request_headers=dict(request.headers),
                user_id=user_id,
                session_id=session_id,
                caller_roles=caller_roles,
            )

            # Set envelope in global context for downstream middleware/endpoints
            set_current_envelope(envelope)

            # Attach to request state for handler access
            request.state.security_envelope = envelope

        except Exception as e:
            logger.error(f"Error creating security envelope: {e}")
            clear_current_envelope()
            return JSONResponse(
                status_code=500,
                content={"error": "envelope_creation_failed", "message": str(e)},
            )

        try:
            # Call next middleware/endpoint
            response = await call_next(request)

            # Inject response envelope into response headers
            try:
                envelope = get_current_envelope()
                if envelope:
                    # Create response envelope
                    from chorais.web.security.envelope import create_response_envelope
                    response_envelope = create_response_envelope(
                        request_id=envelope.request_id,
                        caller_roles=envelope.caller_roles,
                        result_data={"status": response.status_code},
                        response_status=response.status_code,
                    ).with_hash()

                    inject_security_envelope_to_response(
                        response_headers=response.headers,  # type: ignore
                        envelope=response_envelope,
                    )
            except Exception as e:
                logger.warning(f"Error injecting response envelope: {e}")

            return response

        finally:
            # Clean up envelope context
            clear_current_envelope()



    """CSRF protection with token rotation (every 24 hours)."""

    def __init__(self, app, rotation_hours: int = 24):
        super().__init__(app)
        self.rotation_hours = rotation_hours
        self.audit_logger = get_audit_logger()
        self.csrf_tokens: Dict[str, Dict] = {}  # session_id -> {token, created_at, rotations}

    def _generate_csrf_token(self) -> str:
        """Generate a cryptographically secure CSRF token."""
        return secrets.token_urlsafe(32)

    def _should_rotate_token(self, token_data: Dict) -> bool:
        """Check if token should be rotated (older than rotation_hours)."""
        created_at = token_data.get('created_at', time.time())
        return time.time() - created_at > self.rotation_hours * 3600

    async def dispatch(self, request: Request, call_next: Callable) -> object:
        """Manage CSRF token lifecycle."""
        session_id = request.cookies.get("session")
        
        # For POST/PUT/DELETE requests, verify CSRF token
        if request.method in ["POST", "PUT", "DELETE", "PATCH"]:
            if session_id:
                provided_token = request.headers.get("x-csrf-token") or request.form().get("_csrf_token")
                token_data = self.csrf_tokens.get(session_id, {})
                current_token = token_data.get('token')
                
                if not current_token or provided_token != current_token:
                    # CSRF violation
                    client_ip = request.client.host if request.client else "unknown"
                    user_id = getattr(request.state, "user_id", None)
                    
                    self.audit_logger.csrf_violation(
                        ip_address=client_ip,
                        user_agent=request.headers.get("user-agent"),
                        user_id=user_id,
                        session_id=session_id,
                        details={"endpoint": request.url.path, "reason": "token_mismatch"},
                    )
                    
                    return JSONResponse(
                        status_code=403,
                        content={
                            "error": "csrf_failure",
                            "message": "CSRF token validation failed",
                        },
                    )
                
                # Check if rotation needed
                if self._should_rotate_token(token_data):
                    self.csrf_tokens[session_id] = {
                        'token': self._generate_csrf_token(),
                        'created_at': time.time(),
                        'rotations': token_data.get('rotations', 0) + 1,
                    }
        
        # Generate new token if not present
        if session_id and session_id not in self.csrf_tokens:
            self.csrf_tokens[session_id] = {
                'token': self._generate_csrf_token(),
                'created_at': time.time(),
                'rotations': 0,
            }
        
        response = await call_next(request)
        
        # Add CSRF token to response if session exists
        if session_id and session_id in self.csrf_tokens:
            response.headers["X-CSRF-Token"] = self.csrf_tokens[session_id]['token']
        
        return response


class SessionFingerprintMiddleware(BaseHTTPMiddleware):
    """Session fingerprinting with IP and User-Agent binding."""

    def __init__(self, app):
        super().__init__(app)
        self.audit_logger = get_audit_logger()
        self.session_fingerprints: Dict[str, Dict] = {}  # session_id -> {ip, ua_hash, created_at}

    def _get_fingerprint(self, request: Request) -> tuple:
        """Extract session fingerprint (IP + UA hash)."""
        client_ip = request.client.host if request.client else "unknown"
        user_agent = request.headers.get("user-agent", "")
        ua_hash = hashlib.sha256(user_agent.encode()).hexdigest()
        return client_ip, ua_hash

    async def dispatch(self, request: Request, call_next: Callable) -> object:
        """Validate session fingerprint and enforce sliding expiration."""
        session_id = request.cookies.get("session")
        client_ip, ua_hash = self._get_fingerprint(request)
        
        if session_id:
            fingerprint_data = self.session_fingerprints.get(session_id)
            
            if fingerprint_data:
                # Check for fingerprint mismatch
                if fingerprint_data['ip'] != client_ip or fingerprint_data['ua_hash'] != ua_hash:
                    # Fingerprint mismatch - potential session hijacking
                    user_id = getattr(request.state, "user_id", None)
                    self.audit_logger.session_event(
                        event_type=AuditEventType.SESSION_INVALIDATED,
                        user_id=user_id or "unknown",
                        session_id=session_id,
                        ip_address=client_ip,
                        user_agent=request.headers.get("user-agent"),
                        details={"reason": "fingerprint_mismatch"},
                    )
                    
                    # Clear fingerprint
                    del self.session_fingerprints[session_id]
                    
                    # Return forced logout response
                    return JSONResponse(
                        status_code=401,
                        content={
                            "error": "session_invalid",
                            "message": "Session fingerprint mismatch. Please log in again.",
                        },
                    )
                
                # Update expiration (sliding window) - 1 hour from now
                fingerprint_data['expires_at'] = time.time() + 3600
            else:
                # Register new fingerprint
                self.session_fingerprints[session_id] = {
                    'ip': client_ip,
                    'ua_hash': ua_hash,
                    'created_at': time.time(),
                    'expires_at': time.time() + 3600,  # 1 hour
                }
        
        response = await call_next(request)
        return response


class RateLimitMiddleware(BaseHTTPMiddleware):
    """Rate limiting middleware with multi-tier support."""

    def __init__(self, app, config: RateLimitConfig = None):
        super().__init__(app)
        self.config = config or RateLimitConfig()
        self.rate_limiter = get_rate_limiter(self.config)
        self.audit_logger = get_audit_logger()

    async def dispatch(self, request: Request, call_next: Callable) -> object:
        """Apply rate limiting to request."""
        if not self.config.enabled:
            return await call_next(request)

        # Extract client IP
        client_ip = request.client.host if request.client else "unknown"

        # Skip rate limiting for health checks
        if request.url.path == "/health":
            return await call_next(request)

        # Check rate limit (IP-based primary check)
        allowed, info = await self.rate_limiter.check_ip_limit(client_ip)

        # Also check session/user limits if available
        session_id = request.cookies.get("session")
        user_id = getattr(request.state, "user_id", None)
        
        if session_id and not allowed:
            session_allowed, _ = await self.rate_limiter.check_session_limit(session_id)
            allowed = session_allowed

        if user_id and not allowed:
            user_allowed, _ = await self.rate_limiter.check_user_limit(user_id)
            allowed = user_allowed

        if not allowed:
            # Log rate limit violation
            self.audit_logger.rate_limit_exceeded(
                ip_address=client_ip,
                user_agent=request.headers.get("user-agent"),
                endpoint=request.url.path,
                details={"method": request.method, "user_id": user_id},
            )

            # Return 429 with deterministic error payload
            error_payload = self.rate_limiter.get_rate_limit_error(info["reset_after"])
            
            return JSONResponse(
                status_code=429,
                content=error_payload,
                headers={
                    "Retry-After": str(info["reset_after"]),
                    "X-RateLimit-Limit": str(info["limit"]),
                    "X-RateLimit-Remaining": str(max(0, info["remaining"])),
                    "X-RateLimit-Reset": str(info["reset_after"]),
                },
            )

        # Process request
        response = await call_next(request)

        # Add rate limit headers
        response.headers["X-RateLimit-Limit"] = str(info["limit"])
        response.headers["X-RateLimit-Remaining"] = str(max(0, info["remaining"]))
        response.headers["X-RateLimit-Reset"] = str(info["reset_after"])

        return response


class SecurityHeadersMiddleware(BaseHTTPMiddleware):
    """Add security headers to all responses."""

    async def dispatch(self, request: Request, call_next: Callable) -> object:
        """Add security headers."""
        response = await call_next(request)

        # Security headers
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "SAMEORIGIN"
        response.headers["X-XSS-Protection"] = "1; mode=block"
        response.headers["Referrer-Policy"] = "no-referrer-when-downgrade"

        # HTTPS only
        if request.url.scheme == "https":
            response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"

        return response


class AuditLoggingMiddleware(BaseHTTPMiddleware):
    """Log API access and security events."""

    def __init__(self, app):
        super().__init__(app)
        self.audit_logger = get_audit_logger()

    async def dispatch(self, request: Request, call_next: Callable) -> object:
        """Log request and response."""
        response = await call_next(request)

        # Log errors (4xx, 5xx)
        if response.status_code >= 400:
            client_ip = request.client.host if request.client else "unknown"
            user_id = getattr(request.state, "user_id", None)
            session_id = request.cookies.get("session")
            
            # Log plugin access denials
            if "/api/runtime/plugins" in request.url.path and response.status_code in [403, 404]:
                self.audit_logger.plugin_access(
                    user_id=user_id or "unknown",
                    session_id=session_id,
                    ip_address=client_ip,
                    user_agent=request.headers.get("user-agent"),
                    plugin_name=request.url.path.split("/")[-1],
                    component="metadata",
                    success=False,
                    details={"status_code": response.status_code},
                )
            
            # Log CSRF failures (403)
            elif response.status_code == 403 and "csrf" in request.url.path.lower():
                self.audit_logger.csrf_violation(
                    ip_address=client_ip,
                    user_agent=request.headers.get("user-agent"),
                    user_id=user_id,
                    session_id=session_id,
                    details={"endpoint": request.url.path},
                )

        return response
