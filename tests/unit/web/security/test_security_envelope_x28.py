"""Tests for unified runtime security envelope (CEIT-2.8.4.8).

Covers:
- Envelope creation and initialization
- Deterministic JSON encoding
- SHA-256 integrity hashing
- Hash validation
- Role and permission checking
- Envelope context management
- Dark tests (invalid envelopes, tampering)
- Golden tests (deterministic behavior)
"""

import pytest
import json
from chorais.web.security.envelope import (
    SecurityEnvelopeRequest,
    SecurityEnvelopeResponse,
    RateLimitTier,
    TrustRank,
    PostureState,
    GovernanceDecision,
    create_request_envelope,
    create_response_envelope,
    get_current_envelope,
    set_current_envelope,
    clear_current_envelope,
    reset_envelope_context,
)


class TestSecurityEnvelopeRequest:
    """Test SecurityEnvelopeRequest."""

    def test_create_default_envelope(self):
        """Test creating default envelope."""
        envelope = SecurityEnvelopeRequest()

        assert envelope.request_id is not None
        assert envelope.user_id is None
        assert envelope.session_id is None
        assert len(envelope.caller_roles) == 0
        assert envelope.trust_rank == TrustRank.UNTRUSTED
        assert envelope.posture == PostureState.DEGRADED

    def test_envelope_with_user_info(self):
        """Test envelope with user information."""
        envelope = SecurityEnvelopeRequest(
            user_id="user_123",
            session_id="session_abc",
            caller_roles=["operator"],
        )

        assert envelope.user_id == "user_123"
        assert envelope.session_id == "session_abc"
        assert "operator" in envelope.caller_roles

    def test_envelope_is_frozen(self):
        """Test envelope is immutable."""
        envelope = SecurityEnvelopeRequest()

        with pytest.raises(Exception):  # FrozenInstanceError
            envelope.user_id = "modified"

    def test_envelope_to_dict(self):
        """Test envelope dict conversion."""
        envelope = SecurityEnvelopeRequest(
            user_id="user_123",
            caller_roles=["operator", "viewer"],
        )

        data = envelope.to_dict()

        assert isinstance(data, dict)
        assert data["user_id"] == "user_123"
        assert "operator" in data["caller_roles"]

    def test_envelope_dict_deterministic(self):
        """Test envelope dict is deterministic (sorted keys)."""
        envelope = SecurityEnvelopeRequest(
            user_id="user_123",
            caller_roles=["z_role", "a_role"],
        )

        dict1 = envelope.to_dict()
        dict2 = envelope.to_dict()

        json1 = json.dumps(dict1, sort_keys=True)
        json2 = json.dumps(dict2, sort_keys=True)

        assert json1 == json2


class TestEnvelopeHashing:
    """Test envelope hashing and integrity."""

    def test_compute_hash(self):
        """Test computing envelope hash."""
        envelope = SecurityEnvelopeRequest(user_id="user_123")

        hash_value = envelope.compute_hash()

        assert isinstance(hash_value, str)
        assert len(hash_value) == 64  # SHA-256 hex is 64 chars

    def test_hash_deterministic(self):
        """Test hash is deterministic for same envelope."""
        fixed_timestamp = "2026-01-01T00:00:00+00:00"
        fixed_request_id = "req_fixed_123"
        fixed_operation_id = "op_fixed_456"
        
        envelope1 = SecurityEnvelopeRequest(
            user_id="user_123",
            timestamp_utc=fixed_timestamp,
            request_id=fixed_request_id,
            operation_id=fixed_operation_id,
        )
        envelope2 = SecurityEnvelopeRequest(
            user_id="user_123",
            timestamp_utc=fixed_timestamp,
            request_id=fixed_request_id,
            operation_id=fixed_operation_id,
        )

        hash1 = envelope1.compute_hash()
        hash2 = envelope2.compute_hash()

        assert hash1 == hash2

    def test_hash_changes_with_data(self):
        """Test hash changes when data changes."""
        envelope1 = SecurityEnvelopeRequest(user_id="user_123")
        envelope2 = SecurityEnvelopeRequest(user_id="user_456")

        hash1 = envelope1.compute_hash()
        hash2 = envelope2.compute_hash()

        assert hash1 != hash2

    def test_with_hash_creates_new_envelope(self):
        """Test with_hash() creates new envelope with hash."""
        envelope = SecurityEnvelopeRequest(user_id="user_123")
        assert envelope.deterministic_hash == ""

        hashed = envelope.with_hash()

        assert hashed.deterministic_hash != ""
        assert hashed.deterministic_hash == hashed.compute_hash()

    def test_validate_hash_success(self):
        """Test valid hash passes validation."""
        envelope = SecurityEnvelopeRequest(user_id="user_123")
        hashed = envelope.with_hash()

        assert hashed.validate_hash() is True

    def test_validate_hash_failure(self):
        """Test invalid hash fails validation."""
        envelope = SecurityEnvelopeRequest(
            user_id="user_123",
            deterministic_hash="invalid_hash",
        )

        assert envelope.validate_hash() is False


