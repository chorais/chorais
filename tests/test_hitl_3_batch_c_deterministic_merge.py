"""
HITL-3 Batch C: Deterministic Profile Merge Tests
Tests for deterministic profile merge across runs and nodes.
"""

import json
import pytest
from typing import Dict, Any, List, Tuple

from chorais.runtime.deterministic_merge import (
    DeterministicProfileMerge,
    ProfileMergeTrace,
    merge_profiles,
    merge_with_defaults,
    validate_determinism,
)


class TestDeterministicProfileMerge:
    """Test deterministic profile merging."""
    
    def test_profile_merge_deterministic_key_ordering(self):
        """Test that profile merge produces sorted keys."""
        merger = DeterministicProfileMerge()
        
        profiles = [
            ("base", {"z": 1, "a": 2, "m": 3}),
            ("override", {"b": 4, "a": 5}),
        ]
        
        merged, trace = merger.merge_governance_profiles(profiles)
        
        # Keys should be sorted
        keys = list(merged.keys())
        assert keys == sorted(keys)
        assert keys == ["a", "b", "m", "z"]
    
    def test_profile_merge_deterministic_across_runs(self):
        """Test that same merge produces identical output across runs."""
        profiles = [
            ("base", {"key1": "value1", "key2": "value2"}),
            ("override", {"key3": "value3"}),
        ]
        
        # Run merge twice
        merged1 = merge_profiles(profiles)
        merged2 = merge_profiles(profiles)
        
        # Should be identical
        assert merged1 == merged2
        
        # JSON should be identical
        json1 = json.dumps(merged1, sort_keys=True)
        json2 = json.dumps(merged2, sort_keys=True)
        assert json1 == json2
    
    def test_profile_merge_conflict_resolution(self):
        """Test that conflicts are resolved deterministically."""
        merger = DeterministicProfileMerge()
        
        profiles = [
            ("base", {"key1": "base_value", "shared": "from_base"}),
            ("override", {"key2": "override_value", "shared": "from_override"}),
        ]
        
        merged, trace = merger.merge_governance_profiles(profiles)
        
        # Override (last in list) should win
        assert merged["shared"] == "from_override"
        
        # Conflict should be tracked
        assert "shared" in trace.conflicts_resolved
        conflict = trace.conflicts_resolved["shared"]
        assert conflict[2] == "override"
    
    def test_profile_merge_trace_determinism(self):
        """Test that merge trace is deterministic."""
        profiles = [
            ("profile1", {"a": 1}),
            ("profile2", {"b": 2}),
            ("profile3", {"c": 3}),
        ]
        
        merger1 = DeterministicProfileMerge()
        _, trace1 = merger1.merge_governance_profiles(profiles)
        
        merger2 = DeterministicProfileMerge()
        _, trace2 = merger2.merge_governance_profiles(profiles)
        
        # Traces should have same structure
        assert trace1.operation == trace2.operation
        assert trace1.merge_order == trace2.merge_order
        assert trace1.source_profiles == trace2.source_profiles
    
    def test_posture_defaults_merge(self):
        """Test posture defaults merge."""
        merger = DeterministicProfileMerge()
        
        defaults = {"timeout": 30, "retries": 3, "level": "default"}
        overrides = {"timeout": 60, "rate_limit": 100}
        
        merged, trace = merger.merge_posture_defaults(
            defaults,
            overrides,
            "my_posture@1.0",
        )
        
        # Merged should have all keys with overrides taking precedence
        assert merged["timeout"] == 60
        assert merged["retries"] == 3
        assert merged["rate_limit"] == 100
        assert merged["level"] == "default"
        
        # Keys should be sorted
        keys = list(merged.keys())
        assert keys == sorted(keys)
    
    def test_governance_inheritance(self):
        """Test governance inheritance with defaults."""
        merger = DeterministicProfileMerge()
        
        entity_gov = {"timeout": 60}
        parent_gov = {"retries": 5, "timeout": 30}
        default_gov = {"retries": 3, "rate_limit": 100}
        
        merged, trace = merger.resolve_governance_inheritance(
            entity_gov,
            parent_gov,
            default_gov,
            "persona",
        )
        
        # Entity should override parent (entity is last in the list)
        assert merged["timeout"] == 60
        # Parent should override default for retries
        assert merged["retries"] == 5
        # Default should provide rate_limit
        assert merged["rate_limit"] == 100
        
        # Should be sorted
        assert list(merged.keys()) == sorted(merged.keys())
    
    def test_nested_profile_merge(self):
        """Test merging nested profile structures."""
        merger = DeterministicProfileMerge()
        
        profiles = [
            ("base", {
                "security": {"level": "medium", "encryption": "aes256"},
                "performance": {"cache": True},
            }),
            ("override", {
                "security": {"level": "high"},
                "performance": {"cache": False, "threads": 4},
            }),
        ]
        
        merged, trace = merger.merge_governance_profiles(profiles)
        
        # Both top-level keys should be present
        assert "security" in merged
        assert "performance" in merged
        
        # Override comes last in the list, so override profile has highest precedence
        # Nested dicts are replaced entirely when merging
        assert merged["security"]["level"] == "high"
        assert merged["performance"]["cache"] is False


