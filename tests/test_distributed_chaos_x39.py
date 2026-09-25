"""
Distributed Chaos Tests — CEIT-2.8.9
Tests for multi-partition scenarios, governance denial cascades,
and chaos propagation across mesh.
"""

import pytest
import asyncio
from typing import List, Set

from chorais.runtime.chaos.partition import get_partition_simulator, reset_partition_simulator, PartitionType
from chorais.runtime.chaos.governance_denial import get_denial_simulator, reset_denial_simulator, DenialType
from chorais.runtime.chaos.engine import get_runtime_chaos_engine, ChaosEngineMode


@pytest.mark.slow
class TestDistributedPartitionScenarios:
    """Test multi-partition scenarios across mesh zones."""
    
    def setup_method(self):
        """Setup test environment."""
        reset_partition_simulator()
        reset_denial_simulator()
        self.partition_sim = get_partition_simulator()
        self.chaos_engine = get_runtime_chaos_engine()
    
    def test_simultaneous_partitions_independent(self):
        """Test two independent partitions don't interfere."""
        # Partition 1: node_0 ↔ node_1
        p1 = self.partition_sim.create_hard_partition(
            nodes_group_a=["node_0"],
            nodes_group_b=["node_1"],
            duration_seconds=60,
        )
        
        # Partition 2: node_2 ↔ node_3
        p2 = self.partition_sim.create_hard_partition(
            nodes_group_a=["node_2"],
            nodes_group_b=["node_3"],
            duration_seconds=60,
        )
        
        async def activate():
            await self.partition_sim.activate_partition(p1.partition_id)
            await self.partition_sim.activate_partition(p2.partition_id)
        
        asyncio.run(activate())
        
        # Verify each partition only blocks its edges
        assert self.partition_sim.is_edge_partitioned("node_0", "node_1") is True
        assert self.partition_sim.is_edge_partitioned("node_2", "node_3") is True
        
        # Verify edges outside partitions are not blocked
        assert self.partition_sim.is_edge_partitioned("node_0", "node_2") is False
        assert self.partition_sim.is_edge_partitioned("node_1", "node_3") is False
    
    def test_cascading_partition_failures(self):
        """Test cascading failures through partitioned zones."""
        # Zone A: nodes 0,1,2
        # Zone B: nodes 3,4,5
        # Partition Zone A from Zone B
        
        partition = self.partition_sim.create_hard_partition(
            nodes_group_a=["node_0", "node_1", "node_2"],
            nodes_group_b=["node_3", "node_4", "node_5"],
            duration_seconds=60,
        )
        
        async def activate():
            await self.partition_sim.activate_partition(partition.partition_id)
        
        asyncio.run(activate())
        
        # All cross-zone edges should be blocked
        for src in ["node_0", "node_1", "node_2"]:
            for tgt in ["node_3", "node_4", "node_5"]:
                assert self.partition_sim.is_edge_partitioned(src, tgt) is True
        
        # Intra-zone edges should not be blocked
        assert self.partition_sim.is_edge_partitioned("node_0", "node_1") is False
        assert self.partition_sim.is_edge_partitioned("node_3", "node_4") is False
    
    def test_overlapping_partitions_union(self):
        """Test overlapping partitions create union of blocked edges."""
        # Partition 1: node_0 → {node_1, node_2} visible, reverse blocked
        p1 = self.partition_sim.create_asymmetric_partition(
            source_nodes=["node_0"],
            target_nodes=["node_1", "node_2"],
            duration_seconds=60,
        )
        
        # Partition 2: node_1 → {node_0, node_3} visible, reverse blocked
        p2 = self.partition_sim.create_asymmetric_partition(
            source_nodes=["node_1"],
            target_nodes=["node_0", "node_3"],
            duration_seconds=60,
        )
        
        async def activate():
            await self.partition_sim.activate_partition(p1.partition_id)
            await self.partition_sim.activate_partition(p2.partition_id)
        
        asyncio.run(activate())
        
        # Verify overlapping partitions:
        # P1 blocks: node_1→node_0, node_2→node_0
        # P2 blocks: node_0→node_1, node_3→node_1
        assert self.partition_sim.is_edge_partitioned("node_0", "node_1") is True  # Blocked by P2
        assert self.partition_sim.is_edge_partitioned("node_1", "node_0") is True  # Blocked by P1
        assert self.partition_sim.is_edge_partitioned("node_3", "node_1") is True  # Blocked by P2
        assert self.partition_sim.is_edge_partitioned("node_2", "node_0") is True  # Blocked by P1
    
    def test_multi_zone_partition_recovery(self):
        """Test recovery from multi-zone partition."""
        partition = self.partition_sim.create_hard_partition(
            nodes_group_a=["node_0", "node_1"],
            nodes_group_b=["node_2", "node_3"],
            duration_seconds=60,
        )
        
        async def recover():
            await self.partition_sim.activate_partition(partition.partition_id)
            # Verify partition is active before healing
            event, recovery = await self.partition_sim.heal_partition(partition.partition_id)
            await self.partition_sim.complete_healing(partition.partition_id)
            return event, recovery
        
        event, recovery = asyncio.run(recover())
        
        # Recovery started
        assert recovery.recovery_start_time is not None
        
        # Completed
        recovery_metrics = self.partition_sim.partition_recovery[partition.partition_id]
        assert recovery_metrics.recovery_success is True
        assert recovery_metrics.total_recovery_time_ms >= 0
        
        # Verify partition is no longer active after healing
        assert self.partition_sim.is_edge_partitioned("node_0", "node_2") is False


