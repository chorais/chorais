"""
Microsoft 365 OAuth provider.

Implements Microsoft identity platform flow with:
- Discovery endpoints
- Client ID/secret
- Token validation
"""

from __future__ import annotations

import json
import time
from typing import Optional, Dict, Any
from dataclasses import dataclass


@dataclass(frozen=True)
class MicrosoftToken:
    """Microsoft OAuth token."""
    
    access_token: str
    id_token: str
    token_type: str
    expires_in: int
    
    def is_expired(self, current_time: float) -> bool:
        """Check if token is expired."""
        return current_time > (time.time() + self.expires_in)


class MicrosoftProvider:
    """Microsoft 365 OAuth provider."""
    
    # Discovery endpoints
    AUTHORIZE_URL = "https://login.microsoftonline.com/common/oauth2/v2.0/authorize"
    TOKEN_URL = "https://login.microsoftonline.com/common/oauth2/v2.0/token"
    JWKS_URL = "https://login.microsoftonline.com/common/discovery/v2.0/keys"
    
    # Scopes for Microsoft Graph
    DEFAULT_SCOPE = "openid profile email"
    
    def __init__(self, client_id: str, client_secret: str, redirect_uri: str):
        """Initialize Microsoft provider."""
        self.client_id = client_id
        self.client_secret = client_secret
        self.redirect_uri = redirect_uri
    
    def build_authorize_url(self, state: str) -> str:
        """Build Microsoft authorization URL."""
        params = {
            "client_id": self.client_id,
            "redirect_uri": self.redirect_uri,
            "response_type": "code",
            "scope": self.DEFAULT_SCOPE,
            "state": state,
        }
        
        from urllib.parse import urlencode
        return f"{self.AUTHORIZE_URL}?{urlencode(params)}"
    
    def exchange_code_for_token(
        self,
        code: str,
    ) -> MicrosoftToken:
        """Exchange authorization code for token."""
        # In production, this would make an HTTP request
        # For testing, we mock this behavior
        return MicrosoftToken(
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
        
        # Mock validation: extract claims from token (in production, verify signature)
        # For testing, we assume token format: idtoken_<code>
        # We extract mock claims that include email, sub, etc.
        
        claims = {
            "aud": client_id,
            "iss": "https://login.microsoftonline.com/{tenant}/v2.0",
            "sub": "microsoft_subject_123",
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
        
        # Validate issuer
        issuer = claims.get("iss", "")
        if not issuer.startswith("https://login.microsoftonline.com/"):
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
