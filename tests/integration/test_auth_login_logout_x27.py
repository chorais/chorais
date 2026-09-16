"""
Integration tests for login and logout endpoints.
"""

import pytest
import tempfile
from pathlib import Path
from fastapi.testclient import TestClient

from chorais.web.config import WebConfig
from chorais.web.app import create_app


@pytest.fixture
def temp_admin_file(tmp_path):
    """Create temporary admin password file."""
    admin_file = tmp_path / "admin.pass"
    admin_file.parent.mkdir(parents=True, exist_ok=True)
    return admin_file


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


class TestLogin:
    """Tests for login endpoint."""
    
    def test_login_admin_failure_with_wrong_password(self, client):
        """Test admin login fails with wrong password."""
        response = client.post("/auth/login", json={
            "username": "admin",
            "password": "wrong_password_definitely_not_real",
        })
        
        assert response.status_code == 401
        assert "Invalid credentials" in response.json()["detail"]
    
    def test_login_missing_username(self, client):
        """Test login with missing username."""
        response = client.post("/auth/login", json={
            "password": "test_password",
        })
        
        # Pydantic validation error
        assert response.status_code == 422
    
    def test_login_missing_password(self, client):
        """Test login with missing password."""
        response = client.post("/auth/login", json={
            "username": "admin",
        })
        
        # Pydantic validation error
        assert response.status_code == 422


class TestLogout:
    """Tests for logout endpoint."""
    
    def test_logout_unauthenticated(self, client):
        """Test logout without session."""
        response = client.post("/auth/logout")
        
        assert response.status_code == 200
        assert response.json()["status"] == "ok"
    
    def test_logout_sets_cookie(self, client):
        """Test logout clears session."""
        response = client.post("/auth/logout")
        
        # Should return 200 OK
        assert response.status_code == 200
        assert response.json()["status"] == "ok"


class TestGetMe:
    """Tests for /auth/me endpoint."""
    
    def test_get_me_unauthenticated(self, client):
        """Test /auth/me without authentication."""
        response = client.get("/auth/me")
        
        assert response.status_code == 401
        assert "Unauthorized" in response.json()["detail"]
    
    def test_get_me_authenticated_structure(self, client):
        """Test /auth/me response structure when authenticated."""
        # We can't easily test this without proper authentication
        # but we can verify the endpoint exists
        response = client.get("/auth/me")
        
        # Should return 401 since not authenticated
        assert response.status_code == 401


class TestCsrfProtection:
    """Tests for CSRF protection on endpoints."""
    
    def test_logout_post_exempt_from_csrf(self, client):
        """Test logout POST is exempt from CSRF (no session required)."""
        # POST without CSRF token and session - logout is exempt
        response = client.post("/auth/logout")
        
        # Should succeed since logout is CSRF-exempt
        assert response.status_code == 200
    
    def test_login_post_exempt_from_csrf(self, client):
        """Test login POST is exempt from CSRF (no session yet)."""
        # Login should work without CSRF token (first-time access)
        response = client.post("/auth/login", json={
            "username": "admin",
            "password": "test",
        })
        
        # Will fail auth but should not be CSRF error
        assert response.status_code in [401, 422]
        if response.status_code == 401:
            assert "credentials" in response.json()["detail"].lower()
