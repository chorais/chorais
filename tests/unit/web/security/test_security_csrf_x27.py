"""Tests for CSRF protection (double-submit cookie pattern).

Covers:
- CSRF token generation and validation
- Session-bound token lifecycle (issue / rotate / expire via the session store)
- Dark tests (replay attacks, token tampering)
- Golden tests (consistent behavior)

Modernized (Batch L / HITL-3): the retired ``CSRFTokenManager`` singleton API
(``chorais.web.security.csrf``, a stub) was replaced by the stateless
double-submit API in ``chorais.web.auth.csrf`` exposing ``CSRFToken`` and
``CSRFProtection``. Class/test names are kept stable for auditability; bodies
were remapped onto the real API with equivalent-or-stronger assertions. Each
remapped test carries a short comment explaining the mapping.
"""

import string
from unittest.mock import patch

import pytest

from chorais.web.auth.csrf import CSRFProtection, CSRFToken


def issue_session_token(session_store: dict, session_id: str) -> str:
    """Issue a CSRF token for a session, modeling the real login flow.

    Mirrors ``chorais.web.auth.endpoints`` (login stores ``session.csrf_token``)
    and ``AuthMiddleware``, which validates ``request.headers[CSRFProtection.HEADER_NAME]``
    against ``session.csrf_token``. Session binding lives in the server-side
    store, not inside the token itself.
    """
    token = CSRFToken.generate()
    session_store[session_id] = token
    return token


@pytest.fixture
def session_store():
    """Fresh server-side session store (session_id -> session.csrf_token)."""
    return {}


class TestCSRFTokenGeneration:
    """Test CSRF token generation."""

    def test_generate_token_format(self):
        """Test generated token has correct format."""
        token = CSRFToken.generate()

        assert isinstance(token, str)
        assert len(token) > 0
        # Remapped: retired API emitted hex-encoded hashes; the real API uses
        # secrets.token_urlsafe(32), i.e. URL-safe base64 (A-Za-z0-9-_).
        assert all(c in string.ascii_letters + string.digits + "-_" for c in token)
        # 32 bytes of entropy encode to at least 43 URL-safe base64 chars
        assert len(token) >= 43

    def test_generate_token_unique(self):
        """Test generated tokens are unique."""
        token1 = CSRFToken.generate()
        token2 = CSRFToken.generate()

        assert token1 != token2

    def test_generate_token_deterministic_with_seed(self):
        """Test tokens are not reproducible from a controllable seed."""
        # Remapped (assertion inverted): the retired hash-of-seed API was
        # deterministic under a fixed seed, but unpredictability is the property
        # CSRF tokens actually need. Even with an attempted os.urandom override,
        # generation stays CSPRNG-driven (random.SystemRandom binds the OS
        # urandom directly), so consecutive tokens must remain unique.
        with patch("os.urandom", return_value=b"fixed_random"):
            token1 = CSRFToken.generate()
            token2 = CSRFToken.generate()

            assert token1 != token2


