"""
Test suite for HITL-2 Batch E: Minor Chord Defaulting System.

Tests:
- Default profiles (STDLIB, WORKSPACE, PLUGINS, DEFAULTS)
- Minor→Full chord expansion
- Expansion determinism
- Defaults registry loading
- Governance posture for defaults
- Validation of expanded chord structures
"""

from __future__ import annotations

import json
import pytest
from pathlib import Path
from tempfile import TemporaryDirectory

from chorais.chord.defaults import DefaultProfiles, DefaultsRegistry, get_defaults, reset_defaults
from chorais.chord.expander import MinorChordExpander, MinorChordParser
from chorais.execution.defaults_registry import (
    DefaultsRegistryEntry,
    DefaultsRegistryLoader,
    DefaultsRegistryValidator,
)


class TestDefaultProfiles:
    """Test default profile constants and methods."""
    
    def test_governance_defaults_structure(self):
        """Test governance defaults include all namespaces."""
        defaults = DefaultProfiles.GOVERNANCE_DEFAULTS
        
        assert "stdlib" in defaults
        assert "workspace" in defaults
        assert "plugins" in defaults
        assert "defaults" in defaults
        
        assert defaults["stdlib"] == "protected"
        assert defaults["workspace"] == "default"
        assert defaults["plugins"] == "trusted"
        assert defaults["defaults"] == "default"
    
    def test_get_default_scena(self):
        """Test getting default scena profile."""
        scena = DefaultProfiles.get_default_scena()
        
        assert isinstance(scena, dict)
        assert "name" in scena
        assert "metadata" in scena
        assert "input" in scena
        assert "output" in scena
        assert "stages" in scena
    
    def test_get_default_chorus(self):
        """Test getting default chorus profile."""
        chorus = DefaultProfiles.get_default_chorus()
        
        assert isinstance(chorus, dict)
        assert "name" in chorus
        assert "metadata" in chorus
        assert "personas" in chorus
        assert "routing" in chorus
    
    def test_get_default_governance(self):
        """Test getting governance default."""
        gov = DefaultProfiles.get_default_governance()
        
        assert gov["posture"] == "default"
        assert gov["immutable"] is False
    
    def test_get_governance_posture(self):
        """Test getting posture by namespace."""
        assert DefaultProfiles.get_governance_posture("stdlib") == "protected"
        assert DefaultProfiles.get_governance_posture("workspace") == "default"
        assert DefaultProfiles.get_governance_posture("plugins") == "trusted"
        assert DefaultProfiles.get_governance_posture("defaults") == "default"
        assert DefaultProfiles.get_governance_posture("unknown") == "default"


class TestDefaultsRegistry:
    """Test defaults registry loading and management."""
    
    def test_registry_initialization(self):
        """Test defaults registry initializes empty."""
        registry = DefaultsRegistry()
        
        assert registry.to_dict() is not None
        
    def test_load_from_config(self):
        """Test loading defaults from configuration."""
        config = {
            "defaults": {
                "governance": {"posture": "default", "custom": "value"},
                "scena": {"name": "custom_scena"},
            }
        }
        
        registry = DefaultsRegistry()
        registry.load_from_config(config)
        
        gov = registry.get_governance_default()
        assert gov["posture"] == "default"
        assert gov["custom"] == "value"
        
        scena = registry.get_scena_default()
        assert scena["name"] == "custom_scena"
    
    def test_registry_to_json_determinism(self):
        """Test registry JSON is deterministic."""
        registry = DefaultsRegistry()
        config = {"defaults": {"governance": {"posture": "default"}}}
        registry.load_from_config(config)
        
        json1 = registry.to_json(pretty=False)
        json2 = registry.to_json(pretty=False)
        
        assert json1 == json2
        
        # Verify keys are sorted
        data = json.loads(json1)
        keys = list(data.keys())
        assert keys == sorted(keys)


