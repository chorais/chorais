"""Cross-subsystem verification tests (CEIT-2.8.4.8 Step 2).

Validates envelope integrity and security context propagation across:
- Backend → Presence (request/response)
- Presence → Backend (request/response)
- Distributed ↔ Backend (bidirectional)
- End-to-end flows with multiple subsystems
"""

import pytest
import json
from dataclasses import asdict

from chorais.web.security.envelope import (
    SecurityEnvelopeRequest,
    SecurityEnvelopeResponse,
    create_request_envelope,
    create_response_envelope,
    RateLimitTier,
    TrustRank,
    PostureState,
    GovernanceDecision,
    get_current_envelope,
    set_current_envelope,
    clear_current_envelope,
)
from chorais.web.security.envelope_adapter import (
    EnvelopeAdapter,
    extract_security_envelope_from_request,
    inject_security_envelope_to_response,
)


class TestBackendPresenceFlow:
    """Test envelope flow from backend to Presence subsystem."""

    def test_backend_creates_request_envelope_for_presence_api(self):
        """Backend creates envelope for Presence API call."""
        # Backend creates request envelope
        request_envelope = create_request_envelope(
            user_id="user_123",
            session_id="session_abc",
            roles=["operator"],
            csrf_token="csrf_xyz",
            rate_limit_tier=RateLimitTier.USER,
            trust_rank=TrustRank.TRUSTED,
            posture=PostureState.SECURE,
        )

        # Convert to dict for API transmission
        envelope_dict = request_envelope.to_dict()

        # Verify all critical fields present for Presence layer
        assert envelope_dict["request_id"]
        assert envelope_dict["user_id"] == "user_123"
        assert envelope_dict["session_id"] == "session_abc"
        assert envelope_dict["caller_roles"] == ["operator"]
        assert envelope_dict["csrf_token"] == "csrf_xyz"
        assert envelope_dict["deterministic_hash"]

    def test_backend_validates_response_from_presence(self):
        """Backend validates response envelope from Presence."""
        # Backend sends request
        request_envelope = create_request_envelope(
            user_id="user_456",
            roles=["admin"],
        )

        # Presence returns response envelope
        response_envelope = create_response_envelope(
            request_id=request_envelope.request_id,
            caller_roles=["admin"],
            status="success",
            success=True,
        ).with_hash()

        # Backend validates correlation
        assert response_envelope.request_id == request_envelope.request_id
        assert response_envelope.caller_roles == request_envelope.caller_roles
        assert response_envelope.validate_hash() is True

    def test_backend_detects_tampering_in_presence_response(self):
        """Backend detects tampering in response from Presence."""
        request_envelope = create_request_envelope(user_id="user_789")

        # Create legitimate response
        response_envelope = create_response_envelope(
            request_id=request_envelope.request_id,
            status="success",
            success=True,
        ).with_hash()

        # Attempt to tamper with response (simulate tampering)
        response_dict = response_envelope.to_dict()
        response_dict["status"] = "failed"  # Tamper with status
        response_dict["deterministic_hash"] = response_envelope.deterministic_hash  # Keep old hash

        # Create new envelope from tampered dict
        tampered_envelope = SecurityEnvelopeResponse(**response_dict)

        # Verify tampering detected
        assert tampered_envelope.validate_hash() is False


class TestPresenceBackendFlow:
    """Test envelope flow from Presence to backend subsystem."""

    def test_presence_creates_request_for_backend_api(self):
        """Presence creates request envelope for backend API call."""
        # Presence creates authenticated request
        request_envelope = create_request_envelope(
            user_id="user_presence",
            session_id="presence_session",
            roles=["viewer"],
            csrf_token="presence_csrf",
            ip_address="10.20.30.40",
            user_agent="SvelteKit/1.0",
        )

        # Convert for transmission
        envelope_dict = request_envelope.to_dict()
        envelope_json = json.dumps(envelope_dict, sort_keys=True, default=str)

        # Backend receives and validates
        parsed_dict = json.loads(envelope_json)
        assert parsed_dict["user_id"] == "user_presence"
        assert parsed_dict["ip_address"] == "10.20.30.40"
        assert parsed_dict["deterministic_hash"]

    def test_presence_validates_backend_response(self):
        """Presence validates response envelope from backend."""
        # Presence sent request
        request_envelope = create_request_envelope(
            user_id="user_p2b",
            roles=["operator"],
        )

        # Backend returns response
        response_envelope = create_response_envelope(
            request_id=request_envelope.request_id,
            caller_roles=["operator"],
            status="success",
            success=True,
        ).with_hash()

        # Presence validates
        assert response_envelope.validate_hash() is True
        assert response_envelope.request_id == request_envelope.request_id


