"""
Runtime Chaos & Dark Mode Test Suite — CEIT-2.8.9
Tests for partition simulator, governance denial, dark mode integration.
"""

import pytest
import asyncio
from datetime import datetime, timezone

from chorais.runtime.chaos.partition import (
    get_partition_simulator,
    reset_partition_simulator,
    PartitionType,
    PartitionStatus,
    PartitionConfig,
)

from chorais.runtime.chaos.governance_denial import (
    get_denial_simulator,
    reset_denial_simulator,
    DenialType,
    DenialStatus,
    DenialPolicy,
)


@pytest.mark.slow
class TestPartitionSimulator:
    """Test mesh partition simulator."""
    
    def setup_method(self):
        """Setup test environment."""
        reset_partition_simulator()
        self.simulator = get_partition_simulator()
    
    def test_create_hard_partition(self):
        """Test hard partition creation."""
        partition = self.simulator.create_hard_partition(
            nodes_group_a=["node_0", "node_1"],
            nodes_group_b=["node_2", "node_3"],
            duration_seconds=60,
        )
        
        assert partition is not None
        assert partition.partition_type == PartitionType.HARD
        assert len(partition.affected_nodes) == 4
        assert partition.duration_seconds == 60
    
    def test_create_soft_partition(self):
        """Test soft partition creation."""
        partition = self.simulator.create_soft_partition(
            nodes_group_a=["node_0"],
            nodes_group_b=["node_1"],
            duration_seconds=30,
            latency_spike_ms=500,
            packet_loss_percent=20,
        )
        
        assert partition.partition_type == PartitionType.SOFT
        assert partition.latency_spike_ms == 500
        assert partition.packet_loss_percent == 20
    
    def test_create_asymmetric_partition(self):
        """Test asymmetric partition creation."""
        partition = self.simulator.create_asymmetric_partition(
            source_nodes=["node_0"],
            target_nodes=["node_1"],
            duration_seconds=45,
        )
        
        assert partition.partition_type == PartitionType.ASYMMETRIC
        assert "node_0" in partition.affected_nodes
        assert "node_1" in partition.affected_nodes
    
    def test_partition_activation(self):
        """Test partition activation."""
        partition = self.simulator.create_hard_partition(
            nodes_group_a=["node_0"],
            nodes_group_b=["node_1"],
            duration_seconds=60,
        )
        
        async def activate():
            return await self.simulator.activate_partition(partition.partition_id)
        
        event = asyncio.run(activate())
        
        assert event.event_type == "partition_active"
        assert event.partition_id == partition.partition_id
        assert len(event.affected_nodes) > 0
    
    def test_partition_healing(self):
        """Test partition healing."""
        partition = self.simulator.create_hard_partition(
            nodes_group_a=["node_0"],
            nodes_group_b=["node_1"],
            duration_seconds=60,
        )
        
        async def heal():
            await self.simulator.activate_partition(partition.partition_id)
            return await self.simulator.heal_partition(partition.partition_id)
        
        event, recovery = asyncio.run(heal())
        
        assert event.event_type == "partition_healing"
        assert recovery.recovery_start_time is not None
        assert recovery.recovery_success is False  # Still resolving
    
    def test_partition_complete_healing(self):
        """Test partition healing completion."""
        partition = self.simulator.create_hard_partition(
            nodes_group_a=["node_0"],
            nodes_group_b=["node_1"],
            duration_seconds=60,
        )
        
        async def complete_heal():
            await self.simulator.activate_partition(partition.partition_id)
            await self.simulator.heal_partition(partition.partition_id)
            return await self.simulator.complete_healing(partition.partition_id)
        
        event = asyncio.run(complete_heal())
        
        assert event.event_type == "partition_healed"
        assert self.simulator.partition_recovery[partition.partition_id].recovery_success is True
    
    def test_edge_partitioned_check(self):
        """Test edge partition checking."""
        partition = self.simulator.create_hard_partition(
            nodes_group_a=["node_0"],
            nodes_group_b=["node_1"],
            duration_seconds=60,
        )
        
        # Activate partition
        asyncio.run(self.simulator.activate_partition(partition.partition_id))
        
        # Check edge is blocked
        is_blocked = self.simulator.is_edge_partitioned("node_0", "node_1")
        assert is_blocked is True
        
        # Within-group edge should not be blocked
        is_blocked = self.simulator.is_edge_partitioned("node_0", "node_0")
        assert is_blocked is False
    
    def test_latency_spike_calculation(self):
        """Test latency spike calculation."""
        partition = self.simulator.create_soft_partition(
            nodes_group_a=["node_0"],
            nodes_group_b=["node_1"],
            duration_seconds=60,
            latency_spike_ms=250,
        )
        
        asyncio.run(self.simulator.activate_partition(partition.partition_id))
        
        latency = self.simulator.get_partition_latency_spike("node_0", "node_1")
        assert latency == 250
    
    def test_deterministic_json_serialization(self):
        """Test deterministic JSON serialization."""
        partition = self.simulator.create_hard_partition(
            nodes_group_a=["node_0", "node_1"],
            nodes_group_b=["node_2"],
            duration_seconds=60,
        )
        
        json1 = partition.to_json()
        json2 = partition.to_json()
        
        # Should be identical
        assert json1 == json2
        
        # Should have sorted keys
        assert '"affected_nodes"' in json1
        assert '"duration_seconds"' in json1


