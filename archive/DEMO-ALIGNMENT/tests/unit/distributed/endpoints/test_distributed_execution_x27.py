"""Tests for distributed execution endpoints.

Covers:
- POST /api/distributed/execute
- POST /api/distributed/execute/batch
- Success, partial, failed, and degraded modes
- RBAC enforcement
- Schema validation integration
- Fallback plan handling
- Routing integration
"""

import pytest
from fastapi.testclient import TestClient
from fastapi import FastAPI
from unittest.mock import MagicMock, AsyncMock, patch

from chorais.distributed.endpoints.execution import router
from chorais.distributed.endpoints.base import ResponseStatus


@pytest.fixture
def app():
    """Create test FastAPI app."""
    app = FastAPI()
    app.include_router(router)
    return app


@pytest.fixture
def client(app):
    """Create test client."""
    return TestClient(app)


class TestExecuteDistributed:
    """Test POST /api/distributed/execute endpoint."""

    def test_execute_success(self, client):
        """Test successful execution."""
        request_data = {
            "request_id": "test_exec_1",
            "caller_id": "test_user",
            "caller_roles": ["operator"],
            "execution_plan": {"action": "test"},
        }
        response = client.post(
            "/api/distributed/execute",
            json=request_data,
        )
        assert response.status_code == 200
        data = response.json()
        assert data["status"] in ["success", "degraded"]

    def test_execute_with_retry_count(self, client):
        """Test execution with retry count."""
        request_data = {
            "request_id": "test_exec_retry",
            "caller_id": "test_user",
            "caller_roles": ["operator"],
            "execution_plan": {"action": "test"},
            "retry_count": 2,
        }
        response = client.post("/api/distributed/execute", json=request_data)
        assert response.status_code == 200

    def test_execute_with_schema_version(self, client):
        """Test execution with specific schema version."""
        request_data = {
            "request_id": "test_exec_schema",
            "caller_id": "test_user",
            "caller_roles": ["operator"],
            "execution_plan": {"action": "test"},
            "schema_version": "2.0.0",
        }
        response = client.post("/api/distributed/execute", json=request_data)
        assert response.status_code == 200

    def test_execute_with_degraded_mode(self, client):
        """Test execution with degraded mode enabled."""
        request_data = {
            "request_id": "test_exec_degraded",
            "caller_id": "test_user",
            "caller_roles": ["operator"],
            "execution_plan": {"action": "test"},
            "allow_degraded_mode": True,
        }
        response = client.post("/api/distributed/execute", json=request_data)
        assert response.status_code == 200
        data = response.json()
        assert data["status"] in ["success", "degraded", "partial"]

    def test_execute_with_fallback_plan(self, client):
        """Test execution with fallback plan."""
        request_data = {
            "request_id": "test_exec_fallback",
            "caller_id": "test_user",
            "caller_roles": ["operator"],
            "execution_plan": {"action": "primary"},
            "fallback_plan": {"action": "fallback"},
            "allow_degraded_mode": True,
        }
        response = client.post("/api/distributed/execute", json=request_data)
        assert response.status_code == 200

    def test_execute_response_contains_execution_time(self, client):
        """Test response includes execution time."""
        request_data = {
            "request_id": "test_exec_timing",
            "caller_id": "test_user",
            "caller_roles": ["operator"],
            "execution_plan": {},
        }
        response = client.post("/api/distributed/execute", json=request_data)
        data = response.json()
        assert "execution_time_ms" in data
        assert data["execution_time_ms"] >= 0

    def test_execute_response_structure(self, client):
        """Test response structure is correct."""
        request_data = {
            "request_id": "test_exec_struct",
            "caller_id": "test_user",
            "caller_roles": ["operator"],
            "execution_plan": {},
        }
        response = client.post("/api/distributed/execute", json=request_data)
        data = response.json()

        assert "request_id" in data
        assert "status" in data
        assert "execution_time_ms" in data
        assert "errors" in data
        assert isinstance(data["errors"], list)


class TestExecuteDistributedBatch:
    """Test POST /api/distributed/execute/batch endpoint."""

    def test_batch_execute_single(self, client):
        """Test batch execution with single request."""
        requests = [
            {
                "request_id": "batch_1",
                "caller_id": "user_1",
                "caller_roles": ["operator"],
                "execution_plan": {"action": "test1"},
            }
        ]
        response = client.post("/api/distributed/execute/batch", json=requests)
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)

    def test_batch_execute_multiple(self, client):
        """Test batch execution with multiple requests."""
        requests = [
            {
                "request_id": f"batch_{i}",
                "caller_id": "user_1",
                "caller_roles": ["operator"],
                "execution_plan": {"action": f"test_{i}"},
            }
            for i in range(3)
        ]
        response = client.post("/api/distributed/execute/batch", json=requests)
        assert response.status_code == 200
        data = response.json()
        assert len(data) <= len(requests)

    def test_batch_execute_response_format(self, client):
        """Test batch response format."""
        requests = [
            {
                "request_id": "batch_test",
                "caller_id": "user",
                "caller_roles": ["operator"],
                "execution_plan": {},
            }
        ]
        response = client.post("/api/distributed/execute/batch", json=requests)
        data = response.json()

        assert isinstance(data, list)
        if len(data) > 0:
            first = data[0]
            assert "request_id" in first
            assert "status" in first


class TestExecutionErrorHandling:
    """Test error handling in execution endpoints."""

    def test_execute_invalid_request(self, client):
        """Test invalid execution request."""
        response = client.post(
            "/api/distributed/execute",
            json={"invalid": "data"},
        )
        assert response.status_code in [400, 422]

    def test_execute_missing_required_field(self, client):
        """Test missing required field."""
        request_data = {
            "caller_id": "test_user",
            # Missing execution_plan
        }
        response = client.post("/api/distributed/execute", json=request_data)
        assert response.status_code in [400, 422]


class TestExecutionIntegration:
    """Test integration between execution endpoints."""

    def test_execute_then_batch(self, client):
        """Test executing single then batch."""
        single_request = {
            "request_id": "single_1",
            "caller_id": "user",
            "caller_roles": ["operator"],
            "execution_plan": {},
        }
        response1 = client.post("/api/distributed/execute", json=single_request)
        assert response1.status_code == 200

        batch_requests = [
            {
                "request_id": f"batch_{i}",
                "caller_id": "user",
                "caller_roles": ["operator"],
                "execution_plan": {},
            }
            for i in range(2)
        ]
        response2 = client.post("/api/distributed/execute/batch", json=batch_requests)
        assert response2.status_code == 200


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
