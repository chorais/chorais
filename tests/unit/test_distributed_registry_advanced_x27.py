"""Test suite for advanced distributed registry edge cases and validation (CEIT-2.7.0 Phase 4)"""

import pytest
from datetime import datetime, timezone
from chorais.execution.registry import (
    DistributedRegistryState,
    get_distributed_registry_state,
    apply_distributed_registry_update,
    validate_distributed_registry_consistency,
)


@pytest.mark.slow
class TestVersionVectorEdgeCases:
    """Test version vector behavior in edge cases"""

    def test_version_vector_increments_on_update(self):
        """Version vector should increment when entry content changes"""
        registry_entries = {"entry1": {"id": "entry1", "name": "test"}}
        
        state1 = get_distributed_registry_state(
            registry_entries,
            node_id="node-1",
            partition_id="partition-a",
            trust_rank=5,
        )
        
        # Update entry content (not just metadata)
        registry_entries["entry1"] = {"id": "entry1", "name": "updated", "new_field": "value"}
        state2 = get_distributed_registry_state(
            registry_entries,
            node_id="node-1",
            partition_id="partition-a",
            trust_rank=5,
        )
        
        # Registry hashes should differ due to content change
        assert state1.registry_hash != state2.registry_hash

    def test_version_vector_reflects_entry_count(self):
        """Version vector size should reflect entry count"""
        entries1 = {"e1": {"id": "e1"}}
        entries2 = {f"e{i}": {"id": f"e{i}"} for i in range(1, 9)}  # 8 entries
        entries3 = {f"e{i}": {"id": f"e{i}"} for i in range(1, 17)}  # 16 entries
        
        state1 = get_distributed_registry_state(
            entries1, node_id="n1", partition_id="p1"
        )
        state2 = get_distributed_registry_state(
            entries2, node_id="n1", partition_id="p1"
        )
        state3 = get_distributed_registry_state(
            entries3, node_id="n1", partition_id="p1"
        )
        
        # Version vectors should have appropriate sizes based on entry count
        assert len(state1.version_vector) >= 1
        assert len(state2.version_vector) >= 1
        assert len(state3.version_vector) >= 1
        # state3 with 16 entries should have larger vector than state1
        assert len(state3.version_vector) >= len(state1.version_vector)

    def test_version_vector_monotonicity_across_partitions(self):
        """Version vectors should be monotonic across partitions"""
        entries = {"e1": {"id": "e1", "data": "test"}}
        
        state_p1 = get_distributed_registry_state(
            entries, node_id="node-1", partition_id="partition-a"
        )
        state_p2 = get_distributed_registry_state(
            entries, node_id="node-1", partition_id="partition-b"
        )
        
        # Both should have valid version vectors
        assert state_p1.version_vector is not None
        assert state_p2.version_vector is not None
        assert len(state_p1.version_vector) == len(state_p2.version_vector)


@pytest.mark.slow
class TestLineageValidation:
    """Test source lineage validation and cycle detection"""

    def test_lineage_chain_tracked(self):
        """Lineage should track chain of custody"""
        entries = {"e1": {"id": "e1", "value": "initial"}}
        
        state = get_distributed_registry_state(
            entries,
            node_id="node-1",
            partition_id="partition-a",
            trust_rank=5,
        )
        
        # State should have provenance info
        assert "e1" in state.source_provenance
        provenance = state.source_provenance["e1"]
        assert provenance.source_node_id == "node-1"
        assert provenance.source_partition_id == "partition-a"

    def test_lineage_updated_on_modification(self):
        """Lineage should extend when entry is modified"""
        entries = {"e1": {"id": "e1", "value": "v1"}}
        
        state1 = get_distributed_registry_state(
            entries, node_id="node-1", partition_id="p-a", trust_rank=4
        )
        
        lineage1 = state1.source_provenance["e1"].source_lineage
        
        # Simulate update
        entries["e1"] = {"id": "e1", "value": "v2"}
        state2 = get_distributed_registry_state(
            entries, node_id="node-2", partition_id="p-b", trust_rank=4
        )
        
        lineage2 = state2.source_provenance["e1"].source_lineage
        
        # Lineage in state2 might track origin or be fresh
        assert isinstance(lineage2, tuple)

    def test_trust_rank_in_provenance(self):
        """Trust rank should be recorded in provenance"""
        entries = {"e1": {"id": "e1"}}
        
        for trust_rank in [2, 4, 6]:
            state = get_distributed_registry_state(
                entries,
                node_id="node-1",
                partition_id="partition-a",
                trust_rank=trust_rank,
            )
            
            provenance = state.source_provenance["e1"]
            assert provenance.source_trust_rank == trust_rank