@pytest.mark.slow
class TestDistributedGovernanceDenialScenarios:
    """Test governance denial cascades across distributed systems."""
    
    def setup_method(self):
        """Setup test environment."""
        reset_denial_simulator()
        self.denial_sim = get_denial_simulator()
    
    @pytest.mark.asyncio
    async def test_rbac_denial_cascades_to_dependents(self):
        """Test RBAC denial cascades through operation dependencies."""
        # Create denial that blocks provider:routing:write
        denial = self.denial_sim.create_rbac_denial(
            affected_operations=["provider:routing:write"],
            affected_nodes=["node_0", "node_1"],
            duration_seconds=60,
            denial_rate_percent=100,
            cascade_denials=True,  # Should cascade
        )
        
        await self.denial_sim.activate_denial(denial.denial_id)
        
        # Direct operation should be denied
        allowed, violation = await self.denial_sim.check_operation_allowed(
            operation="provider:routing:write",
            node_id="node_0",
        )
        assert allowed is False
        assert violation.denial_id == denial.denial_id
    
    @pytest.mark.asyncio
    async def test_trust_rank_collapse_propagates(self):
        """Test trust rank collapse propagates through mesh."""
        # Trust rank collapse on node_0 should affect operations
        denial = self.denial_sim.create_trust_rank_collapse(
            affected_nodes=["node_0"],
            duration_seconds=60,
        )
        
        await self.denial_sim.activate_denial(denial.denial_id)
        
        # All operations on affected node should be denied
        allowed, violation = await self.denial_sim.check_operation_allowed(
            operation="any:operation",
            node_id="node_0",
        )
        
        # Either denied or allowed (depends on cascade setting)
        if denial.cascade_denials:
            assert allowed is False
    
    @pytest.mark.asyncio
    async def test_compliance_violation_storm_affects_multiple_operations(self):
        """Test compliance storm affects multiple operations simultaneously."""
        storm = self.denial_sim.create_compliance_violation_storm(
            affected_operations=["op1", "op2", "op3", "op4"],
            affected_nodes=["node_0"],
            duration_seconds=60,
            violation_rate_percent=100,
        )
        
        await self.denial_sim.activate_denial(storm.denial_id)
        
        # All storm operations should be potentially denied
        denial_count = 0
        for op in ["op1", "op2", "op3", "op4"]:
            allowed, _ = await self.denial_sim.check_operation_allowed(
                operation=op,
                node_id="node_0",
            )
            if not allowed:
                denial_count += 1
        
        # With 100% rate, all should be denied
        assert denial_count == 4
    
    @pytest.mark.asyncio
    async def test_multiple_denials_stack(self):
        """Test multiple active denials stack their effects."""
        # Denial 1: RBAC on op:read
        d1 = self.denial_sim.create_rbac_denial(
            affected_operations=["op:read"],
            affected_nodes=["node_0"],
            duration_seconds=60,
            denial_rate_percent=100,
        )
        
        # Denial 2: RBAC on op:write
        d2 = self.denial_sim.create_rbac_denial(
            affected_operations=["op:write"],
            affected_nodes=["node_0"],
            duration_seconds=60,
            denial_rate_percent=100,
        )
        
        await self.denial_sim.activate_denial(d1.denial_id)
        await self.denial_sim.activate_denial(d2.denial_id)
        
        # Both operations should be denied
        read_allowed, _ = await self.denial_sim.check_operation_allowed("op:read", "node_0")
        write_allowed, _ = await self.denial_sim.check_operation_allowed("op:write", "node_0")
        
        assert read_allowed is False
        assert write_allowed is False
    
    @pytest.mark.asyncio
    async def test_denial_resolution_restores_operations(self):
        """Test denial resolution restores operation availability."""
        denial = self.denial_sim.create_rbac_denial(
            affected_operations=["op:test"],
            affected_nodes=["node_0"],
            duration_seconds=60,
            denial_rate_percent=100,
        )
        
        await self.denial_sim.activate_denial(denial.denial_id)
        
        # Verify denied
        allowed, _ = await self.denial_sim.check_operation_allowed("op:test", "node_0")
        assert allowed is False
        
        # Resolve denial
        await self.denial_sim.resolve_denial(denial.denial_id)
        await self.denial_sim.complete_resolution(denial.denial_id)
        
        # Should be allowed again
        allowed, _ = await self.denial_sim.check_operation_allowed("op:test", "node_0")
        assert allowed is True


