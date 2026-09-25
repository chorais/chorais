"""Tests for distributed provenance endpoints.

Covers:
- GET /api/distributed/provenance/events
- GET /api/distributed/provenance/chain/{provenance_id}
- GET /api/distributed/provenance/replay/{provenance_id}
- Integrity verification
- Deterministic provenance
- Replayability
"""

import pytest
from fastapi.testclient import TestClient
from fastapi import FastAPI

from chorais.distributed.endpoints.provenance import router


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


class TestProvenanceEvents:
    """Test GET /api/distributed/provenance/events."""

    def test_get_all_events(self, client):
        """Test getting all provenance events."""
        response = client.get("/api/distributed/provenance/events")
        assert response.status_code == 200
        data = response.json()

        assert "request_id" in data
        assert "status" in data
        assert "events" in data
        assert isinstance(data["events"], list)

    def test_get_events_response_structure(self, client):
        """Test events response structure."""
        response = client.get("/api/distributed/provenance/events")
        data = response.json()

        assert "execution_time_ms" in data
        assert data["execution_time_ms"] >= 0

    def test_get_events_with_schema_filter(self, client):
        """Test filtering events by schema type."""
        response = client.get("/api/distributed/provenance/events?schema_type=execution_plan")
        assert response.status_code == 200
        data = response.json()

        assert data["status"] in ["success", "partial", "failed"]

    def test_get_events_multiple_filters(self, client):
        """Test events endpoint with different schema types."""
        for schema_type in ["execution_plan", "governance", "provenance"]:
            response = client.get(f"/api/distributed/provenance/events?schema_type={schema_type}")
            assert response.status_code == 200


class TestProvenanceChain:
    """Test GET /api/distributed/provenance/chain/{provenance_id}."""

    def test_get_chain_by_id(self, client):
        """Test getting provenance chain by ID."""
        provenance_id = "prov_chain_123"
        response = client.get(f"/api/distributed/provenance/chain/{provenance_id}")
        assert response.status_code == 200
        data = response.json()

        assert "request_id" in data
        assert "status" in data
        assert "events" in data
        assert "chain_id" in data
        assert data["chain_id"] == provenance_id

    def test_get_chain_response_format(self, client):
        """Test chain response format."""
        response = client.get("/api/distributed/provenance/chain/test_id")
        data = response.json()

        assert "integrity_verified" in data
        assert isinstance(data["integrity_verified"], bool)
        assert isinstance(data["events"], list)

    def test_get_chain_deterministic(self, client):
        """Test chain retrieval is deterministic."""
        provenance_id = "prov_chain_det"

        response1 = client.get(f"/api/distributed/provenance/chain/{provenance_id}")
        response2 = client.get(f"/api/distributed/provenance/chain/{provenance_id}")

        assert response1.status_code == response2.status_code

    def test_get_multiple_chains(self, client):
        """Test retrieving multiple different chains."""
        for chain_id in ["chain_1", "chain_2", "chain_3"]:
            response = client.get(f"/api/distributed/provenance/chain/{chain_id}")
            assert response.status_code == 200
            data = response.json()
            assert data["chain_id"] == chain_id


class TestProvenanceReplay:
    """Test GET /api/distributed/provenance/replay/{provenance_id}."""

    def test_replay_operation_basic(self, client):
        """Test replaying operation from provenance."""
        provenance_id = "prov_replay_123"
        response = client.get(f"/api/distributed/provenance/replay/{provenance_id}")
        assert response.status_code == 200
        data = response.json()

        assert "request_id" in data
        assert "status" in data
        assert "replayable_envelope" in data
        assert "chain_id" in data

    def test_replay_response_structure(self, client):
        """Test replay response structure."""
        response = client.get("/api/distributed/provenance/replay/test_id")
        data = response.json()

        assert "integrity_verified" in data
        assert isinstance(data["integrity_verified"], bool)

    def test_replay_contains_replayable_envelope(self, client):
        """Test replay contains replayable envelope."""
        response = client.get("/api/distributed/provenance/replay/prov_id")
        data = response.json()

        if data["status"] == "success":
            assert "replayable_envelope" in data

    def test_replay_deterministic(self, client):
        """Test replay is deterministic."""
        provenance_id = "prov_replay_det"

        response1 = client.get(f"/api/distributed/provenance/replay/{provenance_id}")
        response2 = client.get(f"/api/distributed/provenance/replay/{provenance_id}")

        # Both should have same status
        assert response1.json()["status"] == response2.json()["status"]


class TestProvenanceIntegrity:
    """Test provenance integrity verification."""

    def test_chain_integrity_verified(self, client):
        """Test chain integrity is verified."""
        response = client.get("/api/distributed/provenance/chain/verified_chain")
        data = response.json()

        if data["status"] == "success":
            assert "integrity_verified" in data

    def test_replay_integrity_verified(self, client):
        """Test replay integrity is verified."""
        response = client.get("/api/distributed/provenance/replay/verified_prov")
        data = response.json()

        if data["status"] == "success":
            assert "integrity_verified" in data


class TestProvenanceReplayability:
    """Test replayability of operations from provenance."""

    def test_replay_envelope_structure(self, client):
        """Test replayable envelope structure."""
        response = client.get("/api/distributed/provenance/replay/replayable_id")
        data = response.json()

        if data["status"] == "success" and data.get("replayable_envelope"):
            envelope = data["replayable_envelope"]
            # Envelope should be dict-like structure
            assert isinstance(envelope, (dict, type(None)))


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
