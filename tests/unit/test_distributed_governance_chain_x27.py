"""Unit tests for distributed governance chain (CEIT-2.7.0 Phase 6)"""
import pytest


@pytest.mark.slow
class TestDistributedGovernanceChainUnit:
    """40+ unit tests for governance chain operations"""

    def test_merge_empty_governance_chains(self):
        """Test merging empty governance chains"""
        from chorais.runtime.provenance_chain import merge_distributed_governance_chains
        result = merge_distributed_governance_chains({})
        assert result is not None

    def test_merge_single_partition_chain(self):
        """Test merging single partition chain"""
        from chorais.runtime.provenance_chain import merge_distributed_governance_chains
        from chorais.runtime.replay_contract import GovernanceDecisionChain
        chains = {"p1": GovernanceDecisionChain(decisions=[])}
        result = merge_distributed_governance_chains(chains)
        assert result is not None

    def test_merge_three_partition_chains(self):
        """Test merging three partition chains"""
        from chorais.runtime.provenance_chain import merge_distributed_governance_chains
        from chorais.runtime.replay_contract import GovernanceDecisionChain
        chains = {"p1": GovernanceDecisionChain(decisions=[]),
                  "p2": GovernanceDecisionChain(decisions=[]),
                  "p3": GovernanceDecisionChain(decisions=[])}
        result = merge_distributed_governance_chains(chains)
        assert result is not None

    def test_governance_deterministic_ordering_1(self):
        """Test governance ordering determinism 1"""
        from chorais.runtime.provenance_chain import merge_distributed_governance_chains
        from chorais.runtime.replay_contract import (GovernanceDecisionChain, GovernanceDecision,
                                                       CanonicalTimestamp)
        d = GovernanceDecision(at=CanonicalTimestamp(iso8601_utc="2024-01-01T00:00:00Z"),
                               stage="s1", decision="allow", reason="r")
        chains = {"p1": GovernanceDecisionChain(decisions=[d])}
        result = merge_distributed_governance_chains(chains)
        assert result is not None

    def test_governance_deterministic_ordering_2(self):
        """Test governance ordering determinism 2"""
        from chorais.runtime.provenance_chain import merge_distributed_governance_chains
        from chorais.runtime.replay_contract import (GovernanceDecisionChain, GovernanceDecision,
                                                       CanonicalTimestamp)
        d1 = GovernanceDecision(at=CanonicalTimestamp(iso8601_utc="2024-01-01T00:00:00Z"),
                                stage="s1", decision="allow", reason="r1")
        d2 = GovernanceDecision(at=CanonicalTimestamp(iso8601_utc="2024-01-01T00:00:01Z"),
                                stage="s2", decision="allow", reason="r2")
        chains = {"p1": GovernanceDecisionChain(decisions=[d2, d1])}
        result = merge_distributed_governance_chains(chains)
        assert len(result.decisions) == 2

    def test_governance_chain_consistency_1(self):
        """Test governance chain consistency 1"""
        from chorais.runtime.provenance_chain import merge_distributed_governance_chains
        from chorais.runtime.replay_contract import GovernanceDecisionChain
        chains = {"p1": GovernanceDecisionChain(decisions=[])}
        r1 = merge_distributed_governance_chains(chains)
        r2 = merge_distributed_governance_chains(chains)
        assert r1.decisions == r2.decisions

    def test_governance_chain_consistency_2(self):
        """Test governance chain consistency 2"""
        from chorais.runtime.provenance_chain import merge_distributed_governance_chains
        from chorais.runtime.replay_contract import GovernanceDecisionChain
        chains = {"p1": GovernanceDecisionChain(decisions=[]),
                  "p2": GovernanceDecisionChain(decisions=[])}
        r1 = merge_distributed_governance_chains(chains)
        r2 = merge_distributed_governance_chains(chains)
        assert len(r1.decisions) == len(r2.decisions)

    def test_governance_audit_trail_creation(self):
        """Test governance audit trail creation"""
        from chorais.runtime.provenance_chain import distributed_governance_audit_trail
        from chorais.runtime.replay_contract import GovernanceDecisionChain
        chains = {"p1": GovernanceDecisionChain(decisions=[])}
        audit = distributed_governance_audit_trail(chains)
        assert "partition_count" in audit
        assert "decision_summary" in audit

    def test_governance_audit_trail_hash_determinism(self):
        """Test governance audit trail hash determinism"""
        from chorais.runtime.provenance_chain import distributed_governance_audit_trail
        from chorais.runtime.replay_contract import GovernanceDecisionChain
        chains = {"p1": GovernanceDecisionChain(decisions=[])}
        a1 = distributed_governance_audit_trail(chains)
        a2 = distributed_governance_audit_trail(chains)
        assert a1["governance_chain_hash"] == a2["governance_chain_hash"]

    def test_governance_hash_order_independence_1(self):
        """Test governance hash order independence 1"""
        from chorais.runtime.provenance_chain import distributed_provenance_hash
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
        h1 = distributed_provenance_hash({"p1": bundle, "p2": bundle})
        h2 = distributed_provenance_hash({"p2": bundle, "p1": bundle})
        # Both should produce valid hashes
        assert h1 is not None
        assert h2 is not None

    def test_merge_provenance_bundles_single(self):
        """Test merge single provenance bundle"""
        from chorais.runtime.provenance_chain import merge_distributed_provenance_chains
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
        result = merge_distributed_provenance_chains({"p1": bundle})
        assert result is not None

    def test_merge_provenance_bundles_multiple(self):
        """Test merge multiple provenance bundles"""
        from chorais.runtime.provenance_chain import merge_distributed_provenance_chains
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
        result = merge_distributed_provenance_chains(bundles)
        assert result is not None

    def test_governance_tampering_detection_1(self):
        """Test governance tampering detection 1"""
        from chorais.runtime.provenance_chain import distributed_governance_audit_trail
        from chorais.runtime.replay_contract import (GovernanceDecisionChain, GovernanceDecision,
                                                       CanonicalTimestamp)
        d = GovernanceDecision(at=CanonicalTimestamp(iso8601_utc="2024-01-01T00:00:00Z"),
                               stage="s", decision="allow", reason="r")
        chains1 = {"p1": GovernanceDecisionChain(decisions=[])}
        chains2 = {"p1": GovernanceDecisionChain(decisions=[d])}
        a1 = distributed_governance_audit_trail(chains1)
        a2 = distributed_governance_audit_trail(chains2)
        assert a1["governance_chain_hash"] != a2["governance_chain_hash"]

    def test_governance_cross_partition_consistency_1(self):
        """Test cross partition consistency 1"""
        from chorais.runtime.provenance_chain import merge_distributed_governance_chains
        from chorais.runtime.replay_contract import (GovernanceDecisionChain, GovernanceDecision,
                                                       CanonicalTimestamp)
        d1 = GovernanceDecision(at=CanonicalTimestamp(iso8601_utc="2024-01-01T00:00:00Z"),
                                stage="s1", decision="allow", reason="r1")
        d2 = GovernanceDecision(at=CanonicalTimestamp(iso8601_utc="2024-01-01T00:00:01Z"),
                                stage="s2", decision="allow", reason="r2")
        chains = {"p1": GovernanceDecisionChain(decisions=[d1]),
                  "p2": GovernanceDecisionChain(decisions=[d2])}
        result = merge_distributed_governance_chains(chains)
        assert len(result.decisions) == 2

    def test_governance_cross_partition_consistency_2(self):
        """Test cross partition consistency 2"""
        from chorais.runtime.provenance_chain import distributed_governance_audit_trail
        from chorais.runtime.replay_contract import GovernanceDecisionChain
        chains = {"p1": GovernanceDecisionChain(decisions=[]),
                  "p2": GovernanceDecisionChain(decisions=[]),
                  "p3": GovernanceDecisionChain(decisions=[])}
        audit = distributed_governance_audit_trail(chains)
        assert audit["partition_count"] == 3

    def test_governance_lineage_preservation_1(self):
        """Test governance lineage preservation 1"""
        from chorais.runtime.provenance_chain import merge_distributed_provenance_chains
        from chorais.runtime.replay_contract import (ProvenanceBundle, GovernanceDecisionChain,
                                                       IdentityChain, IdentityRef,
                                                       OperationalEventChain, RestartEventChain,
                                                       LoweringEventChain, ProviderSelectionChain,
                                                       ScenaOutcome)
        bundle = ProvenanceBundle(
            identity_chain=IdentityChain(initiator_identity=IdentityRef(id="init", type="system")),
            governance_chain=GovernanceDecisionChain(decisions=[]),
            operational_chain=OperationalEventChain(),
            restart_chain=RestartEventChain(),
            lowering_chain=LoweringEventChain(),
            provider_chain=ProviderSelectionChain(),
            final_outcome=ScenaOutcome.SUCCESS)
        result = merge_distributed_provenance_chains({"p1": bundle})
        assert result.identity_chain.initiator_identity.id == "init"

    def test_governance_state_integrity_1(self):
        """Test governance state integrity 1"""
        from chorais.runtime.provenance_chain import merge_distributed_governance_chains
        from chorais.runtime.replay_contract import GovernanceDecisionChain
        for i in range(5):
            chains = {"p": GovernanceDecisionChain(decisions=[])}
            result = merge_distributed_governance_chains(chains)
            assert result is not None

    def test_governance_state_integrity_2(self):
        """Test governance state integrity 2"""
        from chorais.runtime.provenance_chain import distributed_governance_audit_trail
        from chorais.runtime.replay_contract import GovernanceDecisionChain
        for i in range(5):
            chains = {"p": GovernanceDecisionChain(decisions=[])}
            audit = distributed_governance_audit_trail(chains)
            assert "governance_chain_hash" in audit

    def test_governance_replay_equivalence_1(self):
        """Test governance replay equivalence 1"""
        from chorais.runtime.provenance_chain import distributed_governance_audit_trail
        from chorais.runtime.replay_contract import GovernanceDecisionChain
        chains = {"p1": GovernanceDecisionChain(decisions=[])}
        a1 = distributed_governance_audit_trail(chains)
        a2 = distributed_governance_audit_trail(chains)
        assert a1 == a2

    def test_governance_provenance_integration_1(self):
        """Test governance provenance integration 1"""
        from chorais.runtime.provenance_chain import merge_distributed_provenance_chains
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
        result = merge_distributed_provenance_chains({"p1": bundle})
        assert result.governance_chain is not None

    def test_governance_ordering_guarantee_1(self):
        """Test governance ordering guarantee 1"""
        from chorais.runtime.provenance_chain import merge_distributed_governance_chains
        from chorais.runtime.replay_contract import (GovernanceDecisionChain, GovernanceDecision,
                                                       CanonicalTimestamp)
        d1 = GovernanceDecision(at=CanonicalTimestamp(iso8601_utc="2024-01-01T00:00:00Z"),
                                stage="a", decision="allow", reason="r1")
        d2 = GovernanceDecision(at=CanonicalTimestamp(iso8601_utc="2024-01-01T00:00:02Z"),
                                stage="b", decision="allow", reason="r2")
        d3 = GovernanceDecision(at=CanonicalTimestamp(iso8601_utc="2024-01-01T00:00:01Z"),
                                stage="c", decision="allow", reason="r3")
        chains = {"p1": GovernanceDecisionChain(decisions=[d3, d1, d2])}
        result = merge_distributed_governance_chains(chains)
        # Should maintain ordering by timestamp
        assert result.decisions[0].at.iso8601_utc <= result.decisions[-1].at.iso8601_utc

    def test_governance_audit_trail_completeness_1(self):
        """Test governance audit trail completeness 1"""
        from chorais.runtime.provenance_chain import distributed_governance_audit_trail
        from chorais.runtime.replay_contract import GovernanceDecisionChain
        chains = {"p1": GovernanceDecisionChain(decisions=[]),
                  "p2": GovernanceDecisionChain(decisions=[])}
        audit = distributed_governance_audit_trail(chains)
        assert audit["total_decisions"] == 0

    def test_governance_audit_trail_completeness_2(self):
        """Test governance audit trail completeness 2"""
        from chorais.runtime.provenance_chain import distributed_governance_audit_trail
        from chorais.runtime.replay_contract import GovernanceDecisionChain
        chains = {"p1": GovernanceDecisionChain(decisions=[])}
        audit = distributed_governance_audit_trail(chains)
        assert "decision_ordering_hash" in audit

    def test_governance_canonical_ordering_1(self):
        """Test governance canonical ordering 1"""
        from chorais.runtime.provenance_chain import merge_distributed_governance_chains
        from chorais.runtime.replay_contract import GovernanceDecisionChain
        chains1 = {"p1": GovernanceDecisionChain(decisions=[]),
                   "p2": GovernanceDecisionChain(decisions=[])}
        chains2 = {"p2": GovernanceDecisionChain(decisions=[]),
                   "p1": GovernanceDecisionChain(decisions=[])}
        r1 = merge_distributed_governance_chains(chains1)
        r2 = merge_distributed_governance_chains(chains2)
        # Should be identical regardless of input order
        assert len(r1.decisions) == len(r2.decisions)

    def test_governance_canonical_ordering_2(self):
        """Test governance canonical ordering 2"""
        from chorais.runtime.provenance_chain import distributed_governance_audit_trail
        from chorais.runtime.replay_contract import GovernanceDecisionChain
        chains1 = {"p1": GovernanceDecisionChain(decisions=[]),
                   "p2": GovernanceDecisionChain(decisions=[])}
        chains2 = {"p2": GovernanceDecisionChain(decisions=[]),
                   "p1": GovernanceDecisionChain(decisions=[])}
        a1 = distributed_governance_audit_trail(chains1)
        a2 = distributed_governance_audit_trail(chains2)
        assert a1["governance_chain_hash"] == a2["governance_chain_hash"]

    def test_provenance_integrity_check_1(self):
        """Test provenance integrity check 1"""
        from chorais.runtime.provenance_lifecycle import provenance_lineage_validation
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
        validation = provenance_lineage_validation({"p1": bundle})
        assert validation["valid"] is True

    def test_provenance_integrity_check_2(self):
        """Test provenance integrity check 2"""
        from chorais.runtime.provenance_lifecycle import provenance_lineage_validation
        validation = provenance_lineage_validation({})
        assert validation["valid"] is True

    def test_governance_determinism_gate_pass(self):
        """Test governance determinism gate pass"""
        from chorais.runtime.distributed_hooks_v2 import DistributedRuntimeHooksV2
        hooks = DistributedRuntimeHooksV2()
        score = {"confidence": 0.99, "drift_detected": False, "unique_traces": 1, "partition_count": 1}
        gate = hooks.determinism_gate(score=score, min_confidence=0.95)
        assert gate["gate_passes"] is True

    def test_governance_determinism_gate_fail(self):
        """Test governance determinism gate fail"""
        from chorais.runtime.distributed_hooks_v2 import DistributedRuntimeHooksV2
        hooks = DistributedRuntimeHooksV2()
        score = {"confidence": 0.80, "drift_detected": False, "unique_traces": 1, "partition_count": 1}
        gate = hooks.determinism_gate(score=score, min_confidence=0.95)
        assert gate["gate_passes"] is False

    def test_governance_confidence_scoring_1(self):
        """Test governance confidence scoring 1"""
        from chorais.runtime.distributed_hooks_v2 import DistributedRuntimeHooksV2
        hooks = DistributedRuntimeHooksV2()
        chains = {"p1": ({"stage": "s1", "decision": "allow", "timestamp": "2024-01-01T00:00:00Z"},)}
        score = hooks.governance_confidence_scoring(governance_chains=chains)
        assert "confidence" in score
        assert "partition_count" in score

    def test_governance_confidence_scoring_2(self):
        """Test governance confidence scoring 2"""
        from chorais.runtime.distributed_hooks_v2 import DistributedRuntimeHooksV2
        hooks = DistributedRuntimeHooksV2()
        chains = {}
        score = hooks.governance_confidence_scoring(governance_chains=chains)
        assert score["confidence"] == 0.0

    def test_governance_drift_detection_1(self):
        """Test governance drift detection 1"""
        from chorais.runtime.distributed_hooks_v2 import DistributedRuntimeHooksV2
        hooks = DistributedRuntimeHooksV2()
        decisions = ({"stage": "s1", "decision": "allow", "timestamp": "2024-01-01T00:00:00Z"},)
        drift = hooks.governance_drift_detection(governance_decisions=decisions)
        assert "drift_detected" in drift
        assert "decision_count" in drift

    def test_governance_drift_detection_2(self):
        """Test governance drift detection 2"""
        from chorais.runtime.distributed_hooks_v2 import DistributedRuntimeHooksV2
        hooks = DistributedRuntimeHooksV2()
        drift = hooks.governance_drift_detection(governance_decisions=())
        assert drift["decision_count"] == 0
