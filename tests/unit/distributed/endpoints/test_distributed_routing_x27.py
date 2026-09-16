"""Tests for distributed routing and safety endpoints.

Covers:
- GET /api/distributed/routing/nodes
- POST /api/distributed/routing/plan
- GET /api/distributed/safety/posture
- GET /api/distributed/safety/trust
- POST /api/distributed/safety/evaluate
"""

import pytest
from fastapi.testclient import TestClient
from fastapi import FastAPI

from chorais.distributed.endpoints.routing import routing_router, safety_router


@pytest.fixture
def app():
    """Create test FastAPI app."""
    app = FastAPI()
    app.include_router(routing_router)
    app.include_router(safety_router)
    return app


@pytest.fixture
def client(app):
    """Create test client."""
    return TestClient(app)


class TestRoutingNodes:
    """Test GET /api/distributed/routing/nodes."""

    def test_list_nodes(self, client):
        """Test listing routing nodes."""
        response = client.get("/api/distributed/routing/nodes")
        assert response.status_code == 200
        data = response.json()

        assert "request_id" in data
        assert "status" in data
        assert "nodes" in data
        assert isinstance(data["nodes"], list)


class TestRoutingPlan:
    """Test POST /api/distributed/routing/plan."""

    def test_get_plan(self, client):
        """Test getting routing plan."""
        request_data = {
            "request_id": "plan_1",
            "caller_id": "user",
            "caller_roles": ["operator"],
            "operation": "get_plan",
            "source_partition": "part_a",
            "target_partition": "part_b",
        }
        response = client.post("/api/distributed/routing/plan", json=request_data)
        assert response.status_code == 200
        data = response.json()

        assert "request_id" in data
        assert "status" in data
        assert "plan" in data


class TestSafetyPosture:
    """Test GET /api/distributed/safety/posture."""

    def test_evaluate_posture(self, client):
        """Test evaluating safety posture."""
        response = client.get("/api/distributed/safety/posture")
        assert response.status_code == 200
        data = response.json()

        assert "request_id" in data
        assert "status" in data
        assert "posture" in data
        assert "safe_to_execute" in data

    def test_evaluate_posture_with_target(self, client):
        """Test posture evaluation for specific node."""
        response = client.get("/api/distributed/safety/posture?target_node=node_1")
        assert response.status_code == 200


class TestSafetyTrust:
    """Test GET /api/distributed/safety/trust."""

    def test_evaluate_trust(self, client):
        """Test evaluating trust-rank."""
        response = client.get("/api/distributed/safety/trust")
        assert response.status_code == 200
        data = response.json()

        assert "request_id" in data
        assert "status" in data
        assert "trust" in data


class TestSafetyEvaluate:
    """Test POST /api/distributed/safety/evaluate."""

    def test_evaluate_combined(self, client):
        """Test combined safety evaluation."""
        request_data = {
            "request_id": "safety_1",
            "caller_id": "user",
            "caller_roles": ["viewer"],
            "operation": "evaluate_combined",
            "target_node": "node_1",
            "operation_context": {},
            "threshold_scores": {"posture": 0.5, "trust": 0.5},
        }
        response = client.post("/api/distributed/safety/evaluate", json=request_data)
        assert response.status_code == 200
        data = response.json()

        assert "request_id" in data
        assert "status" in data
        assert "safe_to_execute" in data
        assert "risk_factors" in data


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
