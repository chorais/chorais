"""
CSRF protection using double-submit cookie pattern.

Implements CSRF token validation for mutating operations.
"""

from __future__ import annotations

import secrets
from typing import Optional


class CSRFToken:
    """CSRF token manager."""
    
    @staticmethod
    def generate() -> str:
        """Generate new CSRF token."""
        return secrets.token_urlsafe(32)
    
    @staticmethod
    def validate(token_from_cookie: str, token_from_header: str) -> bool:
        """
        Validate CSRF tokens using double-submit cookie pattern.
        
        Args:
            token_from_cookie: CSRF token from session/cookie
            token_from_header: CSRF token from request header
            
        Returns:
            True if tokens match
        """
        if not token_from_cookie or not token_from_header:
            return False
        
        # Use constant-time comparison to prevent timing attacks
        try:
            return secrets.compare_digest(token_from_cookie, token_from_header)
        except (TypeError, AttributeError):
            return False


class CSRFProtection:
    """CSRF protection middleware component."""
    
    HEADER_NAME = "X-CSRF-Token"
    COOKIE_NAME = "csrf_token"
    
    # Methods that require CSRF protection
    PROTECTED_METHODS = {"POST", "PUT", "PATCH", "DELETE"}
    
    @staticmethod
    def is_protected_method(method: str) -> bool:
        """Check if method requires CSRF protection."""
        return method.upper() in CSRFProtection.PROTECTED_METHODS
    
    @staticmethod
    def validate_request_csrf(
        method: str,
        header_token: Optional[str],
        session_token: Optional[str],
    ) -> tuple[bool, Optional[str]]:
        """
        Validate CSRF for request.
        
        Returns:
            Tuple of (is_valid, error_message)
        """
        # GET requests don't need CSRF
        if method.upper() == "GET":
            return True, None
        
        # Mutating requests require CSRF
        if not CSRFProtection.is_protected_method(method):
            return True, None
        
        if not header_token:
            return False, "Missing CSRF token in header"
        
        if not session_token:
            return False, "Missing CSRF token in session"
        
        if not CSRFToken.validate(session_token, header_token):
            return False, "CSRF token mismatch"
        
        return True, None
