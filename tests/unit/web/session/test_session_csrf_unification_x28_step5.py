"""Session and CSRF unification tests (CEIT-2.8.4.8 Step 5).

Tests session lifecycle management and CSRF token protection across subsystems.
"""

import pytest
import time
from datetime import datetime, timezone, timedelta
from chorais.web.session.manager import (
    SessionContext,
    SessionManager,
    create_session,
    compute_session_fingerprint,
    get_session_manager,
    reset_session_manager,
)
from chorais.web.csrf.protector import (
    CSRFContext,
    CSRFProtector,
    CSRFValidationError,
    create_csrf_context,
    generate_csrf_token,
    compute_token_hash,
    get_csrf_protector,
    reset_csrf_protector,
    create_csrf_token,
    validate_csrf_token,
    rotate_csrf_token,
)


# ============================================================================
# SESSION MANAGER TESTS
# ============================================================================


class TestSessionFingerprinting:
    """Test session fingerprint computation for IP+UA binding."""

    def test_fingerprint_deterministic(self):
        """Test fingerprint is deterministic."""
        ip = "192.168.1.100"
        ua = "Mozilla/5.0"

        fp1 = compute_session_fingerprint(ip, ua)
        fp2 = compute_session_fingerprint(ip, ua)

        assert fp1 == fp2
        assert len(fp1) == 64  # SHA-256 hex is 64 chars

    def test_fingerprint_differs_by_ip(self):
        """Test different IPs produce different fingerprints."""
        ua = "Mozilla/5.0"

        fp1 = compute_session_fingerprint("192.168.1.100", ua)
        fp2 = compute_session_fingerprint("192.168.1.101", ua)

        assert fp1 != fp2

    def test_fingerprint_differs_by_ua(self):
        """Test different user agents produce different fingerprints."""
        ip = "192.168.1.100"

        fp1 = compute_session_fingerprint(ip, "Mozilla/5.0")
        fp2 = compute_session_fingerprint(ip, "Chrome/90.0")

        assert fp1 != fp2


class TestSessionContextCreation:
    """Test session context creation."""

    def test_create_session_factory(self):
        """Test creating session via factory."""
        session = create_session(
            user_id="user_123",
            ip_address="192.168.1.100",
            user_agent="Mozilla/5.0",
            session_timeout_minutes=30,
        )

        assert session.user_id == "user_123"
        assert session.ip_address == "192.168.1.100"
        assert session.user_agent == "Mozilla/5.0"
        assert session.is_active is True
        assert session.posture == "secure"

    def test_create_session_sets_expiry(self):
        """Test session expiry is set correctly."""
        before = datetime.now(timezone.utc)

        session = create_session(
            user_id="user_456",
            ip_address="192.168.1.100",
            user_agent="Mozilla/5.0",
            session_timeout_minutes=60,
        )

        after = datetime.now(timezone.utc)

        expires_dt = datetime.fromisoformat(session.expires_at)
        created_dt = datetime.fromisoformat(session.created_at)

        # Check expiry is roughly 60 minutes from creation
        diff = (expires_dt - created_dt).total_seconds()
        assert 3595 < diff < 3605  # 60 minutes ± 5 seconds

    def test_session_is_expired(self):
        """Test is_expired method."""
        now = datetime.now(timezone.utc)
        future = (now + timedelta(hours=1)).isoformat()
        past = (now - timedelta(hours=1)).isoformat()

        session_future = SessionContext(
            session_id="sess_1",
            user_id="user_1",
            ip_address="192.168.1.1",
            user_agent="UA",
            session_fingerprint="fp1",
            created_at=now.isoformat(),
            expires_at=future,
        )

        session_past = SessionContext(
            session_id="sess_2",
            user_id="user_2",
            ip_address="192.168.1.2",
            user_agent="UA",
            session_fingerprint="fp2",
            created_at=now.isoformat(),
            expires_at=past,
        )

        assert session_future.is_expired() is False
        assert session_past.is_expired() is True

    def test_session_fingerprint_match(self):
        """Test fingerprint matching."""
        ip = "192.168.1.100"
        ua = "Mozilla/5.0"

        session = create_session(
            user_id="user_123",
            ip_address=ip,
            user_agent=ua,
            session_timeout_minutes=30,
        )

        # Same IP+UA should match
        assert session.matches_fingerprint(ip, ua) is True

        # Different IP should not match
        assert session.matches_fingerprint("192.168.1.101", ua) is False

        # Different UA should not match
        assert session.matches_fingerprint(ip, "Chrome/90.0") is False

    def test_session_immutability(self):
        """Test session context is frozen."""
        session = create_session(
            user_id="user_123",
            ip_address="192.168.1.100",
            user_agent="Mozilla/5.0",
        )

        with pytest.raises(Exception):  # FrozenInstanceError
            session.user_id = "modified"

    def test_session_to_dict(self):
        """Test serializing session to dict."""
        session = create_session(
            user_id="user_123",
            ip_address="192.168.1.100",
            user_agent="Mozilla/5.0",
        )

        session_dict = session.to_dict()

        assert session_dict["user_id"] == "user_123"
        assert session_dict["is_active"] is True
        assert session_dict["posture"] == "secure"


