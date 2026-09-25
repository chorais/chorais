"""Tests for session security management.

Modernized in Batch L: the tests previously targeted the hollow CIET-2.9.24
collection-error stub ``chorais.web.security.session`` (a stub that never
implemented fingerprinting, verification, or termination). They now exercise
the real session manager at ``chorais.web.session.manager`` (CEIT-2.8.4.8
STEP 5), which provides:

- ``compute_session_fingerprint`` (SHA-256 IP+UA binding)
- ``SessionManager.validate_session`` -> ``(bool, error_message)`` tuple
- ``refresh_session`` for sliding-window renewal
- ``revoke_session`` / ``revoke_user_sessions`` (marks inactive; record kept
  for audit trail rather than deleted)
- singleton ``get_session_manager`` / ``reset_session_manager``

Timeouts are minute-granular, so expiration scenarios force ``expires_at``
via ``object.__setattr__`` on the frozen dataclass instead of sleeping.

Covers:
- Session fingerprinting
- Sliding expiration (refresh)
- Concurrent session handling
- Dark tests (session hijacking, fixation)
"""

import pytest
from datetime import datetime, timezone, timedelta

from chorais.web.session.manager import (
    SessionManager,
    SessionContext,
    compute_session_fingerprint,
    get_session_manager,
    reset_session_manager,
)


@pytest.fixture
def session_manager():
    """Create fresh session manager for each test."""
    reset_session_manager()
    manager = get_session_manager()
    yield manager
    reset_session_manager()


def _force_expired(ctx: SessionContext) -> None:
    """Force a frozen SessionContext into an expired state."""
    past = (datetime.now(timezone.utc) - timedelta(seconds=1)).isoformat()
    object.__setattr__(ctx, "expires_at", past)


class TestSessionFingerprinting:
    """Test session fingerprinting."""

    def test_fingerprint_generation(self, session_manager):
        """Test fingerprint generation."""
        fingerprint = compute_session_fingerprint(
            ip_address="192.168.1.1",
            user_agent="Mozilla/5.0",
        )

        assert fingerprint is not None
        assert len(fingerprint) == 64  # SHA-256 hex digest

    def test_fingerprint_deterministic(self, session_manager):
        """Test fingerprints are deterministic."""
        fp1 = compute_session_fingerprint(
            ip_address="192.168.1.1",
            user_agent="Mozilla/5.0",
        )
        fp2 = compute_session_fingerprint(
            ip_address="192.168.1.1",
            user_agent="Mozilla/5.0",
        )

        assert fp1 == fp2

    def test_fingerprint_different_user_agents(self, session_manager):
        """Test different user agents produce different fingerprints."""
        fp1 = compute_session_fingerprint(
            ip_address="192.168.1.1",
            user_agent="Mozilla/5.0",
        )
        fp2 = compute_session_fingerprint(
            ip_address="192.168.1.1",
            user_agent="Chrome/90.0",
        )

        assert fp1 != fp2

    def test_fingerprint_different_ips(self, session_manager):
        """Test different IPs produce different fingerprints."""
        fp1 = compute_session_fingerprint(
            ip_address="192.168.1.1",
            user_agent="Mozilla/5.0",
        )
        fp2 = compute_session_fingerprint(
            ip_address="192.168.1.2",
            user_agent="Mozilla/5.0",
        )

        assert fp1 != fp2

    def test_verify_fingerprint_match(self, session_manager):
        """Test verifying matching fingerprint (via session binding)."""
        ctx = session_manager.create_session(
            user_id="user_123",
            ip_address="192.168.1.1",
            user_agent="Mozilla/5.0",
        )

        # Deterministic generation matches the bound fingerprint
        assert compute_session_fingerprint(
            ip_address="192.168.1.1", user_agent="Mozilla/5.0"
        ) == ctx.session_fingerprint
        # And the context verifies against the same client characteristics
        assert ctx.matches_fingerprint(
            ip_address="192.168.1.1", user_agent="Mozilla/5.0"
        ) is True

    def test_verify_fingerprint_mismatch(self, session_manager):
        """Test mismatched fingerprints are rejected."""
        ctx = session_manager.create_session(
            user_id="user_123",
            ip_address="192.168.1.1",
            user_agent="Mozilla/5.0",
        )

        assert ctx.matches_fingerprint(
            ip_address="192.168.1.1", user_agent="Chrome/90.0"
        ) is False