class TestEnvelopeRoles:
    """Test role and permission checking."""

    def test_has_role_present(self):
        """Test has_role for present role."""
        envelope = SecurityEnvelopeRequest(
            caller_roles=["viewer", "operator"],
        )

        assert envelope.has_role("operator") is True

    def test_has_role_absent(self):
        """Test has_role for absent role."""
        envelope = SecurityEnvelopeRequest(
            caller_roles=["viewer"],
        )

        assert envelope.has_role("admin") is False

    def test_has_permission_admin(self):
        """Test admin has all permissions."""
        envelope = SecurityEnvelopeRequest(
            caller_roles=["admin"],
        )

        assert envelope.has_permission("any_permission", "operator") is True

    def test_has_permission_operator(self):
        """Test operator has operator+ permissions."""
        envelope = SecurityEnvelopeRequest(
            caller_roles=["operator"],
        )

        assert envelope.has_permission("operation", "operator") is True
        assert envelope.has_permission("operation", "admin") is False

    def test_has_permission_viewer(self):
        """Test viewer has limited permissions."""
        envelope = SecurityEnvelopeRequest(
            caller_roles=["viewer"],
        )

        assert envelope.has_permission("read", "viewer") is True
        assert envelope.has_permission("read", "operator") is False


class TestSecurityEnvelopeResponse:
    """Test SecurityEnvelopeResponse."""

    def test_create_success_response(self):
        """Test creating success response."""
        response = SecurityEnvelopeResponse(
            request_id="req_123",
            status="success",
            success=True,
        )

        assert response.request_id == "req_123"
        assert response.status == "success"
        assert response.success is True

    def test_create_error_response(self):
        """Test creating error response."""
        response = SecurityEnvelopeResponse(
            request_id="req_123",
            status="failed",
            success=False,
            error_code="AUTH_FAILED",
            error_message="Authentication failed",
        )

        assert response.success is False
        assert response.error_code == "AUTH_FAILED"

    def test_response_to_dict(self):
        """Test response dict conversion."""
        response = SecurityEnvelopeResponse(
            request_id="req_123",
            user_id="user_123",
        )

        data = response.to_dict()

        assert data["request_id"] == "req_123"
        assert data["user_id"] == "user_123"

    def test_response_hash_validation(self):
        """Test response hash validation."""
        response = SecurityEnvelopeResponse(request_id="req_123")
        hashed = response.with_hash()

        assert hashed.validate_hash() is True


