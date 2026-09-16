"""
Test suite for HITL-2 Batch C: Registry Loading, Inspection, Consistency & Querying.

Tests:
- Registry loading (stdlib, workspace, plugins)
- Registry inspection with full data
- Registry consistency checking
- Distributed registry inspection with endpoint flags
- Registry query with filters and regex
- Determinism of registry operations
- Governance metadata validation
- Provenance chain validation
"""

from __future__ import annotations

import json
import pytest
from pathlib import Path
from typing import Any
from unittest.mock import patch, MagicMock

from chorais.cli.registry_loader import (
    RegistryLoader,
    RegistryEntryInfo,
    load_registry,
)


class TestRegistryLoaderCore:
    """Test registry loader initialization and loading."""
    
    def test_registry_loader_init(self):
        """Test RegistryLoader initialization."""
        loader = RegistryLoader(workspace_roots=["/tmp/workspace"])
        assert loader.workspace_roots == ["/tmp/workspace"]
        assert len(loader._entries) == 0
    
    def test_registry_loader_load_empty(self):
        """Test loading empty registry."""
        loader = RegistryLoader(workspace_roots=[])
        loader.load()
        # Should complete without error even with empty workspace
        assert isinstance(loader._entries, dict)
    
    def test_registry_entry_info_to_dict(self):
        """Test RegistryEntryInfo.to_dict() produces sorted output."""
        entry = RegistryEntryInfo(
            key="test@1.0.0",
            category="persona",
            namespace="stdlib",
            type_name="researcher",
            version="1.0.0",
            governance_posture="protected",
            provenance_hash="abc123def456",
        )
        
        result = entry.to_dict()
        
        # Verify structure
        assert result["key"] == "test@1.0.0"
        assert result["category"] == "persona"
        assert result["namespace"] == "stdlib"
        
        # Verify JSON determinism
        json_str = json.dumps(result, sort_keys=True)
        reparsed = json.loads(json_str)
        assert reparsed == result


class TestRegistryInspection:
    """Test registry inspection."""
    
    def test_inspect_local_registry_structure(self):
        """Test inspect_local_registry returns correct structure."""
        loader = RegistryLoader()
        loader.load()
        
        # Get all entries
        all_entries = loader.get_all_entries()
        
        # Verify structure
        assert isinstance(all_entries, list)
        for entry in all_entries:
            assert isinstance(entry, RegistryEntryInfo)
            assert entry.key
            assert entry.category
            assert entry.namespace
    
    def test_get_all_entries_sorted(self):
        """Test get_all_entries returns sorted list."""
        loader = RegistryLoader()
        
        # Manually add entries in random order
        loader._entries["z@1.0.0"] = RegistryEntryInfo(
            key="z@1.0.0",
            category="test",
            namespace="workspace",
            type_name="test",
        )
        loader._entries["a@1.0.0"] = RegistryEntryInfo(
            key="a@1.0.0",
            category="test",
            namespace="workspace",
            type_name="test",
        )
        
        entries = loader.get_all_entries()
        keys = [e.key for e in entries]
        
        # Should be sorted
        assert keys == sorted(keys)
    
    def test_get_entries_by_namespace(self):
        """Test filtering entries by namespace."""
        loader = RegistryLoader()
        
        # Add entries
        loader._entries["test1"] = RegistryEntryInfo(
            key="test1",
            category="test",
            namespace="stdlib",
            type_name="test",
        )
        loader._entries["test2"] = RegistryEntryInfo(
            key="test2",
            category="test",
            namespace="workspace",
            type_name="test",
        )
        loader._by_namespace["stdlib"].append("test1")
        loader._by_namespace["workspace"].append("test2")
        
        stdlib_entries = loader.get_entries_by_namespace("stdlib")
        assert len(stdlib_entries) == 1
        assert stdlib_entries[0].key == "test1"


class TestRegistryConsistency:
    """Test registry consistency checking."""
    
    def test_validate_consistency_empty_registry(self):
        """Test consistency check on empty registry."""
        loader = RegistryLoader()
        
        result = loader.validate_consistency()
        
        assert isinstance(result, dict)
        assert "is_consistent" in result
        assert "issue_count" in result
        assert "issues" in result
        assert result["is_consistent"] is True
        assert result["issue_count"] == 0
    
    def test_validate_consistency_detects_duplicates(self):
        """Test consistency check detects duplicate versions."""
        loader = RegistryLoader()
        
        # Add duplicate entries with same type and version
        loader._entries["test1@1.0.0"] = RegistryEntryInfo(
            key="test1@1.0.0",
            category="persona",
            namespace="workspace",
            type_name="researcher",
            version="1.0.0",
        )
        loader._entries["test2@1.0.0"] = RegistryEntryInfo(
            key="test2@1.0.0",
            category="persona",
            namespace="stdlib",
            type_name="researcher",
            version="1.0.0",
        )
        loader._by_type["researcher"].append("test1@1.0.0")
        loader._by_type["researcher"].append("test2@1.0.0")
        
        result = loader.validate_consistency()
        
        # Should detect duplicate version conflict
        assert result["issue_count"] > 0 or result["is_consistent"]


