"""Session management for unified authentication (CEIT-2.8.4.8 STEP 5).

Implements session lifecycle management with IP+UA binding for security.
"""

import logging
import hashlib
import uuid
from dataclasses import dataclass, field
from datetime import datetime, timezone, timedelta
from typing import Dict, Optional

logger = logging.getLogger(__name__)


def compute_session_fingerprint(ip_address: str, user_agent: str) -> str:
    """Compute deterministic session fingerprint from IP and User-Agent.
    
    Binding session to specific client characteristics prevents session hijacking.
    """
    fingerprint_str = f"{ip_address}:{user_agent}"
    return hashlib.sha256(fingerprint_str.encode()).hexdigest()


@dataclass(frozen=True)
class SessionContext:
    """Frozen session context with binding security."""

    session_id: str
    user_id: str
    ip_address: str
    user_agent: str
    session_fingerprint: str  # SHA-256(IP:UA) for binding
    created_at: str  # ISO format UTC
    expires_at: str  # ISO format UTC
    last_activity: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    is_active: bool = True
    posture: str = "secure"  # secure, degraded, compromised

    def to_dict(self) -> Dict:
        """Serialize to dict."""
        return {
            "session_id": self.session_id,
            "user_id": self.user_id,
            "ip_address": self.ip_address,
            "user_agent": self.user_agent,
            "session_fingerprint": self.session_fingerprint,
            "created_at": self.created_at,
            "expires_at": self.expires_at,
            "last_activity": self.last_activity,
            "is_active": self.is_active,
            "posture": self.posture,
        }

    def is_expired(self) -> bool:
        """Check if session has expired."""
        expires_dt = datetime.fromisoformat(self.expires_at)
        return datetime.now(timezone.utc) > expires_dt

    def matches_fingerprint(self, ip_address: str, user_agent: str) -> bool:
        """Verify session fingerprint matches current request."""
        current_fingerprint = compute_session_fingerprint(ip_address, user_agent)
        return self.session_fingerprint == current_fingerprint


def create_session(
    user_id: str,
    ip_address: str,
    user_agent: str,
    session_timeout_minutes: int = 30,
) -> SessionContext:
    """Factory: create new session context."""
    now = datetime.now(timezone.utc)
    expires = now + timedelta(minutes=session_timeout_minutes)
    session_id = str(uuid.uuid4())
    fingerprint = compute_session_fingerprint(ip_address, user_agent)

    return SessionContext(
        session_id=session_id,
        user_id=user_id,
        ip_address=ip_address,
        user_agent=user_agent,
        session_fingerprint=fingerprint,
        created_at=now.isoformat(),
        expires_at=expires.isoformat(),
        is_active=True,
        posture="secure",
    )


