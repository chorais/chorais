"""Tests for distributed endpoints base types and envelopes.

Covers:
- DistributedError creation and serialization
- DistributedRequestEnvelope structure and hashing
- DistributedResponseEnvelope status and results
- Response envelope factory functions
"""

import pytest
import json
from datetime import datetime

from chorais.distributed.endpoints.base import (
    DistributedError,
    DistributedRequestEnvelope,
    DistributedResponseEnvelope,
    OperationType,
    ResponseStatus,
    create_success_response,
    create_partial_response,
    create_error_response,
    create_degraded_response,
)


class TestDistributedError:
    """Test DistributedError creation and serialization."""

    def test_create_error_minimal(self):
        """Test creating error with minimal fields."""
        error = DistributedError(
            code="RBAC_DENIED",
            message="Access denied",
        )
        assert error.code == "RBAC_DENIED"
        assert error.message == "Access denied"
        assert error.details == {}
        assert error.schema_errors == []

    def test_create_error_with_details(self):
        """Test creating error with details."""
        details = {"required_role": "operator", "provided_role": "viewer"}
        error = DistributedError(
            code="RBAC_DENIED",
            message="Insufficient permissions",
            details=details,
        )
        assert error.details == details

    def test_error_to_dict(self):
        """Test error serialization to dict."""
        error = DistributedError(
            code="SCHEMA_INVALID",
            message="Schema validation failed",
            schema_errors=["missing_field: id", "type_error: expected str"],
        )
        error_dict = error.to_dict()

        assert error_dict["code"] == "SCHEMA_INVALID"
        assert error_dict["message"] == "Schema validation failed"
        assert error_dict["schema_errors"] == ["missing_field: id", "type_error: expected str"]

    def test_error_to_json(self):
        """Test error serialization to JSON."""
        error = DistributedError(
            code="GOVERNANCE_DENIED",
            message="Policy violation",
            governance_reason="Insufficient approval level",
        )
        error_json = error.to_json()

        decoded = json.loads(error_json)
        assert decoded["code"] == "GOVERNANCE_DENIED"
        assert decoded["governance_reason"] == "Insufficient approval level"

    def test_error_integrity_hash_determinism(self):
        """Test that same error produces same hash."""
        error1 = DistributedError(
            code="TEST_ERROR",
            message="Test message",
            details={"key": "value"},
        )
        error2 = DistributedError(
            code="TEST_ERROR",
            message="Test message",
            details={"key": "value"},
        )

        assert error1.integrity_hash() == error2.integrity_hash()

    def test_error_frozen(self):
        """Test that error is frozen (immutable)."""
        error = DistributedError(
            code="IMMUTABLE",
            message="Cannot change",
        )

        with pytest.raises(AttributeError):
            error.code = "MODIFIED"


class TestDistributedRequestEnvelope:
    """Test DistributedRequestEnvelope creation and methods."""

    def test_create_envelope_minimal(self):
        """Test creating envelope with minimal fields."""
        envelope = DistributedRequestEnvelope()

        assert envelope.request_id is not None
        assert envelope.caller_id == ""
        assert envelope.caller_roles == []
        assert envelope.operation_type == OperationType.EXECUTION

    def test_create_envelope_with_roles(self):
        """Test creating envelope with caller roles."""
        envelope = DistributedRequestEnvelope(
            caller_id="user123",
            caller_roles=["operator", "viewer"],
            operation_type=OperationType.REGISTRY,
        )

        assert envelope.caller_id == "user123"
        assert envelope.caller_roles == ["operator", "viewer"]
        assert envelope.operation_type == OperationType.REGISTRY

    def test_envelope_to_dict(self):
        """Test envelope serialization to dict."""
        envelope = DistributedRequestEnvelope(
            request_id="req_001",
            caller_id="user1",
            caller_roles=["viewer"],
            operation_type=OperationType.EXECUTION,
        )

        env_dict = envelope.to_dict()
        assert env_dict["request_id"] == "req_001"
        assert env_dict["caller_id"] == "user1"
        assert env_dict["operation_type"] == "execution"

    def test_envelope_to_json(self):
        """Test envelope serialization to JSON."""
        envelope = DistributedRequestEnvelope(
            request_id="req_123",
            caller_id="admin",
        )

        env_json = envelope.to_json()
        decoded = json.loads(env_json)

        assert decoded["request_id"] == "req_123"
        assert decoded["caller_id"] == "admin"

    def test_envelope_integrity_hash_determinism(self):
        """Test that same envelope produces same hash."""
        envelope1 = DistributedRequestEnvelope(
            request_id="fixed_id",
            caller_id="user1",
            timestamp_utc="2026-01-01T00:00:00Z",
        )
        envelope2 = DistributedRequestEnvelope(
            request_id="fixed_id",
            caller_id="user1",
            timestamp_utc="2026-01-01T00:00:00Z",
        )

        assert envelope1.integrity_hash() == envelope2.integrity_hash()

    def test_envelope_get_routing_context(self):
        """Test extracting routing context from envelope."""
        envelope = DistributedRequestEnvelope(
            target_nodes=["node1", "node2"],
            operation_type=OperationType.EXECUTION,
            retry_count=2,
            allow_degraded_mode=True,
        )

        context = envelope.get_routing_context()
        assert context["target_nodes"] == ["node1", "node2"]
        assert context["retry_count"] == 2
        assert context["allow_degraded_mode"] is True

    def test_envelope_get_governance_context(self):
        """Test extracting governance context from envelope."""
        envelope = DistributedRequestEnvelope(
            caller_id="user1",
            caller_roles=["operator"],
            operation_type=OperationType.GOVERNANCE,
            governance_context={"policy": "payment_approval"},
        )

        context = envelope.get_governance_context()
        assert context["caller_id"] == "user1"
        assert context["caller_roles"] == ["operator"]
        assert context["policy"] == "payment_approval"

    def test_envelope_frozen(self):
        """Test that envelope is frozen (immutable)."""
        envelope = DistributedRequestEnvelope()

        with pytest.raises(AttributeError):
            envelope.caller_id = "modified"


