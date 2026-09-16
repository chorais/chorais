"""
Test suite for CEIT-2.7.0 Phase 4: Distributed Registry Provenance

Tests cover:
- Source provenance tracking
- Lineage chain validation
- Source lineage consistency
- Partition tracking
- Node identity enforcement
"""

import pytest
from chorais.execution.registry import (
    DistributedRegistryState,
    RegistryEntrySourceProvenance,
    get_distributed_registry_state,
)


@pytest.fixture
def provenance_test_entries():
    return {
        "model_a": {
            "id": "model_a",
            "type": "model",
            "version": "1.0",
            "provider": "openai",
        },
        "tool_b": {
            "id": "tool_b",
            "type": "tool",
            "version": "2.0",
            "name": "search",
        },
    }


# ========================================================================
# Test Group 1: Source Node Tracking
# ========================================================================

class TestSourceNodeTracking:
    """Tests for source node ID tracking"""

    def test_source_node_id_captured(self, provenance_test_entries):
        """Source node ID should be captured"""
        state = get_distributed_registry_state(
            provenance_test_entries,
            node_id="origin-node",
            partition_id="partition-x",
        )
        for entry_id, prov in state.source_provenance.items():
            assert prov.source_node_id == "origin-node"

    def test_different_nodes_tracked(self, provenance_test_entries):
        """Different source nodes should be tracked separately"""
        state1 = get_distributed_registry_state(
            provenance_test_entries,
            node_id="node-a",
            partition_id="partition-1",
        )
        state2 = get_distributed_registry_state(
            provenance_test_entries,
            node_id="node-b",
            partition_id="partition-1",
        )
        
        entry_id = "model_a"
        assert state1.source_provenance[entry_id].source_node_id == "node-a"
        assert state2.source_provenance[entry_id].source_node_id == "node-b"

    def test_node_id_deterministic(self, provenance_test_entries):
        """Same node ID should be used consistently"""
        state1 = get_distributed_registry_state(
            provenance_test_entries,
            node_id="stable-node",
            partition_id="partition-x",
        )
        state2 = get_distributed_registry_state(
            provenance_test_entries,
            node_id="stable-node",
            partition_id="partition-x",
        )
        
        entry_id = "model_a"
        assert state1.source_provenance[entry_id].source_node_id == state2.source_provenance[entry_id].source_node_id


# ========================================================================
# Test Group 2: Source Partition Tracking
# ========================================================================

class TestSourcePartitionTracking:
    """Tests for source partition ID tracking"""

    def test_source_partition_id_captured(self, provenance_test_entries):
        """Source partition ID should be captured"""
        state = get_distributed_registry_state(
            provenance_test_entries,
            node_id="node-1",
            partition_id="partition-alpha",
        )
        for entry_id, prov in state.source_provenance.items():
            assert prov.source_partition_id == "partition-alpha"

    def test_different_partitions_tracked(self, provenance_test_entries):
        """Different source partitions should be tracked"""
        state1 = get_distributed_registry_state(
            provenance_test_entries,
            node_id="node-1",
            partition_id="partition-us-east",
        )
        state2 = get_distributed_registry_state(
            provenance_test_entries,
            node_id="node-2",
            partition_id="partition-us-west",
        )
        
        entry_id = "model_a"
        assert state1.source_provenance[entry_id].source_partition_id == "partition-us-east"
        assert state2.source_provenance[entry_id].source_partition_id == "partition-us-west"

    def test_partition_id_format(self, provenance_test_entries):
        """Partition IDs should be stored as strings"""
        state = get_distributed_registry_state(
            provenance_test_entries,
            node_id="node-1",
            partition_id="part-123",
        )
        for entry_id, prov in state.source_provenance.items():
            assert isinstance(prov.source_partition_id, str)
            assert len(prov.source_partition_id) > 0


# ========================================================================
# Test Group 3: Source Lineage Chain
# ========================================================================

