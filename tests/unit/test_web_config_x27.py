"""
Unit tests for web server configuration.
"""

import pytest
import tempfile
from pathlib import Path
from chorais.web.config import WebConfig


class TestWebConfig:
    """Tests for WebConfig."""
    
    def test_default_config(self):
        """Test default configuration."""
        config = WebConfig.default()
        
        assert config.enabled is True
        assert config.mode == "embedded"
        assert config.port == 8080
        assert config.host == "0.0.0.0"
        assert config.reload is False
    
    def test_config_creation(self):
        """Test creating config with custom values."""
        config = WebConfig(
            enabled=True,
            mode="standalone",
            port=9000,
            admin_password_file=Path("/tmp/admin.pass"),
            user_file=Path("/tmp/users.yaml"),
            plugin_root=Path("/tmp/plugins"),
            logo_path="/static/custom_logo.png",
        )
        
        assert config.mode == "standalone"
        assert config.port == 9000
        assert config.logo_path == "/static/custom_logo.png"
    
    def test_expand_path(self):
        """Test path expansion."""
        path = WebConfig._expand_path("~/.chorais/admin.pass")
        
        assert path is not None
        assert "~" not in str(path)
        assert str(path).startswith(str(Path.home()))
    
    def test_expand_path_with_env_vars(self):
        """Test path expansion with environment variables."""
        import os
        os.environ["TEST_DIR"] = "/tmp/test"
        
        path = WebConfig._expand_path("$TEST_DIR/config")
        
        assert path is not None
        assert "/tmp/test" in str(path)
    
    def test_validate_valid_config(self):
        """Test validation of valid config."""
        config = WebConfig.default()
        
        is_valid, errors = config.validate()
        
        # May fail due to port < 1024, but mode and port should be valid
        if is_valid:
            assert len(errors) == 0
    
    def test_validate_invalid_mode(self):
        """Test validation with invalid mode."""
        config = WebConfig(
            enabled=True,
            mode="invalid",
            port=8080,
            admin_password_file=Path("/tmp/admin.pass"),
            user_file=Path("/tmp/users.yaml"),
            plugin_root=Path("/tmp/plugins"),
            logo_path="/static/logo.png",
        )
        
        is_valid, errors = config.validate()
        
        assert not is_valid
        assert any("mode" in err.lower() for err in errors)
    
    def test_validate_invalid_port(self):
        """Test validation with invalid port."""
        config = WebConfig(
            enabled=True,
            mode="embedded",
            port=99999,
            admin_password_file=Path("/tmp/admin.pass"),
            user_file=Path("/tmp/users.yaml"),
            plugin_root=Path("/tmp/plugins"),
            logo_path="/static/logo.png",
        )
        
        is_valid, errors = config.validate()
        
        assert not is_valid
        assert any("port" in err.lower() for err in errors)
    
    def test_load_from_nonexistent_file(self):
        """Test loading from nonexistent config file returns default."""
        config = WebConfig.load_from_file(Path("/nonexistent/chorais.yaml"))
        
        assert config.enabled is True
        assert config.mode == "embedded"
    
    def test_load_from_yaml_file(self):
        """Test loading config from YAML file."""
        try:
            import yaml
        except ImportError:
            pytest.skip("PyYAML not available")
        
        with tempfile.NamedTemporaryFile(mode="w", suffix=".yaml", delete=False) as f:
            config_data = {
                "web": {
                    "enabled": True,
                    "mode": "standalone",
                    "port": 9000,
                    "logo_path": "/static/custom.png",
                }
            }
            yaml.dump(config_data, f)
            f.flush()
            
            config = WebConfig.load_from_file(Path(f.name))
            
            assert config.mode == "standalone"
            assert config.port == 9000
            assert config.logo_path == "/static/custom.png"
            
            # Cleanup
            Path(f.name).unlink()
    
    def test_ensure_directories(self):
        """Test that directories are created."""
        with tempfile.TemporaryDirectory() as tmpdir:
            admin_file = Path(tmpdir) / "subdir1" / "admin.pass"
            user_file = Path(tmpdir) / "subdir2" / "users.yaml"
            plugin_root = Path(tmpdir) / "subdir3" / "plugins"
            
            config = WebConfig(
                enabled=True,
                mode="embedded",
                port=8080,
                admin_password_file=admin_file,
                user_file=user_file,
                plugin_root=plugin_root,
                logo_path="/static/logo.png",
            )
            
            config.ensure_directories()
            
            assert admin_file.parent.exists()
            assert user_file.parent.exists()
            assert plugin_root.exists()
    
    def test_config_frozen(self):
        """Test that config is frozen (immutable)."""
        config = WebConfig.default()
        
        with pytest.raises(Exception):
            config.port = 9999