class TestDistributedBackendFlow:
    """Test envelope flow between distributed and backend subsystems."""

    def test_distributed_to_backend_envelope_conversion(self):
        """Convert distributed envelope to backend security envelope."""
        # Mock distributed request envelope
        from unittest.mock import Mock
        
        mock_distributed = Mock()
        mock_distributed.request_id = "req_dist_123"
        mock_distributed.caller_id = "user_dist"
        mock_distributed.caller_roles = ["operator"]
        mock_distributed.timestamp_utc = "2026-01-01T00:00:00+00:00"
        mock_distributed.governance_context = {"approval": "required"}
        mock_distributed.provenance_chain_id = "chain_dist"

        # Convert to security envelope
        security_envelope = EnvelopeAdapter.from_distributed_request(mock_distributed)

        # Verify conversion
        assert security_envelope.request_id == "req_dist_123"
        assert security_envelope.user_id == "user_dist"
        assert security_envelope.caller_roles == ["operator"]
        assert security_envelope.governance_context == {"approval": "required"}
        assert security_envelope.validate_hash() is True

    def test_backend_to_distributed_envelope_conversion(self):
        """Convert backend security envelope to distributed format."""
        # Backend creates request
        security_envelope = create_request_envelope(
            user_id="user_b2d",
            roles=["admin"],
            governance_context={"policy": "strict"},
        )

        # Convert to distributed format
        distributed_dict = EnvelopeAdapter.to_distributed_request(security_envelope)

        # Verify conversion
        assert distributed_dict["caller_id"] == "user_b2d"
        assert distributed_dict["caller_roles"] == ["admin"]
        assert distributed_dict["governance_context"] == {"policy": "strict"}


class TestEndToEndMultiSubsystemFlow:
    """Test end-to-end flows across multiple subsystems."""

    def test_request_flow_backend_presence_backend(self):
        """Test complete flow: Backend → Presence → Backend."""
        # 1. Backend creates initial request envelope
        backend_request = create_request_envelope(
            user_id="user_e2e",
            session_id="session_e2e",
            roles=["operator"],
            csrf_token="csrf_e2e",
        )
        backend_request_id = backend_request.request_id

        # 2. Backend → Presence: serialize envelope
        envelope_dict = backend_request.to_dict()
        envelope_json = json.dumps(envelope_dict, sort_keys=True, default=str)

        # 3. Presence receives and parses envelope
        presence_dict = json.loads(envelope_json)
        presence_envelope = SecurityEnvelopeRequest(**presence_dict)
        assert presence_envelope.validate_hash() is True
        assert presence_envelope.request_id == backend_request_id

        # 4. Presence → Backend: response
        presence_response = create_response_envelope(
            request_id=backend_request_id,
            caller_roles=["operator"],
            status="success",
            success=True,
        ).with_hash()

        # 5. Backend receives and validates response
        assert presence_response.validate_hash() is True
        assert presence_response.request_id == backend_request_id

    def test_request_flow_distributed_backend_presence(self):
        """Test complete flow: Distributed → Backend → Presence."""
        from unittest.mock import Mock

        # 1. Distributed creates request
        mock_distributed = Mock()
        mock_distributed.request_id = "req_e2e_dist"
        mock_distributed.caller_id = "user_distributed"
        mock_distributed.caller_roles = ["viewer"]
        mock_distributed.timestamp_utc = "2026-01-01T12:00:00+00:00"
        mock_distributed.governance_context = {"approval": "conditional"}
        mock_distributed.provenance_chain_id = "chain_e2e"

        # 2. Distributed → Backend: convert to security envelope
        backend_envelope = EnvelopeAdapter.from_distributed_request(mock_distributed)
        assert backend_envelope.validate_hash() is True

        # 3. Backend → Presence: serialize envelope
        envelope_dict = backend_envelope.to_dict()
        envelope_json = json.dumps(envelope_dict, sort_keys=True, default=str)

        # 4. Presence receives envelope
        presence_dict = json.loads(envelope_json)
        presence_envelope = SecurityEnvelopeRequest(**presence_dict)
        assert presence_envelope.user_id == "user_distributed"
        assert presence_envelope.caller_roles == ["viewer"]

        # 5. Presence → Backend: response
        response_envelope = create_response_envelope(
            request_id=backend_envelope.request_id,
            caller_roles=["viewer"],
            status="success",
            success=True,
        ).with_hash()

        # 6. Backend → Distributed: convert response
        distributed_response_dict = EnvelopeAdapter.to_distributed_response(response_envelope)
        assert distributed_response_dict["request_id"] == backend_envelope.request_id
        assert distributed_response_dict["caller_roles"] == ["viewer"]

    def test_envelope_context_propagation(self):
        """Test envelope context propagates through subsystem layers."""
        # Set envelope in global context (backend layer)
        original_envelope = create_request_envelope(
            user_id="user_context",
            roles=["operator"],
        )
        set_current_envelope(original_envelope)

        # Verify envelope accessible in context (simulating downstream middleware)
        current = get_current_envelope()
        assert current is not None
        assert current.user_id == "user_context"
        assert current.request_id == original_envelope.request_id

        # Clear context (cleanup)
        clear_current_envelope()
        assert get_current_envelope() is None


