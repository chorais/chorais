"""
Web server configuration.

Loads and validates chorais.yaml web settings.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional, Dict, Any
import os

try:
    import yaml
except ImportError:
    yaml = None


@dataclass(frozen=True)
class OAuthProviderConfig:
    """OAuth provider configuration."""
    
    client_id: str
    """OAuth client ID."""
    
    client_secret: str
    """OAuth client secret."""
    
    redirect_uri: str
    """OAuth redirect URI."""


@dataclass(frozen=True)
class OAuthConfig:
    """OAuth configuration."""
    
    enabled: bool = False
    """Whether OAuth is enabled."""
    
    providers: Dict[str, OAuthProviderConfig] = field(default_factory=dict)
    """OAuth providers (microsoft, google, etc)."""


@dataclass(frozen=True, slots=True)
class WebConfig:
    """Web server configuration."""
    
    enabled: bool
    """Whether web server is enabled."""
    
    mode: str
    """Mode: 'embedded' or 'standalone'."""
    
    port: int
    """Port to listen on."""
    
    admin_password_file: Path
    """Path to admin password file."""
    
    user_file: Path
    """Path to users.yaml file."""
    
    plugin_root: Path
    """Root directory for plugins."""
    
    logo_path: str
    """Path to logo (relative to static root)."""
    
    host: str = "0.0.0.0"
    """Host to bind to."""
    
    reload: bool = False
    """Enable auto-reload (development only)."""
    
    oauth: OAuthConfig = field(default_factory=lambda: OAuthConfig(enabled=False))
    """OAuth configuration."""
    
    @staticmethod
    def _expand_path(path_str: Optional[str]) -> Optional[Path]:
        """Expand ~ and environment variables in path."""
        if path_str is None:
            return None
        
        expanded = os.path.expanduser(os.path.expandvars(path_str))
        return Path(expanded)
    
    @staticmethod
    def load_from_file(config_path: Optional[Path] = None) -> WebConfig:
        """Load web config from chorais.yaml."""
        if config_path is None:
            # Try default locations
            config_path = Path.home() / ".chorais" / "chorais.yaml"
            if not config_path.exists():
                config_path = Path("chorais.yaml")
        
        if not config_path.exists():
            return WebConfig.default()
        
        if yaml is None:
            raise ImportError("PyYAML required for config loading")
        
        with open(config_path) as f:
            data = yaml.safe_load(f) or {}
        
        web_config = data.get("web", {})
        
        # Load OAuth config if present
        oauth_enabled = web_config.get("oauth", {}).get("enabled", False)
        oauth_providers_config = web_config.get("oauth", {}).get("providers", {})
        oauth_providers = {}
        
        for provider_name, provider_config in oauth_providers_config.items():
            if isinstance(provider_config, dict):
                oauth_providers[provider_name] = OAuthProviderConfig(
                    client_id=provider_config.get("client_id", ""),
                    client_secret=provider_config.get("client_secret", ""),
                    redirect_uri=provider_config.get("redirect_uri", ""),
                )
        
        oauth_config = OAuthConfig(
            enabled=oauth_enabled,
            providers=oauth_providers,
        )
        
        # Load with defaults
        return WebConfig(
            enabled=web_config.get("enabled", True),
            mode=web_config.get("mode", "embedded"),
            port=web_config.get("port", 8080),
            admin_password_file=WebConfig._expand_path(
                web_config.get("admin_password_file", "~/.chorais/admin.pass")
            ),
            user_file=WebConfig._expand_path(
                web_config.get("user_file", "~/.chorais/users.yaml")
            ),
            plugin_root=WebConfig._expand_path(
                web_config.get("plugin_root", "~/.chorais/plugins")
            ),
            logo_path=web_config.get("logo_path", "/static/logo.png"),
            host=web_config.get("host", "0.0.0.0"),
            reload=web_config.get("reload", False),
            oauth=oauth_config,
        )
    
    @staticmethod
    def default() -> WebConfig:
        """Create default configuration."""
        return WebConfig(
            enabled=True,
            mode="embedded",
            port=8080,
            admin_password_file=Path.home() / ".chorais" / "admin.pass",
            user_file=Path.home() / ".chorais" / "users.yaml",
            plugin_root=Path.home() / ".chorais" / "plugins",
            logo_path="/static/logo.png",
            host="0.0.0.0",
            reload=False,
            oauth=OAuthConfig(enabled=False, providers={}),
        )
    
    def validate(self) -> tuple[bool, list[str]]:
        """Validate configuration."""
        errors = []
        
        if self.mode not in ("embedded", "standalone"):
            errors.append(f"Invalid mode: {self.mode}")
        
        if not (1 <= self.port <= 65535):
            errors.append(f"Invalid port: {self.port}")
        
        if self.port < 1024:
            errors.append(f"Port {self.port} requires elevated privileges")
        
        return (len(errors) == 0, errors)
    
    def ensure_directories(self) -> None:
        """Create necessary directories."""
        for path in [
            self.admin_password_file.parent,
            self.user_file.parent,
            self.plugin_root,
        ]:
            path.mkdir(parents=True, exist_ok=True)