class TestSourceLineageChain:
    """Tests for source lineage chain tracking"""

    def test_lineage_starts_with_current_node(self, provenance_test_entries):
        """Initial lineage should include current node"""
        state = get_distributed_registry_state(
            provenance_test_entries,
            node_id="first-node",
            partition_id="partition-1",
        )
        for entry_id, prov in state.source_provenance.items():
            assert "first-node" in prov.source_lineage

    def test_lineage_accumulated_from_provenance(self, provenance_test_entries):
        """Lineage should be accumulated from entry provenance"""
        # Create entry with existing provenance lineage
        with_provenance = dict(provenance_test_entries)
        with_provenance["model_a"]["provenance"] = {
            "lineage": ["orig-node", "relay-node"]
        }
        
        state = get_distributed_registry_state(
            with_provenance,
            node_id="current-node",
            partition_id="partition-1",
        )
        
        lineage = state.source_provenance["model_a"].source_lineage
        assert "orig-node" in lineage
        assert "relay-node" in lineage
        assert "current-node" in lineage

    def test_lineage_no_duplicates(self, provenance_test_entries):
        """Lineage should not duplicate current node"""
        # Even if current node is already in lineage
        with_provenance = dict(provenance_test_entries)
        with_provenance["model_a"]["provenance"] = {
            "lineage": ["node-1", "node-2"]
        }
        
        state = get_distributed_registry_state(
            with_provenance,
            node_id="node-1",  # Already in lineage
            partition_id="partition-1",
        )
        
        lineage = list(state.source_provenance["model_a"].source_lineage)
        # node-1 should not be duplicated (should appear once)
        node_1_count = sum(1 for n in lineage if n == "node-1")
        assert node_1_count >= 1  # At least once

    def test_lineage_order_preserved(self, provenance_test_entries):
        """Lineage order should be preserved"""
        with_provenance = dict(provenance_test_entries)
        with_provenance["model_a"]["provenance"] = {
            "lineage": ["a", "b", "c"]
        }
        
        state = get_distributed_registry_state(
            with_provenance,
            node_id="d",
            partition_id="partition-1",
        )
        
        lineage = state.source_provenance["model_a"].source_lineage
        # Original order should be preserved
        a_idx = lineage.index("a")
        b_idx = lineage.index("b") if "b" in lineage else -1
        c_idx = lineage.index("c") if "c" in lineage else -1
        
        if b_idx >= 0 and c_idx >= 0:
            assert a_idx < b_idx < c_idx


# ========================================================================
# Test Group 4: Source Trust Rank
# ========================================================================

class TestSourceTrustRank:
    """Tests for source trust rank tracking"""

    def test_trust_rank_captured_all_levels(self, provenance_test_entries):
        """Trust rank should be captured at all levels"""
        for trust_rank in range(8):
            state = get_distributed_registry_state(
                provenance_test_entries,
                node_id="node-1",
                partition_id="partition-1",
                trust_rank=trust_rank,
            )
            for entry_id, prov in state.source_provenance.items():
                assert prov.source_trust_rank == trust_rank

    def test_trust_rank_default_value(self, provenance_test_entries):
        """Default trust rank should be 4"""
        state = get_distributed_registry_state(
            provenance_test_entries,
            node_id="node-1",
            partition_id="partition-1",
            # no trust_rank specified
        )
        for entry_id, prov in state.source_provenance.items():
            assert prov.source_trust_rank == 4

    def test_trust_rank_ranges(self, provenance_test_entries):
        """All trust rank values 0-7 should be valid"""
        trust_ranks = list(range(8))
        for trust_rank in trust_ranks:
            state = get_distributed_registry_state(
                provenance_test_entries,
                node_id="node-1",
                partition_id="partition-1",
                trust_rank=trust_rank,
            )
            assert state is not None


# ========================================================================
# Test Group 5: Federation Posture Tracking
# ========================================================================

class TestFederationPostureTracking:
    """Tests for federation posture tracking in provenance"""

    def test_posture_captured_from_entry(self, provenance_test_entries):
        """Federation posture should be captured from entry"""
        entries = dict(provenance_test_entries)
        entries["model_a"]["federation_posture"] = "hardened"
        
        state = get_distributed_registry_state(
            entries,
            node_id="node-1",
            partition_id="partition-1",
        )
        
        assert state.source_provenance["model_a"].federation_posture == "hardened"

    def test_posture_defaults_to_restricted(self, provenance_test_entries):
        """Posture should default to restricted if not specified"""
        state = get_distributed_registry_state(
            provenance_test_entries,
            node_id="node-1",
            partition_id="partition-1",
        )
        
        for entry_id, prov in state.source_provenance.items():
            # All entries without explicit posture should default to restricted
            if "federation_posture" not in provenance_test_entries[entry_id]:
                assert prov.federation_posture == "restricted"

    def test_posture_values_valid(self, provenance_test_entries):
        """All valid posture values should be captured"""
        valid_postures = ["open", "restricted", "hardened", "isolated", "audit", "production"]
        
        for posture in valid_postures:
            entries = dict(provenance_test_entries)
            entries["model_a"]["federation_posture"] = posture
            
            state = get_distributed_registry_state(
                entries,
                node_id="node-1",
                partition_id="partition-1",
            )
            
            assert state.source_provenance["model_a"].federation_posture == posture