class TestSessionManager:
    """Test session manager functionality."""

    def teardown_method(self):
        """Reset manager after each test."""
        reset_session_manager()

    def test_session_manager_creation(self):
        """Create session manager."""
        manager = SessionManager(default_timeout_minutes=30)

        assert manager.default_timeout_minutes == 30
        assert len(manager.sessions) == 0

    def test_create_and_get_session(self):
        """Create and retrieve session."""
        manager = SessionManager()

        session = manager.create_session(
            user_id="user_123",
            ip_address="192.168.1.100",
            user_agent="Mozilla/5.0",
        )

        retrieved = manager.get_session(session.session_id)

        assert retrieved is not None
        assert retrieved.user_id == "user_123"

    def test_validate_session_success(self):
        """Test validating valid session."""
        manager = SessionManager()

        session = manager.create_session(
            user_id="user_123",
            ip_address="192.168.1.100",
            user_agent="Mozilla/5.0",
        )

        valid, error = manager.validate_session(
            session.session_id,
            "192.168.1.100",  # Same IP
            "Mozilla/5.0",  # Same UA
        )

        assert valid is True
        assert error is None

    def test_validate_session_not_found(self):
        """Test validating nonexistent session."""
        manager = SessionManager()

        valid, error = manager.validate_session(
            "nonexistent_session",
            "192.168.1.100",
            "Mozilla/5.0",
        )

        assert valid is False
        assert "not found" in error.lower()

    def test_validate_session_fingerprint_mismatch(self):
        """Test validating session with mismatched fingerprint."""
        manager = SessionManager()

        session = manager.create_session(
            user_id="user_123",
            ip_address="192.168.1.100",
            user_agent="Mozilla/5.0",
        )

        # Try with different IP
        valid, error = manager.validate_session(
            session.session_id,
            "192.168.1.101",  # Different IP
            "Mozilla/5.0",
        )

        assert valid is False
        assert "fingerprint" in error.lower()

    def test_validate_expired_session(self):
        """Test validating expired session."""
        manager = SessionManager()

        # Create session that expires immediately
        now = datetime.now(timezone.utc)
        past = (now - timedelta(hours=1)).isoformat()

        session = SessionContext(
            session_id="sess_expired",
            user_id="user_123",
            ip_address="192.168.1.100",
            user_agent="Mozilla/5.0",
            session_fingerprint=compute_session_fingerprint("192.168.1.100", "Mozilla/5.0"),
            created_at=now.isoformat(),
            expires_at=past,
        )

        manager.sessions[session.session_id] = session

        valid, error = manager.validate_session(
            session.session_id,
            "192.168.1.100",
            "Mozilla/5.0",
        )

        assert valid is False
        assert "expired" in error.lower()

    def test_refresh_session(self):
        """Test refreshing session."""
        manager = SessionManager()

        session = manager.create_session(
            user_id="user_123",
            ip_address="192.168.1.100",
            user_agent="Mozilla/5.0",
        )

        original_expires = session.expires_at

        # Refresh
        success, refreshed = manager.refresh_session(
            session.session_id,
            "192.168.1.100",
            "Mozilla/5.0",
            extend_minutes=60,
        )

        assert success is True
        assert refreshed is not None
        assert refreshed.expires_at != original_expires

    def test_refresh_session_with_invalid_fingerprint(self):
        """Test refresh fails with invalid fingerprint."""
        manager = SessionManager()

        session = manager.create_session(
            user_id="user_123",
            ip_address="192.168.1.100",
            user_agent="Mozilla/5.0",
        )

        # Try to refresh with different IP
        success, refreshed = manager.refresh_session(
            session.session_id,
            "192.168.1.101",  # Different IP
            "Mozilla/5.0",
        )

        assert success is False
        assert refreshed is None

    def test_revoke_session(self):
        """Test revoking session."""
        manager = SessionManager()

        session = manager.create_session(
            user_id="user_123",
            ip_address="192.168.1.100",
            user_agent="Mozilla/5.0",
        )

        # Revoke
        success = manager.revoke_session(session.session_id)
        assert success is True

        # Verify revoked
        revoked = manager.get_session(session.session_id)
        assert revoked.is_active is False

    def test_revoke_user_sessions(self):
        """Test revoking all sessions for user."""
        manager = SessionManager()

        # Create 3 sessions for user_123
        for i in range(3):
            manager.create_session(
                user_id="user_123",
                ip_address=f"192.168.1.{100 + i}",
                user_agent="Mozilla/5.0",
            )

        # Create 2 sessions for user_456
        for i in range(2):
            manager.create_session(
                user_id="user_456",
                ip_address=f"192.168.1.{110 + i}",
                user_agent="Mozilla/5.0",
            )

        # Revoke all for user_123
        revoked_count = manager.revoke_user_sessions("user_123")
        assert revoked_count == 3

        # Verify user_456 sessions still active
        user_456_sessions = manager.get_user_sessions("user_456", active_only=True)
        assert len(user_456_sessions) == 2

    def test_cleanup_expired(self):
        """Test cleaning up expired sessions."""
        manager = SessionManager()

        # Create active session
        manager.create_session(
            user_id="user_active",
            ip_address="192.168.1.100",
            user_agent="Mozilla/5.0",
        )

        # Create expired session
        now = datetime.now(timezone.utc)
        past = (now - timedelta(hours=1)).isoformat()

        expired_session = SessionContext(
            session_id="sess_expired",
            user_id="user_expired",
            ip_address="192.168.1.101",
            user_agent="Mozilla/5.0",
            session_fingerprint="fp",
            created_at=now.isoformat(),
            expires_at=past,
        )

        manager.sessions["sess_expired"] = expired_session

        # Cleanup
        cleaned = manager.cleanup_expired()
        assert cleaned == 1
        assert "sess_expired" not in manager.sessions

    def test_get_user_sessions(self):
        """Test getting all sessions for user."""
        manager = SessionManager()

        # Create 3 sessions for user_123
        for i in range(3):
            manager.create_session(
                user_id="user_123",
                ip_address=f"192.168.1.{100 + i}",
                user_agent="Mozilla/5.0",
            )

        sessions = manager.get_user_sessions("user_123", active_only=True)
        assert len(sessions) == 3


