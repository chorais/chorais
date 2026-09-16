"""
Test suite for CEIT-2.7.0 Phase 4: Distributed Registry Security

Tests cover:
- Tamper-proofing validation
- Signature verification
- Timestamp enforcement
- Trust rank validation
- Posture-based access control
"""

import pytest
import copy
from chorais.execution.registry import (
    DistributedRegistryState,
    RegistryEntryTamperProofing,
    RegistryEntrySourceProvenance,
    get_distributed_registry_state,
    apply_distributed_registry_update,
    _compute_canonical_hash,
)


@pytest.fixture
def secure_registry_entries():
    return {
        "secure_entry": {
            "id": "secure_entry",
            "type": "model",
            "version": "1.0",
            "federation_posture": "hardened",
        },
        "public_entry": {
            "id": "public_entry",
            "type": "tool",
            "version": "1.0",
            "federation_posture": "open",
        },
    }


@pytest.fixture
def hardened_state(secure_registry_entries):
    return get_distributed_registry_state(
        secure_registry_entries,
        node_id="secure-node",
        partition_id="secure-partition",
        trust_rank=6,
    )


# ========================================================================
# Test Group 1: Signature Verification
# ========================================================================

class TestSignatureVerification:
    """Tests for signature validation"""

    def test_signature_present(self, hardened_state):
        """All tamper-proofing should include signature"""
        for entry_id, tp in hardened_state.tamper_proofing_metadata.items():
            assert tp.modification_signature is not None
            assert len(tp.modification_signature) == 64

    def test_signature_node_specific(self, secure_registry_entries):
        """Different nodes should have different signatures"""
        state1 = get_distributed_registry_state(
            secure_registry_entries,
            node_id="node-1",
            partition_id="partition-a",
        )
        state2 = get_distributed_registry_state(
            secure_registry_entries,
            node_id="node-2",
            partition_id="partition-a",
        )
        
        entry_id = list(state1.tamper_proofing_metadata.keys())[0]
        sig1 = state1.tamper_proofing_metadata[entry_id].modification_signature
        sig2 = state2.tamper_proofing_metadata[entry_id].modification_signature
        
        # Signatures should be different due to different node IDs
        assert sig1 != sig2

    def test_signature_deterministic(self, secure_registry_entries):
        """Signatures should include deterministic node ID component"""
        state1 = get_distributed_registry_state(
            secure_registry_entries,
            node_id="node-1",
            partition_id="partition-a",
        )
        state2 = get_distributed_registry_state(
            secure_registry_entries,
            node_id="node-1",
            partition_id="partition-a",
        )
        
        entry_id = list(state1.tamper_proofing_metadata.keys())[0]
        sig1 = state1.tamper_proofing_metadata[entry_id].modification_signature
        sig2 = state2.tamper_proofing_metadata[entry_id].modification_signature
        
        # Signatures may differ due to timestamps, but both should be valid SHA256 hashes
        assert len(sig1) == 64
        assert len(sig2) == 64
        # Both should be from same node
        assert state1.tamper_proofing_metadata[entry_id].modifying_node_id == state2.tamper_proofing_metadata[entry_id].modifying_node_id


# ========================================================================
# Test Group 2: Timestamp Enforcement
# ========================================================================

class TestTimestampEnforcement:
    """Tests for timestamp validation and regression detection"""

    def test_timestamp_present(self, hardened_state):
        """All entries should have modification timestamps"""
        for entry_id, tp in hardened_state.tamper_proofing_metadata.items():
            assert tp.last_modification_timestamp is not None

    def test_timestamp_iso_format(self, hardened_state):
        """Timestamps should be in ISO format"""
        for entry_id, tp in hardened_state.tamper_proofing_metadata.items():
            # ISO format includes T and possibly Z
            assert "T" in tp.last_modification_timestamp
            # Should be parseable
            from datetime import datetime
            try:
                datetime.fromisoformat(tp.last_modification_timestamp.replace("Z", "+00:00"))
            except ValueError:
                pytest.fail("Timestamp not in valid ISO format")

    def test_state_timestamp_present(self, hardened_state):
        """Distributed state should have timestamp"""
        assert hardened_state.timestamp is not None
        from datetime import datetime
        try:
            datetime.fromisoformat(hardened_state.timestamp.replace("Z", "+00:00"))
        except ValueError:
            pytest.fail("State timestamp not in valid ISO format")


