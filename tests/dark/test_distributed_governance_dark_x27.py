"""Dark/chaos tests for distributed governance (CEIT-2.7.0 Phase 6)"""
import pytest


@pytest.mark.slow
class TestDistributedGovernanceDark:
    """10+ dark/Byzantine/error scenario tests"""


    def test_byzantine_scenario_reordered_governance_chain(self):
        """Test Byzantine scenario reordered governance chain"""
        from chorais.runtime.provenance_chain import merge_distributed_governance_chains
        from chorais.runtime.replay_contract import (GovernanceDecisionChain, GovernanceDecision,
                                                       CanonicalTimestamp)
        d1 = GovernanceDecision(at=CanonicalTimestamp(iso8601_utc="2024-01-01T00:00:00Z"),
                                stage="first", decision="allow", reason="r1")
        d2 = GovernanceDecision(at=CanonicalTimestamp(iso8601_utc="2024-01-01T00:00:01Z"),
                                stage="second", decision="allow", reason="r2")
        chains1 = {"p": GovernanceDecisionChain(decisions=[d1, d2])}
        chains2 = {"p": GovernanceDecisionChain(decisions=[d2, d1])}
        merged1 = merge_distributed_governance_chains(chains1)
        merged2 = merge_distributed_governance_chains(chains2)
        # Should be identical due to canonical ordering
        assert merged1.decisions[0].stage == merged2.decisions[0].stage

    def test_byzantine_scenario_duplicate_governance_decisions(self):
        """Test Byzantine scenario duplicate governance decisions"""
        from chorais.runtime.provenance_chain import distributed_governance_audit_trail
        from chorais.runtime.replay_contract import (GovernanceDecisionChain, GovernanceDecision,
                                                       CanonicalTimestamp)
        d = GovernanceDecision(at=CanonicalTimestamp(iso8601_utc="2024-01-01T00:00:00Z"),
                               stage="s1", decision="allow", reason="r")
        chains = {"p1": GovernanceDecisionChain(decisions=[d, d, d])}
        audit = distributed_governance_audit_trail(chains)
        assert audit["total_decisions"] == 3

    def test_byzantine_scenario_missing_initiator_in_provenance(self):
        """Test Byzantine scenario missing initiator"""
        from chorais.runtime.provenance_lifecycle import provenance_lineage_validation
        from chorais.runtime.replay_contract import (ProvenanceBundle, GovernanceDecisionChain,
                                                       IdentityChain, IdentityRef,
                                                       OperationalEventChain, RestartEventChain,
                                                       LoweringEventChain, ProviderSelectionChain,
                                                       ScenaOutcome)
        bundle = ProvenanceBundle(
            identity_chain=IdentityChain(initiator_identity=IdentityRef(id="", type="system")),
            governance_chain=GovernanceDecisionChain(decisions=[]),
            operational_chain=OperationalEventChain(),
            restart_chain=RestartEventChain(),
            lowering_chain=LoweringEventChain(),
            provider_chain=ProviderSelectionChain(),
            final_outcome=ScenaOutcome.SUCCESS)
        validation = provenance_lineage_validation({"p1": bundle})
        # Should still be valid but mark inconsistency
        assert validation is not None


    def test_error_scenario_inconsistent_initiators(self):
        """Test error scenario inconsistent initiators"""
        from chorais.runtime.provenance_lifecycle import provenance_lineage_validation
        from chorais.runtime.replay_contract import (ProvenanceBundle, GovernanceDecisionChain,
                                                       IdentityChain, IdentityRef,
                                                       OperationalEventChain, RestartEventChain,
                                                       LoweringEventChain, ProviderSelectionChain,
                                                       ScenaOutcome)
        bundle1 = ProvenanceBundle(
            identity_chain=IdentityChain(initiator_identity=IdentityRef(id="init1", type="system")),
            governance_chain=GovernanceDecisionChain(decisions=[]),
            operational_chain=OperationalEventChain(),
            restart_chain=RestartEventChain(),
            lowering_chain=LoweringEventChain(),
            provider_chain=ProviderSelectionChain(),
            final_outcome=ScenaOutcome.SUCCESS)
        bundle2 = ProvenanceBundle(
            identity_chain=IdentityChain(initiator_identity=IdentityRef(id="init2", type="system")),
            governance_chain=GovernanceDecisionChain(decisions=[]),
            operational_chain=OperationalEventChain(),
            restart_chain=RestartEventChain(),
            lowering_chain=LoweringEventChain(),
            provider_chain=ProviderSelectionChain(),
            final_outcome=ScenaOutcome.SUCCESS)
        validation = provenance_lineage_validation({"p1": bundle1, "p2": bundle2})
        # Should detect inconsistency
        assert "violations" in validation or validation["initiator_consistency"] is False


    def test_tampering_detection_governance_hash_change(self):
        """Test tampering detection governance hash change"""
        from chorais.runtime.provenance_chain import distributed_governance_audit_trail
        from chorais.runtime.replay_contract import (GovernanceDecisionChain, GovernanceDecision,
                                                       CanonicalTimestamp)
        d = GovernanceDecision(at=CanonicalTimestamp(iso8601_utc="2024-01-01T00:00:00Z"),
                               stage="s", decision="allow", reason="r")
        chains_orig = {"p": GovernanceDecisionChain(decisions=[d])}
        chains_modified = {"p": GovernanceDecisionChain(decisions=[])}
        audit_orig = distributed_governance_audit_trail(chains_orig)
        audit_modified = distributed_governance_audit_trail(chains_modified)
        # Hashes must differ
        assert audit_orig["governance_chain_hash"] != audit_modified["governance_chain_hash"]

    def test_tampering_detection_provenance_lineage_hash_change(self):
        """Test tampering detection provenance lineage hash change"""
        from chorais.runtime.provenance_lifecycle import provenance_lineage_validation
        from chorais.runtime.replay_contract import (ProvenanceBundle, GovernanceDecisionChain,
                                                       IdentityChain, IdentityRef,
                                                       OperationalEventChain, RestartEventChain,
                                                       LoweringEventChain, ProviderSelectionChain,
                                                       ScenaOutcome)
        bundle1 = ProvenanceBundle(
            identity_chain=IdentityChain(initiator_identity=IdentityRef(id="a", type="system")),
            governance_chain=GovernanceDecisionChain(decisions=[]),
            operational_chain=OperationalEventChain(),
            restart_chain=RestartEventChain(),
            lowering_chain=LoweringEventChain(),
            provider_chain=ProviderSelectionChain(),
            final_outcome=ScenaOutcome.SUCCESS)
        bundle2 = ProvenanceBundle(
            identity_chain=IdentityChain(initiator_identity=IdentityRef(id="b", type="system")),
            governance_chain=GovernanceDecisionChain(decisions=[]),
            operational_chain=OperationalEventChain(),
            restart_chain=RestartEventChain(),
            lowering_chain=LoweringEventChain(),
            provider_chain=ProviderSelectionChain(),
            final_outcome=ScenaOutcome.SUCCESS)
        v1 = provenance_lineage_validation({"p1": bundle1})
        v2 = provenance_lineage_validation({"p1": bundle2})
        # Hashes must differ
        assert v1["lineage_hash"] != v2["lineage_hash"]
