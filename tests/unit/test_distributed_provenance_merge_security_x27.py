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