class TestFactoryFunctions:
    """Test envelope factory functions."""

    def test_create_request_envelope_defaults(self):
        """Test create_request_envelope with defaults."""
        envelope = create_request_envelope()

        assert envelope.request_id is not None
        assert envelope.deterministic_hash != ""
        assert envelope.validate_hash() is True

    def test_create_request_envelope_with_user(self):
        """Test create_request_envelope with user info."""
        envelope = create_request_envelope(
            user_id="user_123",
            session_id="session_abc",
            roles=["operator"],
        )

        assert envelope.user_id == "user_123"
        assert envelope.session_id == "session_abc"
        assert envelope.has_role("operator") is True

    def test_create_request_envelope_hash_computed(self):
        """Test created envelope has valid hash."""
        envelope = create_request_envelope(user_id="user_123")

        assert envelope.validate_hash() is True

    def test_create_response_envelope(self):
        """Test create_response_envelope."""
        response = create_response_envelope(
            request_id="req_123",
            status="success",
        )

        assert response.request_id == "req_123"
        assert response.deterministic_hash != ""
        assert response.validate_hash() is True


class TestEnvelopeContext:
    """Test global envelope context management."""

    def teardown_method(self):
        """Clean up after each test."""
        reset_envelope_context()

    def test_set_and_get_envelope(self):
        """Test setting and getting current envelope."""
        envelope = create_request_envelope(user_id="user_123")
        set_current_envelope(envelope)

        current = get_current_envelope()

        assert current is not None
        assert current.user_id == "user_123"

    def test_get_envelope_none(self):
        """Test getting envelope when none set."""
        reset_envelope_context()

        current = get_current_envelope()

        assert current is None

    def test_clear_envelope(self):
        """Test clearing envelope."""
        envelope = create_request_envelope()
        set_current_envelope(envelope)
        assert get_current_envelope() is not None

        clear_current_envelope()

        assert get_current_envelope() is None


class TestDarkScenarios:
    """Test invalid and attack scenarios."""

    def test_envelope_hash_tampering(self):
        """Test detecting hash tampering."""
        envelope = create_request_envelope(user_id="user_123")

        # Tamper with envelope
        tampered = SecurityEnvelopeRequest(
            request_id=envelope.request_id,
            user_id="user_456",  # Changed
            deterministic_hash=envelope.deterministic_hash,  # Old hash
        )

        assert tampered.validate_hash() is False

    def test_enum_string_values(self):
        """Test enum string conversion."""
        envelope = SecurityEnvelopeRequest(
            trust_rank=TrustRank.VERIFIED,
            posture=PostureState.SECURE,
        )

        data = envelope.to_dict()

        assert data["trust_rank"] == "verified"
        assert data["posture"] == "secure"

    def test_governance_decisions_dict(self):
        """Test governance decisions dictionary."""
        envelope = SecurityEnvelopeRequest(
            governance_decisions={
                "data_access": GovernanceDecision.APPROVED,
                "resource_modify": GovernanceDecision.CONDITIONAL,
            }
        )

        data = envelope.to_dict()

        assert data["governance_decisions"]["data_access"] == "approved"
        assert data["governance_decisions"]["resource_modify"] == "conditional"


class TestGoldenScenarios:
    """Test reproducible, deterministic behavior."""

    def test_deterministic_multiple_hashes(self):
        """Test multiple hash computations are identical."""
        envelope = create_request_envelope(user_id="user_123")

        hash1 = envelope.compute_hash()
        hash2 = envelope.compute_hash()
        hash3 = envelope.compute_hash()

        assert hash1 == hash2 == hash3

    def test_request_response_correlation(self):
        """Test request-response correlation."""
        request = create_request_envelope(
            user_id="user_123",
            session_id="session_abc",
        )

        response = create_response_envelope(
            request_id=request.request_id,
            user_id=request.user_id,
            session_id=request.session_id,
        )

        assert response.request_id == request.request_id
        assert response.user_id == request.user_id
        assert response.validate_hash() is True

    def test_envelope_serialization_deserialization(self):
        """Test envelope can be serialized and reconstructed."""
        original = create_request_envelope(
            user_id="user_123",
            roles=["operator"],
        )

        # Serialize
        data = original.to_dict()
        json_str = json.dumps(data)

        # Deserialize
        data2 = json.loads(json_str)

        # Reconstruct
        reconstructed = SecurityEnvelopeRequest(**data2)

        # Should have same hash
        assert original.deterministic_hash == reconstructed.deterministic_hash


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
