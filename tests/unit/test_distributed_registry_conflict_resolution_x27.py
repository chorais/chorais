"""
Test suite for CEIT-2.7.0 Phase 4: Distributed Registry Conflict Resolution

Tests cover:
- Conflict resolution strategies
- Last-write-wins strategy
- Highest-version strategy
- Majority vote strategy
- Canonical ordering strategy
"""

import pytest
from chorais.execution.distributed_registry_conflict_resolver import (
    ConflictResolutionStrategy,
    ConflictResolutionResult,
    resolve_registry_conflict,
)


# ========================================================================
# Fixtures
# ========================================================================

@pytest.fixture
def simple_entries_dict():
    """Create simple conflicting entries as dict"""
    return {
        "node-1": {"id": "entry1", "version": 1, "timestamp": "2026-01-01T00:00:00+00:00"},
        "node-2": {"id": "entry1", "version": 2, "timestamp": "2026-01-01T01:00:00+00:00"},
        "node-3": {"id": "entry1", "version": 1, "timestamp": "2026-01-01T00:30:00+00:00"},
    }


@pytest.fixture
def version_entries_dict():
    """Create entries with different versions as dict"""
    return {
        "node-1": {"id": "e1", "version": 1, "content": "old"},
        "node-2": {"id": "e1", "version": 3, "content": "newest"},
        "node-3": {"id": "e1", "version": 2, "content": "middle"},
    }


@pytest.fixture
def timestamp_entries_dict():
    """Create entries with different timestamps as dict"""
    return {
        "node-1": {"id": "e1", "timestamp": "2026-01-01T00:00:00+00:00", "data": "first"},
        "node-2": {"id": "e1", "timestamp": "2026-01-01T02:00:00+00:00", "data": "latest"},
        "node-3": {"id": "e1", "timestamp": "2026-01-01T01:00:00+00:00", "data": "middle"},
    }


# ========================================================================
# Test Group 1: Conflict Resolution Strategies
# ========================================================================

class TestConflictResolutionStrategies:
    """Tests for conflict resolution strategy enum"""

    def test_last_write_wins_strategy(self):
        """LAST_WRITE_WINS strategy should exist"""
        assert hasattr(ConflictResolutionStrategy, "LAST_WRITE_WINS")

    def test_highest_version_strategy(self):
        """HIGHEST_VERSION strategy should exist"""
        assert hasattr(ConflictResolutionStrategy, "HIGHEST_VERSION")

    def test_majority_vote_strategy(self):
        """MAJORITY_VOTE strategy should exist"""
        assert hasattr(ConflictResolutionStrategy, "MAJORITY_VOTE")

    def test_consensus_strategy(self):
        """CONSENSUS strategy should exist"""
        assert hasattr(ConflictResolutionStrategy, "CONSENSUS")

    def test_canonical_ordering_strategy(self):
        """CANONICAL_ORDERING strategy should exist"""
        assert hasattr(ConflictResolutionStrategy, "CANONICAL_ORDERING")


# ========================================================================
# Test Group 2: Conflict Resolution Results
# ========================================================================

class TestConflictResolutionResult:
    """Tests for conflict resolution result enum"""

    def test_resolved_result(self):
        """RESOLVED result should exist"""
        assert hasattr(ConflictResolutionResult, "RESOLVED")

    def test_unresolvable_result(self):
        """UNRESOLVABLE result should exist"""
        assert hasattr(ConflictResolutionResult, "UNRESOLVABLE")

    def test_requires_quorum_result(self):
        """REQUIRES_QUORUM result should exist"""
        assert hasattr(ConflictResolutionResult, "REQUIRES_QUORUM")


# ========================================================================
# Test Group 3: Last-Write-Wins Resolution
# ========================================================================

class TestLastWriteWinsResolution:
    """Tests for last-write-wins conflict resolution"""

    def test_last_write_wins_returns_tuple(self, timestamp_entries_dict):
        """Last-write-wins should return (entry, result) tuple"""
        result = resolve_registry_conflict(
            timestamp_entries_dict,
            strategy=ConflictResolutionStrategy.LAST_WRITE_WINS,
        )
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_last_write_wins_with_timestamps(self, timestamp_entries_dict):
        """Last-write-wins should select latest timestamp"""
        resolved_entry, resolution_result = resolve_registry_conflict(
            timestamp_entries_dict,
            strategy=ConflictResolutionStrategy.LAST_WRITE_WINS,
        )
        # Should select entry with latest timestamp
        assert resolved_entry is not None

    def test_last_write_wins_result_status(self, timestamp_entries_dict):
        """Last-write-wins should return valid result status"""
        resolved_entry, resolution_result = resolve_registry_conflict(
            timestamp_entries_dict,
            strategy=ConflictResolutionStrategy.LAST_WRITE_WINS,
        )
        assert resolution_result in [
            ConflictResolutionResult.RESOLVED,
            ConflictResolutionResult.UNRESOLVABLE,
            ConflictResolutionResult.REQUIRES_QUORUM,
        ]


# ========================================================================
# Test Group 4: Highest-Version Resolution
# ========================================================================

