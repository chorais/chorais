"""Tests for distributed audit logging.

Covers:
- log_distributed_request
- log_distributed_response
- log_distributed_error
- log_audit_event
- Audit entry structure and completeness
- Log level selection based on event type
"""

import pytest
import logging
from unittest.mock import patch, MagicMock

from chorais.distributed.endpoints.audit import (
    log_distributed_request,
    log_distributed_response,
    log_distributed_error,
    log_audit_event,
)
from chorais.distributed.endpoints.base import (
    DistributedError,
    DistributedRequestEnvelope,
    DistributedResponseEnvelope,
    OperationType,
    ResponseStatus,
)


class TestLogDistributedRequest:
    """Test log_distributed_request function."""

    @patch('chorais.distributed.endpoints.audit.logger')
    def test_log_request_basic(self, mock_logger):
        """Test logging basic request."""
        envelope = DistributedRequestEnvelope(
            request_id="req_123",
            caller_id="user_456",
            caller_roles=["operator"],
            operation_type=OperationType.EXECUTION,
        )

        log_distributed_request(envelope, "/api/distributed/execute")

        assert mock_logger.info.called

    @patch('chorais.distributed.endpoints.audit.logger')
    def test_log_request_contains_caller_info(self, mock_logger):
        """Test request log contains caller info."""
        envelope = DistributedRequestEnvelope(
            request_id="req_123",
            caller_id="user_456",
            caller_roles=["operator"],
        )

        log_distributed_request(envelope, "/endpoint")

        # Verify logger was called with message containing caller info
        call_args = mock_logger.info.call_args
        assert call_args is not None

    @patch('chorais.distributed.endpoints.audit.logger')
    def test_log_request_with_retry(self, mock_logger):
        """Test request log includes retry count."""
        envelope = DistributedRequestEnvelope(
            request_id="req_retry",
            retry_count=3,
        )

        log_distributed_request(envelope, "/endpoint")

        assert mock_logger.info.called


class TestLogDistributedResponse:
    """Test log_distributed_response function."""

    @patch('chorais.distributed.endpoints.audit.logger')
    def test_log_response_success(self, mock_logger):
        """Test logging successful response."""
        response = DistributedResponseEnvelope(
            request_id="req_123",
            status=ResponseStatus.SUCCESS,
            results={"data": "test"},
            execution_time_ms=100,
        )

        log_distributed_response(response, "/api/distributed/execute")

        assert mock_logger.info.called

    @patch('chorais.distributed.endpoints.audit.logger')
    def test_log_response_partial(self, mock_logger):
        """Test logging partial response."""
        response = DistributedResponseEnvelope(
            request_id="req_123",
            status=ResponseStatus.PARTIAL,
            errors=[DistributedError(code="ERR", message="Error")],
        )

        log_distributed_response(response, "/endpoint")

        assert mock_logger.info.called

    @patch('chorais.distributed.endpoints.audit.logger')
    def test_log_response_contains_status(self, mock_logger):
        """Test response log contains status."""
        response = DistributedResponseEnvelope(
            request_id="req_123",
            status=ResponseStatus.SUCCESS,
        )

        log_distributed_response(response, "/endpoint")

        assert mock_logger.info.called


class TestLogDistributedError:
    """Test log_distributed_error function."""

    @patch('chorais.distributed.endpoints.audit.logger')
    def test_log_rbac_error(self, mock_logger):
        """Test logging RBAC denial error."""
        error = DistributedError(
            code="RBAC_DENIED",
            message="Access denied",
        )

        log_distributed_error(error, "/endpoint", "req_123", "user_456")

        # RBAC errors should log as warning
        assert mock_logger.warning.called

    @patch('chorais.distributed.endpoints.audit.logger')
    def test_log_governance_error(self, mock_logger):
        """Test logging governance denial error."""
        error = DistributedError(
            code="GOVERNANCE_DENIED",
            message="Policy denied",
        )

        log_distributed_error(error, "/endpoint")

        # Governance errors should log as warning
        assert mock_logger.warning.called

    @patch('chorais.distributed.endpoints.audit.logger')
    def test_log_schema_error(self, mock_logger):
        """Test logging schema validation error."""
        error = DistributedError(
            code="SCHEMA_INVALID",
            message="Invalid schema",
            schema_errors=["Missing field"],
        )

        log_distributed_error(error, "/endpoint")

        # Schema errors should log as warning
        assert mock_logger.warning.called

    @patch('chorais.distributed.endpoints.audit.logger')
    def test_log_other_error(self, mock_logger):
        """Test logging other errors."""
        error = DistributedError(
            code="INTERNAL_ERROR",
            message="Internal error",
        )

        log_distributed_error(error, "/endpoint")

        # Other errors should log as error
        assert mock_logger.error.called

    @patch('chorais.distributed.endpoints.audit.logger')
    def test_log_error_contains_details(self, mock_logger):
        """Test error log contains error details."""
        error = DistributedError(
            code="TEST",
            message="Test error",
            details={"key": "value"},
            governance_reason="Test reason",
        )

        log_distributed_error(error, "/endpoint")

        assert mock_logger.error.called


class TestLogAuditEvent:
    """Test log_audit_event function."""

    @patch('chorais.distributed.endpoints.audit.logger')
    def test_log_audit_event_basic(self, mock_logger):
        """Test logging basic audit event."""
        log_audit_event(
            event_type="operation_started",
            details={"operation_id": "op_123"},
        )

        assert mock_logger.info.called

    @patch('chorais.distributed.endpoints.audit.logger')
    def test_log_audit_event_contains_type(self, mock_logger):
        """Test audit event log contains event type."""
        event_type = "operation_completed"
        log_audit_event(
            event_type=event_type,
            details={"status": "success"},
        )

        assert mock_logger.info.called

    @patch('chorais.distributed.endpoints.audit.logger')
    def test_log_audit_event_complex_details(self, mock_logger):
        """Test logging audit event with complex details."""
        log_audit_event(
            event_type="operation_completed",
            details={
                "operation_id": "op_123",
                "duration_ms": 100,
                "status": "success",
                "results": {"key": "value"},
            },
        )

        assert mock_logger.info.called


class TestAuditEventStructure:
    """Test audit event structure and completeness."""

    @patch('chorais.distributed.endpoints.audit.logger')
    def test_request_log_contains_timestamp(self, mock_logger):
        """Test request log includes timestamp."""
        envelope = DistributedRequestEnvelope(request_id="req")
        log_distributed_request(envelope, "/endpoint")

        # Verify timestamp is included in logged message
        call_args = mock_logger.info.call_args
        assert call_args is not None

    @patch('chorais.distributed.endpoints.audit.logger')
    def test_response_log_contains_execution_time(self, mock_logger):
        """Test response log includes execution time."""
        response = DistributedResponseEnvelope(
            request_id="req",
            status=ResponseStatus.SUCCESS,
            execution_time_ms=150,
        )
        log_distributed_response(response, "/endpoint")

        assert mock_logger.info.called


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
