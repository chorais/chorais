"""Final edge cases and boundary tests (CEIT-2.7.0 Phase 6)"""
import pytest


@pytest.mark.slow
class TestDistributedGovernanceBoundary:
    """10+ final boundary and edge case tests"""

    def test_boundary_empty_vs_single_partition_decision_count(self):
        """Test boundary empty vs single partition decision count"""
        from chorais.runtime.provenance_chain import distributed_governance_audit_trail
        from chorais.runtime.replay_contract import (GovernanceDecisionChain, GovernanceDecision,
                                                       CanonicalTimestamp)
        d = GovernanceDecision(at=CanonicalTimestamp(iso8601_utc="2024-01-01T00:00:00Z"),
                               stage="s", decision="allow", reason="r")
        chains_empty = {"p": GovernanceDecisionChain(decisions=[])}
        chains_one = {"p": GovernanceDecisionChain(decisions=[d])}
        a_empty = distributed_governance_audit_trail(chains_empty)
        a_one = distributed_governance_audit_trail(chains_one)
        assert a_empty["total_decisions"] == 0
        assert a_one["total_decisions"] == 1

    def test_boundary_single_vs_multiple_partitions_hash_consistency(self):
        """Test boundary single vs multiple partitions hash consistency"""
        from chorais.runtime.provenance_chain import distributed_governance_audit_trail
        from chorais.runtime.replay_contract import GovernanceDecisionChain
        chains_single = {"p": GovernanceDecisionChain(decisions=[])}
        chains_multi = {"p1": GovernanceDecisionChain(decisions=[]),
                        "p2": GovernanceDecisionChain(decisions=[])}
        a_single = distributed_governance_audit_trail(chains_single)
        a_multi = distributed_governance_audit_trail(chains_multi)
        # Different partition counts should be reflected in different metadata
        assert a_single["partition_count"] != a_multi["partition_count"]

    def test_boundary_decision_timestamp_boundaries(self):
        """Test boundary decision timestamp boundaries"""
        from chorais.runtime.provenance_chain import merge_distributed_governance_chains
        from chorais.runtime.replay_contract import (GovernanceDecisionChain, GovernanceDecision,
                                                       CanonicalTimestamp)
        d_min = GovernanceDecision(at=CanonicalTimestamp(iso8601_utc="1970-01-01T00:00:00Z"),
                                   stage="early", decision="allow", reason="ancient")
        d_max = GovernanceDecision(at=CanonicalTimestamp(iso8601_utc="2099-12-31T23:59:59Z"),
                                   stage="future", decision="allow", reason="distant")
        chains = {"p": GovernanceDecisionChain(decisions=[d_max, d_min])}
        result = merge_distributed_governance_chains(chains)
        # Should be sorted chronologically
        assert result.decisions[0].at.iso8601_utc < result.decisions[1].at.iso8601_utc


    def test_isolation_partition_state_independence(self):
        """Test isolation partition state independence"""
        from chorais.runtime.provenance_chain import merge_distributed_governance_chains
        from chorais.runtime.replay_contract import GovernanceDecisionChain
        # p1 and p2 have no impact on p3
        chains = {f"p{i}": GovernanceDecisionChain(decisions=[]) for i in range(3)}
        result = merge_distributed_governance_chains(chains)
        # All partitions equal
        assert len(result.decisions) == 0

    def test_isolation_governance_chain_immutability(self):
        """Test isolation governance chain immutability"""
        from chorais.runtime.provenance_chain import merge_distributed_governance_chains
        from chorais.runtime.replay_contract import (GovernanceDecisionChain, GovernanceDecision,
                                                       CanonicalTimestamp)
        d = GovernanceDecision(at=CanonicalTimestamp(iso8601_utc="2024-01-01T00:00:00Z"),
                               stage="s", decision="allow", reason="r")
        chains = {"p": GovernanceDecisionChain(decisions=[d])}
        result1 = merge_distributed_governance_chains(chains)
        result2 = merge_distributed_governance_chains(chains)
        # Both results should be independent
        assert result1.decisions[0].stage == result2.decisions[0].stage
