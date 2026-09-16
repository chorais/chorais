"""Tests for session security management.

Covers:
- Session fingerprinting
- Sliding expiration
- Concurrent session handling
- Dark tests (session hijacking, fixation)
- Golden tests (deterministic behavior)
"""

import pytest
import time
import hashlib
from unittest.mock import MagicMock, patch

from chorais.web.security.session import (
    SessionManager,
    SessionInfo,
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


class TestSessionFingerprinting:
    """Test session fingerprinting."""

    def test_fingerprint_generation(self, session_manager):
        """Test fingerprint generation."""
        fingerprint = session_manager.generate_fingerprint(
            user_agent="Mozilla/5.0",
            ip_address="192.168.1.1",
        )

        assert fingerprint is not None
        assert len(fingerprint) > 0

    def test_fingerprint_deterministic(self, session_manager):
        """Test fingerprints are deterministic."""
        fp1 = session_manager.generate_fingerprint(
            user_agent="Mozilla/5.0",
            ip_address="192.168.1.1",
        )
        fp2 = session_manager.generate_fingerprint(
            user_agent="Mozilla/5.0",
            ip_address="192.168.1.1",
        )

        assert fp1 == fp2

    def test_fingerprint_different_user_agents(self, session_manager):
        """Test different user agents produce different fingerprints."""
        fp1 = session_manager.generate_fingerprint(
            user_agent="Mozilla/5.0",
            ip_address="192.168.1.1",
        )
        fp2 = session_manager.generate_fingerprint(
            user_agent="Chrome/90.0",
            ip_address="192.168.1.1",
        )

        assert fp1 != fp2

    def test_fingerprint_different_ips(self, session_manager):
        """Test different IPs produce different fingerprints."""
        fp1 = session_manager.generate_fingerprint(
            user_agent="Mozilla/5.0",
            ip_address="192.168.1.1",
        )
        fp2 = session_manager.generate_fingerprint(
            user_agent="Mozilla/5.0",
            ip_address="192.168.1.2",
        )

        assert fp1 != fp2

    def test_verify_fingerprint_match(self, session_manager):
        """Test verifying matching fingerprint."""
        fp1 = session_manager.generate_fingerprint(
            user_agent="Mozilla/5.0",
            ip_address="192.168.1.1",
        )
        fp2 = session_manager.generate_fingerprint(
            user_agent="Mozilla/5.0",
            ip_address="192.168.1.1",
        )

        assert session_manager.verify_fingerprint(fp1, fp2) is True

    def test_verify_fingerprint_mismatch(self, session_manager):
        """Test mismatched fingerprints."""
        fp1 = session_manager.generate_fingerprint(
            user_agent="Mozilla/5.0",
            ip_address="192.168.1.1",
        )
        fp2 = session_manager.generate_fingerprint(
            user_agent="Chrome/90.0",
            ip_address="192.168.1.1",
        )

        assert session_manager.verify_fingerprint(fp1, fp2) is False


class TestSessionManagement:
    """Test session creation and management."""

    def test_create_session(self, session_manager):
        """Test creating session."""
        session_id = session_manager.create_session(
            user_id="user_123",
            user_agent="Mozilla/5.0",
            ip_address="192.168.1.1",
        )

        assert session_id is not None
        assert len(session_id) > 0

    def test_create_session_unique(self, session_manager):
        """Test created sessions are unique."""
        sid1 = session_manager.create_session(
            user_id="user_123",
            user_agent="Mozilla/5.0",
            ip_address="192.168.1.1",
        )
        sid2 = session_manager.create_session(
            user_id="user_123",
            user_agent="Mozilla/5.0",
            ip_address="192.168.1.1",
        )

        assert sid1 != sid2

    def test_get_session(self, session_manager):
        """Test retrieving session."""
        session_id = session_manager.create_session(
            user_id="user_123",
            user_agent="Mozilla/5.0",
            ip_address="192.168.1.1",
        )

        session = session_manager.get_session(session_id)

        assert session is not None
        assert session.user_id == "user_123"

    def test_get_session_not_found(self, session_manager):
        """Test retrieving non-existent session."""
        session = session_manager.get_session("non_existent")

        assert session is None

    def test_verify_session_valid(self, session_manager):
        """Test verifying valid session."""
        session_id = session_manager.create_session(
            user_id="user_123",
            user_agent="Mozilla/5.0",
            ip_address="192.168.1.1",
        )

        is_valid = session_manager.verify_session(
            session_id,
            user_agent="Mozilla/5.0",
            ip_address="192.168.1.1",
        )

        assert is_valid is True

    def test_verify_session_wrong_user_agent(self, session_manager):
        """Test verification fails with different user agent."""
        session_id = session_manager.create_session(
            user_id="user_123",
            user_agent="Mozilla/5.0",
            ip_address="192.168.1.1",
        )

        is_valid = session_manager.verify_session(
            session_id,
            user_agent="Chrome/90.0",
            ip_address="192.168.1.1",
        )

        assert is_valid is False

    def test_verify_session_wrong_ip(self, session_manager):
        """Test verification fails with different IP."""
        session_id = session_manager.create_session(
            user_id="user_123",
            user_agent="Mozilla/5.0",
            ip_address="192.168.1.1",
        )

        is_valid = session_manager.verify_session(
            session_id,
            user_agent="Mozilla/5.0",
            ip_address="192.168.1.2",
        )

        assert is_valid is False


class TestSlidingExpiration:
    """Test sliding expiration window."""

    def test_session_expiration(self, session_manager):
        """Test session expiration."""
        session_id = session_manager.create_session(
            user_id="user_123",
            user_agent="Mozilla/5.0",
            ip_address="192.168.1.1",
            max_age=1,  # 1 second
        )

        # Should be valid immediately
        session = session_manager.get_session(session_id)
        assert session is not None

        # Wait for expiration
        time.sleep(1.1)

        # Should be expired
        session = session_manager.get_session(session_id)
        assert session is None

    def test_sliding_window_renewal(self, session_manager):
        """Test sliding window renews expiration."""
        session_id = session_manager.create_session(
            user_id="user_123",
            user_agent="Mozilla/5.0",
            ip_address="192.168.1.1",
            max_age=2,
        )

        # Access at 0.5 seconds (renews window)
        time.sleep(0.5)
        session_manager.verify_session(
            session_id,
            user_agent="Mozilla/5.0",
            ip_address="192.168.1.1",
        )

        # Access at 1.5 seconds (renews again)
        time.sleep(1.0)
        session_manager.verify_session(
            session_id,
            user_agent="Mozilla/5.0",
            ip_address="192.168.1.1",
        )

        # Should still be valid
        session = session_manager.get_session(session_id)
        assert session is not None

    def test_sliding_window_expiration(self, session_manager):
        """Test expiration when no access for full window."""
        session_id = session_manager.create_session(
            user_id="user_123",
            user_agent="Mozilla/5.0",
            ip_address="192.168.1.1",
            max_age=1,
        )

        # Wait full window without access
        time.sleep(1.1)

        # Should be expired
        session = session_manager.get_session(session_id)
        assert session is None


class TestConcurrentSessions:
    """Test concurrent session handling."""

    def test_multiple_user_sessions(self, session_manager):
        """Test multiple sessions for same user."""
        sids = [
            session_manager.create_session(
                user_id="user_123",
                user_agent=f"Agent_{i}",
                ip_address=f"192.168.1.{i}",
            )
            for i in range(5)
        ]

        # All should be retrievable
        for sid in sids:
            session = session_manager.get_session(sid)
            assert session is not None

    def test_terminate_session(self, session_manager):
        """Test terminating session."""
        session_id = session_manager.create_session(
            user_id="user_123",
            user_agent="Mozilla/5.0",
            ip_address="192.168.1.1",
        )

        # Session should exist
        assert session_manager.get_session(session_id) is not None

        # Terminate
        session_manager.terminate_session(session_id)

        # Should no longer exist
        assert session_manager.get_session(session_id) is None

    def test_terminate_all_user_sessions(self, session_manager):
        """Test terminating all sessions for user."""
        sids = [
            session_manager.create_session(
                user_id="user_123",
                user_agent=f"Agent_{i}",
                ip_address=f"192.168.1.{i}",
            )
            for i in range(3)
        ]

        # Terminate all for user
        session_manager.terminate_user_sessions("user_123")

        # All should be gone
        for sid in sids:
            assert session_manager.get_session(sid) is None


class TestSessionDarkScenarios:
    """Test session attack scenarios."""

    def test_session_hijacking_attempt(self, session_manager):
        """Test preventing session hijacking."""
        session_id = session_manager.create_session(
            user_id="user_123",
            user_agent="Mozilla/5.0",
            ip_address="192.168.1.1",
        )

        # Try to use from different IP
        is_valid = session_manager.verify_session(
            session_id,
            user_agent="Mozilla/5.0",
            ip_address="192.168.1.99",  # Different IP
        )

        assert is_valid is False

    def test_session_fixation_attack(self, session_manager):
        """Test session fixation protection."""
        # Create known session
        session_id = session_manager.create_session(
            user_id="user_123",
            user_agent="Mozilla/5.0",
            ip_address="192.168.1.1",
        )

        # Try to use same ID for different user
        session_manager.terminate_session(session_id)
        new_sid = session_manager.create_session(
            user_id="user_456",
            user_agent="Mozilla/5.0",
            ip_address="192.168.1.1",
        )

        # Should be different
        assert session_id != new_sid

    def test_concurrent_session_access(self, session_manager):
        """Test concurrent access to same session."""
        session_id = session_manager.create_session(
            user_id="user_123",
            user_agent="Mozilla/5.0",
            ip_address="192.168.1.1",
        )

        # Simulate concurrent access
        results = [
            session_manager.verify_session(
                session_id,
                user_agent="Mozilla/5.0",
                ip_address="192.168.1.1",
            )
            for _ in range(10)
        ]

        # All should succeed
        assert all(results)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
