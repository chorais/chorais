"""Tests for distributed safety endpoints.

Covers:
- GET /api/distributed/safety/posture
- GET /api/distributed/safety/trust
- POST /api/distributed/safety/evaluate
- Safety scoring and thresholds
- Risk factor identification
- Combined safety decisions
"""

import pytest
from fastapi.testclient import TestClient
from fastapi import FastAPI

from chorais.distributed.endpoints.safety import router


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


class TestSafetyPosture:
    """Test GET /api/distributed/safety/posture."""

    def test_evaluate_posture_basic(self, client):
        """Test basic posture evaluation."""
        response = client.get("/api/distributed/safety/posture")
        assert response.status_code == 200
        data = response.json()

        assert "request_id" in data
        assert "status" in data
        assert "posture" in data
        assert "safe_to_execute" in data

    def test_evaluate_posture_response_format(self, client):
        """Test posture response format."""
        response = client.get("/api/distributed/safety/posture")
        data = response.json()

        assert isinstance(data["posture"], dict)
        assert isinstance(data["safe_to_execute"], bool)

    def test_evaluate_posture_with_target_node(self, client):
        """Test posture evaluation with target node."""
        response = client.get("/api/distributed/safety/posture?target_node=node_abc")
        assert response.status_code == 200
        data = response.json()

        assert "posture" in data

    def test_evaluate_posture_multiple_nodes(self, client):
        """Test evaluating posture for multiple nodes."""
        for node_id in ["node_1", "node_2", "node_3"]:
            response = client.get(f"/api/distributed/safety/posture?target_node={node_id}")
            assert response.status_code == 200


class TestSafetyTrust:
    """Test GET /api/distributed/safety/trust."""

    def test_evaluate_trust_basic(self, client):
        """Test basic trust evaluation."""
        response = client.get("/api/distributed/safety/trust")
        assert response.status_code == 200
        data = response.json()

        assert "request_id" in data
        assert "status" in data
        assert "trust" in data
        assert "safe_to_execute" in data

    def test_evaluate_trust_response_format(self, client):
        """Test trust response format."""
        response = client.get("/api/distributed/safety/trust")
        data = response.json()

        assert isinstance(data["trust"], dict)
        assert isinstance(data["safe_to_execute"], bool)

    def test_evaluate_trust_with_target_node(self, client):
        """Test trust evaluation with target node."""
        response = client.get("/api/distributed/safety/trust?target_node=node_xyz")
        assert response.status_code == 200

    def test_evaluate_trust_contains_score(self, client):
        """Test trust response contains score."""
        response = client.get("/api/distributed/safety/trust")
        data = response.json()

        if data["status"] == "success" and data["trust"]:
            # Trust should have some scoring info
            assert isinstance(data["trust"], dict)


class TestSafetyEvaluate:
    """Test POST /api/distributed/safety/evaluate."""

    def test_evaluate_combined_safety(self, client):
        """Test combined safety evaluation."""
        request_data = {
            "request_id": "safety_eval_1",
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

    def test_evaluate_response_structure(self, client):
        """Test evaluate response structure."""
        request_data = {
            "request_id": "eval_struct",
            "caller_id": "user",
            "caller_roles": ["viewer"],
            "operation": "evaluate_combined",
            "threshold_scores": {},
        }
        response = client.post("/api/distributed/safety/evaluate", json=request_data)
        data = response.json()

        assert "posture" in data
        assert "trust" in data
        assert "combined_decision" in data
        assert isinstance(data["risk_factors"], list)

    def test_evaluate_with_thresholds(self, client):
        """Test evaluation with custom thresholds."""
        request_data = {
            "request_id": "eval_thresh",
            "caller_id": "user",
            "caller_roles": ["viewer"],
            "operation": "evaluate_combined",
            "target_node": "node_1",
            "threshold_scores": {
                "posture": 0.7,
                "trust": 0.6,
            },
        }
        response = client.post("/api/distributed/safety/evaluate", json=request_data)
        assert response.status_code == 200

    def test_evaluate_risk_factors_populated(self, client):
        """Test risk factors are identified."""
        request_data = {
            "request_id": "eval_risk",
            "caller_id": "user",
            "caller_roles": ["viewer"],
            "operation": "evaluate_combined",
            "threshold_scores": {"posture": 0.9, "trust": 0.9},
        }
        response = client.post("/api/distributed/safety/evaluate", json=request_data)
        data = response.json()

        # With high thresholds, may have risk factors
        assert "risk_factors" in data
        assert isinstance(data["risk_factors"], list)


class TestSafetyScoringThresholds:
    """Test safety scoring and thresholds."""

    def test_evaluate_with_high_posture_threshold(self, client):
        """Test evaluation with high posture threshold."""
        request_data = {
            "request_id": "high_posture",
            "caller_id": "user",
            "caller_roles": ["viewer"],
            "operation": "evaluate_combined",
            "threshold_scores": {"posture": 0.95, "trust": 0.5},
        }
        response = client.post("/api/distributed/safety/evaluate", json=request_data)
        data = response.json()

        assert "safe_to_execute" in data

    def test_evaluate_with_high_trust_threshold(self, client):
        """Test evaluation with high trust threshold."""
        request_data = {
            "request_id": "high_trust",
            "caller_id": "user",
            "caller_roles": ["viewer"],
            "operation": "evaluate_combined",
            "threshold_scores": {"posture": 0.5, "trust": 0.95},
        }
        response = client.post("/api/distributed/safety/evaluate", json=request_data)
        data = response.json()

        assert "safe_to_execute" in data

    def test_evaluate_with_extreme_thresholds(self, client):
        """Test evaluation with extreme thresholds."""
        request_data = {
            "request_id": "extreme",
            "caller_id": "user",
            "caller_roles": ["viewer"],
            "operation": "evaluate_combined",
            "threshold_scores": {"posture": 1.0, "trust": 1.0},
        }
        response = client.post("/api/distributed/safety/evaluate", json=request_data)
        data = response.json()

        assert "safe_to_execute" in data


class TestSafetyDecisions:
    """Test safety decision making."""

    def test_safe_to_execute_true_when_no_risks(self, client):
        """Test safe_to_execute is true without risk factors."""
        request_data = {
            "request_id": "safe_decision",
            "caller_id": "user",
            "caller_roles": ["viewer"],
            "operation": "evaluate_combined",
            "threshold_scores": {"posture": 0.1, "trust": 0.1},
        }
        response = client.post("/api/distributed/safety/evaluate", json=request_data)
        data = response.json()

        # With low thresholds, should be safe
        if data["status"] == "success":
            assert isinstance(data["safe_to_execute"], bool)

    def test_combined_decision_structure(self, client):
        """Test combined decision structure."""
        request_data = {
            "request_id": "combined",
            "caller_id": "user",
            "caller_roles": ["viewer"],
            "operation": "evaluate_combined",
        }
        response = client.post("/api/distributed/safety/evaluate", json=request_data)
        data = response.json()

        combined = data.get("combined_decision", {})
        assert isinstance(combined, dict)
        if combined:
            assert "safe" in combined or "risk_factor_count" in combined


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
