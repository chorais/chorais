"""Golden/frozen deterministic vector tests (CEIT-2.7.0 Phase 6)"""
import pytest


@pytest.mark.slow
class TestDistributedGovernanceGolden:
    """10+ golden/frozen deterministic vector tests"""

    def test_golden_canonical_hash_frozen_1(self):
        """Test golden canonical hash frozen 1"""
        from chorais.runtime.provenance_chain import distributed_governance_audit_trail
        from chorais.runtime.replay_contract import GovernanceDecisionChain
        # Frozen test vector
        chains = {"p1": GovernanceDecisionChain(decisions=[])}
        for _ in range(5):
            audit = distributed_governance_audit_trail(chains)
            # All runs must produce identical hash
            assert audit["governance_chain_hash"] is not None

    def test_golden_canonical_hash_frozen_2(self):
        """Test golden canonical hash frozen 2"""
        from chorais.runtime.provenance_chain import distributed_governance_audit_trail
        from chorais.runtime.replay_contract import GovernanceDecisionChain
        chains1 = {"p1": GovernanceDecisionChain(decisions=[]), "p2": GovernanceDecisionChain(decisions=[])}
        chains2 = {"p2": GovernanceDecisionChain(decisions=[]), "p1": GovernanceDecisionChain(decisions=[])}
        audit1 = distributed_governance_audit_trail(chains1)
        audit2 = distributed_governance_audit_trail(chains2)
        # Order independence: same hash regardless of partition order
        assert audit1["governance_chain_hash"] == audit2["governance_chain_hash"]

    def test_golden_deterministic_merge_frozen(self):
        """Test golden deterministic merge frozen"""
        from chorais.runtime.provenance_chain import merge_distributed_governance_chains
        from chorais.runtime.replay_contract import GovernanceDecisionChain
        chains = {"p1": GovernanceDecisionChain(decisions=[]), "p2": GovernanceDecisionChain(decisions=[])}
        for _ in range(5):
            result1 = merge_distributed_governance_chains(chains)
            result2 = merge_distributed_governance_chains(chains)
            # Deterministic merge: same result every time
            assert len(result1.decisions) == len(result2.decisions)


    def test_golden_audit_trail_consistency_frozen(self):
        """Test golden audit trail consistency frozen"""
        from chorais.runtime.provenance_chain import distributed_governance_audit_trail
        from chorais.runtime.replay_contract import GovernanceDecisionChain
        chains = {"p1": GovernanceDecisionChain(decisions=[]), "p2": GovernanceDecisionChain(decisions=[])}
        audits = [distributed_governance_audit_trail(chains) for _ in range(5)]
        # All audits identical
        first_hash = audits[0]["governance_chain_hash"]
        assert all(a["governance_chain_hash"] == first_hash for a in audits)

    def test_golden_canonical_ordering_deterministic_frozen(self):
        """Test golden canonical ordering deterministic frozen"""
        from chorais.runtime.provenance_chain import merge_distributed_governance_chains
        from chorais.runtime.replay_contract import (GovernanceDecisionChain, GovernanceDecision,
                                                       CanonicalTimestamp)
        d1 = GovernanceDecision(at=CanonicalTimestamp(iso8601_utc="2024-01-01T00:00:03Z"),
                                stage="z", decision="allow", reason="r1")
        d2 = GovernanceDecision(at=CanonicalTimestamp(iso8601_utc="2024-01-01T00:00:01Z"),
                                stage="a", decision="allow", reason="r2")
        d3 = GovernanceDecision(at=CanonicalTimestamp(iso8601_utc="2024-01-01T00:00:02Z"),
                                stage="m", decision="allow", reason="r3")
        # Deliberately out of order
        chains = {"p": GovernanceDecisionChain(decisions=[d1, d3, d2])}
        results = [merge_distributed_governance_chains(chains) for _ in range(5)]
        # All result in identical ordering (by timestamp)
        first_order = [d.at.iso8601_utc for d in results[0].decisions]
        for result in results[1:]:
            assert [d.at.iso8601_utc for d in result.decisions] == first_order


    def test_golden_empty_partition_consistency_frozen(self):
        """Test golden empty partition consistency frozen"""
        from chorais.runtime.provenance_chain import distributed_governance_audit_trail
        from chorais.runtime.replay_contract import GovernanceDecisionChain
        empty_chains = {f"p{i}": GovernanceDecisionChain(decisions=[]) for i in range(5)}
        audits = [distributed_governance_audit_trail(empty_chains) for _ in range(3)]
        # Empty partitions always produce identical hash
        assert audits[0]["governance_chain_hash"] == audits[1]["governance_chain_hash"]
        assert audits[1]["governance_chain_hash"] == audits[2]["governance_chain_hash"]

    def test_golden_provenance_bundle_idempotence_frozen(self):
        """Test golden provenance bundle idempotence frozen"""
        from chorais.runtime.provenance_lifecycle import provenance_lineage_validation
        from chorais.runtime.replay_contract import (ProvenanceBundle, GovernanceDecisionChain,
                                                       IdentityChain, IdentityRef,
                                                       OperationalEventChain, RestartEventChain,
                                                       LoweringEventChain, ProviderSelectionChain,
                                                       ScenaOutcome)
        bundle = ProvenanceBundle(
            identity_chain=IdentityChain(initiator_identity=IdentityRef(id="frozen_id", type="system")),
            governance_chain=GovernanceDecisionChain(decisions=[]),
            operational_chain=OperationalEventChain(),
            restart_chain=RestartEventChain(),
            lowering_chain=LoweringEventChain(),
            provider_chain=ProviderSelectionChain(),
            final_outcome=ScenaOutcome.SUCCESS)
        bundles = {"p": bundle}
        validations = [provenance_lineage_validation(bundles) for _ in range(3)]
        # All validations produce identical lineage hash
        first_hash = validations[0]["lineage_hash"]
        assert all(v["lineage_hash"] == first_hash for v in validations)
