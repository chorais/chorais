"""
Integration tests for /auth/me endpoint.
"""

import pytest
from pathlib import Path
from fastapi.testclient import TestClient

from chorais.web.config import WebConfig
from chorais.web.app import create_app


@pytest.fixture
def config(tmp_path):
    """Create test config."""
    return WebConfig(
        enabled=True,
        mode="embedded",
        port=8080,
        admin_password_file=tmp_path / "admin.pass",
        user_file=Path("/tmp/users.yaml"),
        plugin_root=Path("/tmp/plugins"),
        logo_path="/static/logo.png",
    )


@pytest.fixture
def client(config):
    """Create test client."""
    app = create_app(config)
    return TestClient(app)


class TestAuthMe:
    """Tests for GET /auth/me endpoint."""
    
    def test_me_unauthenticated(self, client):
        """Test /auth/me without authentication returns 401."""
        response = client.get("/auth/me")
        
        assert response.status_code == 401
        data = response.json()
        assert "detail" in data
        assert "Unauthorized" in data["detail"]
    
    def test_me_response_structure(self, client):
        """Test /auth/me response structure."""
        # We can verify the endpoint structure through a failed request
        response = client.get("/auth/me")
        
        assert response.status_code == 401
        # Response should have detail field
        data = response.json()
        assert isinstance(data, dict)
        assert "detail" in data
    
    def test_me_returns_json(self, client):
        """Test /auth/me returns valid JSON."""
        response = client.get("/auth/me")
        
        # Should always return JSON
        assert response.headers.get("content-type") is not None
        assert "json" in response.headers.get("content-type", "").lower()
    
    def test_me_endpoint_exists(self, client):
        """Test /auth/me endpoint exists and is callable."""
        response = client.get("/auth/me")
        
        # Endpoint should exist (200 or 401, not 404)
        assert response.status_code != 404