class TestCSRFTokenManager:
    """Test session-bound CSRF token lifecycle (issue / validate / rotate / expire)."""

    def test_manager_creation(self):
        """Test the public CSRF API surface exists."""
        # Remapped: the old CSRFTokenManager singleton is gone; the stateless
        # API surface is the CSRFToken + CSRFProtection static methods.
        assert callable(CSRFToken.generate)
        assert callable(CSRFToken.validate)
        assert callable(CSRFProtection.is_protected_method)
        assert callable(CSRFProtection.validate_request_csrf)

    def test_issue_token(self, session_store):
        """Test issuing CSRF token."""
        session_id = "sess_123"
        token = issue_session_token(session_store, session_id)

        assert isinstance(token, str)
        assert len(token) > 0
        assert session_store[session_id] == token

    def test_validate_token_success(self, session_store):
        """Test validating correct token."""
        session_id = "sess_123"
        token = issue_session_token(session_store, session_id)

        # Model AuthMiddleware: header token extracted via HEADER_NAME,
        # session token read from the server-side session record.
        request_headers = {CSRFProtection.HEADER_NAME: token}
        header_token = request_headers.get(CSRFProtection.HEADER_NAME)

        is_valid, error_msg = CSRFProtection.validate_request_csrf(
            "POST", header_token, session_store[session_id]
        )
        assert is_valid is True
        assert error_msg is None
        # Primitive double-submit comparison agrees with the request-level check
        assert CSRFToken.validate(session_store[session_id], header_token) is True

    def test_validate_token_failure_wrong_session(self, session_store):
        """Test validation fails for wrong session."""
        # Remapped: session binding is enforced by the server-side store lookup;
        # a token presented under a different session never pairs correctly.
        issue_session_token(session_store, "sess_123")
        attacker_token = session_store["sess_123"]
        issue_session_token(session_store, "sess_456")  # victim has own token

        is_valid, error_msg = CSRFProtection.validate_request_csrf(
            "POST", attacker_token, session_store["sess_456"]
        )
        assert is_valid is False
        assert error_msg == "CSRF token mismatch"

    def test_validate_token_failure_wrong_token(self, session_store):
        """Test validation fails for wrong token."""
        session_id = "sess_123"
        issue_session_token(session_store, session_id)

        is_valid, error_msg = CSRFProtection.validate_request_csrf(
            "POST", "wrong_token", session_store[session_id]
        )
        assert is_valid is False
        assert error_msg == "CSRF token mismatch"
        # A missing header is a distinct failure, also rejected (fail closed)
        is_valid_missing, error_missing = CSRFProtection.validate_request_csrf(
            "POST", None, session_store[session_id]
        )
        assert is_valid_missing is False
        assert error_missing == "Missing CSRF token in header"

    def test_token_rotation(self, session_store):
        """Test token rotation on validation."""
        # Remapped: rotation is no longer implicit in a manager; the session
        # re-issues its token (as the login flow does), which must invalidate
        # the previous token.
        session_id = "sess_123"
        token1 = issue_session_token(session_store, session_id)

        # Validate (should succeed)
        is_valid, _ = CSRFProtection.validate_request_csrf(
            "POST", token1, session_store[session_id]
        )
        assert is_valid is True

        # Rotate: session re-issues its token
        token2 = issue_session_token(session_store, session_id)
        assert token2 != token1

        # Old token must no longer validate against the rotated session
        is_valid_old, error_msg = CSRFProtection.validate_request_csrf(
            "POST", token1, session_store[session_id]
        )
        assert is_valid_old is False
        assert error_msg == "CSRF token mismatch"

        is_valid_new, _ = CSRFProtection.validate_request_csrf(
            "POST", token2, session_store[session_id]
        )
        assert is_valid_new is True

    def test_token_expiration(self, session_store):
        """Test token expiration."""
        # Remapped: the stateless module has no TTL registry; expiry manifests
        # as the session token disappearing from the server-side store, which
        # must fail closed rather than resurrect an expired credential.
        session_id = "sess_123"
        token = issue_session_token(session_store, session_id)
        assert (
            CSRFProtection.validate_request_csrf("POST", token, session_store[session_id])[0]
            is True
        )

        # Session expiry: the server-side store entry is removed
        session_store.pop(session_id)

        is_valid, error_msg = CSRFProtection.validate_request_csrf(
            "POST", token, session_store.get(session_id)
        )
        assert is_valid is False
        assert error_msg == "Missing CSRF token in session"
        # Expired/empty credentials never validate at the primitive level either
        assert CSRFToken.validate("", token) is False

    def test_issue_token_cleanup_old(self, session_store):
        """Test cleanup of old sessions on issue."""
        # Remapped: the retired manager GC'd expired sessions on issue; in the
        # current design, a cleaned-up/expired session must not be resurrected
        # by replaying a previously-issued token.
        old_session = "old_sess"
        stale_token = issue_session_token(session_store, old_session)

        # Cleanup removes the expired session, then a new session is issued
        session_store.pop(old_session)
        new_token = issue_session_token(session_store, "new_sess")

        assert new_token is not None
        is_valid, error_msg = CSRFProtection.validate_request_csrf(
            "POST", stale_token, session_store.get(old_session)
        )
        assert is_valid is False
        assert error_msg == "Missing CSRF token in session"

    def test_get_token_info(self, session_store):
        """Test getting token info."""
        # Remapped: there is no per-token metadata API anymore. The equivalent
        # introspection surface is the store lookup the middleware performs,
        # plus CSRFProtection's public configuration constants.
        session_id = "sess_123"
        issued = issue_session_token(session_store, session_id)

        # What AuthMiddleware reads as session.csrf_token for validation
        info = session_store.get(session_id)
        assert info == issued

        assert CSRFProtection.HEADER_NAME == "X-CSRF-Token"
        assert CSRFProtection.COOKIE_NAME == "csrf_token"
        assert CSRFProtection.PROTECTED_METHODS == {"POST", "PUT", "PATCH", "DELETE"}


