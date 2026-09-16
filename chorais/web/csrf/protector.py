"""CSRF protection for unified security (CEIT-2.8.4.8 STEP 5).

Implements CSRF token generation, validation, and rotation.
"""

import logging
import secrets
import hashlib
from dataclasses import dataclass, field
from datetime import datetime, timezone, timedelta
from typing import Dict, Optional

logger = logging.getLogger(__name__)


def generate_csrf_token() -> str:
    """Generate cryptographically secure CSRF token.
    
    Uses secrets module for proper randomness suitable for security tokens.
    """
    return secrets.token_urlsafe(32)


def compute_token_hash(token: str) -> str:
    """Compute SHA-256 hash of token for storage/comparison."""
    return hashlib.sha256(token.encode()).hexdigest()


@dataclass(frozen=True)
class CSRFContext:
    """Frozen CSRF context with token and rotation tracking."""

    csrf_token: str  # The actual token
    session_id: str
    created_at: str  # ISO format UTC
    rotated_at: str  # Last rotation time
    token_hash: str  # SHA-256(token) for safe storage
    failed_validations: int = 0
    max_failed_attempts: int = 5

    def to_dict(self) -> Dict:
        """Serialize to dict (safe - uses hash not token)."""
        return {
            "session_id": self.session_id,
            "token_hash": self.token_hash,
            "created_at": self.created_at,
            "rotated_at": self.rotated_at,
            "failed_validations": self.failed_validations,
            "is_compromised": self.is_compromised(),
        }

    def is_expired(self, max_age_minutes: int = 30) -> bool:
        """Check if token has aged beyond acceptable time."""
        created_dt = datetime.fromisoformat(self.created_at)
        max_age = created_dt + timedelta(minutes=max_age_minutes)
        return datetime.now(timezone.utc) > max_age

    def is_compromised(self) -> bool:
        """Check if token marked compromised due to failed attempts."""
        return self.failed_validations >= self.max_failed_attempts

    def can_use_token(self) -> bool:
        """Check if token is still usable."""
        return not self.is_compromised()


def create_csrf_context(session_id: str) -> CSRFContext:
    """Factory: create new CSRF context."""
    token = generate_csrf_token()
    now = datetime.now(timezone.utc)

    return CSRFContext(
        csrf_token=token,
        session_id=session_id,
        created_at=now.isoformat(),
        rotated_at=now.isoformat(),
        token_hash=compute_token_hash(token),
        failed_validations=0,
    )