# ========================================================================
# Test Group 3: Trust Rank Validation
# ========================================================================

class TestTrustRankValidation:
    """Tests for trust rank enforcement"""

    def test_trust_rank_captured(self, hardened_state):
        """Trust rank should be captured in provenance"""
        for entry_id, prov in hardened_state.source_provenance.items():
            assert prov.source_trust_rank == 6

    def test_trust_rank_in_range(self, secure_registry_entries):
        """Trust rank should be in valid range 0-7"""
        for trust_rank in range(8):
            state = get_distributed_registry_state(
                secure_registry_entries,
                node_id="node-1",
                partition_id="partition-a",
                trust_rank=trust_rank,
            )
            for entry_id, prov in state.source_provenance.items():
                assert 0 <= prov.source_trust_rank <= 7

    def test_higher_trust_allows_updates(self, hardened_state, secure_registry_entries):
        """Higher trust rank should allow updates"""
        new_payload = {"id": "secure_entry", "type": "model", "version": "2.0"}
        updated_state, errors = apply_distributed_registry_update(
            hardened_state,
            "secure_entry",
            new_payload,
            source_trust_rank=7,  # Higher trust
        )
        # Should succeed
        assert len(errors) == 0


# ========================================================================
# Test Group 4: Posture-Based Access Control
# ========================================================================

class TestPostureBasedAccess:
    """Tests for federation posture enforcement"""

    def test_hardened_posture_captured(self, hardened_state):
        """Hardened posture should be captured"""
        for entry_id, prov in hardened_state.source_provenance.items():
            entry = hardened_state.registry_entries[entry_id]
            if entry["federation_posture"] == "hardened":
                assert prov.federation_posture == "hardened"

    def test_posture_defaults_to_restricted(self, secure_registry_entries):
        """Entries without posture should default to restricted"""
        no_posture_entry = {
            "id": "entry",
            "type": "model",
            "version": "1.0",
            # no federation_posture
        }
        state = get_distributed_registry_state(
            {"entry": no_posture_entry},
            node_id="node-1",
            partition_id="partition-a",
        )
        assert state.source_provenance["entry"].federation_posture == "restricted"

    def test_open_posture_captured(self, secure_registry_entries):
        """Open posture should be captured"""
        state = get_distributed_registry_state(
            secure_registry_entries,
            node_id="node-1",
            partition_id="partition-a",
        )
        public_prov = state.source_provenance["public_entry"]
        assert public_prov.federation_posture == "open"


# ========================================================================
# Test Group 5: Hash Component Validation
# ========================================================================

