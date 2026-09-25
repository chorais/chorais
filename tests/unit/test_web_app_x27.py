"""
Unit tests for web server FastAPI app.
"""

import bcrypt
import pytest
from fastapi.testclient import TestClient
from pathlib import Path
from chorais.web.config import WebConfig
from chorais.web.app import create_app
from chorais.web.auth import (
    AuthService,
    PasswordManager,
    set_auth_service,
)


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
    """Create test client with configured auth service."""
    # Set up auth service with known password
    password_manager = PasswordManager(password_file=Path("/tmp/admin.pass"))

    test_password = "test_admin_password"
    hashed_password = bcrypt.hashpw(
        test_password.encode("utf-8"), bcrypt.gensalt()
    ).decode("utf-8")

    auth_service = AuthService(
        admin_password_hash=hashed_password,
        users=[],
        password_manager=password_manager,
    )
    set_auth_service(auth_service)

    # https base_url so the middleware's Secure session cookies are sent on
    # every request (over http://testserver httpx only carries them once).
    return TestClient(app, base_url="https://testserver")


@pytest.fixture
def auth_client(client):
    """Create a test client authenticated as admin.

    Runtime endpoints require an authenticated session (auth middleware
    loads the session from the ``session_id`` cookie and attaches the user
    to ``request.state``); TestClient preserves cookies across requests.
    """
    response = client.post(
        "/auth/login",
        json={"username": "admin", "password": "test_admin_password"},
    )
    assert response.status_code == 200
    return client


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
    """Tests for root and API metadata endpoints."""

    def test_root_endpoint_serves_spa(self, client):
        """Test root endpoint serves the SPA shell."""
        response = client.get("/")

        assert response.status_code == 200
        assert "text/html" in response.headers["content-type"]

    def test_api_root_metadata(self, client):
        """Test /api returns service metadata."""
        response = client.get("/api")

        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "ok"
        assert data["service"] == "chorais-web"
        assert "endpoints" in data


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
    """Tests for runtime API endpoints (authenticated admin)."""

    def test_summary_endpoint(self, auth_client):
        """Test summary endpoint."""
        response = auth_client.get("/api/runtime/summary")
        
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "ok"
        assert "summary" in data
        assert "human_readable" in data
    
    def test_summary_with_params(self, auth_client):
        """Test summary endpoint with parameters."""
        response = auth_client.get(
            "/api/runtime/summary?chord_path=test.chord&status=success&duration_ms=150"
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["summary"]["chord_path"] == "test.chord"
        assert data["summary"]["status"] == "success"
        assert data["summary"]["duration_ms"] == 150.0
    
    def test_story_endpoint(self, auth_client):
        """Test story endpoint."""
        response = auth_client.get("/api/runtime/story")
        
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "ok"
        assert "story" in data
        assert "human_readable" in data
    
    def test_artifacts_endpoint(self, auth_client):
        """Test artifacts endpoint."""
        response = auth_client.get("/api/runtime/artifacts")
        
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
    
    def test_operator_endpoint(self, auth_client):
        """Test operator endpoint."""
        response = auth_client.get("/api/runtime/operator")
        
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "ok"
        assert "operator" in data
    
    def test_background_endpoint(self, auth_client):
        """Test background status endpoint."""
        response = auth_client.get("/api/runtime/background")
        
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "ok"
        assert "jobs" in data
    
    def test_plugins_endpoint(self, auth_client):
        """Test plugins endpoint."""
        response = auth_client.get("/api/runtime/plugins")
        
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "ok"
        assert "plugins" in data
        assert "count" in data


class TestAuthEndpoints:
    """Tests for real auth endpoints (stubs replaced in auth unification)."""

    def test_auth_login_rejects_invalid_password(self, client):
        """Test login rejects invalid credentials."""
        response = client.post(
            "/auth/login",
            json={"username": "admin", "password": "wrong_password"},
        )

        assert response.status_code == 401

    def test_auth_logout_without_session(self, client):
        """Test logout is idempotent without a session."""
        response = client.post("/auth/logout")

        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "ok"

    def test_auth_me_unauthenticated(self, client):
        """Test /auth/me rejects unauthenticated access."""
        response = client.get("/auth/me")

        assert response.status_code == 401
