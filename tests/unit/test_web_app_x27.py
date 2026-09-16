"""
Unit tests for web server FastAPI app.
"""

import pytest
from fastapi.testclient import TestClient
from pathlib import Path
from chorais.web.config import WebConfig
from chorais.web.app import create_app


@pytest.fixture
def config():
    """Provide test config."""
    return WebConfig(
        enabled=True,
        mode="embedded",
        port=8080,
        admin_password_file=Path("/tmp/admin.pass"),
        user_file=Path("/tmp/users.yaml"),
        plugin_root=Path("/tmp/plugins"),
        logo_path="/static/logo.png",
    )


@pytest.fixture
def app(config):
    """Create test FastAPI app."""
    return create_app(config)


@pytest.fixture
def client(app):
    """Create test client."""
    return TestClient(app)


class TestAppCreation:
    """Tests for app creation."""
    
    def test_app_creation(self, app):
        """Test app is created successfully."""
        assert app is not None
        assert app.title == "Chorais Web"
    
    def test_app_has_config(self, app, config):
        """Test app has config in state."""
        assert app.state.config is not None
        assert app.state.config.mode == config.mode
        assert app.state.config.port == config.port
    
    def test_routes_registered(self, app):
        """Test that routes are registered."""
        # Convert routes to string for inspection
        route_str = str(app.routes)
        
        # Check for included routers and prefixes
        assert "/api/runtime" in route_str
        assert "/api" in route_str  # health routes
        assert "/auth" in route_str


class TestRootEndpoint:
    """Tests for root endpoint."""
    
    def test_root_endpoint(self, client):
        """Test root endpoint."""
        response = client.get("/")
        
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "ok"
        assert "message" in data


class TestHealthEndpoints:
    """Tests for health endpoints."""
    
    def test_health_endpoint(self, client):
        """Test health endpoint."""
        response = client.get("/api/health")
        
        assert response.status_code == 200
        data = response.json()
        assert "status" in data
        assert data["status"] in ("ok", "degraded")
    
    def test_ready_endpoint(self, client):
        """Test readiness endpoint."""
        response = client.get("/api/ready")
        
        assert response.status_code == 200
        data = response.json()
        assert "ready" in data
        assert isinstance(data["ready"], bool)


class TestRuntimeEndpoints:
    """Tests for runtime API endpoints."""
    
    def test_summary_endpoint(self, client):
        """Test summary endpoint."""
        response = client.get("/api/runtime/summary")
        
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "ok"
        assert "summary" in data
        assert "human_readable" in data
    
    def test_summary_with_params(self, client):
        """Test summary endpoint with parameters."""
        response = client.get(
            "/api/runtime/summary?chord_path=test.chord&status=success&duration_ms=150"
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["summary"]["chord_path"] == "test.chord"
        assert data["summary"]["status"] == "success"
        assert data["summary"]["duration_ms"] == 150.0
    
    def test_story_endpoint(self, client):
        """Test story endpoint."""
        response = client.get("/api/runtime/story")
        
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "ok"
        assert "story" in data
        assert "human_readable" in data
    
    def test_artifacts_endpoint(self, client):
        """Test artifacts endpoint."""
        response = client.get("/api/runtime/artifacts")
        
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "ok"
        assert "artifacts" in data
        
        artifacts = data["artifacts"]
        assert "determinism" in artifacts
        assert "governance" in artifacts
        assert "provenance" in artifacts
        assert "routing" in artifacts
        assert "registry" in artifacts
    
    def test_operator_endpoint(self, client):
        """Test operator endpoint."""
        response = client.get("/api/runtime/operator")
        
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "ok"
        assert "operator" in data
    
    def test_background_endpoint(self, client):
        """Test background status endpoint."""
        response = client.get("/api/runtime/background")
        
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "ok"
        assert "jobs" in data
    
    def test_plugins_endpoint(self, client):
        """Test plugins endpoint."""
        response = client.get("/api/runtime/plugins")
        
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "ok"
        assert "plugins" in data
        assert "count" in data


class TestAuthStubEndpoints:
    """Tests for auth stub endpoints."""
    
    def test_auth_login_stub(self, client):
        """Test auth login stub."""
        response = client.get("/auth/login")
        
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "not_implemented"
    
    def test_auth_logout_stub(self, client):
        """Test auth logout stub."""
        response = client.get("/auth/logout")
        
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "not_implemented"
    
    def test_auth_status_stub(self, client):
        """Test auth status stub."""
        response = client.get("/auth/status")
        
        assert response.status_code == 200
        data = response.json()
        assert data["authenticated"] is False