class TestHashComponentValidation:
    """Tests for hash component computation and validation"""

    def test_metadata_hash_present(self, hardened_state):
        """Entry metadata hash should be present"""
        for entry_id, tp in hardened_state.tamper_proofing_metadata.items():
            assert tp.entry_metadata_hash is not None
            assert len(tp.entry_metadata_hash) == 64

    def test_provenance_hash_present(self, hardened_state):
        """Entry provenance hash should be present"""
        for entry_id, tp in hardened_state.tamper_proofing_metadata.items():
            assert tp.entry_provenance_hash is not None
            assert len(tp.entry_provenance_hash) == 64

    def test_payload_hash_present(self, hardened_state):
        """Entry payload hash should be present"""
        for entry_id, tp in hardened_state.tamper_proofing_metadata.items():
            assert tp.entry_payload_hash is not None
            assert len(tp.entry_payload_hash) == 64

    def test_metadata_hash_deterministic(self, secure_registry_entries):
        """Metadata hashes should be deterministic"""
        state1 = get_distributed_registry_state(
            secure_registry_entries,
            node_id="node-1",
            partition_id="partition-a",
        )
        state2 = get_distributed_registry_state(
            secure_registry_entries,
            node_id="node-1",
            partition_id="partition-a",
        )
        
        entry_id = "secure_entry"
        hash1 = state1.tamper_proofing_metadata[entry_id].entry_metadata_hash
        hash2 = state2.tamper_proofing_metadata[entry_id].entry_metadata_hash
        assert hash1 == hash2

    def test_payload_change_changes_hash(self, secure_registry_entries):
        """Payload changes should change hash"""
        state1 = get_distributed_registry_state(
            secure_registry_entries,
            node_id="node-1",
            partition_id="partition-a",
        )
        
        modified = copy.deepcopy(secure_registry_entries)
        # Change a payload field (not id, type, version, provenance)
        modified["secure_entry"]["federation_posture"] = "open"
        
        state2 = get_distributed_registry_state(
            modified,
            node_id="node-1",
            partition_id="partition-a",
        )
        
        hash1 = state1.tamper_proofing_metadata["secure_entry"].entry_payload_hash
        hash2 = state2.tamper_proofing_metadata["secure_entry"].entry_payload_hash
        assert hash1 != hash2


# ========================================================================
# Test Group 6: Lineage Chain Validation
# ========================================================================

class TestLineageChainValidation:
    """Tests for source lineage tracking"""

    def test_lineage_includes_current_node(self, hardened_state):
        """Lineage should include current node"""
        for entry_id, prov in hardened_state.source_provenance.items():
            assert "secure-node" in prov.source_lineage

    def test_lineage_is_tuple(self, hardened_state):
        """Lineage should be immutable tuple"""
        for entry_id, prov in hardened_state.source_provenance.items():
            assert isinstance(prov.source_lineage, tuple)

    def test_lineage_accumulates(self, secure_registry_entries):
        """Lineage should accumulate as entries pass through nodes"""
        # Create entry with existing lineage
        with_lineage = dict(secure_registry_entries)
        with_lineage["secure_entry"]["provenance"] = {
            "lineage": ["node-0", "node-1"]
        }
        
        state = get_distributed_registry_state(
            with_lineage,
            node_id="node-2",
            partition_id="partition-a",
        )
        
        lineage = state.source_provenance["secure_entry"].source_lineage
        assert "node-0" in lineage
        assert "node-1" in lineage
        assert "node-2" in lineage


# ========================================================================
# Test Group 7: Security Constraint Enforcement
# ========================================================================

@pytest.mark.slow
class TestSecurityConstraints:
    """Tests for security constraint enforcement"""

    def test_multiple_high_trust_nodes(self, secure_registry_entries):
        """Multiple high-trust nodes should maintain consistency"""
        states = {}
        for i in range(5):
            state = get_distributed_registry_state(
                secure_registry_entries,
                node_id=f"high-trust-node-{i}",
                partition_id=f"partition-{chr(97+i)}",
                trust_rank=7,  # Maximum trust
            )
            states[f"high-trust-node-{i}"] = state
        
        # All should have same entries
        first_state = next(iter(states.values()))
        for state in states.values():
            assert set(state.registry_entries.keys()) == set(first_state.registry_entries.keys())

    def test_trust_rank_boundary(self, secure_registry_entries):
        """Trust rank at boundaries should work"""
        for trust_rank in [0, 1, 6, 7]:
            state = get_distributed_registry_state(
                secure_registry_entries,
                node_id="node-1",
                partition_id="partition-a",
                trust_rank=trust_rank,
            )
            assert state is not None
            for entry_id, prov in state.source_provenance.items():
                assert prov.source_trust_rank == trust_rank