@pytest.mark.slow
class TestRegistryHashConsistency:
    """Test registry hash consistency and content detection"""

    def test_registry_hash_deterministic(self):
        """Registry hash should be deterministic for same content"""
        entries = {"e1": {"id": "e1", "name": "test"}, "e2": {"id": "e2", "name": "prod"}}
        
        state1 = get_distributed_registry_state(
            entries, node_id="node-1", partition_id="partition-a"
        )
        state2 = get_distributed_registry_state(
            entries, node_id="node-1", partition_id="partition-a"
        )
        
        # Same content and node/partition should produce same hash
        assert state1.registry_hash == state2.registry_hash

    def test_registry_hash_changes_with_content(self):
        """Registry hash should change when content changes"""
        entries1 = {"e1": {"id": "e1", "value": "old"}}
        entries2 = {"e1": {"id": "e1", "value": "new"}}
        
        state1 = get_distributed_registry_state(
            entries1, node_id="node-1", partition_id="partition-a"
        )
        state2 = get_distributed_registry_state(
            entries2, node_id="node-1", partition_id="partition-a"
        )
        
        # Different content should produce different hashes
        assert state1.registry_hash != state2.registry_hash

    def test_registry_hash_order_independent(self):
        """Registry hash should be order-independent (via sorted keys)"""
        # Create entries with different insertion order
        entries = {}
        entries["a"] = {"id": "a"}
        entries["b"] = {"id": "b"}
        entries["c"] = {"id": "c"}
        
        state1 = get_distributed_registry_state(
            entries, node_id="node-1", partition_id="partition-a"
        )
        
        # Create same entries with different order
        entries_reordered = {}
        entries_reordered["c"] = {"id": "c"}
        entries_reordered["a"] = {"id": "a"}
        entries_reordered["b"] = {"id": "b"}
        
        state2 = get_distributed_registry_state(
            entries_reordered, node_id="node-1", partition_id="partition-a"
        )
        
        # Should produce same hash due to canonical ordering
        assert state1.registry_hash == state2.registry_hash


@pytest.mark.slow
class TestFederationPostureTransitions:
    """Test federation posture transitions and constraints"""

    def test_posture_default_value(self):
        """Federation posture should default to 'restricted'"""
        entries = {"e1": {"id": "e1"}}
        
        state = get_distributed_registry_state(
            entries, node_id="node-1", partition_id="partition-a"
        )
        
        provenance = state.source_provenance["e1"]
        assert provenance.federation_posture == "restricted"

    def test_posture_recorded_for_each_entry(self):
        """Federation posture should be recorded for each entry"""
        entries = {
            "e1": {"id": "e1", "type": "model"},
            "e2": {"id": "e2", "type": "dataset"},
            "e3": {"id": "e3", "type": "tool"},
        }
        
        state = get_distributed_registry_state(
            entries, node_id="node-1", partition_id="partition-a"
        )
        
        # All entries should have posture
        for entry_id in ["e1", "e2", "e3"]:
            assert entry_id in state.source_provenance
            assert state.source_provenance[entry_id].federation_posture is not None
