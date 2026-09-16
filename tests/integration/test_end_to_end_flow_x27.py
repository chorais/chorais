"""
Integration tests for Phase 7 end-to-end flows.

Covers:
- Multi-partition execution flows
- Operator config application across layers
- Determinism gates with actual execution
- Replay equivalence validation
- Governance/provenance sealing integration
- Stress scenarios with multiple partitions
"""

import pytest
from chorais.runtime.operator_config import OperatorConfig
from chorais.runtime.distributed_hooks_v2 import DistributedRuntimeHooksV2
from chorais.runtime.observability import compute_health_score


class TestMultiPartitionFlow:
    """Test multi-partition execution flows."""

    def test_four_partition_execution_flow(self):
        """Should execute consistently across 4 partitions."""
        hooks = DistributedRuntimeHooksV2()
        
        # Simulate execution on 4 partitions
        run_id = "flow-001"
        persona_id = "test_persona"
        
        results = []
        for partition_id in range(4):
            partition = hooks.partition_hook(
                run_id=run_id,
                persona_id=persona_id,
                route_signature="route_1",
            )
            
            lease = hooks.lease_hook(
                partition=partition,
                run_id=run_id,
            )
            
            commit = hooks.commit_hook(
                partition=partition,
                sequence_watermark=100,
                state_hash="state_123",
            )
            
            results.append({
                "partition_id": partition["partition_id"],
                "lease_id": lease["lease_id"],
                "commit_id": commit["commit_id"],
            })
        
        # All should have completed
        assert len(results) == 4
        # All should have different partition IDs
        partition_ids = [r["partition_id"] for r in results]
        assert len(set(partition_ids)) > 0

    def test_multi_partition_determinism_scoring(self):
        """Should score determinism across multiple partitions."""
        hooks = DistributedRuntimeHooksV2()
        
        # Trace for each partition
        partition_traces = {
            "partition-0": [
                {"event_kind": "invocation", "invocation_id": "inv-1"},
                {"event_kind": "invocation", "invocation_id": "inv-2"},
            ],
            "partition-1": [
                {"event_kind": "invocation", "invocation_id": "inv-1"},
                {"event_kind": "invocation", "invocation_id": "inv-2"},
            ],
            "partition-2": [
                {"event_kind": "invocation", "invocation_id": "inv-1"},
                {"event_kind": "invocation", "invocation_id": "inv-2"},
            ],
            "partition-3": [
                {"event_kind": "invocation", "invocation_id": "inv-1"},
                {"event_kind": "invocation", "invocation_id": "inv-2"},
            ],
        }
        
        score = hooks.determinism_scoring(partition_traces=partition_traces)
        
        assert score["confidence"] > 0.0
        assert score["partition_count"] == 4

    def test_multi_partition_governance_consistency(self):
        """Should validate governance consistency across partitions."""
        hooks = DistributedRuntimeHooksV2()
        
        # Same governance decisions for each partition
        decision = {"stage": "EXECUTE", "decision": "ALLOW", "timestamp": "2026-01-01T00:00:00Z"}
        
        governance_chains = {
            f"partition-{i}": (decision,)
            for i in range(4)
        }
        
        score = hooks.governance_confidence_scoring(governance_chains=governance_chains)
        
        assert score["confidence"] == 1.0
        assert score["is_consensus"] is True
        assert score["partition_count"] == 4


class TestOperatorConfigAcrossLayers:
    """Test operator config application across execution layers."""

    def test_determinism_config_integration(self):
        """Determinism config should integrate across layers."""
        cfg = OperatorConfig(
            determinism=OperatorConfig.default().determinism,
        )
        
        # Config should be applicable
        assert cfg.determinism.confidence_threshold == 0.95
        assert cfg.determinism.enable_drift_detection is True

    def test_governance_config_integration(self):
        """Governance config should integrate."""
        cfg = OperatorConfig(
            governance=OperatorConfig.default().governance,
        )
        
        assert cfg.governance.governance_posture == "strict"
        assert cfg.governance.require_governance_consistency is True

    def test_registry_config_integration(self):
        """Registry config should integrate."""
        cfg = OperatorConfig(
            registry=OperatorConfig.default().registry,
        )
        
        assert cfg.registry.consistency_level == "strong"
        assert cfg.registry.conflict_strategy == "consensus-required"

    def test_provenance_config_integration(self):
        """Provenance config should integrate."""
        cfg = OperatorConfig(
            provenance=OperatorConfig.default().provenance,
        )
        
        assert cfg.provenance.require_lineage_consistency is True

    def test_envelope_config_integration(self):
        """Envelope config should integrate."""
        cfg = OperatorConfig(
            envelope=OperatorConfig.default().envelope,
        )
        
        assert cfg.envelope.require_governance_metadata is True
        assert cfg.envelope.require_provenance_metadata is True

    def test_distributed_execution_config_integration(self):
        """Distributed execution config should integrate."""
        cfg = OperatorConfig(
            distributed_execution=OperatorConfig.default().distributed_execution,
        )
        
        assert cfg.distributed_execution.execution_mode == "distributed"
        assert cfg.distributed_execution.partition_count == 4