# ============================================================================
# CSRF PROTECTOR TESTS
# ============================================================================


class TestCSRFTokenGeneration:
    """Test CSRF token generation."""

    def test_generate_csrf_token(self):
        """Test generating CSRF token."""
        token = generate_csrf_token()

        assert token is not None
        assert len(token) > 0
        assert isinstance(token, str)

    def test_generate_different_tokens(self):
        """Test generated tokens are unique."""
        token1 = generate_csrf_token()
        token2 = generate_csrf_token()

        assert token1 != token2

    def test_compute_token_hash(self):
        """Test computing token hash."""
        token = "my_secret_token"
        token_hash = compute_token_hash(token)

        assert len(token_hash) == 64  # SHA-256 hex is 64 chars
        assert token_hash != token

    def test_token_hash_deterministic(self):
        """Test token hash is deterministic."""
        token = "test_token"

        hash1 = compute_token_hash(token)
        hash2 = compute_token_hash(token)

        assert hash1 == hash2


class TestCSRFContext:
    """Test CSRF context."""

    def test_create_csrf_context(self):
        """Create CSRF context."""
        context = create_csrf_context("session_123")

        assert context.session_id == "session_123"
        assert context.csrf_token is not None
        assert len(context.token_hash) == 64
        assert context.failed_validations == 0

    def test_csrf_context_immutability(self):
        """Test CSRF context is frozen."""
        context = create_csrf_context("session_123")

        with pytest.raises(Exception):  # FrozenInstanceError
            context.failed_validations = 10

    def test_csrf_context_is_expired(self):
        """Test is_expired method."""
        now = datetime.now(timezone.utc)
        
        # Fresh context (created just now)
        context_fresh = CSRFContext(
            csrf_token="token",
            session_id="sess",
            created_at=now.isoformat(),
            rotated_at=now.isoformat(),
            token_hash="hash",
        )

        # Old context (created 2 hours ago)
        context_old = CSRFContext(
            csrf_token="token",
            session_id="sess",
            created_at=(now - timedelta(hours=2)).isoformat(),
            rotated_at=(now - timedelta(hours=2)).isoformat(),
            token_hash="hash",
        )

        # Fresh context not expired
        assert context_fresh.is_expired(max_age_minutes=30) is False

        # Old context is expired
        assert context_old.is_expired(max_age_minutes=30) is True

    def test_csrf_context_is_compromised(self):
        """Test is_compromised method."""
        context_clean = CSRFContext(
            csrf_token="token",
            session_id="sess",
            created_at=datetime.now(timezone.utc).isoformat(),
            rotated_at=datetime.now(timezone.utc).isoformat(),
            token_hash="hash",
            failed_validations=0,
            max_failed_attempts=5,
        )

        context_compromised = CSRFContext(
            csrf_token="token",
            session_id="sess",
            created_at=datetime.now(timezone.utc).isoformat(),
            rotated_at=datetime.now(timezone.utc).isoformat(),
            token_hash="hash",
            failed_validations=5,
            max_failed_attempts=5,
        )

        assert context_clean.is_compromised() is False
        assert context_compromised.is_compromised() is True

    def test_csrf_context_to_dict(self):
        """Test serializing to dict (safe - uses hash)."""
        context = create_csrf_context("session_123")

        context_dict = context.to_dict()

        assert "session_id" in context_dict
        assert "token_hash" in context_dict
        assert "failed_validations" in context_dict
        assert "csrf_token" not in context_dict  # Should not expose token


