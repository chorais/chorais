"""
Tests for Chaos Endpoints — CEIT-2.8.5.4
"""

import pytest
from unittest.mock import Mock, MagicMock
from chorais.chaos.chaos_endpoints import router
from chorais.chaos.chaos_adapter import reset_chaos_store


class TestChaosEndpoints:
    """Test chaos REST API endpoints."""
    
    def setup_method(self):
        """Reset store before each test."""
        reset_chaos_store()
    
    def test_create_node_scenario_endpoint(self):
        """Test creating node chaos scenario via endpoint."""
        from starlette.testclient import TestClient
        from fastapi import FastAPI
        
        app = FastAPI()
        app.include_router(router)
        client = TestClient(app)
        
        response = client.post(
            "/api/mesh/chaos/scenarios/node",
            json={
                "name": "node_failure_test",
                "description": "Test node failure",
                "chaos_type": "failure",
                "affected_nodes": ["node_0", "node_1"],
                "duration_seconds": 60,
                "failure_rate_percent": 100,
            },
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["name"] == "node_failure_test"
        assert "scenario_id" in data
    
    def test_create_routing_scenario_endpoint(self):
        """Test creating routing chaos scenario via endpoint."""
        from starlette.testclient import TestClient
        from fastapi import FastAPI
        
        app = FastAPI()
        app.include_router(router)
        client = TestClient(app)
        
        response = client.post(
            "/api/mesh/chaos/scenarios/routing",
            json={
                "name": "routing_test",
                "description": "Test routing disruption",
                "chaos_type": "edge_removal",
                "affected_edges": [["node_0", "node_1"]],
                "corruption_rate_percent": 75,
                "duration_seconds": 120,
            },
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["name"] == "routing_test"
    
    def test_create_certification_scenario_endpoint(self):
        """Test creating certification chaos scenario via endpoint."""
        from starlette.testclient import TestClient
        from fastapi import FastAPI
        
        app = FastAPI()
        app.include_router(router)
        client = TestClient(app)
        
        response = client.post(
            "/api/mesh/chaos/scenarios/certification",
            json={
                "name": "cert_test",
                "description": "Test certificate revocation",
                "chaos_type": "revocation_storm",
                "affected_nodes": ["node_0"],
                "revocation_rate_percent": 100,
                "duration_seconds": 60,
            },
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["name"] == "cert_test"
    
    def test_list_scenarios_endpoint(self):
        """Test listing scenarios endpoint."""
        from starlette.testclient import TestClient
        from fastapi import FastAPI
        from chorais.chaos.chaos_adapter import create_node_chaos_scenario, add_chaos_scenario
        
        app = FastAPI()
        app.include_router(router)
        client = TestClient(app)
        
        scenario = create_node_chaos_scenario(
            name="test", chaos_type="failure", affected_nodes=["node_0"]
        )
        add_chaos_scenario(scenario)
        
        response = client.get("/api/mesh/chaos/scenarios")
        
        assert response.status_code == 200
        data = response.json()
        assert "scenarios" in data
        assert len(data["scenarios"]) >= 1
    
    def test_get_scenario_details_endpoint(self):
        """Test getting scenario details endpoint."""
        from starlette.testclient import TestClient
        from fastapi import FastAPI
        from chorais.chaos.chaos_adapter import create_node_chaos_scenario, add_chaos_scenario
        
        app = FastAPI()
        app.include_router(router)
        client = TestClient(app)
        
        scenario = create_node_chaos_scenario(
            name="test", chaos_type="failure", affected_nodes=["node_0"],
            description="Test scenario"
        )
        add_chaos_scenario(scenario)
        
        response = client.get(f"/api/mesh/chaos/scenarios/{scenario.scenario_id}")
        
        assert response.status_code == 200
        data = response.json()
        assert data["name"] == "test"
        assert data["description"] == "Test scenario"
    
    def test_list_results_endpoint(self):
        """Test listing results endpoint."""
        from starlette.testclient import TestClient
        from fastapi import FastAPI
        from chorais.chaos.chaos_adapter import create_node_chaos_scenario, add_chaos_result
        from chorais.chaos.chaos_models import ChaosTestResult
        
        app = FastAPI()
        app.include_router(router)
        client = TestClient(app)
        
        result = ChaosTestResult(
            scenario_id="test-123",
            name="Test result",
            duration_seconds=60.0,
            total_events=100,
            successful_events=95,
            failed_events=5,
        )
        add_chaos_result(result)
        
        response = client.get("/api/mesh/chaos/results")
        
        assert response.status_code == 200
        data = response.json()
        assert "results" in data
    
    def test_get_result_details_endpoint(self):
        """Test getting result details endpoint."""
        from starlette.testclient import TestClient
        from fastapi import FastAPI
        from chorais.chaos.chaos_adapter import add_chaos_result
        from chorais.chaos.chaos_models import ChaosTestResult
        
        app = FastAPI()
        app.include_router(router)
        client = TestClient(app)
        
        result = ChaosTestResult(
            scenario_id="test-456",
            name="Test result",
            duration_seconds=60.0,
            total_events=100,
            successful_events=90,
            failed_events=10,
            nodes_affected=5,
        )
        add_chaos_result(result)
        
        response = client.get("/api/mesh/chaos/results/test-456")
        
        assert response.status_code == 200
        data = response.json()
        assert data["name"] == "Test result"
        assert data["nodes_affected"] == 5
    
    def test_get_stats_endpoint(self):
        """Test getting stats endpoint."""
        from starlette.testclient import TestClient
        from fastapi import FastAPI
        
        app = FastAPI()
        app.include_router(router)
        client = TestClient(app)
        
        response = client.get("/api/mesh/chaos/stats")
        
        assert response.status_code == 200
        data = response.json()
        assert "total_scenarios" in data
        assert "total_events" in data
    
    def test_delete_scenarios_endpoint(self):
        """Test deleting all scenarios endpoint."""
        from starlette.testclient import TestClient
        from fastapi import FastAPI
        from chorais.chaos.chaos_adapter import create_node_chaos_scenario, add_chaos_scenario, get_all_chaos_scenarios
        
        app = FastAPI()
        app.include_router(router)
        client = TestClient(app)
        
        scenario = create_node_chaos_scenario(
            name="test", chaos_type="failure", affected_nodes=["node_0"]
        )
        add_chaos_scenario(scenario)
        
        response = client.delete("/api/mesh/chaos/scenarios")
        
        assert response.status_code == 200
        assert len(get_all_chaos_scenarios()) == 0
    
    def test_reset_endpoint(self):
        """Test reset endpoint."""
        from starlette.testclient import TestClient
        from fastapi import FastAPI
        from chorais.chaos.chaos_adapter import create_node_chaos_scenario, add_chaos_scenario, get_all_chaos_scenarios
        
        app = FastAPI()
        app.include_router(router)
        client = TestClient(app)
        
        scenario = create_node_chaos_scenario(
            name="test", chaos_type="failure", affected_nodes=["node_0"]
        )
        add_chaos_scenario(scenario)
        
        response = client.delete("/api/mesh/chaos/reset")
        
        assert response.status_code == 200
        assert len(get_all_chaos_scenarios()) == 0
    
    def test_get_nonexistent_scenario_returns_404(self):
        """Test getting non-existent scenario returns 404."""
        from starlette.testclient import TestClient
        from fastapi import FastAPI
        
        app = FastAPI()
        app.include_router(router)
        client = TestClient(app)
        
        response = client.get("/api/mesh/chaos/scenarios/nonexistent")
        
        assert response.status_code == 404
    
    def test_create_fastlane_scenario_endpoint(self):
        """Test creating fastlane chaos scenario via endpoint."""
        from starlette.testclient import TestClient
        from fastapi import FastAPI
        
        app = FastAPI()
        app.include_router(router)
        client = TestClient(app)
        
        response = client.post(
            "/api/mesh/chaos/scenarios/fastlane",
            json={
                "name": "fastlane_test",
                "description": "Test cache poisoning",
                "chaos_type": "cache_poisoning",
                "poison_rate_percent": 80,
                "affected_nodes": ["node_0", "node_1"],
                "duration_seconds": 45,
            },
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["name"] == "fastlane_test"