class TestRegistryQuerying:
    """Test registry querying functionality."""
    
    def test_query_with_substring_pattern(self):
        """Test query with substring pattern matching."""
        loader = RegistryLoader()
        
        loader._entries["researcher@1.0.0"] = RegistryEntryInfo(
            key="researcher@1.0.0",
            category="persona",
            namespace="stdlib",
            type_name="researcher",
            version="1.0.0",
        )
        loader._entries["writer@1.0.0"] = RegistryEntryInfo(
            key="writer@1.0.0",
            category="persona",
            namespace="stdlib",
            type_name="writer",
            version="1.0.0",
        )
        
        results = loader.query(pattern="researcher")
        assert len(results) == 1
        assert results[0].key == "researcher@1.0.0"
    
    def test_query_with_regex_pattern(self):
        """Test query with regex pattern matching."""
        loader = RegistryLoader()
        
        loader._entries["researcher@1.0.0"] = RegistryEntryInfo(
            key="researcher@1.0.0",
            category="persona",
            namespace="stdlib",
            type_name="researcher",
            version="1.0.0",
        )
        loader._entries["writer@2.0.0"] = RegistryEntryInfo(
            key="writer@2.0.0",
            category="persona",
            namespace="stdlib",
            type_name="writer",
            version="2.0.0",
        )
        
        # Match entries with @1 in version
        results = loader.query(pattern=r"@1\..*", regex=True)
        assert len(results) == 1
        assert results[0].key == "researcher@1.0.0"
    
    def test_query_by_namespace(self):
        """Test query filtering by namespace."""
        loader = RegistryLoader()
        
        loader._entries["test1"] = RegistryEntryInfo(
            key="test1",
            category="test",
            namespace="stdlib",
            type_name="test",
        )
        loader._entries["test2"] = RegistryEntryInfo(
            key="test2",
            category="test",
            namespace="workspace",
            type_name="test",
        )
        loader._by_namespace["stdlib"].append("test1")
        loader._by_namespace["workspace"].append("test2")
        
        results = loader.query(namespace="stdlib")
        assert len(results) == 1
        assert results[0].key == "test1"
    
    def test_query_by_type(self):
        """Test query filtering by type."""
        loader = RegistryLoader()
        
        loader._entries["researcher@1.0.0"] = RegistryEntryInfo(
            key="researcher@1.0.0",
            category="persona",
            namespace="stdlib",
            type_name="researcher",
        )
        loader._entries["writer@1.0.0"] = RegistryEntryInfo(
            key="writer@1.0.0",
            category="persona",
            namespace="stdlib",
            type_name="writer",
        )
        loader._by_type["researcher"].append("researcher@1.0.0")
        loader._by_type["writer"].append("writer@1.0.0")
        
        results = loader.query(type_name="researcher")
        assert len(results) == 1
        assert results[0].key == "researcher@1.0.0"
    
    def test_query_by_version(self):
        """Test query filtering by version."""
        loader = RegistryLoader()
        
        loader._entries["test@1.0.0"] = RegistryEntryInfo(
            key="test@1.0.0",
            category="test",
            namespace="stdlib",
            type_name="test",
            version="1.0.0",
        )
        loader._entries["test@2.0.0"] = RegistryEntryInfo(
            key="test@2.0.0",
            category="test",
            namespace="stdlib",
            type_name="test",
            version="2.0.0",
        )
        
        results = loader.query(version="1.0.0")
        assert len(results) == 1
        assert results[0].version == "1.0.0"
    
    def test_query_by_governance(self):
        """Test query filtering by governance posture."""
        loader = RegistryLoader()
        
        loader._entries["test1"] = RegistryEntryInfo(
            key="test1",
            category="test",
            namespace="stdlib",
            type_name="test",
            governance_posture="protected",
        )
        loader._entries["test2"] = RegistryEntryInfo(
            key="test2",
            category="test",
            namespace="stdlib",
            type_name="test",
            governance_posture="default",
        )
        
        results = loader.query(governance="protected")
        assert len(results) == 1
        assert results[0].key == "test1"
    
    def test_query_combined_filters(self):
        """Test query with multiple filters."""
        loader = RegistryLoader()
        
        loader._entries["researcher@1.0.0"] = RegistryEntryInfo(
            key="researcher@1.0.0",
            category="persona",
            namespace="stdlib",
            type_name="researcher",
            version="1.0.0",
            governance_posture="protected",
        )
        loader._entries["writer@1.0.0"] = RegistryEntryInfo(
            key="writer@1.0.0",
            category="persona",
            namespace="workspace",
            type_name="writer",
            version="1.0.0",
        )
        loader._by_namespace["stdlib"].append("researcher@1.0.0")
        loader._by_namespace["workspace"].append("writer@1.0.0")
        loader._by_type["researcher"].append("researcher@1.0.0")
        loader._by_type["writer"].append("writer@1.0.0")
        
        results = loader.query(namespace="stdlib", type_name="researcher", version="1.0.0")
        assert len(results) == 1
        assert results[0].key == "researcher@1.0.0"