class TestCSRFDarkScenarios:
    """Test CSRF attack scenarios and edge cases."""

    def test_replay_attack(self, session_store):
        """Test replay attack protection."""
        # Remapped: double-submit validation is stateless, so replay resistance
        # comes from rotation -- after the session re-issues its token, a replay
        # of the stale token must be rejected.
        session_id = "sess_123"
        token = issue_session_token(session_store, session_id)

        # First use succeeds
        is_valid1, _ = CSRFProtection.validate_request_csrf(
            "POST", token, session_store[session_id]
        )
        assert is_valid1 is True

        # Session rotates (e.g. after a sensitive operation)
        issue_session_token(session_store, session_id)

        # Replay with the stale token must fail
        is_valid2, error_msg = CSRFProtection.validate_request_csrf(
            "POST", token, session_store[session_id]
        )
        assert is_valid2 is False
        assert error_msg == "CSRF token mismatch"

    def test_token_tampering(self, session_store):
        """Test tampered token detection."""
        session_id = "sess_123"
        token = issue_session_token(session_store, session_id)

        # Flip the last character -- guaranteed change
        tampered = token[:-1] + ("A" if token[-1] != "A" else "B")
        assert tampered != token

        is_valid, error_msg = CSRFProtection.validate_request_csrf(
            "POST", tampered, session_store[session_id]
        )
        assert is_valid is False
        assert error_msg == "CSRF token mismatch"

        # Stronger: truncation, type confusion, non-ASCII injection and
        # padding-only mutations are all rejected (compare_digest's TypeError
        # path returns False safely instead of raising)
        assert CSRFToken.validate(token, token[:-1]) is False
        assert CSRFToken.validate(token, b"binary-garbage") is False
        assert CSRFToken.validate(token, "üñî") is False
        assert CSRFToken.validate(token, " ") is False

    def test_session_fixation(self, session_store):
        """Test session fixation protection."""
        session1 = "sess_123"
        session2 = "sess_456"

        token1 = issue_session_token(session_store, session1)
        # Victim session holds its own independently generated token
        issue_session_token(session_store, session2)

        # Try to use token from session1 in session2
        is_valid, error_msg = CSRFProtection.validate_request_csrf(
            "POST", token1, session_store[session2]
        )
        assert is_valid is False
        assert error_msg == "CSRF token mismatch"

        # An attacker-chosen token cannot be planted via the header either:
        # only the server-side store defines a session's token
        is_valid_planted, error_planted = CSRFProtection.validate_request_csrf(
            "POST", "attacker_chosen_token", session_store.get("sess_789")
        )
        assert is_valid_planted is False
        assert error_planted == "Missing CSRF token in session"

    def test_very_long_session_list(self, session_store):
        """Test with many concurrent sessions."""
        # Create many sessions
        for i in range(1000):
            issue_session_token(session_store, f"sess_{i}")

        # All 1000 tokens unique -- no cross-session token reuse
        assert len(set(session_store.values())) == 1000

        # Should still validate correctly
        token = issue_session_token(session_store, "test_sess")
        is_valid, _ = CSRFProtection.validate_request_csrf(
            "POST", token, session_store["test_sess"]
        )
        assert is_valid is True

        # ... and never against another session's token
        is_valid_cross, _ = CSRFProtection.validate_request_csrf(
            "POST", token, session_store["sess_0"]
        )
        assert is_valid_cross is False