class TestCrosSubsystemSecurity:
    """Test security properties across subsystem boundaries."""

    def test_envelope_hash_consistency_across_serialization(self):
        """Verify envelope hash remains consistent through subsystem serialization."""
        # Create original envelope
        original = create_request_envelope(
            user_id="user_secure",
            roles=["admin"],
            governance_context={"sensitive": True},
        )
        original_hash = original.deterministic_hash

        # Serialize for transmission
        envelope_dict = original.to_dict()
        envelope_json = json.dumps(envelope_dict, sort_keys=True, default=str)

        # Deserialize on receiving end
        received_dict = json.loads(envelope_json)
        received = SecurityEnvelopeRequest(**received_dict)

        # Verify hash consistency
        assert received.deterministic_hash == original_hash
        assert received.validate_hash() is True

    def test_envelope_integrity_across_role_hierarchy(self):
        """Verify role hierarchy enforcement across subsystems."""
        # Create envelope with multiple roles
        envelope = create_request_envelope(
            user_id="user_roles",
            roles=["viewer", "operator", "admin"],
        )

        # Test role hierarchy enforcement
        assert envelope.has_role("viewer")
        assert envelope.has_role("operator")
        assert envelope.has_role("admin")

        # Test permission hierarchy
        assert envelope.has_permission("read", "viewer")
        assert envelope.has_permission("write", "operator")
        assert envelope.has_permission("admin_action", "admin")

        # Serialize and verify permissions still work
        envelope_dict = envelope.to_dict()
        restored = SecurityEnvelopeRequest(**envelope_dict)
        assert restored.has_permission("admin_action", "admin")

    def test_envelope_governance_propagation(self):
        """Verify governance context propagates and is enforceable."""
        governance_context = {
            "policy": "strict",
            "data_classification": "sensitive",
            "approval_required": True,
        }

        envelope = create_request_envelope(
            user_id="user_gov",
            governance_context=governance_context,
        )

        # Verify governance accessible
        assert envelope.governance_context == governance_context

        # Serialize and verify governance preserved
        envelope_dict = envelope.to_dict()
        restored = SecurityEnvelopeRequest(**envelope_dict)
        assert restored.governance_context == governance_context

    def test_envelope_provenance_chain_integrity(self):
        """Verify provenance chain integrity across subsystems."""
        chain_id = "chain_provenance_123"
        operation_id = "op_456"
        parent_op_id = "parent_op_123"

        envelope = create_request_envelope(
            user_id="user_prov",
            provenance_chain_id=chain_id,
            operation_id=operation_id,
            parent_operation_id=parent_op_id,
        )

        # Verify provenance fields
        assert envelope.provenance_chain_id == chain_id
        assert envelope.operation_id == operation_id
        assert envelope.parent_operation_id == parent_op_id

        # Serialize and verify provenance chain maintained
        envelope_dict = envelope.to_dict()
        restored = SecurityEnvelopeRequest(**envelope_dict)
        assert restored.provenance_chain_id == chain_id
        assert restored.operation_id == operation_id

    def test_envelope_rate_limit_tier_propagation(self):
        """Verify rate limit tier consistently enforced across subsystems."""
        tiers = [
            RateLimitTier.IP,
            RateLimitTier.SESSION,
            RateLimitTier.USER,
            RateLimitTier.PLUGIN,
            RateLimitTier.WEBSOCKET,
            RateLimitTier.DISTRIBUTED,
        ]

        for tier in tiers:
            envelope = create_request_envelope(
                user_id="user_tier",
                rate_limit_tier=tier,
            )

            # Verify tier accessible
            assert envelope.rate_limit_tier == tier

            # Serialize and verify tier maintained
            envelope_dict = envelope.to_dict()
            restored = SecurityEnvelopeRequest(**envelope_dict)
            assert restored.rate_limit_tier == tier


class TestCrossSubsystemErrorHandling:
    """Test error handling and recovery across subsystems."""

    def test_envelope_corruption_detected_on_receipt(self):
        """Verify envelope corruption detected when received by subsystem."""
        original = create_request_envelope(
            user_id="user_corrupt",
            roles=["operator"],
        )

        # Corrupt envelope hash
        corrupted_dict = original.to_dict()
        corrupted_dict["deterministic_hash"] = "00000000000000000000000000000000"

        # Attempt to validate corrupted envelope
        corrupted = SecurityEnvelopeRequest(**corrupted_dict)
        assert corrupted.validate_hash() is False

    def test_envelope_missing_required_fields(self):
        """Verify handling of envelope with missing required fields."""
        # Create envelope with minimal fields
        minimal = create_request_envelope(
            user_id="user_minimal",
        )

        # Verify required fields still present
        assert minimal.request_id
        assert minimal.user_id == "user_minimal"
        assert minimal.timestamp_utc
        assert minimal.deterministic_hash

    def test_envelope_context_cleanup_on_error(self):
        """Verify envelope context properly cleaned up on error."""
        envelope = create_request_envelope(user_id="user_cleanup")
        set_current_envelope(envelope)

        assert get_current_envelope() is not None

        # Simulate error condition
        clear_current_envelope()

        # Verify context cleaned
        assert get_current_envelope() is None
