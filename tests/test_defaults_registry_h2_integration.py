"""
Integration tests for DefaultsRegistry 2-tier configuration loading (H.2).

Tests verify that:
1. User defaults load from ~/.chorais/config.yaml
2. Project defaults load from ./chorais.yaml
3. Project defaults override user defaults correctly
4. Persona metadata defaults are correctly extracted
5. Graceful fallback when PyYAML missing
6. Backward compatibility with load_from_config()
"""

from __future__ import annotations

import json
import tempfile
from pathlib import Path
from unittest.mock import patch, MagicMock
import pytest

from chord.defaults import (
    DefaultsRegistry,
    get_defaults,
    load_defaults,
    reset_defaults,
)


class TestUserConfigLoading:
    """Test loading user defaults from ~/.chorais/config.yaml"""
    
    def test_user_config_loads_when_exists(self, tmp_path, monkeypatch):
        """User config should load successfully when file exists."""
        # Create temp ~/.chorais/config.yaml
        chorais_dir = tmp_path / ".chorais"
        chorais_dir.mkdir()
        config_file = chorais_dir / "config.yaml"
        config_file.write_text("""
defaults:
  persona:
    metadata:
      model: "user-model"
      temperature: 0.1
""")
        
        # Patch Path.home() to return temp directory
        monkeypatch.setenv("HOME", str(tmp_path))
        
        # Create registry and load from files
        registry = DefaultsRegistry()
        registry.load_from_files()
        
        # Verify user config was loaded
        persona_defaults = registry.get_persona_metadata_defaults()
        assert persona_defaults.get("model") == "user-model"
        assert persona_defaults.get("temperature") == 0.1
    
    def test_user_config_skipped_when_missing(self, tmp_path, monkeypatch):
        """System should work fine if ~/.chorais/config.yaml missing."""
        # Ensure ~/.chorais doesn't exist
        monkeypatch.setenv("HOME", str(tmp_path))
        assert not (tmp_path / ".chorais").exists()
        
        # Registry should still load (with built-in defaults)
        registry = DefaultsRegistry()
        registry.load_from_files()
        
        # Should return empty dict when no user config (no error)
        persona_defaults = registry.get_persona_metadata_defaults()
        assert isinstance(persona_defaults, dict)


class TestProjectConfigLoading:
    """Test loading project defaults from ./chorais.yaml"""
    
    def test_project_config_loads_when_exists(self, tmp_path):
        """Project config should load successfully when file exists."""
        # Create temp ./chorais.yaml
        project_config = tmp_path / "chorais.yaml"
        project_config.write_text("""
defaults:
  persona:
    metadata:
      model: "project-model"
      temperature: 0.5
""")
        
        # Create registry and load from files
        registry = DefaultsRegistry()
        registry.load_from_files(project_config_path=project_config)
        
        # Verify project config was loaded
        persona_defaults = registry.get_persona_metadata_defaults()
        assert persona_defaults.get("model") == "project-model"
        assert persona_defaults.get("temperature") == 0.5
    
    def test_project_config_skipped_when_missing(self, tmp_path):
        """System should work if ./chorais.yaml missing."""
        # Registry loads with no project config (graceful)
        registry = DefaultsRegistry()
        project_config = tmp_path / "chorais.yaml"  # Doesn't exist
        registry.load_from_files(project_config_path=project_config)
        
        # Should return empty dict when no project config (no error)
        persona_defaults = registry.get_persona_metadata_defaults()
        assert isinstance(persona_defaults, dict)


class TestMergingBehavior:
    """Test that project defaults override user defaults correctly."""
    
    def test_project_overrides_user(self, tmp_path, monkeypatch):
        """Project defaults should override user defaults."""
        # Create temp ~/.chorais/config.yaml (user)
        chorais_dir = tmp_path / ".chorais"
        chorais_dir.mkdir()
        user_config = chorais_dir / "config.yaml"
        user_config.write_text("""
defaults:
  persona:
    metadata:
      model: "user-model"
      temperature: 0.1
      max_tokens: 1000
""")
        
        # Create temp ./chorais.yaml (project)
        project_config = tmp_path / "chorais.yaml"
        project_config.write_text("""
defaults:
  persona:
    metadata:
      model: "project-model"
      max_tokens: 2000
""")
        
        # Patch Path.home() to return temp directory
        monkeypatch.setenv("HOME", str(tmp_path))
        
        # Create registry and load
        registry = DefaultsRegistry()
        registry.load_from_files(project_config_path=project_config)
        
        # Verify merging: project overrides user, user fills gaps
        persona_defaults = registry.get_persona_metadata_defaults()
        assert persona_defaults.get("model") == "project-model"  # Project override
        assert persona_defaults.get("temperature") == 0.1  # User value (project didn't override)
        assert persona_defaults.get("max_tokens") == 2000  # Project override
    
    def test_empty_user_with_project(self, tmp_path, monkeypatch):
        """Should use project defaults if user config empty."""
        # Create temp ~/.chorais/config.yaml (empty)
        chorais_dir = tmp_path / ".chorais"
        chorais_dir.mkdir()
        user_config = chorais_dir / "config.yaml"
        user_config.write_text("defaults: {}")
        
        # Create temp ./chorais.yaml (project with values)
        project_config = tmp_path / "chorais.yaml"
        project_config.write_text("""
defaults:
  persona:
    metadata:
      model: "project-model"
      temperature: 0.5
""")
        
        # Patch Path.home()
        monkeypatch.setenv("HOME", str(tmp_path))
        
        # Load
        registry = DefaultsRegistry()
        registry.load_from_files(project_config_path=project_config)
        
        # Should have project values
        persona_defaults = registry.get_persona_metadata_defaults()
        assert persona_defaults.get("model") == "project-model"
        assert persona_defaults.get("temperature") == 0.5