class TestMergeConflictTracking:
    """Test conflict tracking in merges."""
    
    def test_conflict_tracking_records_sources(self):
        """Test that conflict tracking records both sources."""
        merger = DeterministicProfileMerge()
        
        profiles = [
            ("source_a", {"key": "value_a"}),
            ("source_b", {"key": "value_b"}),
        ]
        
        merged, trace = merger.merge_governance_profiles(profiles)
        
        assert "key" in trace.conflicts_resolved
        tracked_conflict = trace.conflicts_resolved["key"]
        # Should track both values and resolution method
        assert len(tracked_conflict) == 3
        assert tracked_conflict[2] == "override"
    
    def test_no_conflict_when_values_equal(self):
        """Test that equal values don't create conflicts."""
        merger = DeterministicProfileMerge()
        
        profiles = [
            ("a", {"key": "value"}),
            ("b", {"key": "value"}),
        ]
        
        merged, trace = merger.merge_governance_profiles(profiles)
        
        # No conflict should be recorded since values are equal
        assert "key" not in trace.conflicts_resolved or not trace.conflicts_resolved["key"]


class TestDeterminismValidation:
    """Test determinism validation."""
    
    def test_validate_determinism_same_result(self):
        """Test validation passes for deterministic merges."""
        profiles = [
            ("profile1", {"a": 1, "b": 2}),
            ("profile2", {"c": 3}),
        ]
        
        def merge_fn():
            return merge_profiles(profiles)
        
        is_deterministic, differences = validate_determinism(merge_fn)
        
        assert is_deterministic is True
        assert len(differences) == 0
    
    def test_merge_with_defaults_deterministic(self):
        """Test merge_with_defaults is deterministic."""
        base = {"override_key": "override_value", "shared": "base"}
        defaults = {"default_key": "default_value", "shared": "default"}
        
        def merge_fn():
            return merge_with_defaults(base, defaults)
        
        is_deterministic, differences = validate_determinism(merge_fn)
        
        assert is_deterministic is True
        assert len(differences) == 0


class TestProfileMergeTrace:
    """Test profile merge tracing."""
    
    def test_trace_has_all_fields(self):
        """Test that trace has all required fields."""
        merger = DeterministicProfileMerge()
        
        profiles = [
            ("profile1", {"key": "value"}),
        ]
        
        merged, trace = merger.merge_governance_profiles(profiles)
        
        # Check trace fields
        assert trace.operation is not None
        assert trace.source_profiles == ["profile1"]
        assert trace.merge_order == ["profile1"]
        assert isinstance(trace.conflicts_resolved, dict)
        assert trace.provenance_chain == ["profile1"]
    
    def test_trace_to_dict_deterministic(self):
        """Test trace.to_dict() produces sorted output."""
        merger = DeterministicProfileMerge()
        
        profiles = [
            ("z_profile", {"z": 1}),
            ("a_profile", {"a": 2}),
        ]
        
        merged, trace = merger.merge_governance_profiles(profiles)
        
        trace_dict = trace.to_dict()
        
        # Check that keys are sorted
        keys = list(trace_dict.keys())
        assert keys == sorted(keys)
        
        # Check that lists are sorted where appropriate
        assert trace_dict["source_profiles"] == sorted(trace_dict["source_profiles"])
        assert trace_dict["merge_order"] == sorted(trace_dict["merge_order"])