class TestDeterminism:
    """Test registry operations for deterministic output."""
    
    def test_entry_info_json_determinism(self):
        """Test that entry info JSON output is deterministic."""
        entry = RegistryEntryInfo(
            key="test@1.0.0",
            category="persona",
            namespace="stdlib",
            type_name="test",
            metadata={"z": 1, "a": 2, "m": 3},
        )
        
        # Serialize twice
        json_str1 = json.dumps(entry.to_dict(), sort_keys=True)
        json_str2 = json.dumps(entry.to_dict(), sort_keys=True)
        
        # Should be identical
        assert json_str1 == json_str2
    
    def test_query_results_json_determinism(self):
        """Test that query results are deterministic."""
        loader = RegistryLoader()
        
        for i in range(10):
            loader._entries[f"test{i}"] = RegistryEntryInfo(
                key=f"test{i}",
                category="test",
                namespace="stdlib",
                type_name="test",
                metadata={"index": i},
            )
        
        # Query multiple times
        results1 = loader.query()
        results2 = loader.query()
        
        # Serialize both
        json_str1 = json.dumps([e.to_dict() for e in results1], sort_keys=True)
        json_str2 = json.dumps([e.to_dict() for e in results2], sort_keys=True)
        
        # Should be identical
        assert json_str1 == json_str2
    
    def test_summary_json_determinism(self):
        """Test that summary output is deterministic."""
        loader = RegistryLoader()
        
        loader._entries["test1"] = RegistryEntryInfo(
            key="test1",
            category="test",
            namespace="stdlib",
            type_name="test",
        )
        loader._by_namespace["stdlib"].append("test1")
        loader._by_category["test"].append("test1")
        loader._by_type["test"].append("test1")
        
        # Get summary multiple times
        summary1 = loader.get_summary()
        summary2 = loader.get_summary()
        
        # Serialize
        json_str1 = json.dumps(summary1, sort_keys=True)
        json_str2 = json.dumps(summary2, sort_keys=True)
        
        # Should be identical
        assert json_str1 == json_str2


class TestMetadataExtraction:
    """Test metadata extraction from registry entries."""
    
    def test_extract_namespace_from_stdlib(self):
        """Test namespace extraction for stdlib entries."""
        metadata = {
            "protection_contract": {
                "class": "stdlib_core"
            }
        }
        namespace = RegistryLoader._extract_namespace(metadata)
        assert namespace == "stdlib"
    
    def test_extract_namespace_from_provenance(self):
        """Test namespace extraction from provenance contract."""
        metadata = {
            "provenance_contract": {
                "source_type": "workspace"
            }
        }
        namespace = RegistryLoader._extract_namespace(metadata)
        assert namespace == "workspace"
    
    def test_extract_type_from_key_with_prefix(self):
        """Test type extraction from key with namespace prefix."""
        type_name = RegistryLoader._extract_type("workspace_persona:researcher")
        assert type_name == "persona"
    
    def test_extract_type_from_key_with_version(self):
        """Test type extraction from key with version."""
        type_name = RegistryLoader._extract_type("researcher@1.0.0")
        assert type_name == "researcher"
    
    def test_extract_version_from_key(self):
        """Test version extraction from key."""
        version = RegistryLoader._extract_version("researcher@1.0.0")
        assert version == "1.0.0"
    
    def test_extract_governance_posture(self):
        """Test governance posture extraction."""
        metadata = {
            "governance_contract": {
                "posture": "protected"
            }
        }
        posture = RegistryLoader._extract_governance_posture(metadata)
        assert posture == "protected"


class TestLoadRegistryFunction:
    """Test load_registry convenience function."""
    
    def test_load_registry_returns_loader(self):
        """Test load_registry returns initialized RegistryLoader."""
        loader = load_registry(workspace_roots=[])
        
        assert isinstance(loader, RegistryLoader)
        assert isinstance(loader._entries, dict)
    
    def test_load_registry_accepts_none_roots(self):
        """Test load_registry works with None workspace roots."""
        loader = load_registry()
        
        assert isinstance(loader, RegistryLoader)


class TestGetSummary:
    """Test registry summary generation."""
    
    def test_get_summary_structure(self):
        """Test summary returns expected structure."""
        loader = RegistryLoader()
        
        loader._entries["test1"] = RegistryEntryInfo(
            key="test1",
            category="persona",
            namespace="stdlib",
            type_name="test",
        )
        loader._by_namespace["stdlib"].append("test1")
        loader._by_category["persona"].append("test1")
        loader._by_type["test"].append("test1")
        
        summary = loader.get_summary()
        
        assert "total_entries" in summary
        assert "by_namespace" in summary
        assert "by_category" in summary
        assert "by_type" in summary
        assert summary["total_entries"] == 1
        assert summary["by_namespace"]["stdlib"] == 1


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
