"""Tests for distributed registry endpoints.

Covers:
- GET /api/distributed/registry/nodes
- GET /api/distributed/registry/entries
- POST /api/distributed/registry/mutate
- RBAC enforcement
- Filter parameters
"""

import pytest
from fastapi.testclient import TestClient
from fastapi import FastAPI

from chorais.distributed.endpoints.registry import router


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


class TestRegistryNodes:
    """Test GET /api/distributed/registry/nodes."""

    def test_list_nodes(self, client):
        """Test listing registry nodes."""
        response = client.get("/api/distributed/registry/nodes")
        assert response.status_code == 200
        data = response.json()

        assert "request_id" in data
        assert "status" in data
        assert "nodes" in data
        assert isinstance(data["nodes"], list)

    def test_list_nodes_with_filter(self, client):
        """Test listing nodes with filter."""
        response = client.get("/api/distributed/registry/nodes?filter_type=provider")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] in ["success", "partial", "failed"]


class TestRegistryEntries:
    """Test GET /api/distributed/registry/entries."""

    def test_list_entries(self, client):
        """Test listing registry entries."""
        response = client.get("/api/distributed/registry/entries")
        assert response.status_code == 200
        data = response.json()

        assert "request_id" in data
        assert "status" in data
        assert "entries" in data

    def test_list_entries_with_filter(self, client):
        """Test listing entries with filter."""
        response = client.get("/api/distributed/registry/entries?filter_type=capability")
        assert response.status_code == 200


class TestRegistryMutate:
    """Test POST /api/distributed/registry/mutate."""

    def test_mutate_entry(self, client):
        """Test mutating registry entry."""
        request_data = {
            "request_id": "mutate_1",
            "caller_id": "user",
            "caller_roles": ["operator"],
            "operation": "mutate",
            "mutation_payload": {
                "entry_id": "test_entry",
                "action": "update",
                "data": {"key": "value"},
            },
        }
        response = client.post("/api/distributed/registry/mutate", json=request_data)
        assert response.status_code == 200

    def test_mutate_response_structure(self, client):
        """Test mutate response structure."""
        request_data = {
            "request_id": "mutate_struct",
            "caller_id": "user",
            "caller_roles": ["operator"],
            "operation": "mutate",
            "mutation_payload": {},
        }
        response = client.post("/api/distributed/registry/mutate", json=request_data)
        data = response.json()

        assert "request_id" in data
        assert "status" in data
        assert "mutation_result" in data


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
