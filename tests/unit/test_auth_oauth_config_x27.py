"""
Unit tests for OAuth configuration.

Tests configuration loading, provider enable/disable, redirect URIs.
"""

import pytest
from pathlib import Path

from chorais.web.config import WebConfig, OAuthConfig, OAuthProviderConfig


class TestOAuthConfig:
    """Tests for OAuth configuration."""
    
    def test_oauth_disabled_by_default(self):
        """Test OAuth is disabled by default."""
        config = WebConfig.default()
        
        assert config.oauth.enabled is False
        assert len(config.oauth.providers) == 0
    
    def test_oauth_config_creation(self):
        """Test creating OAuth config."""
        providers = {
            "microsoft": OAuthProviderConfig(
                client_id="test_client_id",
                client_secret="test_secret",
                redirect_uri="http://localhost:8080/auth/callback/microsoft",
            )
        }
        
        oauth_config = OAuthConfig(enabled=True, providers=providers)
        
        assert oauth_config.enabled is True
        assert "microsoft" in oauth_config.providers
        assert oauth_config.providers["microsoft"].client_id == "test_client_id"
    
    def test_oauth_provider_config_fields(self):
        """Test OAuth provider config has required fields."""
        provider = OAuthProviderConfig(
            client_id="client_123",
            client_secret="secret_456",
            redirect_uri="https://example.com/callback",
        )
        
        assert provider.client_id == "client_123"
        assert provider.client_secret == "secret_456"
        assert provider.redirect_uri == "https://example.com/callback"
    
    def test_oauth_multiple_providers(self):
        """Test OAuth config with multiple providers."""
        providers = {
            "microsoft": OAuthProviderConfig(
                client_id="ms_id",
                client_secret="ms_secret",
                redirect_uri="https://example.com/callback/microsoft",
            ),
            "google": OAuthProviderConfig(
                client_id="google_id",
                client_secret="google_secret",
                redirect_uri="https://example.com/callback/google",
            ),
        }
        
        oauth_config = OAuthConfig(enabled=True, providers=providers)
        
        assert len(oauth_config.providers) == 2
        assert "microsoft" in oauth_config.providers
        assert "google" in oauth_config.providers


class TestWebConfigOAuthIntegration:
    """Tests for WebConfig OAuth integration."""
    
    def test_web_config_has_oauth_field(self):
        """Test WebConfig has oauth field."""
        config = WebConfig.default()
        
        assert hasattr(config, 'oauth')
        assert isinstance(config.oauth, OAuthConfig)
    
    def test_web_config_oauth_disabled_default(self):
        """Test OAuth disabled by default in WebConfig."""
        config = WebConfig.default()
        
        assert config.oauth.enabled is False
    
    def test_oauth_redirect_uri_validation(self):
        """Test OAuth redirect URI is set correctly."""
        provider = OAuthProviderConfig(
            client_id="id",
            client_secret="secret",
            redirect_uri="https://chorais.example.com/auth/callback/microsoft",
        )
        
        assert provider.redirect_uri.startswith("https://")
    
    def test_oauth_disabled_returns_empty_providers(self):
        """Test disabled OAuth has no providers."""
        config = WebConfig.default()
        
        assert config.oauth.enabled is False
        assert len(config.oauth.providers) == 0
