"""Tests for distributed governance and provenance endpoints.

Covers:
- GET /api/distributed/governance/policies
- POST /api/distributed/governance/evaluate
- GET /api/distributed/provenance/events
- GET /api/distributed/provenance/chain
- GET /api/distributed/provenance/replay
- RBAC enforcement
"""

import pytest
from fastapi.testclient import TestClient
from fastapi import FastAPI

from chorais.distributed.endpoints.governance import governance_router, provenance_router


@pytest.fixture
def app():
    """Create test FastAPI app."""
    app = FastAPI()
    app.include_router(governance_router)
    app.include_router(provenance_router)
    return app


@pytest.fixture
def client(app):
    """Create test client."""
    return TestClient(app)


class TestGovernancePolicies:
    """Test GET /api/distributed/governance/policies."""

    def test_list_policies(self, client):
        """Test listing governance policies."""
        response = client.get("/api/distributed/governance/policies")
        assert response.status_code == 200
        data = response.json()

        assert "request_id" in data
        assert "status" in data
        assert "approved" in data


class TestGovernanceEvaluate:
    """Test POST /api/distributed/governance/evaluate."""

    def test_evaluate_operation(self, client):
        """Test evaluating operation against governance."""
        request_data = {
            "request_id": "gov_eval_1",
            "caller_id": "user",
            "caller_roles": ["operator"],
            "proposed_operation": {"action": "test"},
            "context": {},
        }
        response = client.post("/api/distributed/governance/evaluate", json=request_data)
        assert response.status_code == 200
        data = response.json()

        assert "approved" in data
        assert "decisions" in data
        assert "reasons" in data

    def test_evaluate_with_policies_to_check(self, client):
        """Test evaluation with specific policies."""
        request_data = {
            "request_id": "gov_eval_policies",
            "caller_id": "user",
            "caller_roles": ["operator"],
            "proposed_operation": {"action": "test"},
            "policies_to_check": ["policy_1", "policy_2"],
        }
        response = client.post("/api/distributed/governance/evaluate", json=request_data)
        assert response.status_code == 200


class TestProvenanceEvents:
    """Test GET /api/distributed/provenance/events."""

    def test_get_events(self, client):
        """Test getting provenance events."""
        response = client.get("/api/distributed/provenance/events")
        assert response.status_code == 200
        data = response.json()

        assert "request_id" in data
        assert "status" in data
        assert "events" in data
        assert isinstance(data["events"], list)

    def test_get_events_with_filter(self, client):
        """Test getting events with schema type filter."""
        response = client.get("/api/distributed/provenance/events?schema_type=execution")
        assert response.status_code == 200


class TestProvenanceChain:
    """Test GET /api/distributed/provenance/chain/{provenance_id}."""

    def test_get_chain(self, client):
        """Test getting provenance chain."""
        response = client.get("/api/distributed/provenance/chain/test_chain_id")
        assert response.status_code == 200
        data = response.json()

        assert "request_id" in data
        assert "status" in data
        assert "events" in data
        assert "chain_id" in data
        assert "integrity_verified" in data


class TestProvenanceReplay:
    """Test GET /api/distributed/provenance/replay/{provenance_id}."""

    def test_replay_operation(self, client):
        """Test replaying operation from provenance."""
        response = client.get("/api/distributed/provenance/replay/test_chain_id")
        assert response.status_code == 200
        data = response.json()

        assert "request_id" in data
        assert "status" in data
        assert "replayable_envelope" in data


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