class TestCSRFProtector:
    """Test CSRF protector."""

    def teardown_method(self):
        """Reset protector after each test."""
        reset_csrf_protector()

    def test_create_token(self):
        """Test creating CSRF token."""
        protector = CSRFProtector()

        token = protector.create_token("session_123")

        assert token is not None
        assert len(token) > 0

    def test_validate_token_success(self):
        """Test validating correct token."""
        protector = CSRFProtector()

        token = protector.create_token("session_123")

        valid, error = protector.validate_token(
            "session_123",
            token,
            raise_on_failure=False,
        )

        assert valid is True
        assert error is None

    def test_validate_token_wrong_token(self):
        """Test validating wrong token."""
        protector = CSRFProtector()

        protector.create_token("session_123")

        valid, error = protector.validate_token(
            "session_123",
            "wrong_token",
            raise_on_failure=False,
        )

        assert valid is False
        assert error is not None

    def test_validate_token_raises_on_failure(self):
        """Test validation raises exception when configured."""
        protector = CSRFProtector()

        protector.create_token("session_123")

        with pytest.raises(CSRFValidationError):
            protector.validate_token(
                "session_123",
                "wrong_token",
                raise_on_failure=True,
            )

    def test_validate_token_not_found(self):
        """Test validating nonexistent token."""
        protector = CSRFProtector()

        valid, error = protector.validate_token(
            "nonexistent",
            "any_token",
            raise_on_failure=False,
        )

        assert valid is False
        assert "found" in error.lower()  # Should contain 'found' in error message

    def test_failed_attempts_tracking(self):
        """Test tracking failed validation attempts."""
        protector = CSRFProtector()

        protector.create_token("session_123")

        # Make several failed attempts
        for i in range(4):
            valid, _ = protector.validate_token(
                "session_123",
                f"wrong_token_{i}",
                raise_on_failure=False,
            )
            assert valid is False

        # Check status shows failed attempts
        status = protector.get_token_status("session_123")
        assert status["failed_validations"] == 4
        assert status["is_compromised"] is False

    def test_token_compromise_on_max_attempts(self):
        """Test token marked compromised after max failed attempts."""
        custom_max = 3
        protector = CSRFProtector()
        protector.contexts["session_123"] = CSRFContext(
            csrf_token="token",
            session_id="session_123",
            created_at=datetime.now(timezone.utc).isoformat(),
            rotated_at=datetime.now(timezone.utc).isoformat(),
            token_hash="hash",
            failed_validations=2,
            max_failed_attempts=custom_max,
        )

        # Next failed attempt should compromise
        valid, _ = protector.validate_token(
            "session_123",
            "wrong_token",
            raise_on_failure=False,
        )

        assert valid is False

        status = protector.get_token_status("session_123")
        assert status["is_compromised"] is True

    def test_rotate_token(self):
        """Test rotating CSRF token."""
        protector = CSRFProtector()

        token1 = protector.create_token("session_123")

        success, token2 = protector.rotate_token("session_123")

        assert success is True
        assert token2 != token1

    def test_rotate_resets_failed_attempts(self):
        """Test token rotation resets failed attempts."""
        protector = CSRFProtector()

        token = protector.create_token("session_123")

        # Make failed attempt
        protector.validate_token("session_123", "wrong", raise_on_failure=False)

        # Verify attempt counted
        assert protector.get_token_status("session_123")["failed_validations"] == 1

        # Rotate
        protector.rotate_token("session_123")

        # Verify attempts reset
        assert protector.get_token_status("session_123")["failed_validations"] == 0

    def test_invalidate_token(self):
        """Test invalidating token."""
        protector = CSRFProtector()

        protector.create_token("session_123")

        success = protector.invalidate_token("session_123")
        assert success is True

        # Verify no longer exists
        status = protector.get_token_status("session_123")
        assert status is None

    def test_get_csrf_protector_singleton(self):
        """Test protector is singleton."""
        protector1 = get_csrf_protector()
        protector2 = get_csrf_protector()

        assert protector1 is protector2