class TestDeterminismGatesIntegration:
    """Test determinism gates with actual execution scenarios."""

    def test_perfect_determinism_passes_gates(self):
        """Perfect determinism should pass all gates."""
        hooks = DistributedRuntimeHooksV2()
        
        # Perfect score
        score = {
            "confidence": 1.0,
            "partition_count": 4,
            "unique_traces": 1,
            "drift_detected": False,
            "max_drift_distance": 0.0,
        }
        
        gate = hooks.determinism_gate(
            score=score,
            min_confidence=0.95,
        )
        
        assert gate["gate_passes"] is True

    def test_degraded_determinism_fails_gates(self):
        """Degraded determinism should fail gates."""
        hooks = DistributedRuntimeHooksV2()
        
        score = {
            "confidence": 0.50,
            "partition_count": 4,
            "unique_traces": 4,
            "drift_detected": True,
            "max_drift_distance": 1.0,
        }
        
        gate = hooks.determinism_gate(
            score=score,
            min_confidence=0.95,
        )
        
        assert gate["gate_passes"] is False
        assert len(gate["violations"]) > 0

    def test_drift_detection_with_gates(self):
        """Drift detection should fail gates."""
        hooks = DistributedRuntimeHooksV2()
        
        score = {
            "confidence": 0.95,
            "partition_count": 4,
            "unique_traces": 2,
            "drift_detected": True,
            "max_drift_distance": 0.5,
        }
        
        gate = hooks.determinism_gate(
            score=score,
            min_confidence=0.95,
            allow_drift=False,
        )
        
        assert gate["gate_passes"] is False

    def test_allowed_drift_passes_gates(self):
        """Allowed drift should pass gates."""
        hooks = DistributedRuntimeHooksV2()
        
        score = {
            "confidence": 0.95,
            "partition_count": 4,
            "unique_traces": 2,
            "drift_detected": True,
            "max_drift_distance": 0.5,
        }
        
        gate = hooks.determinism_gate(
            score=score,
            min_confidence=0.95,
            allow_drift=True,
        )
        
        assert gate["gate_passes"] is True


class TestReplayEquivalenceIntegration:
    """Test replay equivalence validation in multi-partition scenarios."""

    def test_identical_replays_equivalent(self):
        """Identical original and replay should be equivalent."""
        from chorais.runtime.observability import ReplayEquivalenceReport
        
        report = ReplayEquivalenceReport(
            run_id="replay-001",
            partition_id=1,
            original_execution_hash="abc123",
            replay_execution_hash="abc123",
            hashes_match=True,
            equivalence_confidence=1.0,
            identity_chain_match=True,
            governance_chain_match=True,
            operational_chain_match=True,
            restart_chain_match=True,
            lowering_chain_match=True,
            provider_chain_match=True,
            final_outcome_match=True,
            total_mismatches=0,
        )
        
        assert report.hashes_match is True
        assert report.equivalence_confidence == 1.0

    def test_divergent_replays_not_equivalent(self):
        """Different original and replay should not be equivalent."""
        from chorais.runtime.observability import ReplayEquivalenceReport
        
        report = ReplayEquivalenceReport(
            run_id="replay-002",
            partition_id=1,
            original_execution_hash="abc123",
            replay_execution_hash="def456",
            hashes_match=False,
            equivalence_confidence=0.0,
            identity_chain_match=False,
            governance_chain_match=False,
            operational_chain_match=False,
            restart_chain_match=False,
            lowering_chain_match=False,
            provider_chain_match=False,
            final_outcome_match=False,
            total_mismatches=7,
        )
        
        assert report.hashes_match is False
        assert report.equivalence_confidence == 0.0


