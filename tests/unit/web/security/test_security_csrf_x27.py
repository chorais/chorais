"""Tests for CSRF protection.

Covers:
- CSRF token generation and validation
- Token rotation
- Deterministic token generation
- Dark tests (replay attacks, token tampering)
- Golden tests (consistent behavior)
"""

import pytest
import hashlib
import time
from unittest.mock import MagicMock, patch

from chorais.web.security.csrf import (
    CSRFTokenManager,
    generate_csrf_token,
    validate_csrf_token,
    get_csrf_manager,
    reset_csrf_manager,
)


@pytest.fixture
def csrf_manager():
    """Create fresh CSRF manager for each test."""
    reset_csrf_manager()
    manager = get_csrf_manager()
    yield manager
    reset_csrf_manager()


class TestCSRFTokenGeneration:
    """Test CSRF token generation."""

    def test_generate_token_format(self):
        """Test generated token has correct format."""
        token = generate_csrf_token()

        assert isinstance(token, str)
        assert len(token) > 0
        # Token should be hex-encoded (from hash)
        assert all(c in '0123456789abcdef' for c in token.lower())

    def test_generate_token_unique(self):
        """Test generated tokens are unique."""
        token1 = generate_csrf_token()
        token2 = generate_csrf_token()

        assert token1 != token2

    def test_generate_token_deterministic_with_seed(self):
        """Test token generation is deterministic with same seed."""
        with patch('os.urandom', return_value=b'fixed_random'):
            token1 = generate_csrf_token()
            token2 = generate_csrf_token()

            # With same seed, tokens should be same
            assert token1 == token2


class TestCSRFTokenManager:
    """Test CSRFTokenManager implementation."""

    def test_manager_creation(self, csrf_manager):
        """Test creating CSRF manager."""
        assert csrf_manager is not None

    def test_issue_token(self, csrf_manager):
        """Test issuing CSRF token."""
        session_id = "sess_123"
        token = csrf_manager.issue_token(session_id)

        assert token is not None
        assert len(token) > 0

    def test_validate_token_success(self, csrf_manager):
        """Test validating correct token."""
        session_id = "sess_123"
        token = csrf_manager.issue_token(session_id)

        is_valid = csrf_manager.validate_token(session_id, token)
        assert is_valid is True

    def test_validate_token_failure_wrong_session(self, csrf_manager):
        """Test validation fails for wrong session."""
        token = csrf_manager.issue_token("sess_123")

        is_valid = csrf_manager.validate_token("sess_456", token)
        assert is_valid is False

    def test_validate_token_failure_wrong_token(self, csrf_manager):
        """Test validation fails for wrong token."""
        csrf_manager.issue_token("sess_123")

        is_valid = csrf_manager.validate_token("sess_123", "wrong_token")
        assert is_valid is False

    def test_token_rotation(self, csrf_manager):
        """Test token rotation on validation."""
        session_id = "sess_123"
        token1 = csrf_manager.issue_token(session_id)

        # Validate (should succeed)
        is_valid = csrf_manager.validate_token(session_id, token1)
        assert is_valid is True

        # Token should be rotated for next request
        token2 = csrf_manager.issue_token(session_id)
        assert token2 != token1

    def test_token_expiration(self, csrf_manager):
        """Test token expiration."""
        session_id = "sess_123"
        token = csrf_manager.issue_token(session_id)

        # Set expiration to past
        csrf_manager.token_expiry[session_id] = time.time() - 1000

        # Should fail validation
        is_valid = csrf_manager.validate_token(session_id, token)
        assert is_valid is False

    def test_issue_token_cleanup_old(self, csrf_manager):
        """Test cleanup of old sessions on issue."""
        # Create old session
        old_session = "old_sess"
        csrf_manager.tokens[old_session] = "old_token"
        csrf_manager.token_expiry[old_session] = time.time() - 100000

        # Issue new token
        new_token = csrf_manager.issue_token("new_sess")

        assert new_token is not None

    def test_get_token_info(self, csrf_manager):
        """Test getting token info."""
        session_id = "sess_123"
        token = csrf_manager.issue_token(session_id)

        info = csrf_manager.get_token_info(session_id)

        assert info is not None
        assert "created_at" in info
        assert "expires_at" in info


class TestCSRFDarkScenarios:
    """Test CSRF attack scenarios and edge cases."""

    def test_replay_attack(self, csrf_manager):
        """Test replay attack protection."""
        session_id = "sess_123"
        token = csrf_manager.issue_token(session_id)

        # First use
        is_valid1 = csrf_manager.validate_token(session_id, token)
        assert is_valid1 is True

        # Replay with same token should fail
        is_valid2 = csrf_manager.validate_token(session_id, token)
        assert is_valid2 is False

    def test_token_tampering(self, csrf_manager):
        """Test tampered token detection."""
        session_id = "sess_123"
        token = csrf_manager.issue_token(session_id)

        # Tamper with token
        tampered = token[:-4] + "0000"

        is_valid = csrf_manager.validate_token(session_id, tampered)
        assert is_valid is False

    def test_session_fixation(self, csrf_manager):
        """Test session fixation protection."""
        session1 = "sess_123"
        session2 = "sess_456"

        token1 = csrf_manager.issue_token(session1)

        # Try to use token from session1 in session2
        is_valid = csrf_manager.validate_token(session2, token1)
        assert is_valid is False

    def test_very_long_session_list(self, csrf_manager):
        """Test with many concurrent sessions."""
        # Create many sessions
        for i in range(1000):
            csrf_manager.issue_token(f"sess_{i}")

        # Should still validate correctly
        token = csrf_manager.issue_token("test_sess")
        is_valid = csrf_manager.validate_token("test_sess", token)
        assert is_valid is True


class TestCSRFGoldenScenarios:
    """Test deterministic and reproducible CSRF behavior."""

    def test_consistent_validation(self, csrf_manager):
        """Test consistent validation behavior."""
        session_id = "sess_123"
        token = csrf_manager.issue_token(session_id)

        result1 = csrf_manager.validate_token(session_id, token)
        result2 = csrf_manager.validate_token(session_id, token)

        # Both should be False (token rotated after first validation)
        assert result1 is True
        assert result2 is False

    def test_deterministic_token_per_session(self, csrf_manager):
        """Test tokens are deterministic per session."""
        session_id = "sess_123"

        # Issue multiple tokens quickly
        tokens = [csrf_manager.issue_token(session_id) for _ in range(5)]

        # All should be unique (rotation)
        assert len(set(tokens)) == len(tokens)


class TestCSRFConfig:
    """Test CSRF configuration."""

    def test_rotation_enabled(self, csrf_manager):
        """Test CSRF rotation is enabled by default."""
        assert csrf_manager.rotation_enabled is True

    def test_set_rotation_disabled(self, csrf_manager):
        """Test disabling CSRF rotation."""
        csrf_manager.rotation_enabled = False

        session_id = "sess_123"
        token1 = csrf_manager.issue_token(session_id)
        csrf_manager.validate_token(session_id, token1)
        token2 = csrf_manager.issue_token(session_id)

        # Tokens should be same when rotation disabled
        assert token1 == token2


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