class TestDistributedResponseEnvelope:
    """Test DistributedResponseEnvelope creation and methods."""

    def test_create_response_success(self):
        """Test creating success response envelope."""
        response = DistributedResponseEnvelope(
            request_id="req_001",
            status=ResponseStatus.SUCCESS,
            results={"status": "completed"},
        )

        assert response.request_id == "req_001"
        assert response.status == ResponseStatus.SUCCESS
        assert response.results == {"status": "completed"}

    def test_create_response_with_errors(self):
        """Test creating response with errors."""
        error = DistributedError(
            code="EXECUTION_FAILED",
            message="Execution timeout",
        )
        response = DistributedResponseEnvelope(
            request_id="req_002",
            status=ResponseStatus.FAILED,
            errors=[error],
        )

        assert response.status == ResponseStatus.FAILED
        assert len(response.errors) == 1

    def test_response_is_success(self):
        """Test is_success method."""
        success = DistributedResponseEnvelope(
            status=ResponseStatus.SUCCESS,
        )
        failed = DistributedResponseEnvelope(
            status=ResponseStatus.FAILED,
        )

        assert success.is_success() is True
        assert failed.is_success() is False

    def test_response_is_partial(self):
        """Test is_partial method."""
        partial = DistributedResponseEnvelope(
            status=ResponseStatus.PARTIAL,
        )

        assert partial.is_partial() is True

    def test_response_is_failed(self):
        """Test is_failed method."""
        failed = DistributedResponseEnvelope(
            status=ResponseStatus.FAILED,
        )

        assert failed.is_failed() is True

    def test_response_error_count(self):
        """Test error_count method."""
        errors = [
            DistributedError(code="E1", message="Error 1"),
            DistributedError(code="E2", message="Error 2"),
        ]
        response = DistributedResponseEnvelope(
            errors=errors,
        )

        assert response.error_count() == 2

    def test_response_get_critical_errors(self):
        """Test get_critical_errors method."""
        errors = [
            DistributedError(code="RBAC_DENIED", message="Access denied"),
            DistributedError(code="GOVERNANCE_DENIED", message="Policy rejected"),
            DistributedError(code="SCHEMA_INVALID", message="Invalid schema"),
            DistributedError(code="OTHER_ERROR", message="Other error"),
        ]
        response = DistributedResponseEnvelope(
            errors=errors,
        )

        critical = response.get_critical_errors()
        assert len(critical) == 3
        assert all(e.code in {"RBAC_DENIED", "GOVERNANCE_DENIED", "SCHEMA_INVALID"} for e in critical)

    def test_response_to_dict(self):
        """Test response serialization to dict."""
        response = DistributedResponseEnvelope(
            request_id="req_001",
            status=ResponseStatus.SUCCESS,
            results={"output": "value"},
        )

        resp_dict = response.to_dict()
        assert resp_dict["request_id"] == "req_001"
        assert resp_dict["status"] == "success"

    def test_response_to_json(self):
        """Test response serialization to JSON."""
        response = DistributedResponseEnvelope(
            request_id="req_001",
            status=ResponseStatus.PARTIAL,
            execution_time_ms=150,
        )

        resp_json = response.to_json()
        decoded = json.loads(resp_json)

        assert decoded["request_id"] == "req_001"
        assert decoded["status"] == "partial"
        assert decoded["execution_time_ms"] == 150

    def test_response_integrity_hash_determinism(self):
        """Test that same response produces same hash."""
        response1 = DistributedResponseEnvelope(
            request_id="req_fixed",
            status=ResponseStatus.SUCCESS,
            timestamp_utc="2026-01-01T00:00:00Z",
        )
        response2 = DistributedResponseEnvelope(
            request_id="req_fixed",
            status=ResponseStatus.SUCCESS,
            timestamp_utc="2026-01-01T00:00:00Z",
        )

        assert response1.integrity_hash() == response2.integrity_hash()

    def test_response_frozen(self):
        """Test that response is frozen (immutable)."""
        response = DistributedResponseEnvelope()

        with pytest.raises(AttributeError):
            response.request_id = "modified"


class TestResponseFactoryFunctions:
    """Test response envelope factory functions."""

    def test_create_success_response(self):
        """Test creating success response via factory."""
        response = create_success_response(
            request_id="req_1",
            results={"count": 5},
        )

        assert response.status == ResponseStatus.SUCCESS
        assert response.results == {"count": 5}
        assert response.error_count() == 0

    def test_create_partial_response(self):
        """Test creating partial response via factory."""
        errors = [DistributedError(code="E1", message="Error 1")]
        response = create_partial_response(
            request_id="req_1",
            results={"partial": "data"},
            errors=errors,
        )

        assert response.status == ResponseStatus.PARTIAL
        assert len(response.errors) == 1

    def test_create_error_response(self):
        """Test creating error response via factory."""
        error = DistributedError(code="FAILED", message="Operation failed")
        response = create_error_response(
            request_id="req_1",
            error=error,
        )

        assert response.status == ResponseStatus.FAILED
        assert response.error_count() == 1

    def test_create_degraded_response(self):
        """Test creating degraded response via factory."""
        errors = [DistributedError(code="FALLBACK", message="Using fallback")]
        response = create_degraded_response(
            request_id="req_1",
            results={"fallback": "mode"},
            errors=errors,
        )

        assert response.status == ResponseStatus.DEGRADED


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
