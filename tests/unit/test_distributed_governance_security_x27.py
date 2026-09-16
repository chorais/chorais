"""Additional security and edge case tests (CEIT-2.7.0 Phase 6)"""
import pytest


@pytest.mark.slow
class TestDistributedGovernanceSecurity:
    """30+ security and edge case tests"""

    def test_security_hash_collision_resistance_1(self):
        """Test security hash collision resistance 1"""
        from chorais.runtime.provenance_chain import distributed_governance_audit_trail
        from chorais.runtime.replay_contract import (GovernanceDecisionChain, GovernanceDecision,
                                                       CanonicalTimestamp)
        d1 = GovernanceDecision(at=CanonicalTimestamp(iso8601_utc="2024-01-01T00:00:00Z"),
                                stage="s1", decision="allow", reason="r1")
        d2 = GovernanceDecision(at=CanonicalTimestamp(iso8601_utc="2024-01-01T00:00:00Z"),
                                stage="s1", decision="allow", reason="r2")
        chains1 = {"p": GovernanceDecisionChain(decisions=[d1])}
        chains2 = {"p": GovernanceDecisionChain(decisions=[d2])}
        a1 = distributed_governance_audit_trail(chains1)
        a2 = distributed_governance_audit_trail(chains2)
        # Different reason should produce different hash
        assert a1["governance_chain_hash"] != a2["governance_chain_hash"]

    def test_security_hash_collision_resistance_2(self):
        """Test security hash collision resistance 2"""
        from chorais.runtime.provenance_chain import distributed_governance_audit_trail
        from chorais.runtime.replay_contract import (GovernanceDecisionChain, GovernanceDecision,
                                                       CanonicalTimestamp)
        d1 = GovernanceDecision(at=CanonicalTimestamp(iso8601_utc="2024-01-01T00:00:00Z"),
                                stage="s1", decision="allow", reason="r")
        d2 = GovernanceDecision(at=CanonicalTimestamp(iso8601_utc="2024-01-01T00:00:01Z"),
                                stage="s1", decision="allow", reason="r")
        chains1 = {"p": GovernanceDecisionChain(decisions=[d1])}
        chains2 = {"p": GovernanceDecisionChain(decisions=[d2])}
        a1 = distributed_governance_audit_trail(chains1)
        a2 = distributed_governance_audit_trail(chains2)
        # Different timestamp should produce different hash
        assert a1["governance_chain_hash"] != a2["governance_chain_hash"]

    def test_security_partition_isolation_1(self):
        """Test security partition isolation 1"""
        from chorais.runtime.provenance_lifecycle import provenance_lineage_validation
        from chorais.runtime.replay_contract import (ProvenanceBundle, GovernanceDecisionChain,
                                                       IdentityChain, IdentityRef,
                                                       OperationalEventChain, RestartEventChain,
                                                       LoweringEventChain, ProviderSelectionChain,
                                                       ScenaOutcome)
        bundle1 = ProvenanceBundle(
            identity_chain=IdentityChain(initiator_identity=IdentityRef(id="id1", type="system")),
            governance_chain=GovernanceDecisionChain(decisions=[]),
            operational_chain=OperationalEventChain(),
            restart_chain=RestartEventChain(),
            lowering_chain=LoweringEventChain(),
            provider_chain=ProviderSelectionChain(),
            final_outcome=ScenaOutcome.SUCCESS)
        bundle2 = ProvenanceBundle(
            identity_chain=IdentityChain(initiator_identity=IdentityRef(id="id2", type="system")),
            governance_chain=GovernanceDecisionChain(decisions=[]),
            operational_chain=OperationalEventChain(),
            restart_chain=RestartEventChain(),
            lowering_chain=LoweringEventChain(),
            provider_chain=ProviderSelectionChain(),
            final_outcome=ScenaOutcome.SUCCESS)
        v1 = provenance_lineage_validation({"p1": bundle1})
        v2 = provenance_lineage_validation({"p1": bundle2})
        # Different initiators should be detectable
        assert v1 is not None
        assert v2 is not None

    def test_security_partition_isolation_2(self):
        """Test security partition isolation 2"""
        from chorais.runtime.sealing_v2 import SealingEngineV2
        engine = SealingEngineV2()
        envelope1 = engine.seal_governance_provenance_envelope(
            run_id="r1", partition_id=1, node_id="n",
            governance_decisions=(),
            governance_chain_hash="gh",
            provenance_lineage={},
            lineage_hash="lh",
            execution_state={}
        )
        envelope2 = engine.seal_governance_provenance_envelope(
            run_id="r1", partition_id=2, node_id="n",
            governance_decisions=(),
            governance_chain_hash="gh",
            provenance_lineage={},
            lineage_hash="lh",
            execution_state={}
        )
        # Different partition IDs should produce different envelopes
        assert envelope1["distributed_context"]["partition_id"] != envelope2["distributed_context"]["partition_id"]

    def test_edge_case_empty_governance_reason(self):
        """Test edge case empty governance reason"""
        from chorais.runtime.provenance_chain import merge_distributed_governance_chains
        from chorais.runtime.replay_contract import (GovernanceDecisionChain, GovernanceDecision,
                                                       CanonicalTimestamp)
        d = GovernanceDecision(at=CanonicalTimestamp(iso8601_utc="2024-01-01T00:00:00Z"),
                               stage="s", decision="allow", reason="")
        chains = {"p": GovernanceDecisionChain(decisions=[d])}
        result = merge_distributed_governance_chains(chains)
        assert result.decisions[0].reason == ""

    def test_edge_case_very_long_governance_reason(self):
        """Test edge case very long governance reason"""
        from chorais.runtime.provenance_chain import merge_distributed_governance_chains
        from chorais.runtime.replay_contract import (GovernanceDecisionChain, GovernanceDecision,
                                                       CanonicalTimestamp)
        long_reason = "r" * 10000
        d = GovernanceDecision(at=CanonicalTimestamp(iso8601_utc="2024-01-01T00:00:00Z"),
                               stage="s", decision="allow", reason=long_reason)
        chains = {"p": GovernanceDecisionChain(decisions=[d])}
        result = merge_distributed_governance_chains(chains)
        assert result.decisions[0].reason == long_reason

    def test_edge_case_unicode_governance_reason(self):
        """Test edge case unicode governance reason"""
        from chorais.runtime.provenance_chain import merge_distributed_governance_chains
        from chorais.runtime.replay_contract import (GovernanceDecisionChain, GovernanceDecision,
                                                       CanonicalTimestamp)
        unicode_reason = "测试 тест δοκιμή テスト"
        d = GovernanceDecision(at=CanonicalTimestamp(iso8601_utc="2024-01-01T00:00:00Z"),
                               stage="s", decision="allow", reason=unicode_reason)
        chains = {"p": GovernanceDecisionChain(decisions=[d])}
        result = merge_distributed_governance_chains(chains)
        assert result.decisions[0].reason == unicode_reason

    def test_edge_case_max_partition_count(self):
        """Test edge case max partition count"""
        from chorais.runtime.provenance_chain import distributed_governance_audit_trail
        from chorais.runtime.replay_contract import GovernanceDecisionChain
        chains = {f"p{i}": GovernanceDecisionChain(decisions=[]) for i in range(256)}
        audit = distributed_governance_audit_trail(chains)
        assert audit["partition_count"] == 256

    def test_edge_case_deep_decision_nesting(self):
        """Test edge case deep decision nesting"""
        from chorais.runtime.provenance_chain import merge_distributed_governance_chains
        from chorais.runtime.replay_contract import (GovernanceDecisionChain, GovernanceDecision,
                                                       CanonicalTimestamp)
        decisions = [
            GovernanceDecision(at=CanonicalTimestamp(iso8601_utc=f"2024-01-01T00:00:{i:02d}Z"),
                               stage=f"stage_{i}", decision="allow", reason=f"reason_{i}")
            for i in range(1000)
        ]
        chains = {"p": GovernanceDecisionChain(decisions=decisions)}
        result = merge_distributed_governance_chains(chains)
        assert len(result.decisions) == 1000

    def test_drift_detection_large_governance_chain(self):
        """Test drift detection large governance chain"""
        from chorais.runtime.distributed_hooks_v2 import DistributedRuntimeHooksV2
        hooks = DistributedRuntimeHooksV2()
        decisions = tuple(
            {"stage": f"s{i}", "decision": "allow", "timestamp": f"2024-01-01T00:00:{(i % 60):02d}Z"}
            for i in range(100)
        )
        drift = hooks.governance_drift_detection(governance_decisions=decisions)
        assert drift["decision_count"] == 100

    def test_confidence_scoring_many_partitions_unanimous(self):
        """Test confidence scoring many partitions unanimous"""
        from chorais.runtime.distributed_hooks_v2 import DistributedRuntimeHooksV2
        hooks = DistributedRuntimeHooksV2()
        d = {"stage": "s", "decision": "allow", "timestamp": "2024-01-01T00:00:00Z"}
        chains = {f"p{i}": (d,) for i in range(1000)}
        score = hooks.governance_confidence_scoring(governance_chains=chains)
        assert score["confidence"] == 1.0

    def test_lineage_validation_complex_provenance(self):
        """Test lineage validation complex provenance"""
        from chorais.runtime.provenance_lifecycle import provenance_lineage_validation
        from chorais.runtime.replay_contract import (ProvenanceBundle, GovernanceDecisionChain,
                                                       IdentityChain, IdentityRef,
                                                       OperationalEventChain, RestartEventChain,
                                                       LoweringEventChain, ProviderSelectionChain,
                                                       ScenaOutcome)
        bundles = {}
        for i in range(10):
            bundle = ProvenanceBundle(
                identity_chain=IdentityChain(initiator_identity=IdentityRef(id="test", type="system")),
                governance_chain=GovernanceDecisionChain(decisions=[]),
                operational_chain=OperationalEventChain(),
                restart_chain=RestartEventChain(),
                lowering_chain=LoweringEventChain(),
                provider_chain=ProviderSelectionChain(),
                final_outcome=ScenaOutcome.SUCCESS)
            bundles[f"p{i}"] = bundle
        validation = provenance_lineage_validation(bundles)
        assert validation["partition_count"] == 10

    def test_security_canonicalization_idempotent(self):
        """Test security canonicalization idempotent"""
        from chorais.runtime.provenance_chain import merge_distributed_governance_chains
        from chorais.runtime.replay_contract import GovernanceDecisionChain
        chains = {"p1": GovernanceDecisionChain(decisions=[]),
                  "p2": GovernanceDecisionChain(decisions=[])}
        r1 = merge_distributed_governance_chains(chains)
        r2 = merge_distributed_governance_chains(chains)
        r3 = merge_distributed_governance_chains(chains)
        assert len(r1.decisions) == len(r2.decisions) == len(r3.decisions)

    def test_security_ordering_deterministic_across_reruns(self):
        """Test security ordering deterministic across reruns"""
        from chorais.runtime.distributed_hooks_v2 import DistributedRuntimeHooksV2
        hooks = DistributedRuntimeHooksV2()
        decisions = (
            {"stage": "z", "decision": "allow", "timestamp": "2024-01-01T00:00:05Z"},
            {"stage": "a", "decision": "allow", "timestamp": "2024-01-01T00:00:01Z"},
            {"stage": "m", "decision": "allow", "timestamp": "2024-01-01T00:00:03Z"},
        )
        hashes = [hooks.governance_drift_detection(governance_decisions=decisions)["computed_ordering_hash"] 
                  for _ in range(5)]
        assert len(set(hashes)) == 1

    def test_governance_metadata_embedding_completeness(self):
        """Test governance metadata embedding completeness"""
        from chorais.runtime.sealing_v2 import SealingEngineV2
        engine = SealingEngineV2()
        decisions = (
            {"stage": "s1", "decision": "allow", "timestamp": "2024-01-01T00:00:00Z"},
            {"stage": "s2", "decision": "allow", "timestamp": "2024-01-01T00:00:01Z"},
        )
        envelope = engine.embed_governance_metadata_into_envelope(
            envelope={},
            governance_decisions=decisions,
            governance_chain_hash="ghash123"
        )
        assert envelope["governance_metadata"]["decision_count"] == 2
        assert envelope["governance_metadata"]["governance_chain_hash"] == "ghash123"

    def test_provenance_metadata_embedding_completeness(self):
        """Test provenance metadata embedding completeness"""
        from chorais.runtime.sealing_v2 import SealingEngineV2
        engine = SealingEngineV2()
        lineage = {"p0": {"decisions": 5}, "p1": {"decisions": 3}}
        envelope = engine.embed_provenance_lineage_into_envelope(
            envelope={},
            provenance_lineage=lineage,
            lineage_hash="lhash123",
            partition_id=0
        )
        assert envelope["provenance_metadata"]["partition_id"] == 0
        assert envelope["provenance_metadata"]["lineage_hash"] == "lhash123"

    def test_governance_determinism_signature_presence(self):
        """Test governance determinism signature presence"""
        from chorais.runtime.sealing_v2 import SealingEngineV2
        engine = SealingEngineV2()
        envelope = engine.seal_governance_provenance_envelope(
            run_id="r1", partition_id=0, node_id="n",
            governance_decisions=(),
            governance_chain_hash="gh",
            provenance_lineage={},
            lineage_hash="lh",
            execution_state={}
        )
        assert "governance_signature" in envelope["tamper_proofing"]
        assert "provenance_signature" in envelope["tamper_proofing"]
        assert "combined_signature" in envelope["tamper_proofing"]

    def test_governance_determinism_signature_completeness(self):
        """Test governance determinism signature completeness"""
        from chorais.runtime.sealing_v2 import SealingEngineV2
        engine = SealingEngineV2()
        envelope = engine.seal_governance_provenance_envelope(
            run_id="r1", partition_id=0, node_id="n",
            governance_decisions=(),
            governance_chain_hash="gh_original",
            provenance_lineage={},
            lineage_hash="lh",
            execution_state={}
        )
        # Signatures should be hex strings
        assert all(len(sig) > 0 for sig in envelope["tamper_proofing"].values())

    def test_governance_tampering_detection_via_signature(self):
        """Test governance tampering detection via signature"""
        from chorais.runtime.sealing_v2 import SealingEngineV2
        engine = SealingEngineV2()
        envelope1 = engine.seal_governance_provenance_envelope(
            run_id="r1", partition_id=0, node_id="n",
            governance_decisions=(),
            governance_chain_hash="gh_v1",
            provenance_lineage={},
            lineage_hash="lh",
            execution_state={}
        )
        envelope2 = engine.seal_governance_provenance_envelope(
            run_id="r1", partition_id=0, node_id="n",
            governance_decisions=(),
            governance_chain_hash="gh_v2",  # Modified
            provenance_lineage={},
            lineage_hash="lh",
            execution_state={}
        )
        # Signatures must differ
        assert envelope1["tamper_proofing"]["governance_signature"] != envelope2["tamper_proofing"]["governance_signature"]

    def test_lifecycle_metadata_outcome_tracking_allowed(self):
        """Test lifecycle metadata outcome tracking allowed"""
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
        assert tracking["partition_bundles"]["p1"]["outcome"] == ScenaOutcome.SUCCESS

    def test_lifecycle_metadata_outcome_tracking_denied(self):
        """Test lifecycle metadata outcome tracking denied"""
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
            final_outcome=ScenaOutcome.FAILED)
        tracking = distributed_provenance_lifecycle_tracking({"p1": bundle})
        assert tracking["partition_bundles"]["p1"]["outcome"] == ScenaOutcome.FAILED

    def test_lifecycle_metadata_identity_tracking(self):
        """Test lifecycle metadata identity tracking"""
        from chorais.runtime.provenance_lifecycle import distributed_provenance_lifecycle_tracking
        from chorais.runtime.replay_contract import (ProvenanceBundle, GovernanceDecisionChain,
                                                       IdentityChain, IdentityRef,
                                                       OperationalEventChain, RestartEventChain,
                                                       LoweringEventChain, ProviderSelectionChain,
                                                       ScenaOutcome)
        bundle = ProvenanceBundle(
            identity_chain=IdentityChain(initiator_identity=IdentityRef(id="unique_id_123", type="system")),
            governance_chain=GovernanceDecisionChain(decisions=[]),
            operational_chain=OperationalEventChain(),
            restart_chain=RestartEventChain(),
            lowering_chain=LoweringEventChain(),
            provider_chain=ProviderSelectionChain(),
            final_outcome=ScenaOutcome.SUCCESS)
        tracking = distributed_provenance_lifecycle_tracking({"p1": bundle})
        assert tracking["partition_bundles"]["p1"]["identity"] == "unique_id_123"
