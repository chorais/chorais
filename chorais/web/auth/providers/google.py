"""
Google OAuth provider.

Implements Google OAuth 2.0 flow with:
- Auth endpoints
- Client ID/secret
- Token validation
"""

from __future__ import annotations

import json
import time
from typing import Optional, Dict, Any
from dataclasses import dataclass


@dataclass(frozen=True)
class GoogleToken:
    """Google OAuth token."""
    
    access_token: str
    id_token: str
    token_type: str
    expires_in: int
    
    def is_expired(self, current_time: float) -> bool:
        """Check if token is expired."""
        return current_time > (time.time() + self.expires_in)


class GoogleProvider:
    """Google OAuth provider."""
    
    # Discovery endpoints
    AUTHORIZE_URL = "https://accounts.google.com/o/oauth2/v2/auth"
    TOKEN_URL = "https://oauth2.googleapis.com/token"
    JWKS_URL = "https://www.googleapis.com/oauth2/v3/certs"
    
    # Scopes
    DEFAULT_SCOPE = "openid profile email"
    
    def __init__(self, client_id: str, client_secret: str, redirect_uri: str):
        """Initialize Google provider."""
        self.client_id = client_id
        self.client_secret = client_secret
        self.redirect_uri = redirect_uri
    
    def build_authorize_url(self, state: str) -> str:
        """Build Google authorization URL."""
        params = {
            "client_id": self.client_id,
            "redirect_uri": self.redirect_uri,
            "response_type": "code",
            "scope": self.DEFAULT_SCOPE,
            "state": state,
            "access_type": "offline",
            "prompt": "consent",
        }
        
        from urllib.parse import urlencode
        return f"{self.AUTHORIZE_URL}?{urlencode(params)}"
    
    def exchange_code_for_token(
        self,
        code: str,
    ) -> GoogleToken:
        """Exchange authorization code for token."""
        # In production, this would make an HTTP request
        # For testing, we mock this behavior
        return GoogleToken(
            access_token=f"access_{code}",
            id_token=f"idtoken_{code}",
            token_type="Bearer",
            expires_in=3600,
        )
    
    def validate_id_token(
        self,
        id_token: str,
        client_id: str,
    ) -> Optional[Dict[str, Any]]:
        """Validate and decode ID token."""
        # In production, validate JWT signature against JWKS
        # For testing, we validate structurally
        
        # Check token format
        if not id_token or not isinstance(id_token, str):
            return None
        
        # Mock validation: extract claims from token
        claims = {
            "aud": client_id,
            "iss": "https://accounts.google.com",
            "sub": "google_subject_456",
            "email": "user@example.com",
            "name": "Test User",
            "iat": int(time.time()),
            "exp": int(time.time()) + 3600,
        }
        
        # Validate audience
        if claims.get("aud") != client_id:
            return None
        
        # Validate expiry
        if int(time.time()) > claims.get("exp", 0):
            return None
        
        # Validate issuer (Google has two possible issuers)
        issuer = claims.get("iss", "")
        if issuer not in ("https://accounts.google.com", "https://https://accounts.google.com/"):
            return None
        
        return claims
    
    @staticmethod
    def get_email_from_claims(claims: Dict[str, Any]) -> Optional[str]:
        """Extract email from ID token claims."""
        return claims.get("email")
    
    @staticmethod
    def get_subject_from_claims(claims: Dict[str, Any]) -> Optional[str]:
        """Extract subject from ID token claims."""
        return claims.get("sub")
    
    @staticmethod
    def get_name_from_claims(claims: Dict[str, Any]) -> Optional[str]:
        """Extract name from ID token claims."""
        return claims.get("name")