class TestPersonaMetadataExtraction:
    """Test extracting persona metadata defaults from registry."""
    
    def test_persona_metadata_extracted(self, tmp_path):
        """Should extract persona.metadata from config."""
        config_file = tmp_path / "chorais.yaml"
        config_file.write_text("""
defaults:
  persona:
    metadata:
      model: "gpt-4-turbo"
      temperature: 0.3
      max_tokens: 8192
      custom_field: "value"
""")
        
        registry = DefaultsRegistry()
        registry.load_from_files(project_config_path=config_file)
        
        persona_defaults = registry.get_persona_metadata_defaults()
        assert persona_defaults.get("model") == "gpt-4-turbo"
        assert persona_defaults.get("temperature") == 0.3
        assert persona_defaults.get("max_tokens") == 8192
        assert persona_defaults.get("custom_field") == "value"
    
    def test_persona_metadata_empty_when_missing(self, tmp_path):
        """Should return empty dict if persona.metadata missing."""
        config_file = tmp_path / "chorais.yaml"
        config_file.write_text("defaults: {}")
        
        registry = DefaultsRegistry()
        registry.load_from_files(project_config_path=config_file)
        
        persona_defaults = registry.get_persona_metadata_defaults()
        assert persona_defaults == {}


class TestGracefulDegradation:
    """Test graceful fallback when PyYAML missing."""
    
    def test_pyyaml_missing_raises_error(self, tmp_path, monkeypatch):
        """If PyYAML missing and config file present, should raise helpful error."""
        config_file = tmp_path / "chorais.yaml"
        config_file.write_text("defaults: {}")
        
        # Mock PyYAML as missing
        monkeypatch.setattr("chord.defaults.HAS_YAML", False)
        
        registry = DefaultsRegistry()
        with pytest.raises(RuntimeError, match="PyYAML not installed"):
            registry.load_from_files(project_config_path=config_file)
    
    def test_pyyaml_missing_with_no_config_ok(self, tmp_path, monkeypatch):
        """If PyYAML missing but no config files, should be OK."""
        # Ensure no config files exist
        monkeypatch.setenv("HOME", str(tmp_path))
        
        # Mock PyYAML as missing
        monkeypatch.setattr("chord.defaults.HAS_YAML", False)
        
        # Should not raise error if no config files
        registry = DefaultsRegistry()
        registry.load_from_files(project_config_path=tmp_path / "nonexistent.yaml")
        # No assertion needed - if it doesn't raise, test passes
    
    def test_malformed_yaml_raises_error(self, tmp_path):
        """Malformed YAML should raise helpful error."""
        config_file = tmp_path / "chorais.yaml"
        config_file.write_text("defaults: [invalid: yaml: format:")
        
        registry = DefaultsRegistry()
        with pytest.raises(RuntimeError, match="Malformed YAML"):
            registry.load_from_files(project_config_path=config_file)


class TestBackwardCompatibility:
    """Test backward compatibility with load_from_config()."""
    
    def test_load_from_config_still_works(self):
        """Old load_from_config() method should still work."""
        config_data = {
            "defaults": {
                "persona": {
                    "metadata": {
                        "model": "old-api-model",
                        "temperature": 0.25,
                    }
                }
            }
        }
        
        registry = DefaultsRegistry()
        registry.load_from_config(config_data)
        
        persona_defaults = registry.get_persona_metadata_defaults()
        assert persona_defaults.get("model") == "old-api-model"
        assert persona_defaults.get("temperature") == 0.25
    
    def test_load_from_config_and_files_independent(self, tmp_path):
        """load_from_config() and load_from_files() should use same storage."""
        config_data = {
            "defaults": {
                "persona": {
                    "metadata": {
                        "model": "dict-model",
                    }
                }
            }
        }
        
        registry1 = DefaultsRegistry()
        registry1.load_from_config(config_data)
        
        config_file = tmp_path / "chorais.yaml"
        config_file.write_text("""
defaults:
  persona:
    metadata:
      model: "file-model"
""")
        
        registry2 = DefaultsRegistry()
        registry2.load_from_files(project_config_path=config_file)
        
        # Both registries should have their respective values
        assert registry1.get_persona_metadata_defaults().get("model") == "dict-model"
        assert registry2.get_persona_metadata_defaults().get("model") == "file-model"