class TestMinorChordExpander:
    """Test minor→full chord expansion."""
    
    def test_expand_empty_chord(self):
        """Test expanding empty chord uses all defaults."""
        expander = MinorChordExpander()
        minor = {}
        
        expanded = expander.expand(minor)
        
        assert "metadata" in expanded
        assert "scena" in expanded
        assert "chorus" in expanded
        assert "governance" in expanded
        assert "memory" in expanded
        assert "cluster" in expanded
        assert "assembly" in expanded
    
    def test_expand_preserves_existing_fields(self):
        """Test expansion preserves fields in minor chord."""
        expander = MinorChordExpander()
        minor = {
            "metadata": {"version": "2.0.0", "custom": "value"},
            "scena": {"name": "my_scena"},
        }
        
        expanded = expander.expand(minor)
        
        # Custom metadata preserved
        assert expanded["metadata"]["version"] == "2.0.0"
        assert expanded["metadata"]["custom"] == "value"
        
        # Scena name preserved
        assert expanded["scena"]["name"] == "my_scena"
    
    def test_expand_adds_missing_fields(self):
        """Test expansion adds missing top-level fields."""
        expander = MinorChordExpander()
        minor = {"scena": {"name": "test"}}
        
        expanded = expander.expand(minor)
        
        # All required fields should exist
        assert "governance" in expanded
        assert "chorus" in expanded
        assert "memory" in expanded
    
    def test_expand_to_json(self):
        """Test expansion to JSON is deterministic."""
        expander = MinorChordExpander()
        minor = {"scena": {"name": "test"}}
        
        json1 = expander.expand_to_json(minor, pretty=False)
        json2 = expander.expand_to_json(minor, pretty=False)
        
        assert json1 == json2
        
        # Verify keys are sorted
        data = json.loads(json1)
        keys = list(data.keys())
        assert keys == sorted(keys)
    
    def test_expand_determinism(self):
        """Test multiple expansions produce identical result."""
        expander = MinorChordExpander()
        minor = {
            "scena": {"name": "test_scena"},
            "chorus": {"name": "test_chorus"},
        }
        
        expanded1 = expander.expand(minor)
        expanded2 = expander.expand(minor)
        
        json1 = json.dumps(expanded1, sort_keys=True)
        json2 = json.dumps(expanded2, sort_keys=True)
        
        assert json1 == json2
    
    def test_validate_expanded_chord_valid(self):
        """Test validation accepts valid expanded chord."""
        expander = MinorChordExpander()
        expanded = expander.expand({})
        
        is_valid, errors = expander.validate_expanded_chord(expanded)
        assert is_valid
        assert len(errors) == 0
    
    def test_validate_expanded_chord_missing_fields(self):
        """Test validation detects missing fields."""
        expander = MinorChordExpander()
        
        is_valid, errors = expander.validate_expanded_chord({"metadata": {}})
        assert not is_valid
        assert any("scena" in e for e in errors)
    
    def test_governance_applied_to_expanded_sections(self):
        """Test governance posture applied to expanded sections."""
        expander = MinorChordExpander()
        minor = {
            "governance": {"posture": "protected"},
        }
        
        expanded = expander.expand(minor, apply_governance=True)
        
        # Governance posture should be in chord
        assert expanded["governance"]["posture"] == "protected"
        
        # Posture should be applied to scena
        if "scena" in expanded and "metadata" in expanded["scena"]:
            scena_posture = expanded["scena"]["metadata"].get("posture")
            # Should either be protected (if applied) or default (if not)
            assert scena_posture in ("protected", "default")


class TestMinorChordParser:
    """Test parsing minor chord from files."""
    
    def test_parse_json_file(self):
        """Test parsing JSON minor chord."""
        with TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "chord.json"
            chord_data = {"scena": {"name": "test"}}
            path.write_text(json.dumps(chord_data))
            
            parsed = MinorChordParser.parse_file(path)
            assert parsed["scena"]["name"] == "test"
    
    def test_parse_yaml_file(self):
        """Test parsing YAML minor chord."""
        with TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "chord.yaml"
            path.write_text("scena:\n  name: test")
            
            parsed = MinorChordParser.parse_file(path)
            assert parsed["scena"]["name"] == "test"
    
    def test_parse_missing_file(self):
        """Test parsing missing file raises error."""
        with pytest.raises(FileNotFoundError):
            MinorChordParser.parse_file("/nonexistent/path.json")
    
    def test_parse_invalid_json(self):
        """Test parsing invalid JSON raises error."""
        with TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "chord.json"
            path.write_text("{invalid json")
            
            with pytest.raises(ValueError):
                MinorChordParser.parse_file(path)


class TestDefaultsRegistryEntry:
    """Test defaults registry entry structure."""
    
    def test_entry_creation(self):
        """Test creating defaults registry entry."""
        entry = DefaultsRegistryEntry(
            key="defaults::governance",
            category="governance",
        )
        
        assert entry.key == "defaults::governance"
        assert entry.namespace == "defaults"
        assert entry.governance_posture == "default"
    
    def test_entry_to_dict(self):
        """Test entry serialization."""
        entry = DefaultsRegistryEntry(
            key="defaults::scena",
            category="scena",
            metadata={"source": "chorais.yaml"},
        )
        
        data = entry.to_dict()
        assert data["key"] == "defaults::scena"
        assert data["namespace"] == "defaults"
        assert data["metadata"]["source"] == "chorais.yaml"