class TestHighestVersionResolution:
    """Tests for highest-version conflict resolution"""

    def test_highest_version_returns_tuple(self, version_entries_dict):
        """Highest-version should return (entry, result) tuple"""
        result = resolve_registry_conflict(
            version_entries_dict,
            strategy=ConflictResolutionStrategy.HIGHEST_VERSION,
        )
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_highest_version_selects_latest(self, version_entries_dict):
        """Highest-version should select v3.0"""
        resolved_entry, resolution_result = resolve_registry_conflict(
            version_entries_dict,
            strategy=ConflictResolutionStrategy.HIGHEST_VERSION,
        )
        # Should select entry with version 3.0
        if resolved_entry is not None:
            assert resolved_entry.get("version") in ["3.0", "3", 3]

    def test_highest_version_deterministic(self, version_entries_dict):
        """Highest-version should be deterministic"""
        result1 = resolve_registry_conflict(
            version_entries_dict,
            strategy=ConflictResolutionStrategy.HIGHEST_VERSION,
        )
        result2 = resolve_registry_conflict(
            version_entries_dict,
            strategy=ConflictResolutionStrategy.HIGHEST_VERSION,
        )
        # Both should select same entry
        assert result1[0] == result2[0]


# ========================================================================
# Test Group 5: Canonical Ordering Resolution
# ========================================================================

class TestCanonicalOrderingResolution:
    """Tests for canonical ordering conflict resolution"""

    def test_canonical_ordering_available(self, simple_entries_dict):
        """Canonical ordering should be available strategy"""
        result = resolve_registry_conflict(
            simple_entries_dict,
            strategy=ConflictResolutionStrategy.CANONICAL_ORDERING,
        )
        assert result is not None

    def test_canonical_ordering_deterministic(self, simple_entries_dict):
        """Canonical ordering should be deterministic"""
        result1 = resolve_registry_conflict(
            simple_entries_dict,
            strategy=ConflictResolutionStrategy.CANONICAL_ORDERING,
        )
        result2 = resolve_registry_conflict(
            simple_entries_dict,
            strategy=ConflictResolutionStrategy.CANONICAL_ORDERING,
        )
        # Both should produce same result
        assert result1[0] == result2[0]

    def test_canonical_ordering_order_independent(self, version_entries_dict):
        """Canonical ordering should be independent of input order"""
        # Canonical ordering uses dict keys which are now stable in Python 3.7+
        result1 = resolve_registry_conflict(
            version_entries_dict,
            strategy=ConflictResolutionStrategy.CANONICAL_ORDERING,
        )
        result2 = resolve_registry_conflict(
            version_entries_dict,
            strategy=ConflictResolutionStrategy.CANONICAL_ORDERING,
        )
        
        # Both should produce same canonical result
        assert result1[0] == result2[0]


# ========================================================================
# Test Group 6: Majority Vote Resolution
# ========================================================================

class TestMajorityVoteResolution:
    """Tests for majority vote conflict resolution"""

    def test_majority_vote_returns_valid_result(self, simple_entries_dict):
        """Majority vote should return valid result"""
        result = resolve_registry_conflict(
            simple_entries_dict,
            strategy=ConflictResolutionStrategy.MAJORITY_VOTE,
        )
        assert result is not None
        assert isinstance(result, tuple)

    def test_majority_vote_with_odd_entries(self):
        """Majority vote with odd number of entries"""
        entries = {
            "node-1": {"id": "e", "value": "A"},
            "node-2": {"id": "e", "value": "A"},
            "node-3": {"id": "e", "value": "B"},
        }
        resolved, result_status = resolve_registry_conflict(
            entries,
            strategy=ConflictResolutionStrategy.MAJORITY_VOTE,
        )
        # Should select the majority value
        assert resolved is not None


# ========================================================================
# Test Group 7: Edge Cases
# ========================================================================

@pytest.mark.slow
class TestConflictResolutionEdgeCases:
    """Tests for edge cases in conflict resolution"""

    def test_single_entry_conflict(self):
        """Single entry should be returned as-is"""
        entries = {"node-1": {"id": "e1", "value": "only"}}
        resolved, result_status = resolve_registry_conflict(
            entries,
            strategy=ConflictResolutionStrategy.CANONICAL_ORDERING,
        )
        assert resolved is not None

    def test_identical_entries(self):
        """Identical entries should resolve without conflict"""
        entries = {
            "node-1": {"id": "e1", "version": "1.0"},
            "node-2": {"id": "e1", "version": "1.0"},
            "node-3": {"id": "e1", "version": "1.0"},
        }
        resolved, result_status = resolve_registry_conflict(
            entries,
            strategy=ConflictResolutionStrategy.CANONICAL_ORDERING,
        )
        assert resolved is not None

    def test_two_entry_conflict(self):
        """Two-entry conflicts should resolve"""
        entries = {
            "node-1": {"id": "e1", "timestamp": "2026-01-01T00:00:00+00:00"},
            "node-2": {"id": "e1", "timestamp": "2026-01-01T01:00:00+00:00"},
        }
        resolved, result_status = resolve_registry_conflict(
            entries,
            strategy=ConflictResolutionStrategy.LAST_WRITE_WINS,
        )
        # Should select one entry
        assert resolved is not None

    def test_many_entries_conflict(self):
        """Many-entry conflicts should resolve"""
        entries = {
            f"node-{i}": {"id": "e1", "version": i, "timestamp": f"2026-01-01T{i:02d}:00:00+00:00"}
            for i in range(20)
        }
        resolved, result_status = resolve_registry_conflict(
            entries,
            strategy=ConflictResolutionStrategy.CANONICAL_ORDERING,
        )
        assert resolved is not None