class TestCSRFGoldenScenarios:
    """Test deterministic and reproducible CSRF behavior."""

    def test_consistent_validation(self, session_store):
        """Test consistent validation behavior."""
        # Remapped: the retired manager rotated on validation; the stateless
        # double-submit check is deterministic -- identical inputs always yield
        # the identical verdict, on both accept and reject paths.
        session_id = "sess_123"
        token = issue_session_token(session_store, session_id)
        tampered = token[:-1] + ("A" if token[-1] != "A" else "B")

        results = {
            CSRFProtection.validate_request_csrf("POST", token, session_store[session_id])
            for _ in range(5)
        }
        assert results == {(True, None)}

        bad_results = {
            CSRFProtection.validate_request_csrf(
                "POST", tampered, session_store[session_id]
            )
            for _ in range(5)
        }
        assert bad_results == {(False, "CSRF token mismatch")}

    def test_deterministic_token_per_session(self, session_store):
        """Test tokens are deterministic per session."""
        # Remapped (name kept from old suite): successive issuances for one
        # session are always unique (rotation on re-issue), and only the latest
        # issuance remains authoritative.
        session_id = "sess_123"

        # Issue multiple tokens quickly
        tokens = [issue_session_token(session_store, session_id) for _ in range(5)]

        # All should be unique (rotation)
        assert len(set(tokens)) == len(tokens) == 5

        # Only the latest issuance is authoritative
        is_valid_new, _ = CSRFProtection.validate_request_csrf(
            "POST", tokens[-1], session_store[session_id]
        )
        assert is_valid_new is True
        is_valid_old, _ = CSRFProtection.validate_request_csrf(
            "POST", tokens[0], session_store[session_id]
        )
        assert is_valid_old is False


class TestCSRFConfig:
    """Test CSRF configuration."""

    def test_rotation_enabled(self):
        """Test CSRF protection is enabled by default."""
        # Remapped: no rotation flag exists; the default-on policy is that
        # every mutating method requires CSRF (fail closed) and GET does not.
        assert CSRFProtection.PROTECTED_METHODS == {"POST", "PUT", "PATCH", "DELETE"}
        for method in CSRFProtection.PROTECTED_METHODS:
            is_valid, error_msg = CSRFProtection.validate_request_csrf(method, None, None)
            assert is_valid is False
            assert error_msg == "Missing CSRF token in header"
        assert CSRFProtection.is_protected_method("GET") is False
        assert CSRFProtection.validate_request_csrf("GET", None, None) == (True, None)

    def test_set_rotation_disabled(self, session_store):
        """Test disabling CSRF rotation."""
        # Remapped: rotation is not a runtime flag anymore. Tokens persist
        # (no implicit rotation) until the session explicitly re-issues one;
        # a re-issue always rotates, invalidating the previous token.
        session_id = "sess_123"
        token1 = issue_session_token(session_store, session_id)

        # Without re-issue, the same token keeps validating (stateless check)
        for _ in range(3):
            is_valid, _ = CSRFProtection.validate_request_csrf(
                "POST", token1, session_store[session_id]
            )
            assert is_valid is True

        # Explicit re-issue rotates the token
        token2 = issue_session_token(session_store, session_id)
        assert token2 != token1
        is_valid_old, _ = CSRFProtection.validate_request_csrf(
            "POST", token1, session_store[session_id]
        )
        assert is_valid_old is False


if __name__ == "__main__":
    pytest.main([__file__, "-v"])