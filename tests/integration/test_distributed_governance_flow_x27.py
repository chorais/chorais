"""Integration tests for distributed governance flow (CEIT-2.7.0 Phase 6)"""
import pytest


@pytest.mark.slow
class TestDistributedGovernanceFlow:
    """10+ integration tests for governance flow"""

    def test_end_to_end_single_partition_governance_flow(self):
        """Test end to end single partition governance flow"""
        from chorais.runtime.provenance_chain import (merge_distributed_governance_chains,
                                                        distributed_governance_audit_trail)
        from chorais.runtime.replay_contract import (GovernanceDecisionChain, GovernanceDecision,
                                                       CanonicalTimestamp)
        d = GovernanceDecision(at=CanonicalTimestamp(iso8601_utc="2024-01-01T00:00:00Z"),
                               stage="verify", decision="allow", reason="valid")
        chains = {"p1": GovernanceDecisionChain(decisions=[d])}
        merged = merge_distributed_governance_chains(chains)
        audit = distributed_governance_audit_trail(chains)
        assert len(merged.decisions) == 1
        assert audit["partition_count"] == 1

    def test_end_to_end_multi_partition_governance_flow(self):
        """Test end to end multi partition governance flow"""
        from chorais.runtime.provenance_chain import (merge_distributed_governance_chains,
                                                        distributed_governance_audit_trail)
        from chorais.runtime.replay_contract import (GovernanceDecisionChain, GovernanceDecision,
                                                       CanonicalTimestamp)
        d1 = GovernanceDecision(at=CanonicalTimestamp(iso8601_utc="2024-01-01T00:00:00Z"),
                                stage="v1", decision="allow", reason="r1")
        d2 = GovernanceDecision(at=CanonicalTimestamp(iso8601_utc="2024-01-01T00:00:01Z"),
                                stage="v2", decision="allow", reason="r2")
        chains = {"p1": GovernanceDecisionChain(decisions=[d1]),
                  "p2": GovernanceDecisionChain(decisions=[d2])}
        merged = merge_distributed_governance_chains(chains)
        audit = distributed_governance_audit_trail(chains)
        assert len(merged.decisions) == 2
        assert audit["partition_count"] == 2


    def test_end_to_end_provenance_tracking_flow(self):
        """Test end to end provenance tracking flow"""
        from chorais.runtime.provenance_lifecycle import (distributed_provenance_lifecycle_tracking,
                                                           provenance_lineage_validation)
        from chorais.runtime.replay_contract import (ProvenanceBundle, GovernanceDecisionChain,
                                                       IdentityChain, IdentityRef,
                                                       OperationalEventChain, RestartEventChain,
                                                       LoweringEventChain, ProviderSelectionChain,
                                                       ScenaOutcome)
        bundle = ProvenanceBundle(
            identity_chain=IdentityChain(initiator_identity=IdentityRef(id="test", type="system")),
            governance_chain=GovernanceDecisionChain(decisions=[]),
            operational_chain=OperationalEventChain(),
            restart_chain=RestartEventChain(),
            lowering_chain=LoweringEventChain(),
            provider_chain=ProviderSelectionChain(),
            final_outcome=ScenaOutcome.SUCCESS)
        tracking = distributed_provenance_lifecycle_tracking({"p1": bundle})
        validation = provenance_lineage_validation({"p1": bundle})
        assert tracking["partition_count"] == 1
        assert validation["valid"] is True


    def test_distributed_governance_replay_equivalence(self):
        """Test distributed governance replay equivalence"""
        from chorais.runtime.provenance_chain import (merge_distributed_governance_chains,
                                                        distributed_governance_audit_trail)
        from chorais.runtime.replay_contract import GovernanceDecisionChain
        chains = {"p1": GovernanceDecisionChain(decisions=[]),
                  "p2": GovernanceDecisionChain(decisions=[])}
        audit1 = distributed_governance_audit_trail(chains)
        audit2 = distributed_governance_audit_trail(chains)
        assert audit1["governance_chain_hash"] == audit2["governance_chain_hash"]

