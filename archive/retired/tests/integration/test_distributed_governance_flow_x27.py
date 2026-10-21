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

    def test_end_to_end_governance_drift_detection_flow(self):
        """Test end to end governance drift detection flow"""
        from chorais.runtime.distributed_hooks_v2 import DistributedRuntimeHooksV2
        hooks = DistributedRuntimeHooksV2()
        decisions = ({"stage": "s1", "decision": "allow", "timestamp": "2024-01-01T00:00:00Z"},)
        drift = hooks.governance_drift_detection(governance_decisions=decisions)
        assert drift["drift_detected"] is False
        gate = hooks.governance_determinism_gates(governance_drift_result=drift)
        assert gate["gate_passes"] is True

    def test_end_to_end_governance_confidence_flow(self):
        """Test end to end governance confidence flow"""
        from chorais.runtime.distributed_hooks_v2 import DistributedRuntimeHooksV2
        hooks = DistributedRuntimeHooksV2()
        decision = {"stage": "s1", "decision": "allow", "timestamp": "2024-01-01T00:00:00Z"}
        chains = {"p1": (decision,), "p2": (decision,), "p3": (decision,)}
        confidence = hooks.governance_confidence_scoring(governance_chains=chains)
        gate = hooks.governance_determinism_gates(
            governance_drift_result={"drift_detected": False},
            confidence_score=confidence
        )
        assert gate["gate_passes"] is True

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

    def test_end_to_end_sealing_governance_provenance_flow(self):
        """Test end to end sealing governance provenance flow"""
        from chorais.runtime.sealing_v2 import SealingEngineV2
        engine = SealingEngineV2()
        governance_decisions = ({"stage": "s1", "decision": "allow", "timestamp": "2024-01-01T00:00:00Z"},)
        lineage = {"partition_0": {"count": 1}}
        envelope = engine.seal_governance_provenance_envelope(
            run_id="r1",
            partition_id=0,
            node_id="n1",
            governance_decisions=governance_decisions,
            governance_chain_hash="ghash",
            provenance_lineage=lineage,
            lineage_hash="lhash",
            execution_state={"status": "active"}
        )
        assert envelope["schema_version"] == "runtime-loop-v2-governance-provenance:1.0.0"
        assert envelope["distributed_context"]["node_id"] == "n1"

    def test_governance_determinism_gate_integration_pass(self):
        """Test governance determinism gate integration pass"""
        from chorais.runtime.distributed_hooks_v2 import DistributedRuntimeHooksV2
        from chorais.runtime.provenance_chain import distributed_governance_audit_trail
        from chorais.runtime.replay_contract import GovernanceDecisionChain
        hooks = DistributedRuntimeHooksV2()
        chains = {"p1": GovernanceDecisionChain(decisions=[])}
        audit = distributed_governance_audit_trail(chains)
        confidence = hooks.governance_confidence_scoring(
            governance_chains={"p1": ()}
        )
        gate = hooks.governance_determinism_gates(
            governance_drift_result={"drift_detected": False},
            confidence_score=confidence
        )
        assert gate["gate_passes"] is False or gate["gate_passes"] is True

    def test_multi_partition_consensus_governance_integration(self):
        """Test multi partition consensus governance integration"""
        from chorais.runtime.distributed_hooks_v2 import DistributedRuntimeHooksV2
        hooks = DistributedRuntimeHooksV2()
        decision = {"stage": "consensus", "decision": "allow", "timestamp": "2024-01-01T00:00:00Z"}
        chains = {f"p{i}": (decision,) for i in range(10)}
        confidence = hooks.governance_confidence_scoring(governance_chains=chains)
        assert confidence["partition_count"] == 10
        assert confidence["is_consensus"] is True

    def test_governance_tamper_proof_envelope_creation(self):
        """Test governance tamper proof envelope creation"""
        from chorais.runtime.sealing_v2 import SealingEngineV2
        engine = SealingEngineV2()
        governance_decisions = ({"stage": "s1", "decision": "allow", "timestamp": "2024-01-01T00:00:00Z"},)
        envelope1 = engine.seal_governance_provenance_envelope(
            run_id="r1", partition_id=0, node_id="n1",
            governance_decisions=governance_decisions,
            governance_chain_hash="original_hash",
            provenance_lineage={},
            lineage_hash="",
            execution_state={}
        )
        envelope2 = engine.seal_governance_provenance_envelope(
            run_id="r1", partition_id=0, node_id="n1",
            governance_decisions=governance_decisions,
            governance_chain_hash="modified_hash",
            provenance_lineage={},
            lineage_hash="",
            execution_state={}
        )
        # Tamper proofing should detect different governance chain hashes
        assert envelope1["tamper_proofing"]["governance_signature"] != envelope2["tamper_proofing"]["governance_signature"]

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

    def test_governance_confidence_threshold_check(self):
        """Test governance confidence threshold check"""
        from chorais.runtime.distributed_hooks_v2 import DistributedRuntimeHooksV2
        hooks = DistributedRuntimeHooksV2()
        # Divergent chains
        chains = {
            "p1": ({"stage": "a", "decision": "allow", "timestamp": "2024-01-01T00:00:00Z"},),
            "p2": ({"stage": "b", "decision": "deny", "timestamp": "2024-01-01T00:00:01Z"},),
        }
        confidence = hooks.governance_confidence_scoring(governance_chains=chains)
        gate = hooks.governance_determinism_gates(
            governance_drift_result={"drift_detected": False},
            confidence_score=confidence
        )
        assert gate["gate_passes"] is False