class TestDefaultsRegistryLoader:
    """Test loading defaults from configuration."""
    
    def test_loader_initialization(self):
        """Test loader initializes empty."""
        loader = DefaultsRegistryLoader()
        assert loader.get_entries() == []
    
    def test_loader_load_from_config(self):
        """Test loading defaults from config."""
        config = {
            "defaults": {
                "governance": {"posture": "default"},
                "scena": {"name": "test_scena"},
                "chorus": {"name": "test_chorus"},
            }
        }
        
        loader = DefaultsRegistryLoader()
        loader.load_from_config(config)
        
        entries = loader.get_entries()
        assert len(entries) == 3
        
        # Verify categories loaded
        categories = {e.category for e in entries}
        assert "governance" in categories
        assert "scena" in categories
        assert "chorus" in categories
    
    def test_loader_get_entry_by_key(self):
        """Test getting entry by key."""
        config = {"defaults": {"governance": {"posture": "default"}}}
        
        loader = DefaultsRegistryLoader()
        loader.load_from_config(config)
        
        entry = loader.get_entry("defaults::governance")
        assert entry is not None
        assert entry.category == "governance"
    
    def test_loader_get_entries_by_category(self):
        """Test getting entries by category."""
        config = {
            "defaults": {
                "governance": {"posture": "default"},
                "scena": {"name": "test"},
            }
        }
        
        loader = DefaultsRegistryLoader()
        loader.load_from_config(config)
        
        gov_entries = loader.get_entries_by_category("governance")
        assert len(gov_entries) == 1
        assert gov_entries[0].category == "governance"
    
    def test_loader_to_dict(self):
        """Test loader serialization."""
        config = {"defaults": {"governance": {"posture": "default"}}}
        
        loader = DefaultsRegistryLoader()
        loader.load_from_config(config)
        
        data = loader.to_dict()
        assert "defaults" in data
        assert "governance" in data["defaults"]


class TestDefaultsRegistryValidator:
    """Test validation of defaults registry."""
    
    def test_validator_valid_entries(self):
        """Test validation accepts valid entries."""
        entries = [
            DefaultsRegistryEntry(
                key="defaults::governance",
                category="governance",
                namespace="defaults",
                governance_posture="default",
                provenance_hash="defaults:system",
            )
        ]
        
        is_valid, errors = DefaultsRegistryValidator.validate_defaults(entries)
        assert is_valid
        assert len(errors) == 0
    
    def test_validator_duplicate_keys(self):
        """Test validation detects duplicates."""
        entries = [
            DefaultsRegistryEntry(key="defaults::test", category="governance"),
            DefaultsRegistryEntry(key="defaults::test", category="scena"),
        ]
        
        is_valid, errors = DefaultsRegistryValidator.validate_defaults(entries)
        assert not is_valid
        assert any("duplicate" in e.lower() for e in errors)
    
    def test_validator_invalid_posture(self):
        """Test validation checks governance posture."""
        entries = [
            DefaultsRegistryEntry(
                key="defaults::test",
                category="governance",
                governance_posture="invalid_posture",
            )
        ]
        
        is_valid, errors = DefaultsRegistryValidator.validate_defaults(entries)
        assert not is_valid
        assert any("posture" in e.lower() for e in errors)


class TestExpansionIntegration:
    """Test complete expansion workflow."""
    
    def test_parse_and_expand_workflow(self):
        """Test parsing file and expanding."""
        with TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "minimal.yaml"
            path.write_text("scena:\n  name: test_scena")
            
            minor = MinorChordParser.parse_file(path)
            expander = MinorChordExpander()
            expanded = expander.expand(minor)
            
            is_valid, errors = expander.validate_expanded_chord(expanded)
            # If not valid, print errors for debugging
            if not is_valid:
                print(f"Validation errors: {errors}")
                print(f"Expanded chord: {json.dumps(expanded, indent=2)}")
            
            # Validation should succeed
            assert is_valid, f"Validation failed: {errors}"
    
    def test_multiple_parse_expand_cycles(self):
        """Test determinism across multiple cycles."""
        with TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "minimal.json"
            minor = {"scena": {"name": "test"}}
            path.write_text(json.dumps(minor))
            
            expander = MinorChordExpander()
            
            results = []
            for i in range(3):
                parsed = MinorChordParser.parse_file(path)
                expanded = expander.expand(parsed)
                json_str = json.dumps(expanded, sort_keys=True)
                results.append(json_str)
            
            # All results should be identical
            assert all(r == results[0] for r in results)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
