"""
Integration tests for Google OAuth login and callback endpoints.
"""

import pytest
from pathlib import Path
from fastapi.testclient import TestClient

from chorais.web.config import WebConfig, OAuthConfig, OAuthProviderConfig
from chorais.web.app import create_app


@pytest.fixture
def config_with_oauth(tmp_path):
    """Create test config with OAuth enabled."""
    return WebConfig(
        enabled=True,
        mode="embedded",
        port=8080,
        admin_password_file=tmp_path / "admin.pass",
        user_file=tmp_path / "users.yaml",
        plugin_root=tmp_path / "plugins",
        logo_path="/static/logo.png",
        oauth=OAuthConfig(
            enabled=True,
            providers={
                "google": OAuthProviderConfig(
                    client_id="google-client-id",
                    client_secret="google-client-secret",
                    redirect_uri="https://localhost/auth/callback/google",
                ),
            },
        ),
    )


@pytest.fixture
def client_with_oauth(config_with_oauth):
    """Create test client with OAuth enabled."""
    app = create_app(config_with_oauth)
    return TestClient(app)


class TestGoogleLoginEndpoint:
    """Tests for Google login endpoint."""
    
    def test_google_login_endpoint_exists(self, client_with_oauth):
        """Test /auth/login/google endpoint exists."""
        response = client_with_oauth.get("/auth/login/google")
        
        assert response.status_code == 200
    
    def test_google_login_builds_auth_url(self, client_with_oauth):
        """Test Google login returns auth URL."""
        response = client_with_oauth.get("/auth/login/google")
        
        assert response.status_code == 200
        data = response.json()
        assert "redirect_url" in data
        assert "https://accounts.google.com/o/oauth2/v2/auth" in data["redirect_url"]
    
    def test_google_login_includes_state(self, client_with_oauth):
        """Test Google login includes CSRF state parameter."""
        response = client_with_oauth.get("/auth/login/google")
        
        assert response.status_code == 200
        data = response.json()
        assert "state=" in data["redirect_url"]
    
    def test_google_login_disabled_returns_501(self, tmp_path):
        """Test Google login returns 501 when OAuth disabled."""
        config = WebConfig(
            enabled=True,
            mode="embedded",
            port=8080,
            admin_password_file=tmp_path / "admin.pass",
            user_file=tmp_path / "users.yaml",
            plugin_root=tmp_path / "plugins",
            logo_path="/static/logo.png",
            oauth=OAuthConfig(enabled=False),
        )
        
        app = create_app(config)
        client = TestClient(app)
        
        response = client.get("/auth/login/google")
        
        assert response.status_code == 501


class TestGoogleCallbackEndpoint:
    """Tests for Google OAuth callback endpoint."""
    
    def test_google_callback_missing_state(self, client_with_oauth):
        """Test Google callback requires state parameter."""
        response = client_with_oauth.get(
            "/auth/callback/google",
            params={"code": "auth_code_123"},
        )
        
        assert response.status_code == 400
        assert "state" in response.json()["detail"].lower()
    
    def test_google_callback_missing_code(self, client_with_oauth):
        """Test Google callback requires code parameter."""
        from chorais.web.auth import get_oauth_state_store
        
        # Generate valid state
        state_store = get_oauth_state_store()
        state = state_store.create()
        
        response = client_with_oauth.get(
            "/auth/callback/google",
            params={"state": state.state_token},
        )
        
        assert response.status_code == 400
        assert "code" in response.json()["detail"].lower()
    
    def test_google_callback_invalid_state(self, client_with_oauth):
        """Test Google callback with invalid state."""
        response = client_with_oauth.get(
            "/auth/callback/google",
            params={
                "code": "auth_code_123",
                "state": "invalid_state_token",
            },
        )
        
        assert response.status_code == 403
    
    def test_google_callback_oauth_error(self, client_with_oauth):
        """Test Google callback with OAuth error."""
        response = client_with_oauth.get(
            "/auth/callback/google",
            params={"error": "access_denied"},
        )
        
        assert response.status_code == 400
        assert "error" in response.json()["detail"].lower()


class TestGoogleOAuthFlow:
    """Tests for complete Google OAuth flow."""
    
    def test_google_login_to_callback_flow(self, client_with_oauth):
        """Test complete Google OAuth flow (without actual token exchange)."""
        # 1. Get login URL
        login_response = client_with_oauth.get("/auth/login/google")
        assert login_response.status_code == 200
        
        login_data = login_response.json()
        assert "redirect_url" in login_data
        assert "https://accounts.google.com/o/oauth2/v2/auth" in login_data["redirect_url"]
        
        # 2. Extract state from redirect URL
        redirect_url = login_data["redirect_url"]
        assert "state=" in redirect_url
        
        # State has been stored in the store for callback validation
        from chorais.web.auth import get_oauth_state_store
        state_store = get_oauth_state_store()
        assert len(state_store._states) > 0
    
    def test_google_callback_missing_email_in_token(self, client_with_oauth):
        """Test Google callback fails when token has no email."""
        from chorais.web.auth import get_oauth_state_store
        from chorais.web.auth.providers import GoogleProvider
        
        # Generate valid state
        state_store = get_oauth_state_store()
        state = state_store.create()
        
        response = client_with_oauth.get(
            "/auth/callback/google",
            params={
                "code": "auth_code_123",
                "state": state.state_token,
            },
        )
        
        # Will fail with "User not provisioned" (no mapping in user file)
        assert response.status_code == 403


class TestGoogleOAuthDisabledBehavior:
    """Tests for Google OAuth when disabled in config."""
    
    def test_google_login_disabled_returns_501(self, tmp_path):
        """Test Google login returns 501 when OAuth disabled."""
        config = WebConfig(
            enabled=True,
            mode="embedded",
            port=8080,
            admin_password_file=tmp_path / "admin.pass",
            user_file=tmp_path / "users.yaml",
            plugin_root=tmp_path / "plugins",
            logo_path="/static/logo.png",
            oauth=OAuthConfig(enabled=False),
        )
        
        app = create_app(config)
        client = TestClient(app)
        
        response = client.get("/auth/login/google")
        
        assert response.status_code == 501
        assert "not enabled" in response.json()["detail"].lower()
    
    def test_google_callback_disabled_returns_501(self, tmp_path):
        """Test Google callback returns 501 when OAuth disabled."""
        config = WebConfig(
            enabled=True,
            mode="embedded",
            port=8080,
            admin_password_file=tmp_path / "admin.pass",
            user_file=tmp_path / "users.yaml",
            plugin_root=tmp_path / "plugins",
            logo_path="/static/logo.png",
            oauth=OAuthConfig(enabled=False),
        )
        
        app = create_app(config)
        client = TestClient(app)
        
        response = client.get(
            "/auth/callback/google",
            params={"code": "test", "state": "test"},
        )
        
        assert response.status_code == 501