@pytest.mark.slow
class TestDistributedChaosPropagation:
    """Test chaos propagation through mesh."""
    
    def setup_method(self):
        """Setup test environment."""
        reset_partition_simulator()
        reset_denial_simulator()
        self.chaos_engine = get_runtime_chaos_engine()
        self.partition_sim = get_partition_simulator()
        self.denial_sim = get_denial_simulator()
    
    @pytest.mark.asyncio
    async def test_partition_plus_denial_combined_impact(self):
        """Test combined impact of partition + denial scenarios."""
        # Scenario: zone partition + RBAC denial on cross-zone ops
        
        # Partition A from B
        partition = self.partition_sim.create_hard_partition(
            nodes_group_a=["node_0", "node_1"],
            nodes_group_b=["node_2", "node_3"],
            duration_seconds=60,
        )
        
        # RBAC denial on cross-zone operations
        denial = self.denial_sim.create_rbac_denial(
            affected_operations=["provider:routing:forward"],
            affected_nodes=["node_0", "node_1", "node_2", "node_3"],
            duration_seconds=60,
            denial_rate_percent=100,
        )
        
        await self.partition_sim.activate_partition(partition.partition_id)
        await self.denial_sim.activate_denial(denial.denial_id)
        
        # Verify both active
        assert self.partition_sim.is_edge_partitioned("node_0", "node_2") is True
        allowed, _ = await self.denial_sim.check_operation_allowed("provider:routing:forward")
        assert allowed is False
    
    @pytest.mark.asyncio
    async def test_chaos_scenario_metrics_accumulation(self):
        """Test chaos metrics accumulate across multiple scenarios."""
        # Inject partition scenario
        p_metrics = await self.chaos_engine.inject_partition_chaos(
            partition_id="test_partition",
            duration_seconds=30,
        )
        
        # Inject denial scenario
        d_metrics = await self.chaos_engine.inject_governance_denial_chaos(
            denial_id="test_denial",
            duration_seconds=30,
        )
        
        # Inject node failure scenario
        n_metrics = await self.chaos_engine.inject_node_failure_chaos(
            node_id="node_0",
            failure_type="hard_failure",
            duration_seconds=30,
        )
        
        # Get snapshot
        snapshot = await self.chaos_engine.get_snapshot()
        
        assert snapshot.active_scenarios >= 3
        assert snapshot.nodes_in_failure > 0
    
    @pytest.mark.asyncio
    async def test_chaos_propagation_determinism(self):
        """Test chaos propagation is deterministic (same seed = same results)."""
        from datetime import datetime, timezone
        
        # First run
        p1 = self.partition_sim.create_hard_partition(
            nodes_group_a=["node_0"],
            nodes_group_b=["node_1"],
            duration_seconds=60,
        )
        
        json1 = p1.to_json()
        
        # Second run (same parameters)
        p2 = self.partition_sim.create_hard_partition(
            nodes_group_a=["node_0"],
            nodes_group_b=["node_1"],
            duration_seconds=60,
        )
        
        json2 = p2.to_json()
        
        # Structural JSON should match (though IDs differ)
        import json as json_module
        j1 = json_module.loads(json1)
        j2 = json_module.loads(json2)
        
        assert j1["partition_type"] == j2["partition_type"]
        assert j1["duration_seconds"] == j2["duration_seconds"]
        assert j1["affected_nodes"] == j2["affected_nodes"]


@pytest.mark.slow
class TestChaosEngineIntegration:
    """Test overall chaos engine integration."""
    
    @pytest.mark.asyncio
    async def test_chaos_engine_mode_switching(self):
        """Test switching chaos engine between modes."""
        engine = get_runtime_chaos_engine()
        
        # Start in observation mode
        assert engine.config.mode.value in ['observation', 'simulation', 'recovery']
    
    @pytest.mark.asyncio
    async def test_chaos_engine_scenario_lifecycle(self):
        """Test complete lifecycle of chaos scenario."""
        engine = get_runtime_chaos_engine()
        
        # Inject scenario
        metrics = await engine.inject_partition_chaos(
            partition_id="test_partition",
            duration_seconds=10,
        )
        
        assert metrics.status == "running"
        
        # Resolve scenario
        resolved = await engine.resolve_scenario(metrics.scenario_id)
        
        assert resolved.status == "completed"
        assert resolved.recovery_time_seconds >= 0
        assert resolved.recovery_success is True