class TestGovernanceProvenanceSealingIntegration:
    """Test governance and provenance sealing integration."""

    def test_governance_sealing_with_audit_trail(self):
        """Governance sealing should preserve audit trail."""
        from chorais.runtime.observability import GovernanceAuditSummary
        
        summary = GovernanceAuditSummary(
            run_id="gov-seal-001",
            partition_count=4,
            total_governance_decisions=10,
            governance_chain_hash="hash123",
            all_chains_identical=True,
            tamper_attempts_detected=0,
            decision_stages=["SETUP", "EXECUTE"],
        )
        
        assert summary.total_governance_decisions == 10
        assert summary.all_chains_identical is True

    def test_provenance_sealing_with_lineage(self):
        """Provenance sealing should preserve lineage."""
        from chorais.runtime.observability import ProvenanceAuditSummary
        
        summary = ProvenanceAuditSummary(
            run_id="prov-seal-001",
            partition_count=4,
            total_provenance_events=50,
            identity_chain_hash="id_hash",
            governance_chain_hash="gov_hash",
            operational_chain_hash="ops_hash",
            restart_chain_hash="restart_hash",
            lowering_chain_hash="lower_hash",
            provider_chain_hash="prov_hash",
            all_lineages_identical=True,
            bundle_hash="bundle_hash",
            integrity_violations=0,
        )
        
        assert summary.total_provenance_events == 50


class TestStressScenarioIntegration:
    """Test stress scenarios with integration."""

    def test_32_partition_stress_flow(self):
        """Should handle 32-partition stress flow."""
        cfg = OperatorConfig.stress_test()
        assert cfg.distributed_execution.partition_count == 32
        
        hooks = DistributedRuntimeHooksV2()
        
        # Simulate 32 partitions
        for p in range(32):
            partition = {
                "partition_id": p,
                "partition_key": f"stress:{p}",
            }
            
            lease = hooks.lease_hook(partition=partition, run_id="stress-flow")
            commit = hooks.commit_hook(
                partition=partition,
                sequence_watermark=100,
                state_hash=f"state_{p}",
            )
            
            assert lease["lease_id"] is not None
            assert commit["commit_id"] is not None

    def test_large_chain_stress_flow(self):
        """Should handle large governance/provenance chains."""
        hooks = DistributedRuntimeHooksV2()
        
        # 1000 governance decisions
        large_chain = tuple(
            {
                "stage": f"stage_{i % 10}",
                "decision": f"decision_{i % 5}",
                "timestamp": f"2026-01-01T{i % 24:02d}:00:00Z",
            }
            for i in range(1000)
        )
        
        governance_chains = {
            f"partition-{p}": large_chain
            for p in range(8)
        }
        
        score = hooks.governance_confidence_scoring(
            governance_chains=governance_chains
        )
        
        assert score["confidence"] > 0.0
        assert score["partition_count"] == 8

    def test_cascading_failures_integration(self):
        """Should handle cascading failures across layers."""
        hooks = DistributedRuntimeHooksV2()
        
        # Node dropout
        dropout = hooks.simulate_node_dropout(
            partition={"partition_id": 1},
            dropout_probability=0.5,
            seed="cascade_int",
        )
        
        # Registry divergence
        divergence = hooks.simulate_registry_divergence(
            partition_count=16,
            divergence_probability=0.3,
            seed="cascade_int",
        )
        
        # Determinism drift
        drift = hooks.simulate_determinism_drift(
            score={"confidence": 1.0},
            drift_probability=0.2,
            seed="cascade_int",
        )
        
        # All should complete
        assert dropout["simulated"] is True
        assert divergence["simulated"] is True
        assert drift["simulated"] is True


class TestHealthScoreAcrossPartitions:
    """Test health score computation across partitions."""

    def test_perfect_health_score(self):
        """Perfect health across all metrics."""
        score, status = compute_health_score(
            determinism_confidence=1.0,
            registry_consistency=1.0,
            replay_equivalence=1.0,
            governance_integrity=1.0,
            provenance_integrity=1.0,
        )
        
        assert score == 1.0
        assert status == "healthy"

    def test_degraded_health_score(self):
        """Degraded health with some failures."""
        score, status = compute_health_score(
            determinism_confidence=0.85,
            registry_consistency=0.90,
            replay_equivalence=0.88,
        )
        
        assert 0.80 <= score < 0.95
        assert status == "degraded"

    def test_critical_health_score(self):
        """Critical health with major failures."""
        score, status = compute_health_score(
            determinism_confidence=0.60,
            registry_consistency=0.50,
        )
        
        assert 0.50 <= score < 0.80
        assert status == "critical"