class TestProfileMergeEdgeCases:
    """Test edge cases in profile merge."""
    
    def test_empty_profiles(self):
        """Test merging empty profiles."""
        merger = DeterministicProfileMerge()
        
        profiles = [
            ("empty1", {}),
            ("empty2", {}),
        ]
        
        merged, trace = merger.merge_governance_profiles(profiles)
        
        assert merged == {}
    
    def test_single_profile(self):
        """Test merging single profile."""
        merger = DeterministicProfileMerge()
        
        profiles = [
            ("single", {"key": "value"}),
        ]
        
        merged, trace = merger.merge_governance_profiles(profiles)
        
        assert merged == {"key": "value"}
    
    def test_null_values_in_profile(self):
        """Test profiles with None/null values."""
        merger = DeterministicProfileMerge()
        
        profiles = [
            ("base", {"key1": None, "key2": "value"}),
            ("override", {"key1": "value"}),
        ]
        
        merged, trace = merger.merge_governance_profiles(profiles)
        
        # Override (last in list) should replace None
        assert merged["key1"] == "value"
        assert merged["key2"] == "value"
    
    def test_numeric_values_in_profile(self):
        """Test numeric values are preserved."""
        merger = DeterministicProfileMerge()
        
        profiles = [
            ("base", {"int": 42, "float": 3.14}),
        ]
        
        merged, trace = merger.merge_governance_profiles(profiles)
        
        assert merged["int"] == 42
        assert merged["float"] == 3.14
        assert isinstance(merged["int"], int)
        assert isinstance(merged["float"], float)


class TestMultipleProfileMerge:
    """Test merging multiple profiles."""
    
    def test_three_profile_merge(self):
        """Test merging three profiles with precedence."""
        merger = DeterministicProfileMerge()
        
        # Precedence order: defaults (lowest) < workspace < override (highest)
        profiles = [
            ("defaults", {"a": 1, "b": 1, "c": 1}),
            ("workspace", {"b": 2, "c": 2}),
            ("override", {"c": 3}),
        ]
        
        merged, trace = merger.merge_governance_profiles(profiles)
        
        # Last profile has highest precedence
        assert merged["a"] == 1  # Only in defaults
        assert merged["b"] == 2  # Override from workspace
        assert merged["c"] == 3  # Override from override
    
    def test_many_profiles_deterministic(self):
        """Test merging many profiles is deterministic."""
        profiles = [
            (f"profile{i}", {f"key{i}": i})
            for i in range(10)
        ]
        
        merged1 = merge_profiles(profiles)
        merged2 = merge_profiles(profiles)
        
        # Should be identical
        json1 = json.dumps(merged1, sort_keys=True)
        json2 = json.dumps(merged2, sort_keys=True)
        assert json1 == json2
        
        # Should have all keys
        for i in range(10):
            assert f"key{i}" in merged1


@pytest.mark.slow
class TestProfileMergeDeterminismComprehensive:
    """Comprehensive determinism tests."""
    
    def test_profile_merge_100_iterations(self):
        """Test profile merge is deterministic over 100 iterations."""
        profiles = [
            ("base", {"x": 1, "y": 2, "z": 3}),
            ("override", {"y": 20, "w": 4}),
        ]
        
        results = []
        for _ in range(100):
            merged = merge_profiles(profiles)
            json_result = json.dumps(merged, sort_keys=True)
            results.append(json_result)
        
        # All results should be identical
        assert len(set(results)) == 1, "Profile merge not deterministic"
    
    def test_large_profile_merge(self):
        """Test merging large profiles."""
        base = {f"key{i}": f"value{i}" for i in range(1000)}
        override = {f"key{i}": f"override{i}" for i in range(500, 1000)}
        
        profiles = [("base", base), ("override", override)]
        
        merged1 = merge_profiles(profiles)
        merged2 = merge_profiles(profiles)
        
        # Should be identical
        assert merged1 == merged2
        
        # All keys should be present
        assert len(merged1) == 1000
        
        # Keys should be sorted
        keys = list(merged1.keys())
        assert keys == sorted(keys)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