class SessionManager:
    """Centralized session lifecycle management."""

    def __init__(self, default_timeout_minutes: int = 30):
        """Initialize session manager."""
        self.sessions: Dict[str, SessionContext] = {}
        self.default_timeout_minutes = default_timeout_minutes

    def create_session(
        self,
        user_id: str,
        ip_address: str,
        user_agent: str,
        timeout_minutes: Optional[int] = None,
    ) -> SessionContext:
        """Create new session."""
        timeout = timeout_minutes or self.default_timeout_minutes
        session = create_session(user_id, ip_address, user_agent, timeout)
        self.sessions[session.session_id] = session
        logger.debug(f"Session created: {session.session_id} for user {user_id}")
        return session

    def validate_session(
        self,
        session_id: str,
        ip_address: str,
        user_agent: str,
        require_active: bool = True,
    ) -> tuple[bool, Optional[str]]:
        """Validate session exists, not expired, and fingerprint matches.
        
        Returns (is_valid, error_message).
        """
        if session_id not in self.sessions:
            return (False, "Session not found")

        session = self.sessions[session_id]

        # Check if expired
        if session.is_expired():
            return (False, "Session expired")

        # Check if active
        if require_active and not session.is_active:
            return (False, "Session not active")

        # Check fingerprint (IP+UA binding)
        if not session.matches_fingerprint(ip_address, user_agent):
            logger.warning(f"Session fingerprint mismatch: {session_id}")
            return (False, "Session fingerprint mismatch (possible hijacking)")

        return (True, None)

    def get_session(self, session_id: str) -> Optional[SessionContext]:
        """Get session by ID."""
        return self.sessions.get(session_id)

    def refresh_session(
        self,
        session_id: str,
        ip_address: str,
        user_agent: str,
        extend_minutes: Optional[int] = None,
    ) -> tuple[bool, Optional[SessionContext]]:
        """Refresh session expiry and validate binding.
        
        Returns (success, session_context_or_none).
        """
        # Validate first
        valid, error = self.validate_session(session_id, ip_address, user_agent)
        if not valid:
            return (False, None)

        session = self.sessions[session_id]
        timeout = extend_minutes or self.default_timeout_minutes
        now = datetime.now(timezone.utc)
        new_expires = now + timedelta(minutes=timeout)

        # Create new frozen context with extended expiry
        refreshed = SessionContext(
            session_id=session.session_id,
            user_id=session.user_id,
            ip_address=session.ip_address,
            user_agent=session.user_agent,
            session_fingerprint=session.session_fingerprint,
            created_at=session.created_at,
            expires_at=new_expires.isoformat(),
            last_activity=now.isoformat(),
            is_active=True,
            posture=session.posture,
        )

        self.sessions[session_id] = refreshed
        logger.debug(f"Session refreshed: {session_id}")
        return (True, refreshed)

    def revoke_session(self, session_id: str) -> bool:
        """Revoke/invalidate session."""
        if session_id not in self.sessions:
            return False

        session = self.sessions[session_id]

        # Mark as inactive (keep record for audit trail)
        revoked = SessionContext(
            session_id=session.session_id,
            user_id=session.user_id,
            ip_address=session.ip_address,
            user_agent=session.user_agent,
            session_fingerprint=session.session_fingerprint,
            created_at=session.created_at,
            expires_at=session.expires_at,
            last_activity=datetime.now(timezone.utc).isoformat(),
            is_active=False,
            posture=session.posture,
        )

        self.sessions[session_id] = revoked
        logger.info(f"Session revoked: {session_id}")
        return True

    def revoke_user_sessions(self, user_id: str) -> int:
        """Revoke all sessions for a user (e.g., after password change)."""
        revoked_count = 0
        for session_id, session in list(self.sessions.items()):
            if session.user_id == user_id and session.is_active:
                self.revoke_session(session_id)
                revoked_count += 1

        logger.info(f"Revoked {revoked_count} sessions for user {user_id}")
        return revoked_count

    def cleanup_expired(self) -> int:
        """Clean up expired sessions."""
        expired_count = 0
        for session_id, session in list(self.sessions.items()):
            if session.is_expired():
                del self.sessions[session_id]
                expired_count += 1

        if expired_count > 0:
            logger.debug(f"Cleaned up {expired_count} expired sessions")
        return expired_count

    def get_user_sessions(self, user_id: str, active_only: bool = True) -> list[SessionContext]:
        """Get all sessions for a user."""
        sessions = []
        for session in self.sessions.values():
            if session.user_id == user_id:
                if active_only and not session.is_active:
                    continue
                if not active_only and session.is_expired():
                    continue
                sessions.append(session)
        return sessions

    def clear_all(self) -> None:
        """Clear all sessions (for testing)."""
        self.sessions.clear()


# Global singleton
_global_session_manager: Optional[SessionManager] = None


def get_session_manager() -> SessionManager:
    """Get or create global session manager."""
    global _global_session_manager
    if _global_session_manager is None:
        _global_session_manager = SessionManager()
    return _global_session_manager


def reset_session_manager() -> None:
    """Reset global session manager (for testing)."""
    global _global_session_manager
    _global_session_manager = None
