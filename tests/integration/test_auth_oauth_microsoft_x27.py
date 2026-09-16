"""
Integration tests for Microsoft OAuth.

Tests login URL generation, callback handling, session creation.
"""

import pytest
from pathlib import Path
from fastapi.testclient import TestClient

from chorais.web.config import WebConfig, OAuthConfig, OAuthProviderConfig
from chorais.web.app import create_app


@pytest.fixture
def config_with_oauth(tmp_path):
    """Create test config with OAuth enabled."""
    oauth_config = OAuthConfig(
        enabled=True,
        providers={
            "microsoft": OAuthProviderConfig(
                client_id="test_client_id",
                client_secret="test_secret",
                redirect_uri="http://localhost:8080/auth/callback/microsoft",
            ),
        },
    )
    
    return WebConfig(
        enabled=True,
        mode="embedded",
        port=8080,
        admin_password_file=tmp_path / "admin.pass",
        user_file=Path("/tmp/users.yaml"),
        plugin_root=Path("/tmp/plugins"),
        logo_path="/static/logo.png",
        oauth=oauth_config,
    )


@pytest.fixture
def client_with_oauth(config_with_oauth):
    """Create test client with OAuth enabled."""
    app = create_app(config_with_oauth)
    return TestClient(app)


class TestMicrosoftLoginEndpoint:
    """Tests for Microsoft login endpoint."""
    
    def test_microsoft_login_endpoint_exists(self, client_with_oauth):
        """Test /auth/login/microsoft endpoint exists."""
        response = client_with_oauth.get("/auth/login/microsoft")
        
        assert response.status_code != 404
    
    def test_microsoft_login_builds_auth_url(self, client_with_oauth):
        """Test Microsoft login builds authorization URL."""
        response = client_with_oauth.get("/auth/login/microsoft")
        
        assert response.status_code == 200
        data = response.json()
        assert "redirect_url" in data
        assert "https://login.microsoftonline.com" in data["redirect_url"]
    
    def test_microsoft_login_includes_state(self, client_with_oauth):
        """Test Microsoft login URL includes state parameter."""
        response = client_with_oauth.get("/auth/login/microsoft")
        
        assert response.status_code == 200
        data = response.json()
        assert "state=" in data["redirect_url"]
    
    def test_microsoft_login_disabled_returns_501(self, tmp_path):
        """Test Microsoft login returns 501 when OAuth disabled."""
        config = WebConfig(
            enabled=True,
            mode="embedded",
            port=8080,
            admin_password_file=tmp_path / "admin.pass",
            user_file=Path("/tmp/users.yaml"),
            plugin_root=Path("/tmp/plugins"),
            logo_path="/static/logo.png",
            oauth=OAuthConfig(enabled=False),
        )
        
        app = create_app(config)
        client = TestClient(app)
        
        response = client.get("/auth/login/microsoft")
        
        assert response.status_code == 501


class TestMicrosoftCallbackEndpoint:
    """Tests for Microsoft callback endpoint."""
    
    def test_microsoft_callback_missing_state(self, client_with_oauth):
        """Test Microsoft callback requires state parameter."""
        response = client_with_oauth.get(
            "/auth/callback/microsoft",
            params={"code": "auth_code_123"},
        )
        
        assert response.status_code == 400
        assert "state" in response.json()["detail"].lower()
    
    def test_microsoft_callback_missing_code(self, client_with_oauth):
        """Test Microsoft callback requires code parameter."""
        from chorais.web.auth import get_oauth_state_store
        
        # Generate valid state
        state_store = get_oauth_state_store()
        state = state_store.create()
        
        response = client_with_oauth.get(
            "/auth/callback/microsoft",
            params={"state": state.state_token},
        )
        
        assert response.status_code == 400
        assert "code" in response.json()["detail"].lower()
    
    def test_microsoft_callback_invalid_state(self, client_with_oauth):
        """Test Microsoft callback with invalid state."""
        response = client_with_oauth.get(
            "/auth/callback/microsoft",
            params={
                "code": "auth_code_123",
                "state": "invalid_state_token",
            },
        )
        
        assert response.status_code == 403
    
    def test_microsoft_callback_oauth_error(self, client_with_oauth):
        """Test Microsoft callback with OAuth error."""
        response = client_with_oauth.get(
            "/auth/callback/microsoft",
            params={"error": "access_denied"},
        )
        
        assert response.status_code == 400
        assert "error" in response.json()["detail"].lower()


class TestMicrosoftOAuthFlow:
    """Tests for complete Microsoft OAuth flow."""
    
    def test_microsoft_login_to_callback_flow(self, client_with_oauth):
        """Test complete Microsoft OAuth flow (without actual token exchange)."""
        # 1. Get login URL
        login_response = client_with_oauth.get("/auth/login/microsoft")
        assert login_response.status_code == 200
        
        login_data = login_response.json()
        assert "redirect_url" in login_data
        
        # Extract state from redirect URL
        redirect_url = login_data["redirect_url"]
        assert "state=" in redirect_url
        
        # For testing, we can't complete the actual OAuth flow without
        # mocking HTTP calls to Microsoft's endpoints. This test verifies
        # that the login endpoint exists and generates proper URLs.


class TestOAuthDisabledBehavior:
    """Tests for OAuth disabled behavior."""
    
    def test_microsoft_login_disabled(self, tmp_path):
        """Test Microsoft login returns 501 when OAuth disabled."""
        config = WebConfig.default()
        # OAuth is disabled by default
        
        app = create_app(config)
        client = TestClient(app)
        
        response = client.get("/auth/login/microsoft")
        
        assert response.status_code == 501
    
    def test_google_login_disabled(self, tmp_path):
        """Test Google login returns 501 when OAuth disabled."""
        config = WebConfig.default()
        # OAuth is disabled by default
        
        app = create_app(config)
        client = TestClient(app)
        
        response = client.get("/auth/login/google")
        
        assert response.status_code == 501