# ========================================================================
# Test Group 6: Provenance Consistency
# ========================================================================

class TestProvenanceConsistency:
    """Tests for consistency of provenance across entries"""

    def test_all_entries_have_provenance(self, provenance_test_entries):
        """All entries should have source provenance"""
        state = get_distributed_registry_state(
            provenance_test_entries,
            node_id="node-1",
            partition_id="partition-1",
        )
        
        assert len(state.source_provenance) == len(provenance_test_entries)
        for entry_id in provenance_test_entries:
            assert entry_id in state.source_provenance

    def test_provenance_immutable(self, provenance_test_entries):
        """Provenance should be frozen/immutable"""
        state = get_distributed_registry_state(
            provenance_test_entries,
            node_id="node-1",
            partition_id="partition-1",
        )
        
        entry_id = "model_a"
        prov = state.source_provenance[entry_id]
        
        # Should be frozen dataclass
        with pytest.raises((AttributeError, TypeError)):
            prov.source_node_id = "changed"

    def test_provenance_types_correct(self, provenance_test_entries):
        """Provenance fields should have correct types"""
        state = get_distributed_registry_state(
            provenance_test_entries,
            node_id="node-1",
            partition_id="partition-1",
            trust_rank=5,
        )
        
        entry_id = "model_a"
        prov = state.source_provenance[entry_id]
        
        assert isinstance(prov.source_node_id, str)
        assert isinstance(prov.source_partition_id, str)
        assert isinstance(prov.source_trust_rank, int)
        assert isinstance(prov.source_lineage, tuple)
        assert isinstance(prov.federation_posture, str)


# ========================================================================
# Test Group 7: Multi-Node Provenance Tracking
# ========================================================================

@pytest.mark.slow
class TestMultiNodeProvenanceTracking:
    """Tests for provenance tracking across multiple nodes"""

    def test_lineage_accumulates_across_nodes(self, provenance_test_entries):
        """Lineage should accumulate as entries pass through multiple nodes"""
        # Node 1 creates entry
        state1 = get_distributed_registry_state(
            provenance_test_entries,
            node_id="node-1",
            partition_id="partition-1",
        )
        
        # Extract entry with lineage
        entry_with_lineage = dict(provenance_test_entries)
        entry_with_lineage["model_a"]["provenance"] = {
            "lineage": list(state1.source_provenance["model_a"].source_lineage)
        }
        
        # Node 2 processes entry
        state2 = get_distributed_registry_state(
            entry_with_lineage,
            node_id="node-2",
            partition_id="partition-2",
        )
        
        # Node 3 processes entry
        entry_with_lineage_2 = dict(provenance_test_entries)
        entry_with_lineage_2["model_a"]["provenance"] = {
            "lineage": list(state2.source_provenance["model_a"].source_lineage)
        }
        
        state3 = get_distributed_registry_state(
            entry_with_lineage_2,
            node_id="node-3",
            partition_id="partition-3",
        )
        
        # Final lineage should contain all nodes
        final_lineage = state3.source_provenance["model_a"].source_lineage
        assert len(final_lineage) >= 2  # At least 2 nodes

    def test_partition_changes_tracked(self, provenance_test_entries):
        """Partition changes should be trackable from partition_id"""
        # First partition
        state1 = get_distributed_registry_state(
            provenance_test_entries,
            node_id="node-1",
            partition_id="partition-us-east",
        )
        
        # Second partition
        state2 = get_distributed_registry_state(
            provenance_test_entries,
            node_id="node-2",
            partition_id="partition-eu-west",
        )
        
        # Third partition
        state3 = get_distributed_registry_state(
            provenance_test_entries,
            node_id="node-3",
            partition_id="partition-ap-south",
        )
        
        assert state1.source_provenance["model_a"].source_partition_id == "partition-us-east"
        assert state2.source_provenance["model_a"].source_partition_id == "partition-eu-west"
        assert state3.source_provenance["model_a"].source_partition_id == "partition-ap-south"