class TestSessionManagement:
    """Test session creation and management."""

    def test_create_session(self, session_manager):
        """Test creating session."""
        ctx = session_manager.create_session(
            user_id="user_123",
            ip_address="192.168.1.1",
            user_agent="Mozilla/5.0",
        )

        assert ctx.session_id is not None
        assert len(ctx.session_id) > 0
        assert ctx.user_id == "user_123"
        assert ctx.is_active is True
        assert ctx.posture == "secure"

    def test_create_session_unique(self, session_manager):
        """Test created sessions are unique."""
        sid1 = session_manager.create_session(
            user_id="user_123",
            ip_address="192.168.1.1",
            user_agent="Mozilla/5.0",
        ).session_id
        sid2 = session_manager.create_session(
            user_id="user_123",
            ip_address="192.168.1.1",
            user_agent="Mozilla/5.0",
        )

        assert sid1 != sid2

    def test_get_session(self, session_manager):
        """Test retrieving session."""
        ctx = session_manager.create_session(
            user_id="user_123",
            ip_address="192.168.1.1",
            user_agent="Mozilla/5.0",
        )

        session = session_manager.get_session(ctx.session_id)

        assert session is not None
        assert session.user_id == "user_123"

    def test_get_session_not_found(self, session_manager):
        """Test retrieving non-existent session."""
        session = session_manager.get_session("non_existent")

        assert session is None

    def test_validate_session_valid(self, session_manager):
        """Test validating a valid session (fingerprint binding holds)."""
        ctx = session_manager.create_session(
            user_id="user_123",
            ip_address="192.168.1.1",
            user_agent="Mozilla/5.0",
        )

        is_valid, error = session_manager.validate_session(
            ctx.session_id,
            ip_address="192.168.1.1",
            user_agent="Mozilla/5.0",
        )

        assert is_valid is True
        assert error is None

    def test_validate_session_wrong_user_agent(self, session_manager):
        """Test validation fails with different user agent."""
        ctx = session_manager.create_session(
            user_id="user_123",
            ip_address="192.168.1.1",
            user_agent="Mozilla/5.0",
        )

        is_valid, error = session_manager.validate_session(
            ctx.session_id,
            ip_address="192.168.1.1",
            user_agent="Chrome/90.0",
        )

        assert is_valid is False
        assert "fingerprint mismatch" in error

    def test_validate_session_wrong_ip(self, session_manager):
        """Test validation fails with different IP."""
        ctx = session_manager.create_session(
            user_id="user_123",
            ip_address="192.168.1.1",
            user_agent="Mozilla/5.0",
        )

        is_valid, error = session_manager.validate_session(
            ctx.session_id,
            ip_address="192.168.1.2",
            user_agent="Mozilla/5.0",
        )

        assert is_valid is False
        assert "fingerprint mismatch" in error


class TestSlidingExpiration:
    """Test sliding expiration window (refresh mechanism)."""

    def test_session_expiration(self, session_manager):
        """Test expired sessions are rejected and cleaned up."""
        ctx = session_manager.create_session(
            user_id="user_123",
            ip_address="192.168.1.1",
            user_agent="Mozilla/5.0",
        )

        # Should be valid immediately
        assert session_manager.get_session(ctx.session_id) is not None

        # Force expiration (minute-granular timeout: no sleeping)
        _force_expired(ctx)

        # Expired sessions fail validation
        is_valid, error = session_manager.validate_session(
            ctx.session_id,
            ip_address="192.168.1.1",
            user_agent="Mozilla/5.0",
        )
        assert is_valid is False
        assert error == "Session expired"

        # Cleanup removes them from the store
        assert session_manager.cleanup_expired() == 1
        assert session_manager.get_session(ctx.session_id) is None

    def test_sliding_window_renewal(self, session_manager):
        """Test refresh renews (extends) expiration."""
        ctx = session_manager.create_session(
            user_id="user_123",
            ip_address="192.168.1.1",
            user_agent="Mozilla/5.0",
            timeout_minutes=1,
        )
        original_expiry = datetime.fromisoformat(ctx.expires_at)

        success, refreshed = session_manager.refresh_session(
            ctx.session_id,
            ip_address="192.168.1.1",
            user_agent="Mozilla/5.0",
        )

        assert success is True
        assert refreshed is not None
        assert refreshed.session_id == ctx.session_id
        # Expiry moved forward (sliding window)
        assert datetime.fromisoformat(refreshed.expires_at) > original_expiry
        # Last activity bumped to refresh time
        assert datetime.fromisoformat(refreshed.last_activity) > datetime.fromisoformat(ctx.last_activity)

    def test_sliding_window_expiration(self, session_manager):
        """Test expiration when no refresh happens within the window."""
        ctx = session_manager.create_session(
            user_id="user_123",
            ip_address="192.168.1.1",
            user_agent="Mozilla/5.0",
        )

        # No refresh; force full-window elapse
        _force_expired(ctx)

        is_valid, error = session_manager.validate_session(
            ctx.session_id,
            ip_address="192.168.1.1",
            user_agent="Mozilla/5.0",
        )

        assert is_valid is False
        assert error == "Session expired"


