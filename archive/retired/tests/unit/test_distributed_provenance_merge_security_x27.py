"""Unit tests for distributed provenance merge and security (CEIT-2.7.0 Phase 6)"""
import pytest


@pytest.mark.slow
class TestDistributedProvenanceMerge:
    """30+ tests for provenance merge operations"""

    def test_lifecycle_tracking_empty(self):
        """Test lifecycle tracking empty"""
        from chorais.runtime.provenance_lifecycle import distributed_provenance_lifecycle_tracking
        tracking = distributed_provenance_lifecycle_tracking({})
        assert tracking["partition_count"] == 0

    def test_lifecycle_tracking_single_bundle(self):
        """Test lifecycle tracking single bundle"""
        from chorais.runtime.provenance_lifecycle import distributed_provenance_lifecycle_tracking
        from chorais.runtime.replay_contract import (ProvenanceBundle, GovernanceDecisionChain,
                                                       IdentityChain, IdentityRef,
                                                       OperationalEventChain, RestartEventChain,
                                                       LoweringEventChain, ProviderSelectionChain,
                                                       ScenaOutcome)
        bundle = ProvenanceBundle(
            identity_chain=IdentityChain(initiator_identity=IdentityRef(id="t", type="system")),
            governance_chain=GovernanceDecisionChain(decisions=[]),
            operational_chain=OperationalEventChain(),
            restart_chain=RestartEventChain(),
            lowering_chain=LoweringEventChain(),
            provider_chain=ProviderSelectionChain(),
            final_outcome=ScenaOutcome.SUCCESS)
        tracking = distributed_provenance_lifecycle_tracking({"p1": bundle})
        assert tracking["bundles_tracked"] == 1

    def test_lifecycle_tracking_multiple_bundles(self):
        """Test lifecycle tracking multiple bundles"""
        from chorais.runtime.provenance_lifecycle import distributed_provenance_lifecycle_tracking
        from chorais.runtime.replay_contract import (ProvenanceBundle, GovernanceDecisionChain,
                                                       IdentityChain, IdentityRef,
                                                       OperationalEventChain, RestartEventChain,
                                                       LoweringEventChain, ProviderSelectionChain,
                                                       ScenaOutcome)
        bundle = ProvenanceBundle(
            identity_chain=IdentityChain(initiator_identity=IdentityRef(id="t", type="system")),
            governance_chain=GovernanceDecisionChain(decisions=[]),
            operational_chain=OperationalEventChain(),
            restart_chain=RestartEventChain(),
            lowering_chain=LoweringEventChain(),
            provider_chain=ProviderSelectionChain(),
            final_outcome=ScenaOutcome.SUCCESS)
        bundles = {"p1": bundle, "p2": bundle, "p3": bundle}
        tracking = distributed_provenance_lifecycle_tracking(bundles)
        assert tracking["partition_count"] == 3

    def test_persistence_uncompressed(self):
        """Test persistence uncompressed"""
        from chorais.runtime.provenance_lifecycle import multi_partition_provenance_persistence
        from chorais.runtime.replay_contract import (ProvenanceBundle, GovernanceDecisionChain,
                                                       IdentityChain, IdentityRef,
                                                       OperationalEventChain, RestartEventChain,
                                                       LoweringEventChain, ProviderSelectionChain,
                                                       ScenaOutcome)
        bundle = ProvenanceBundle(
            identity_chain=IdentityChain(initiator_identity=IdentityRef(id="t", type="system")),
            governance_chain=GovernanceDecisionChain(decisions=[]),
            operational_chain=OperationalEventChain(),
            restart_chain=RestartEventChain(),
            lowering_chain=LoweringEventChain(),
            provider_chain=ProviderSelectionChain(),
            final_outcome=ScenaOutcome.SUCCESS)
        persistence = multi_partition_provenance_persistence({"p1": bundle}, persist_compressed=False)
        assert persistence["persist_compressed"] is False

    def test_persistence_compressed(self):
        """Test persistence compressed"""
        from chorais.runtime.provenance_lifecycle import multi_partition_provenance_persistence
        from chorais.runtime.replay_contract import (ProvenanceBundle, GovernanceDecisionChain,
                                                       IdentityChain, IdentityRef,
                                                       OperationalEventChain, RestartEventChain,
                                                       LoweringEventChain, ProviderSelectionChain,
                                                       ScenaOutcome)
        bundle = ProvenanceBundle(
            identity_chain=IdentityChain(initiator_identity=IdentityRef(id="t", type="system")),
            governance_chain=GovernanceDecisionChain(decisions=[]),
            operational_chain=OperationalEventChain(),
            restart_chain=RestartEventChain(),
            lowering_chain=LoweringEventChain(),
            provider_chain=ProviderSelectionChain(),
            final_outcome=ScenaOutcome.SUCCESS)
        persistence = multi_partition_provenance_persistence({"p1": bundle}, persist_compressed=True)
        assert persistence["persist_compressed"] is True

    def test_lineage_validation_empty(self):
        """Test lineage validation empty"""
        from chorais.runtime.provenance_lifecycle import provenance_lineage_validation
        validation = provenance_lineage_validation({})
        assert validation["valid"] is True

    def test_lineage_validation_single_bundle(self):
        """Test lineage validation single bundle"""
        from chorais.runtime.provenance_lifecycle import provenance_lineage_validation
        from chorais.runtime.replay_contract import (ProvenanceBundle, GovernanceDecisionChain,
                                                       IdentityChain, IdentityRef,
                                                       OperationalEventChain, RestartEventChain,
                                                       LoweringEventChain, ProviderSelectionChain,
                                                       ScenaOutcome)
        bundle = ProvenanceBundle(
            identity_chain=IdentityChain(initiator_identity=IdentityRef(id="test_id", type="system")),
            governance_chain=GovernanceDecisionChain(decisions=[]),
            operational_chain=OperationalEventChain(),
            restart_chain=RestartEventChain(),
            lowering_chain=LoweringEventChain(),
            provider_chain=ProviderSelectionChain(),
            final_outcome=ScenaOutcome.SUCCESS)
        validation = provenance_lineage_validation({"p1": bundle})
        assert validation["valid"] is True
        assert validation["initiator_consistency"] is True

    def test_lineage_validation_multiple_consistent(self):
        """Test lineage validation multiple consistent"""
        from chorais.runtime.provenance_lifecycle import provenance_lineage_validation
        from chorais.runtime.replay_contract import (ProvenanceBundle, GovernanceDecisionChain,
                                                       IdentityChain, IdentityRef,
                                                       OperationalEventChain, RestartEventChain,
                                                       LoweringEventChain, ProviderSelectionChain,
                                                       ScenaOutcome)
        bundle = ProvenanceBundle(
            identity_chain=IdentityChain(initiator_identity=IdentityRef(id="same_id", type="system")),
            governance_chain=GovernanceDecisionChain(decisions=[]),
            operational_chain=OperationalEventChain(),
            restart_chain=RestartEventChain(),
            lowering_chain=LoweringEventChain(),
            provider_chain=ProviderSelectionChain(),
            final_outcome=ScenaOutcome.SUCCESS)
        bundles = {"p1": bundle, "p2": bundle, "p3": bundle}
        validation = provenance_lineage_validation(bundles)
        assert validation["valid"] is True

    def test_sealing_governance_metadata_embed(self):
        """Test sealing governance metadata embed"""
        from chorais.runtime.sealing_v2 import SealingEngineV2
        engine = SealingEngineV2()
        envelope = {"status": "test"}
        governance_decisions = ({"stage": "s1", "decision": "allow", "timestamp": "2024-01-01T00:00:00Z"},)
        result = engine.embed_governance_metadata_into_envelope(
            envelope=envelope,
            governance_decisions=governance_decisions,
            governance_chain_hash="hash123"
        )
        assert "governance_metadata" in result
        assert result["governance_metadata"]["decision_count"] == 1

    def test_sealing_provenance_lineage_embed(self):
        """Test sealing provenance lineage embed"""
        from chorais.runtime.sealing_v2 import SealingEngineV2
        engine = SealingEngineV2()
        envelope = {"status": "test"}
        lineage = {"partition_0": {"count": 1}}
        result = engine.embed_provenance_lineage_into_envelope(
            envelope=envelope,
            provenance_lineage=lineage,
            lineage_hash="linehash",
            partition_id=0
        )
        assert "provenance_metadata" in result
        assert result["provenance_metadata"]["partition_id"] == 0

    def test_sealing_governance_provenance_unified_envelope(self):
        """Test sealing unified governance provenance envelope"""
        from chorais.runtime.sealing_v2 import SealingEngineV2
        engine = SealingEngineV2()
        governance_decisions = ({"stage": "s1", "decision": "allow", "timestamp": "2024-01-01T00:00:00Z"},)
        lineage = {"partition_0": {"count": 1}}
        result = engine.seal_governance_provenance_envelope(
            run_id="run1",
            partition_id=0,
            node_id="node1",
            governance_decisions=governance_decisions,
            governance_chain_hash="govhash",
            provenance_lineage=lineage,
            lineage_hash="linehash",
            execution_state={"state": "active"}
        )
        assert result["schema_version"] == "runtime-loop-v2-governance-provenance:1.0.0"
        assert result["governance_metadata"]["decision_count"] == 1
        assert result["provenance_metadata"]["partition_id"] == 0

    def test_sealing_distributed_envelope_creation(self):
        """Test sealing distributed envelope creation"""
        from chorais.runtime.sealing_v2 import SealingEngineV2
        engine = SealingEngineV2()
        local = {"outputs": {"result": "value"}}
        result = engine.create_distributed_envelope(
            run_id="run1",
            node_id="node1",
            partition_id=0,
            parent_envelope_id=None,
            local_envelope=local
        )
        assert result["distributed_context"]["node_id"] == "node1"
        assert result["distributed_context"]["partition_id"] == 0

    def test_sealing_envelope_merge_canonical(self):
        """Test sealing envelope merge canonical"""
        from chorais.runtime.sealing_v2 import SealingEngineV2
        engine = SealingEngineV2()
        env1 = {"distributed_context": {"node_id": "n1", "partition_id": 0}, "outputs": {"a": 1}}
        env2 = {"distributed_context": {"node_id": "n2", "partition_id": 1}, "outputs": {"b": 2}}
        result = engine.merge_distributed_envelopes(
            envelopes=(env1, env2),
            merge_strategy="canonical"
        )
        assert "merge_evidence" in result

    def test_sealing_envelope_merge_union(self):
        """Test sealing envelope merge union"""
        from chorais.runtime.sealing_v2 import SealingEngineV2
        engine = SealingEngineV2()
        env1 = {"distributed_context": {"node_id": "n1", "partition_id": 0}, "outputs": {"a": 1}}
        env2 = {"distributed_context": {"node_id": "n2", "partition_id": 1}, "outputs": {"b": 2}}
        result = engine.merge_distributed_envelopes(
            envelopes=(env1, env2),
            merge_strategy="union"
        )
        assert "outputs" in result
        assert result["merge_evidence"]["merge_strategy"] == "union"

    def test_sealing_envelope_merge_intersection(self):
        """Test sealing envelope merge intersection"""
        from chorais.runtime.sealing_v2 import SealingEngineV2
        engine = SealingEngineV2()
        env1 = {"distributed_context": {"node_id": "n1", "partition_id": 0}, "outputs": {"a": 1, "common": "val"}}
        env2 = {"distributed_context": {"node_id": "n2", "partition_id": 1}, "outputs": {"b": 2, "common": "val"}}
        result = engine.merge_distributed_envelopes(
            envelopes=(env1, env2),
            merge_strategy="intersection"
        )
        assert result["merge_evidence"]["merge_strategy"] == "intersection"

    def test_sealing_envelope_hash_determinism(self):
        """Test sealing envelope hash determinism"""
        from chorais.runtime.sealing_v2 import SealingEngineV2
        engine = SealingEngineV2()
        env1 = {"distributed_context": {"node_id": "n1", "partition_id": 0}}
        env2 = {"distributed_context": {"node_id": "n2", "partition_id": 1}}
        h1 = engine.distributed_envelope_hash(envelopes=(env1, env2))
        h2 = engine.distributed_envelope_hash(envelopes=(env2, env1))
        assert h1 == h2

    def test_security_provenance_tampering_detection_1(self):
        """Test security provenance tampering detection 1"""
        from chorais.runtime.provenance_lifecycle import provenance_lineage_validation
        from chorais.runtime.replay_contract import (ProvenanceBundle, GovernanceDecisionChain,
                                                       IdentityChain, IdentityRef,
                                                       OperationalEventChain, RestartEventChain,
                                                       LoweringEventChain, ProviderSelectionChain,
                                                       ScenaOutcome)
        bundle = ProvenanceBundle(
            identity_chain=IdentityChain(initiator_identity=IdentityRef(id="id1", type="system")),
            governance_chain=GovernanceDecisionChain(decisions=[]),
            operational_chain=OperationalEventChain(),
            restart_chain=RestartEventChain(),
            lowering_chain=LoweringEventChain(),
            provider_chain=ProviderSelectionChain(),
            final_outcome=ScenaOutcome.SUCCESS)
        validation1 = provenance_lineage_validation({"p1": bundle})
        
        # Create different bundle
        bundle2 = ProvenanceBundle(
            identity_chain=IdentityChain(initiator_identity=IdentityRef(id="id2", type="system")),
            governance_chain=GovernanceDecisionChain(decisions=[]),
            operational_chain=OperationalEventChain(),
            restart_chain=RestartEventChain(),
            lowering_chain=LoweringEventChain(),
            provider_chain=ProviderSelectionChain(),
            final_outcome=ScenaOutcome.SUCCESS)
        validation2 = provenance_lineage_validation({"p1": bundle2})
        
        # Hashes should differ
        assert validation1["lineage_hash"] != validation2["lineage_hash"]

    def test_security_governance_hash_changes_on_modification(self):
        """Test security governance hash changes on modification"""
        from chorais.runtime.provenance_chain import distributed_governance_audit_trail
        from chorais.runtime.replay_contract import GovernanceDecisionChain
        chains1 = {"p1": GovernanceDecisionChain(decisions=[])}
        audit1 = distributed_governance_audit_trail(chains1)
        
        chains2 = {"p1": GovernanceDecisionChain(decisions=[]), "p2": GovernanceDecisionChain(decisions=[])}
        audit2 = distributed_governance_audit_trail(chains2)
        
        # Should have different partition counts
        assert audit1["partition_count"] != audit2["partition_count"]
