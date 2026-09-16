"""
Session management for authenticated users.

Implements secure cookie-based sessions with timeout and renewal.
"""

from __future__ import annotations

import secrets
import time
from dataclasses import dataclass, field
from typing import Optional


@dataclass
class Session:
    """User session data."""
    
    session_id: str
    user_id: str
    email: str
    roles: list[str]
    csrf_token: str
    created_at: float = field(default_factory=time.time)
    last_activity: float = field(default_factory=time.time)
    expires_at: float = field(default=0)
    
    def __post_init__(self):
        """Set expiration time."""
        if not self.expires_at:
            # Default 24 hour session
            object.__setattr__(self, 'expires_at', time.time() + 24 * 3600)
    
    def is_expired(self) -> bool:
        """Check if session is expired."""
        return time.time() > self.expires_at
    
    def renew(self, duration_seconds: int = 24 * 3600) -> None:
        """Renew session activity and expiration."""
        object.__setattr__(self, 'last_activity', time.time())
        object.__setattr__(self, 'expires_at', time.time() + duration_seconds)
    
    def to_dict(self) -> dict:
        """Convert to dictionary."""
        return {
            'session_id': self.session_id,
            'user_id': self.user_id,
            'email': self.email,
            'roles': self.roles,
            'csrf_token': self.csrf_token,
            'created_at': self.created_at,
            'last_activity': self.last_activity,
            'expires_at': self.expires_at,
        }


class SessionStore:
    """In-memory session storage."""
    
    def __init__(self):
        """Initialize session store."""
        self.sessions: dict[str, Session] = {}
    
    def create(
        self,
        user_id: str,
        email: str,
        roles: list[str],
        duration_seconds: int = 24 * 3600,
    ) -> Session:
        """Create new session."""
        session_id = secrets.token_urlsafe(32)
        csrf_token = secrets.token_urlsafe(32)
        
        session = Session(
            session_id=session_id,
            user_id=user_id,
            email=email,
            roles=roles,
            csrf_token=csrf_token,
        )
        
        # Set expiration
        object.__setattr__(
            session,
            'expires_at',
            time.time() + duration_seconds,
        )
        
        self.sessions[session_id] = session
        
        return session
    
    def get(self, session_id: str) -> Optional[Session]:
        """Get session by ID."""
        if session_id not in self.sessions:
            return None
        
        session = self.sessions[session_id]
        
        if session.is_expired():
            del self.sessions[session_id]
            return None
        
        return session
    
    def delete(self, session_id: str) -> None:
        """Delete session."""
        if session_id in self.sessions:
            del self.sessions[session_id]
    
    def renew(self, session_id: str) -> Optional[Session]:
        """Renew session."""
        session = self.get(session_id)
        
        if session:
            session.renew()
        
        return session
    
    def cleanup_expired(self) -> None:
        """Remove expired sessions."""
        expired = [
            sid for sid, s in self.sessions.items()
            if s.is_expired()
        ]
        
        for sid in expired:
            del self.sessions[sid]


# Global session store
_session_store: Optional[SessionStore] = None


def get_session_store() -> SessionStore:
    """Get global session store."""
    global _session_store
    
    if _session_store is None:
        _session_store = SessionStore()
    
    return _session_store


def get_session(session_id: str) -> Optional[Session]:
    """Get session by ID."""
    store = get_session_store()
    return store.get(session_id)