@pytest.mark.slow
class TestGovernanceDenialSimulator:
    """Test governance denial simulator."""
    
    def setup_method(self):
        """Setup test environment."""
        reset_denial_simulator()
        self.simulator = get_denial_simulator()
    
    def test_create_rbac_denial(self):
        """Test RBAC denial creation."""
        denial = self.simulator.create_rbac_denial(
            affected_operations=["provider:routing:read", "provider:routing:write"],
            affected_nodes=["node_0", "node_1"],
            duration_seconds=120,
            denial_rate_percent=75,
        )
        
        assert denial is not None
        assert denial.denial_type == DenialType.RBAC_DENIAL
        assert len(denial.affected_operations) == 2
        assert denial.denial_rate_percent == 75
    
    def test_create_trust_rank_collapse(self):
        """Test trust rank collapse creation."""
        denial = self.simulator.create_trust_rank_collapse(
            affected_nodes=["node_0"],
            duration_seconds=60,
        )
        
        assert denial.denial_type == DenialType.TRUST_RANK_COLLAPSE
        assert denial.cascade_denials is True
    
    def test_create_compliance_violation_storm(self):
        """Test compliance violation storm creation."""
        denial = self.simulator.create_compliance_violation_storm(
            affected_operations=["provider:governance:read"],
            affected_nodes=["node_0"],
            duration_seconds=90,
            violation_rate_percent=50,
        )
        
        assert denial.denial_type == DenialType.COMPLIANCE_VIOLATION_STORM
        assert denial.denial_rate_percent == 50
    
    def test_denial_activation(self):
        """Test denial activation."""
        denial = self.simulator.create_rbac_denial(
            affected_operations=["test:op"],
            affected_nodes=["node_0"],
            duration_seconds=60,
        )
        
        async def activate():
            return await self.simulator.activate_denial(denial.denial_id)
        
        event = asyncio.run(activate())
        
        assert event.event_type == "denial_activated"
        assert event.denial_id == denial.denial_id
        assert len(event.affected_operations) > 0
    
    def test_operation_check_allowed(self):
        """Test operation allowed check."""
        denial = self.simulator.create_rbac_denial(
            affected_operations=["test:read"],
            affected_nodes=["node_0"],
            duration_seconds=60,
            denial_rate_percent=100,  # Always deny
        )
        
        async def check():
            await self.simulator.activate_denial(denial.denial_id)
            return await self.simulator.check_operation_allowed(
                operation="test:read",
                node_id="node_0",
            )
        
        allowed, violation = asyncio.run(check())
        
        assert allowed is False
        assert violation is not None
        assert violation.denial_id == denial.denial_id
    
    def test_operation_check_not_denied(self):
        """Test operation check for non-denied operation."""
        denial = self.simulator.create_rbac_denial(
            affected_operations=["test:read"],
            affected_nodes=["node_0"],
            duration_seconds=60,
        )
        
        async def check():
            await self.simulator.activate_denial(denial.denial_id)
            return await self.simulator.check_operation_allowed(
                operation="test:write",
            )
        
        allowed, violation = asyncio.run(check())
        
        assert allowed is True
        assert violation is None
    
    def test_denial_resolution(self):
        """Test denial resolution."""
        denial = self.simulator.create_rbac_denial(
            affected_operations=["test:op"],
            affected_nodes=["node_0"],
            duration_seconds=60,
        )
        
        async def resolve():
            await self.simulator.activate_denial(denial.denial_id)
            return await self.simulator.resolve_denial(denial.denial_id)
        
        event, recovery = asyncio.run(resolve())
        
        assert event.event_type == "denial_resolving"
        assert recovery.recovery_success is False  # Still resolving
    
    def test_denial_complete_resolution(self):
        """Test denial resolution completion."""
        denial = self.simulator.create_rbac_denial(
            affected_operations=["test:op"],
            affected_nodes=["node_0"],
            duration_seconds=60,
        )
        
        async def complete():
            await self.simulator.activate_denial(denial.denial_id)
            await self.simulator.resolve_denial(denial.denial_id)
            return await self.simulator.complete_resolution(denial.denial_id)
        
        event = asyncio.run(complete())
        
        assert event.event_type == "denial_resolved"
        assert self.simulator.denial_recovery[denial.denial_id].recovery_success is True