class CSRFProtector:
    """Centralized CSRF token management and validation."""

    def __init__(self, token_age_minutes: int = 30):
        """Initialize CSRF protector."""
        self.contexts: Dict[str, CSRFContext] = {}
        self.token_age_minutes = token_age_minutes

    def create_token(self, session_id: str) -> str:
        """Create new CSRF token for session."""
        context = create_csrf_context(session_id)
        self.contexts[session_id] = context
        logger.debug(f"CSRF token created for session {session_id}")
        return context.csrf_token

    def validate_token(
        self,
        session_id: str,
        provided_token: str,
        raise_on_failure: bool = True,
    ) -> tuple[bool, Optional[str]]:
        """Validate CSRF token.
        
        Returns (is_valid, error_message).
        """
        if session_id not in self.contexts:
            error = "No CSRF context found for session"
            if raise_on_failure:
                raise CSRFValidationError(error)
            return (False, error)

        context = self.contexts[session_id]

        # Check if token is compromised
        if context.is_compromised():
            error = "CSRF token compromised (too many failed attempts)"
            if raise_on_failure:
                raise CSRFValidationError(error)
            return (False, error)

        # Check if token expired
        if context.is_expired(self.token_age_minutes):
            error = "CSRF token expired"
            if raise_on_failure:
                raise CSRFValidationError(error)
            return (False, error)

        # Verify token matches (using hash comparison to prevent timing attacks)
        provided_hash = compute_token_hash(provided_token)
        if not secrets.compare_digest(provided_hash, context.token_hash):
            # Token mismatch - increment failed attempts
            updated_context = CSRFContext(
                csrf_token=context.csrf_token,
                session_id=context.session_id,
                created_at=context.created_at,
                rotated_at=context.rotated_at,
                token_hash=context.token_hash,
                failed_validations=context.failed_validations + 1,
                max_failed_attempts=context.max_failed_attempts,
            )
            self.contexts[session_id] = updated_context

            error = f"CSRF token mismatch (attempt {updated_context.failed_validations})"
            logger.warning(f"CSRF validation failed for session {session_id}")

            if updated_context.is_compromised():
                logger.error(f"CSRF token compromised for session {session_id}")

            if raise_on_failure:
                raise CSRFValidationError(error)
            return (False, error)

        # Token valid - reset failed attempts
        updated_context = CSRFContext(
            csrf_token=context.csrf_token,
            session_id=context.session_id,
            created_at=context.created_at,
            rotated_at=context.rotated_at,
            token_hash=context.token_hash,
            failed_validations=0,
            max_failed_attempts=context.max_failed_attempts,
        )
        self.contexts[session_id] = updated_context

        logger.debug(f"CSRF token validated for session {session_id}")
        return (True, None)

    def rotate_token(self, session_id: str) -> tuple[bool, Optional[str]]:
        """Rotate CSRF token for session.
        
        Should be called after privilege escalation or sensitive operations.
        Returns (success, new_token_or_none).
        """
        if session_id not in self.contexts:
            return (False, None)

        old_context = self.contexts[session_id]

        # Create new token
        new_token = generate_csrf_token()
        now = datetime.now(timezone.utc)

        new_context = CSRFContext(
            csrf_token=new_token,
            session_id=session_id,
            created_at=old_context.created_at,
            rotated_at=now.isoformat(),
            token_hash=compute_token_hash(new_token),
            failed_validations=0,  # Reset on rotation
            max_failed_attempts=old_context.max_failed_attempts,
        )

        self.contexts[session_id] = new_context
        logger.info(f"CSRF token rotated for session {session_id}")
        return (True, new_token)

    def get_token_status(self, session_id: str) -> Optional[Dict]:
        """Get current token status."""
        if session_id not in self.contexts:
            return None

        context = self.contexts[session_id]
        return context.to_dict()

    def invalidate_token(self, session_id: str) -> bool:
        """Invalidate token for session."""
        if session_id not in self.contexts:
            return False

        del self.contexts[session_id]
        logger.info(f"CSRF token invalidated for session {session_id}")
        return True

    def clear_all(self) -> None:
        """Clear all CSRF contexts (for testing)."""
        self.contexts.clear()


class CSRFValidationError(Exception):
    """Raised when CSRF validation fails."""

    pass


# Global singleton
_global_csrf_protector: Optional[CSRFProtector] = None


def get_csrf_protector() -> CSRFProtector:
    """Get or create global CSRF protector."""
    global _global_csrf_protector
    if _global_csrf_protector is None:
        _global_csrf_protector = CSRFProtector()
    return _global_csrf_protector


def reset_csrf_protector() -> None:
    """Reset global CSRF protector (for testing)."""
    global _global_csrf_protector
    _global_csrf_protector = None


# Global helper functions
def create_csrf_token(session_id: str) -> str:
    """Global helper: create CSRF token."""
    protector = get_csrf_protector()
    return protector.create_token(session_id)


def validate_csrf_token(
    session_id: str,
    token: str,
    raise_on_failure: bool = True,
) -> bool:
    """Global helper: validate CSRF token."""
    protector = get_csrf_protector()
    valid, _ = protector.validate_token(session_id, token, raise_on_failure)
    return valid


def rotate_csrf_token(session_id: str) -> Optional[str]:
    """Global helper: rotate CSRF token."""
    protector = get_csrf_protector()
    success, token = protector.rotate_token(session_id)
    return token if success else None
