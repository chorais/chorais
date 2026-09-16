"""
OAuth orchestration for Microsoft 365 and Google.

Handles:
- Building auth URLs
- Callback processing
- Identity normalization
- Token validation
- Session creation
"""

from __future__ import annotations

import secrets
import time
from dataclasses import dataclass
from typing import Optional, Dict, Any, Tuple
from urllib.parse import urlencode, parse_qs

from .sessions import Session, get_session_store
from .user_file import find_user_by_email, load_users
from pathlib import Path


@dataclass(frozen=True)
class OAuthIdentity:
    """Normalized OAuth identity."""
    
    email: str
    """User email."""
    
    subject: str
    """OAuth provider's subject identifier."""
    
    issuer: str
    """OAuth provider (microsoft, google)."""
    
    id_token: str
    """ID token from provider."""
    
    name: Optional[str] = None
    """User display name."""


@dataclass(frozen=True)
class OAuthState:
    """OAuth state for CSRF protection."""
    
    state_token: str
    """State token for CSRF protection."""
    
    created_at: float
    """Timestamp when state was created."""
    
    ttl_seconds: int = 600
    """Time-to-live for state (10 minutes default)."""
    
    def is_expired(self) -> bool:
        """Check if state is expired."""
        return (time.time() - self.created_at) > self.ttl_seconds
    
    def is_valid_token(self, token: str) -> bool:
        """Validate state token."""
        return not self.is_expired() and secrets.compare_digest(
            self.state_token, token
        )


class OAuthStateStore:
    """In-memory store for OAuth state tokens."""
    
    def __init__(self):
        """Initialize state store."""
        self._states: Dict[str, OAuthState] = {}
    
    def create(self, ttl_seconds: int = 600) -> OAuthState:
        """Create new OAuth state."""
        state_token = secrets.token_urlsafe(32)
        state = OAuthState(
            state_token=state_token,
            created_at=time.time(),
            ttl_seconds=ttl_seconds,
        )
        self._states[state_token] = state
        return state
    
    def get(self, state_token: str) -> Optional[OAuthState]:
        """Get state by token."""
        state = self._states.get(state_token)
        
        if state and state.is_expired():
            del self._states[state_token]
            return None
        
        return state
    
    def validate(self, state_token: str) -> bool:
        """Validate and consume state token."""
        state = self.get(state_token)
        
        if not state:
            return False
        
        # Remove after validation
        del self._states[state_token]
        return True
    
    def cleanup_expired(self) -> None:
        """Remove all expired state tokens."""
        expired_tokens = [
            token for token, state in self._states.items()
            if state.is_expired()
        ]
        for token in expired_tokens:
            del self._states[token]


# Global OAuth state store
_oauth_state_store: Optional[OAuthStateStore] = None


def get_oauth_state_store() -> OAuthStateStore:
    """Get global OAuth state store (singleton)."""
    global _oauth_state_store
    
    if _oauth_state_store is None:
        _oauth_state_store = OAuthStateStore()
    
    return _oauth_state_store


class OAuthFlow:
    """OAuth flow orchestration."""
    
    @staticmethod
    def build_auth_url(
        auth_url: str,
        client_id: str,
        redirect_uri: str,
        scope: str,
        state: str,
    ) -> str:
        """Build OAuth authorization URL."""
        params = {
            "client_id": client_id,
            "redirect_uri": redirect_uri,
            "scope": scope,
            "state": state,
            "response_type": "code",
        }
        return f"{auth_url}?{urlencode(params)}"
    
    @staticmethod
    def map_identity_to_roles(
        identity: OAuthIdentity,
        users: list,
    ) -> Optional[list[str]]:
        """Map OAuth identity to roles using user file."""
        user = find_user_by_email(users, identity.email)
        
        if not user:
            # No mapping found
            return None
        
        return user.roles
    
    @staticmethod
    def create_session_from_identity(
        identity: OAuthIdentity,
        roles: list[str],
    ) -> Session:
        """Create session from OAuth identity."""
        session_store = get_session_store()
        
        session = session_store.create(
            user_id=identity.email,
            email=identity.email,
            roles=roles,
        )
        
        return session
    
    @staticmethod
    def parse_callback_params(query_string: str) -> Tuple[Optional[str], Optional[str], Optional[str]]:
        """
        Parse OAuth callback parameters.
        
        Returns (code, state, error)
        """
        params = parse_qs(query_string)
        
        code = params.get("code", [None])[0]
        state = params.get("state", [None])[0]
        error = params.get("error", [None])[0]
        
        return (code, state, error)
    
    @staticmethod
    def validate_auth_url(auth_url: str) -> bool:
        """Validate auth URL is HTTPS in production."""
        # In tests, allow http://localhost for testing
        if auth_url.startswith("http://localhost"):
            return True
        
        # In production, require HTTPS
        return auth_url.startswith("https://")


# Re-export session store getter
from .sessions import get_session_store