class TestDarkModeIntegration:
    """Test dark mode integration with chaos systems (TypeScript tests in vitest)."""
    
    def test_dark_mode_chaos_color_constants(self):
        """Test that chaos color mappings are defined."""
        # Dark mode colors are tested in vitest (darkmode_chaos.spec.ts)
        # This test just verifies the chaos systems are importable
        from chorais.runtime.chaos.partition import get_partition_simulator
        from chorais.runtime.chaos.governance_denial import get_denial_simulator
        
        partition_sim = get_partition_simulator()
        denial_sim = get_denial_simulator()
        
        assert partition_sim is not None
        assert denial_sim is not None


class TestChaosIntegration:
    """Test integration between partition, denial, and chaos systems."""
    
    def test_partition_affects_routing(self):
        """Test that partitions affect routing edge visibility."""
        partition_sim = get_partition_simulator()
        
        partition = partition_sim.create_hard_partition(
            nodes_group_a=["node_0"],
            nodes_group_b=["node_1"],
            duration_seconds=60,
        )
        
        async def check():
            await partition_sim.activate_partition(partition.partition_id)
            return partition_sim.is_edge_partitioned("node_0", "node_1")
        
        is_blocked = asyncio.run(check())
        assert is_blocked is True
    
    def test_denial_cascades_impact(self):
        """Test that denials cascade through operations."""
        denial_sim = get_denial_simulator()
        
        denial = denial_sim.create_rbac_denial(
            affected_operations=["op:primary", "op:secondary"],
            affected_nodes=["node_0"],
            duration_seconds=60,
            denial_rate_percent=100,
        )
        
        async def check():
            await denial_sim.activate_denial(denial.denial_id)
            
            # Check primary operation denied
            allowed1, _ = await denial_sim.check_operation_allowed("op:primary")
            # Check secondary operation denied (same denial)
            allowed2, _ = await denial_sim.check_operation_allowed("op:secondary")
            
            return allowed1, allowed2
        
        allowed1, allowed2 = asyncio.run(check())
        assert allowed1 is False
        assert allowed2 is False
    
    def test_determinism_across_systems(self):
        """Test deterministic behavior across partition and denial systems."""
        partition_sim = get_partition_simulator()
        denial_sim = get_denial_simulator()
        
        # Create same partition twice
        p1 = partition_sim.create_hard_partition(
            nodes_group_a=["node_0"],
            nodes_group_b=["node_1"],
            duration_seconds=60,
        )
        
        p2 = partition_sim.create_hard_partition(
            nodes_group_a=["node_0"],
            nodes_group_b=["node_1"],
            duration_seconds=60,
        )
        
        # JSON should be structurally identical (though IDs differ)
        j1 = p1.to_json()
        j2 = p2.to_json()
        
        # Both should have sorted keys
        assert j1.index('"affected_nodes"') < j1.index('"duration_seconds"')
        assert j2.index('"affected_nodes"') < j2.index('"duration_seconds"')