class TestGlobalSingleton:
    """Test global defaults registry singleton."""
    
    def test_get_defaults_returns_singleton(self):
        """get_defaults() should return same singleton across calls."""
        defaults1 = get_defaults()
        defaults2 = get_defaults()
        assert defaults1 is defaults2
    
    def test_load_defaults_updates_global(self, tmp_path):
        """load_defaults() should update the global singleton."""
        config_file = tmp_path / "chorais.yaml"
        config_file.write_text("""
defaults:
  persona:
    metadata:
      model: "global-model"
""")
        
        # Reset to ensure clean state
        reset_defaults()
        
        # Load defaults
        load_defaults(project_config_path=config_file)
        
        # get_defaults() should reflect the loaded values
        registry = get_defaults()
        persona_defaults = registry.get_persona_metadata_defaults()
        assert persona_defaults.get("model") == "global-model"


class TestConfigSources:
    """Test get_config_sources() debug method."""
    
    def test_config_sources_recorded(self, tmp_path, monkeypatch):
        """get_config_sources() should return paths that were loaded."""
        # Create temp ~/.chorais/config.yaml
        chorais_dir = tmp_path / ".chorais"
        chorais_dir.mkdir()
        user_config = chorais_dir / "config.yaml"
        user_config.write_text("defaults: {}")
        
        # Create temp ./chorais.yaml
        project_config = tmp_path / "chorais.yaml"
        project_config.write_text("defaults: {}")
        
        # Patch Path.home()
        monkeypatch.setenv("HOME", str(tmp_path))
        
        # Load
        registry = DefaultsRegistry()
        registry.load_from_files(project_config_path=project_config)
        
        # Check sources
        sources = registry.get_config_sources()
        assert sources["user_config"] == user_config
        assert sources["project_config"] == project_config
    
    def test_config_sources_none_when_missing(self, tmp_path, monkeypatch):
        """get_config_sources() should show None for missing files."""
        monkeypatch.setenv("HOME", str(tmp_path))
        
        registry = DefaultsRegistry()
        registry.load_from_files(project_config_path=tmp_path / "nonexistent.yaml")
        
        sources = registry.get_config_sources()
        assert sources["user_config"] is None
        assert sources["project_config"] is None


class TestSerialization:
    """Test to_dict() and to_json() methods."""
    
    def test_to_dict_includes_persona_metadata(self, tmp_path):
        """to_dict() should include persona metadata."""
        config_file = tmp_path / "chorais.yaml"
        config_file.write_text("""
defaults:
  persona:
    metadata:
      model: "test-model"
""")
        
        registry = DefaultsRegistry()
        registry.load_from_files(project_config_path=config_file)
        
        result = registry.to_dict()
        assert result["persona"]["metadata"]["model"] == "test-model"
    
    def test_to_json_is_valid(self, tmp_path):
        """to_json() should produce valid JSON."""
        config_file = tmp_path / "chorais.yaml"
        config_file.write_text("""
defaults:
  persona:
    metadata:
      model: "test-model"
      temperature: 0.5
""")
        
        registry = DefaultsRegistry()
        registry.load_from_files(project_config_path=config_file)
        
        json_str = registry.to_json()
        parsed = json.loads(json_str)
        
        assert parsed["persona"]["metadata"]["model"] == "test-model"
        assert parsed["persona"]["metadata"]["temperature"] == 0.5


class TestIntegrationWithPersonaValidator:
    """Test integration with PersonaMetadataValidator from assembly_lowering."""
    
    def test_validator_uses_registry_defaults(self, tmp_path):
        """PersonaMetadataValidator should use registry defaults."""
        from chord.pipeline_v2.assembly_lowering import PersonaMetadataValidator
        
        # Setup registry with test defaults
        config_file = tmp_path / "chorais.yaml"
        config_file.write_text("""
defaults:
  persona:
    metadata:
      model: "registry-model"
      temperature: 0.4
""")
        
        registry = DefaultsRegistry()
        registry.load_from_files(project_config_path=config_file)
        
        # Mock get_defaults to return test registry (it's imported inside the method)
        with patch('chord.defaults.get_defaults') as mock_get:
            mock_get.return_value = registry
            
            # Validate empty metadata → should use registry defaults
            result = PersonaMetadataValidator.validate({})
            
            assert result["model"] == "registry-model"
            assert result["temperature"] == 0.4
    
    def test_validator_explicit_overrides_registry(self, tmp_path):
        """Explicit metadata should override registry defaults."""
        from chord.pipeline_v2.assembly_lowering import PersonaMetadataValidator
        
        # Setup registry
        config_file = tmp_path / "chorais.yaml"
        config_file.write_text("""
defaults:
  persona:
    metadata:
      model: "registry-model"
      temperature: 0.4
""")
        
        registry = DefaultsRegistry()
        registry.load_from_files(project_config_path=config_file)
        
        # Mock get_defaults (it's imported inside the method)
        with patch('chord.defaults.get_defaults') as mock_get:
            mock_get.return_value = registry
            
            # Validate with explicit value → should override
            result = PersonaMetadataValidator.validate({
                "temperature": 0.9
            })
            
            assert result["model"] == "registry-model"  # From registry
            assert result["temperature"] == 0.9  # Explicit override


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
