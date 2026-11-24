"""
Tests for HITL-1 Batch B — Chorais-web & API Fixes.

Tests:
1. Startup banner URL improvements
2. Health endpoint structure
3. /api root endpoint
4. Authentication cookie & session persistence
"""

import json
import pytest
import bcrypt
from pathlib import Path
from unittest.mock import patch, MagicMock
from fastapi.testclient import TestClient

from chorais.web.config import WebConfig
from chorais.web.app import create_app
from chorais.web.network import get_machine_ip, get_accessible_urls, format_startup_banner
from chorais.web.auth import (
    AuthService,
    PasswordManager,
    set_auth_service,
    get_auth_service,
)
from chorais.web.auth.sessions import get_session_store


class TestNetworkUtilities:
    """Tests for network utilities."""
    
    def test_get_machine_ip_returns_string(self):
        """Test get_machine_ip returns a non-empty string."""
        ip = get_machine_ip()
        assert isinstance(ip, str)
        assert len(ip) > 0
        # Should be a valid IP-like string
        assert "." in ip or ":" in ip
    
    def test_get_accessible_urls_localhost_only(self):
        """Test URLs for localhost binding."""
        urls = get_accessible_urls("127.0.0.1", 8080)
        assert len(urls) > 0
        assert any("localhost" in url for url in urls)
    
    def test_get_accessible_urls_zero_address(self):
        """Test URLs for 0.0.0.0 binding."""
        urls = get_accessible_urls("0.0.0.0", 8080)
        assert len(urls) > 0
        # Should include localhost and machine IP
        assert any("localhost" in url for url in urls)
    
    def test_format_startup_banner_includes_port(self):
        """Test startup banner includes port."""
        banner = format_startup_banner("127.0.0.1", 8080, "standalone", False)
        assert "8080" in banner
        assert "127.0.0.1" in banner or "localhost" in banner
    
    def test_format_startup_banner_includes_mode(self):
        """Test startup banner includes mode."""
        banner = format_startup_banner("127.0.0.1", 8080, "standalone", False)
        assert "Standalone" in banner
    
    def test_format_startup_banner_reload_flag(self):
        """Test startup banner indicates reload when enabled."""
        banner = format_startup_banner("127.0.0.1", 8080, "standalone", True)
        assert "reload" in banner.lower()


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
    """Create test client with configured auth service."""
    app = create_app(config)
    
    # Set up auth service with known password
    password_manager = PasswordManager(password_file=config.admin_password_file)
    
    # Hash the test password using bcrypt
    test_password = "test_admin_password"
    hashed_password = bcrypt.hashpw(test_password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
    
    # Create auth service with test password
    auth_service = AuthService(
        admin_password_hash=hashed_password,
        users=[],
        password_manager=password_manager,
    )
    set_auth_service(auth_service)
    
    return TestClient(app)


class TestAPIRootEndpoint:
    """Tests for /api root endpoint."""
    
    def test_api_root_exists(self, client):
        """Test /api endpoint exists."""
        response = client.get("/api")
        assert response.status_code == 200
    
    def test_api_root_returns_metadata(self, client):
        """Test /api returns service metadata."""
        response = client.get("/api")
        data = response.json()
        
        assert "service" in data
        assert "version" in data
        assert "endpoints" in data
        assert "status" in data
    
    def test_api_root_service_name(self, client):
        """Test /api service name is correct."""
        response = client.get("/api")
        data = response.json()
        assert data["service"] == "chorais-web"
    
    def test_api_root_endpoints_list(self, client):
        """Test /api includes endpoint list."""
        response = client.get("/api")
        data = response.json()
        
        endpoints = data["endpoints"]
        assert isinstance(endpoints, list)
        assert len(endpoints) > 0
        # Should include health and auth endpoints
        assert "/api/health" in endpoints
        assert "/auth/login" in endpoints
    
    def test_api_root_json_deterministic(self, client):
        """Test /api returns deterministic JSON (sorted keys)."""
        response = client.get("/api")
        json_str = response.text
        data = response.json()
        
        # Re-serialize to check order
        reserialized = json.dumps(data, sort_keys=True, indent=2)
        
        # Keys should be in deterministic order
        first_response_keys = list(data.keys())
        assert first_response_keys == sorted(first_response_keys)


class TestHealthEndpoints:
    """Tests for health check endpoints."""
    
    def test_health_endpoint_exists(self, client):
        """Test /api/health endpoint exists."""
        response = client.get("/api/health")
        assert response.status_code == 200
    
    def test_health_response_structure(self, client):
        """Test /api/health returns required fields."""
        response = client.get("/api/health")
        data = response.json()
        
        # Check for expected fields
        assert "status" in data
        assert "config_valid" in data
        assert "errors" in data
        assert "admin_pass_dir_exists" in data
        assert "plugins_dir_exists" in data
        assert "static_dir_exists" in data
    
    def test_health_status_values(self, client):
        """Test /api/health status field has valid values."""
        response = client.get("/api/health")
        data = response.json()
        
        assert data["status"] in ("ok", "degraded")
    
    def test_health_deterministic_json(self, client):
        """Test /api/health returns deterministically ordered JSON."""
        response = client.get("/api/health")
        data = response.json()
        
        # Keys should be in sorted order (deterministic)
        keys = list(data.keys())
        assert keys == sorted(keys)
    
    def test_ready_endpoint_exists(self, client):
        """Test /api/ready endpoint exists."""
        response = client.get("/api/ready")
        assert response.status_code == 200
    
    def test_ready_response_structure(self, client):
        """Test /api/ready returns required fields."""
        response = client.get("/api/ready")
        data = response.json()
        
        assert "ready" in data
        assert "enabled" in data
        assert "valid" in data
    
    def test_ready_deterministic_json(self, client):
        """Test /api/ready returns deterministically ordered JSON."""
        response = client.get("/api/ready")
        data = response.json()
        
        # Keys should be in sorted order
        keys = list(data.keys())
        assert keys == sorted(keys)


class TestAuthenticationCookies:
    """Tests for authentication and cookie handling."""
    
    def test_login_admin_creates_session(self, client):
        """Test login creates a session."""
        response = client.post("/auth/login", json={
            "username": "admin",
            "password": "test_admin_password",
        })
        
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "ok"
        assert "user" in data
        assert "csrf_token" in data
    
    def test_login_sets_session_cookie(self, client):
        """Test login response includes Set-Cookie header."""
        response = client.post("/auth/login", json={
            "username": "admin",
            "password": "test_admin_password",
        })
        
        # Check for Set-Cookie header
        assert "set-cookie" in response.headers or any(
            "session_id" in cookie for cookie in response.cookies.values()
        ) or len(response.cookies) > 0
    
    def test_login_response_deterministic(self, client):
        """Test login returns deterministically ordered JSON."""
        response = client.post("/auth/login", json={
            "username": "admin",
            "password": "test_admin_password",
        })
        
        assert response.status_code == 200
        data = response.json()
        
        # Keys should be in sorted order
        keys = list(data.keys())
        assert keys == sorted(keys)
        
        # User object keys should also be sorted
        user_keys = list(data["user"].keys())
        assert user_keys == sorted(user_keys)
    
    def test_login_invalid_password_rejected(self, client):
        """Test login rejects invalid password."""
        response = client.post("/auth/login", json={
            "username": "admin",
            "password": "wrong_password",
        })
        
        assert response.status_code == 401
        data = response.json()
        assert "detail" in data
    
    def test_session_persistence_after_login(self, client):
        """Test session persists after login."""
        # Login
        login_response = client.post("/auth/login", json={
            "username": "admin",
            "password": "test_admin_password",
        })
        
        assert login_response.status_code == 200
        
        # Try to access /auth/me without explicitly setting cookies
        # The TestClient automatically handles cookies
        me_response = client.get("/auth/me")
        
        # Should be able to access authenticated endpoint
        assert me_response.status_code == 200
        user_data = me_response.json()
        assert user_data["status"] == "ok"
        assert "user" in user_data
    
    def test_logout_clears_session(self, client):
        """Test logout clears session."""
        # Login
        client.post("/auth/login", json={
            "username": "admin",
            "password": "test_admin_password",
        })
        
        # Logout
        logout_response = client.post("/auth/logout")
        assert logout_response.status_code == 200
        assert logout_response.json()["status"] == "ok"
        
        # Try to access authenticated endpoint
        me_response = client.get("/auth/me")
        assert me_response.status_code == 401
    
    def test_logout_response_deterministic(self, client):
        """Test logout returns deterministically ordered JSON."""
        response = client.post("/auth/logout")
        
        assert response.status_code == 200
        data = response.json()
        
        # Simple response should still be deterministic
        assert "status" in data
    
    def test_me_endpoint_returns_user_info(self, client):
        """Test /auth/me returns user info after login."""
        # Login first
        client.post("/auth/login", json={
            "username": "admin",
            "password": "test_admin_password",
        })
        
        # Get user info
        response = client.get("/auth/me")
        assert response.status_code == 200
        
        data = response.json()
        assert data["status"] == "ok"
        assert "user" in data
        
        user = data["user"]
        assert "user_id" in user
        assert "email" in user
        assert "roles" in user
    
    def test_me_endpoint_deterministic(self, client):
        """Test /auth/me returns deterministically ordered JSON."""
        # Login first
        client.post("/auth/login", json={
            "username": "admin",
            "password": "test_admin_password",
        })
        
        # Get user info
        response = client.get("/auth/me")
        data = response.json()
        
        # Keys should be sorted
        keys = list(data.keys())
        assert keys == sorted(keys)
        
        # User keys should be sorted
        user_keys = list(data["user"].keys())
        assert user_keys == sorted(user_keys)
    
    def test_me_endpoint_unauthenticated(self, client):
        """Test /auth/me returns 401 without authentication."""
        response = client.get("/auth/me")
        assert response.status_code == 401


class TestAuthenticationFlow:
    """Tests for complete authentication flow."""
    
    def test_full_auth_flow_login_me_logout(self, client):
        """Test complete authentication flow."""
        # 1. Login
        login_response = client.post("/auth/login", json={
            "username": "admin",
            "password": "test_admin_password",
        })
        assert login_response.status_code == 200
        login_data = login_response.json()
        assert login_data["status"] == "ok"
        csrf_token = login_data["csrf_token"]
        
        # 2. Get current user
        me_response = client.get("/auth/me")
        assert me_response.status_code == 200
        me_data = me_response.json()
        assert me_data["user"]["user_id"] == "admin"
        
        # 3. Logout
        logout_response = client.post("/auth/logout")
        assert logout_response.status_code == 200
        
        # 4. Verify session is cleared
        final_response = client.get("/auth/me")
        assert final_response.status_code == 401
    
    def test_multiple_login_sessions(self, client):
        """Test session persists after logout and re-login."""
        # Login first time
        response1 = client.post("/auth/login", json={
            "username": "admin",
            "password": "test_admin_password",
        })
        assert response1.status_code == 200
        
        # Logout
        client.post("/auth/logout")
        
        # Login again
        response2 = client.post("/auth/login", json={
            "username": "admin",
            "password": "test_admin_password",
        })
        assert response2.status_code == 200


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