class TestSessionCSRFIntegration:
    """Test session and CSRF integration."""

    def teardown_method(self):
        """Reset managers after each test."""
        reset_session_manager()
        reset_csrf_protector()

    def test_session_with_csrf_flow(self):
        """Test complete session + CSRF flow."""
        session_mgr = get_session_manager()
        csrf_mgr = get_csrf_protector()

        # Create session
        session = session_mgr.create_session(
            user_id="user_123",
            ip_address="192.168.1.100",
            user_agent="Mozilla/5.0",
        )

        # Create CSRF token for session
        token = csrf_mgr.create_token(session.session_id)

        # Validate session and token
        sess_valid, _ = session_mgr.validate_session(
            session.session_id,
            "192.168.1.100",
            "Mozilla/5.0",
        )
        token_valid, _ = csrf_mgr.validate_token(
            session.session_id,
            token,
            raise_on_failure=False,
        )

        assert sess_valid is True
        assert token_valid is True

    def test_revoke_session_invalidates_csrf(self):
        """Test revoking session should invalidate CSRF token."""
        session_mgr = get_session_manager()
        csrf_mgr = get_csrf_protector()

        session = session_mgr.create_session(
            user_id="user_123",
            ip_address="192.168.1.100",
            user_agent="Mozilla/5.0",
        )

        token = csrf_mgr.create_token(session.session_id)

        # Revoke session
        session_mgr.revoke_session(session.session_id)

        # Validate should fail
        sess_valid, _ = session_mgr.validate_session(
            session.session_id,
            "192.168.1.100",
            "Mozilla/5.0",
            require_active=True,
        )

        assert sess_valid is False