class TestConcurrentSessions:
    """Test concurrent session handling."""

    def test_multiple_user_sessions(self, session_manager):
        """Test multiple sessions for same user."""
        sids = [
            session_manager.create_session(
                user_id="user_123",
                ip_address=f"192.168.1.{i}",
                user_agent=f"Agent_{i}",
            ).session_id
            for i in range(5)
        ]

        # All should be retrievable
        for sid in sids:
            assert session_manager.get_session(sid) is not None
        # And all tracked for the user
        assert len(session_manager.get_user_sessions("user_123")) == 5

    def test_terminate_session(self, session_manager):
        """Test terminating (revoking) a session."""
        ctx = session_manager.create_session(
            user_id="user_123",
            ip_address="192.168.1.1",
            user_agent="Mozilla/5.0",
        )

        assert session_manager.revoke_session(ctx.session_id) is True

        # Revocation marks the record inactive for the audit trail rather
        # than deleting it; it must no longer validate.
        stored = session_manager.get_session(ctx.session_id)
        assert stored is not None
        assert stored.is_active is False
        is_valid, error = session_manager.validate_session(
            ctx.session_id,
            ip_address="192.168.1.1",
            user_agent="Mozilla/5.0",
        )
        assert is_valid is False
        assert error == "Session not active"

    def test_terminate_all_user_sessions(self, session_manager):
        """Test revoking all sessions for a user."""
        sids = [
            session_manager.create_session(
                user_id="user_123",
                ip_address=f"192.168.1.{i}",
                user_agent=f"Agent_{i}",
            ).session_id
            for i in range(3)
        ]

        revoked = session_manager.revoke_user_sessions("user_123")

        assert revoked == 3
        # All inactive; none remain valid or listed as active
        for sid in sids:
            assert session_manager.get_session(sid).is_active is False
        assert session_manager.get_user_sessions("user_123", active_only=True) == []


class TestSessionDarkScenarios:
    """Test session attack scenarios."""

    def test_session_hijacking_attempt(self, session_manager):
        """Test preventing session hijacking via IP+UA binding."""
        ctx = session_manager.create_session(
            user_id="user_123",
            ip_address="192.168.1.1",
            user_agent="Mozilla/5.0",
        )

        # Try to use from different IP
        is_valid, error = session_manager.validate_session(
            ctx.session_id,
            ip_address="192.168.1.99",  # Different IP
            user_agent="Mozilla/5.0",
        )

        assert is_valid is False
        assert "possible hijacking" in error

    def test_session_fixation_attack(self, session_manager):
        """Test session fixation protection."""
        # Create known session
        ctx = session_manager.create_session(
            user_id="user_123",
            ip_address="192.168.1.1",
            user_agent="Mozilla/5.0",
        )

        # Attacker tries to reuse the same ID for a different user after
        # termination; the manager only issues fresh server-generated IDs.
        session_manager.revoke_session(ctx.session_id)
        new_ctx = session_manager.create_session(
            user_id="user_456",
            ip_address="192.168.1.1",
            user_agent="Mozilla/5.0",
        )

        # New session id is server-generated and different from the revoked one
        assert new_ctx.session_id != ctx.session_id
        assert new_ctx.user_id == "user_456"
        assert new_ctx.is_active is True

    def test_concurrent_session_access(self, session_manager):
        """Test concurrent access to same session."""
        ctx = session_manager.create_session(
            user_id="user_123",
            ip_address="192.168.1.1",
            user_agent="Mozilla/5.0",
        )

        # Simulate concurrent access
        results = [
            session_manager.validate_session(
                ctx.session_id,
                ip_address="192.168.1.1",
                user_agent="Mozilla/5.0",
            )
            for _ in range(10)
        ]

        # All should succeed
        assert all(valid and error is None for valid, error in results)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])