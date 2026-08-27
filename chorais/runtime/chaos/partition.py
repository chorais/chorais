"""
Mesh Partition Simulator — CEIT-2.8.9
Simulates network partitions, soft partitions, asymmetric partitions,
multi-zone partitions, and partition healing.
"""

from dataclasses import dataclass, field, asdict
from datetime import datetime, timezone
from typing import Dict, List, Set, Tuple, Optional
import uuid
import json


class PartitionType:
    """Partition type constants."""
    HARD = "hard"  # A cannot see B
    SOFT = "soft"  # Latency spikes, partial visibility
    ASYMMETRIC = "asymmetric"  # A sees B, B cannot see A
    MULTI_ZONE = "multi_zone"  # A/B/C zones with selective visibility


class PartitionStatus:
    """Partition status constants."""
    CREATING = "creating"
    ACTIVE = "active"
    HEALING = "healing"
    HEALED = "healed"
    FAILED = "failed"


@dataclass(frozen=True)
class PartitionEdge:
    """Single edge in a partition."""
    source_node: str
    target_node: str
    visibility: bool = False  # Can communication occur?
    latency_spike_ms: int = 0  # Additional latency during partition


@dataclass(frozen=True)
class PartitionConfig:
    """Configuration for a network partition scenario."""
    partition_id: str
    partition_type: str  # hard, soft, asymmetric, multi_zone
    affected_nodes: List[str]
    partition_edges: List[PartitionEdge]
    duration_seconds: int
    latency_spike_ms: int = 0  # For soft partitions
    packet_loss_percent: int = 0  # 0-100
    reorder_probability: float = 0.0  # 0.0-1.0
    created_at: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat() + "Z")
    
    def to_json(self) -> str:
        """Deterministic JSON serialization."""
        data = asdict(self)
        data['partition_edges'] = [asdict(e) for e in self.partition_edges]
        return json.dumps(data, sort_keys=True)


@dataclass(frozen=True)
class PartitionEvent:
    """Event triggered by partition activity."""
    event_id: str
    partition_id: str
    event_type: str  # partition_created, partition_active, partition_healing, partition_healed
    timestamp_utc: str
    affected_nodes: List[str]
    affected_edges: List[Tuple[str, str]]  # (source, target) tuples
    severity: str  # info, warn, critical
    description: str
    
    def to_json(self) -> str:
        """Deterministic JSON serialization."""
        return json.dumps(asdict(self), sort_keys=True)


@dataclass
class PartitionRecoveryMetrics:
    """Metrics on partition recovery."""
    partition_id: str
    recovery_start_time: str
    recovery_end_time: Optional[str]
    nodes_recovered: int
    edges_recovered: int
    total_recovery_time_ms: Optional[int]
    cascading_failures: int
    recovery_success: bool
    recovery_obstacles: List[str]


class PartitionSimulator:
    """Simulates mesh network partitions."""
    
    def __init__(self):
        """Initialize partition simulator."""
        self.partitions: Dict[str, PartitionConfig] = {}
        self.partition_status: Dict[str, str] = {}
        self.partition_events: Dict[str, List[PartitionEvent]] = {}
        self.partition_recovery: Dict[str, PartitionRecoveryMetrics] = {}
        self.node_partition_map: Dict[str, Set[str]] = {}  # node → partition IDs
        self.edge_partition_map: Dict[Tuple[str, str], Set[str]] = {}  # edge → partition IDs
    
    def create_hard_partition(
        self,
        nodes_group_a: List[str],
        nodes_group_b: List[str],
        duration_seconds: int,
    ) -> PartitionConfig:
        """Create hard partition (A ↔→ B)."""
        partition_id = f"part_{uuid.uuid4().hex[:12]}"
        
        # Create edges: A↔B blocked, within-group allowed
        edges = []
        
        # Block A→B
        for a_node in nodes_group_a:
            for b_node in nodes_group_b:
                edges.append(PartitionEdge(a_node, b_node, visibility=False))
                edges.append(PartitionEdge(b_node, a_node, visibility=False))
        
        affected_nodes = nodes_group_a + nodes_group_b
        
        partition = PartitionConfig(
            partition_id=partition_id,
            partition_type=PartitionType.HARD,
            affected_nodes=affected_nodes,
            partition_edges=edges,
            duration_seconds=duration_seconds,
            latency_spike_ms=0,
        )
        
        self.partitions[partition_id] = partition
        self.partition_status[partition_id] = PartitionStatus.CREATING
        self.partition_events[partition_id] = []
        
        # Record nodes involved
        for node in affected_nodes:
            if node not in self.node_partition_map:
                self.node_partition_map[node] = set()
            self.node_partition_map[node].add(partition_id)
        
        # Record edges involved
        for edge in edges:
            key = (edge.source_node, edge.target_node)
            if key not in self.edge_partition_map:
                self.edge_partition_map[key] = set()
            self.edge_partition_map[key].add(partition_id)
        
        return partition
    
    def create_soft_partition(
        self,
        nodes_group_a: List[str],
        nodes_group_b: List[str],
        duration_seconds: int,
        latency_spike_ms: int = 500,
        packet_loss_percent: int = 20,
    ) -> PartitionConfig:
        """Create soft partition (latency/loss, still visible)."""
        partition_id = f"part_{uuid.uuid4().hex[:12]}"
        
        # Create edges: A↔B visible but degraded
        edges = []
        
        for a_node in nodes_group_a:
            for b_node in nodes_group_b:
                edges.append(PartitionEdge(
                    a_node, b_node,
                    visibility=True,
                    latency_spike_ms=latency_spike_ms
                ))
                edges.append(PartitionEdge(
                    b_node, a_node,
                    visibility=True,
                    latency_spike_ms=latency_spike_ms
                ))
        
        affected_nodes = nodes_group_a + nodes_group_b
        
        partition = PartitionConfig(
            partition_id=partition_id,
            partition_type=PartitionType.SOFT,
            affected_nodes=affected_nodes,
            partition_edges=edges,
            duration_seconds=duration_seconds,
            latency_spike_ms=latency_spike_ms,
            packet_loss_percent=packet_loss_percent,
        )
        
        self.partitions[partition_id] = partition
        self.partition_status[partition_id] = PartitionStatus.CREATING
        self.partition_events[partition_id] = []
        
        for node in affected_nodes:
            if node not in self.node_partition_map:
                self.node_partition_map[node] = set()
            self.node_partition_map[node].add(partition_id)
        
        for edge in edges:
            key = (edge.source_node, edge.target_node)
            if key not in self.edge_partition_map:
                self.edge_partition_map[key] = set()
            self.edge_partition_map[key].add(partition_id)
        
        return partition
    
    def create_asymmetric_partition(
        self,
        source_nodes: List[str],
        target_nodes: List[str],
        duration_seconds: int,
    ) -> PartitionConfig:
        """Create asymmetric partition (A→B allowed, B→A blocked)."""
        partition_id = f"part_{uuid.uuid4().hex[:12]}"
        
        edges = []
        
        # A can send to B, B cannot send to A
        for src in source_nodes:
            for tgt in target_nodes:
                edges.append(PartitionEdge(src, tgt, visibility=True))  # A→B OK
                edges.append(PartitionEdge(tgt, src, visibility=False))  # B→A blocked
        
        affected_nodes = list(set(source_nodes + target_nodes))
        
        partition = PartitionConfig(
            partition_id=partition_id,
            partition_type=PartitionType.ASYMMETRIC,
            affected_nodes=affected_nodes,
            partition_edges=edges,
            duration_seconds=duration_seconds,
        )
        
        self.partitions[partition_id] = partition
        self.partition_status[partition_id] = PartitionStatus.CREATING
        self.partition_events[partition_id] = []
        
        for node in affected_nodes:
            if node not in self.node_partition_map:
                self.node_partition_map[node] = set()
            self.node_partition_map[node].add(partition_id)
        
        for edge in edges:
            key = (edge.source_node, edge.target_node)
            if key not in self.edge_partition_map:
                self.edge_partition_map[key] = set()
            self.edge_partition_map[key].add(partition_id)
        
        return partition
    
    async def activate_partition(self, partition_id: str) -> PartitionEvent:
        """Activate partition, starting simulation."""
        if partition_id not in self.partitions:
            raise ValueError(f"Partition {partition_id} not found")
        
        partition = self.partitions[partition_id]
        self.partition_status[partition_id] = PartitionStatus.ACTIVE
        
        now = datetime.now(timezone.utc).isoformat().replace('+00:00', 'Z')
        event = PartitionEvent(
            event_id=f"event_{uuid.uuid4().hex[:12]}",
            partition_id=partition_id,
            event_type="partition_active",
            timestamp_utc=now,
            affected_nodes=partition.affected_nodes,
            affected_edges=[(e.source_node, e.target_node) for e in partition.partition_edges if not e.visibility],
            severity="critical",
            description=f"Partition {partition.partition_type} activated on nodes {partition.affected_nodes}",
        )
        
        self.partition_events[partition_id].append(event)
        return event
    
    async def heal_partition(self, partition_id: str) -> Tuple[PartitionEvent, PartitionRecoveryMetrics]:
        """Begin healing partition."""
        if partition_id not in self.partitions:
            raise ValueError(f"Partition {partition_id} not found")
        
        self.partition_status[partition_id] = PartitionStatus.HEALING
        
        now = datetime.now(timezone.utc).isoformat().replace('+00:00', 'Z')
        event = PartitionEvent(
            event_id=f"event_{uuid.uuid4().hex[:12]}",
            partition_id=partition_id,
            event_type="partition_healing",
            timestamp_utc=now,
            affected_nodes=self.partitions[partition_id].affected_nodes,
            affected_edges=[],
            severity="warn",
            description=f"Partition {partition_id} healing started",
        )
        
        self.partition_events[partition_id].append(event)
        
        # Create recovery metrics
        recovery = PartitionRecoveryMetrics(
            partition_id=partition_id,
            recovery_start_time=now,
            recovery_end_time=None,
            nodes_recovered=0,
            edges_recovered=0,
            total_recovery_time_ms=None,
            cascading_failures=0,
            recovery_success=False,
            recovery_obstacles=[],
        )
        
        self.partition_recovery[partition_id] = recovery
        
        return event, recovery
    
    async def complete_healing(self, partition_id: str) -> PartitionEvent:
        """Complete partition healing."""
        if partition_id not in self.partitions:
            raise ValueError(f"Partition {partition_id} not found")
        
        self.partition_status[partition_id] = PartitionStatus.HEALED
        
        partition = self.partitions[partition_id]
        now = datetime.now(timezone.utc).isoformat().replace('+00:00', 'Z')
        
        event = PartitionEvent(
            event_id=f"event_{uuid.uuid4().hex[:12]}",
            partition_id=partition_id,
            event_type="partition_healed",
            timestamp_utc=now,
            affected_nodes=partition.affected_nodes,
            affected_edges=[(e.source_node, e.target_node) for e in partition.partition_edges],
            severity="info",
            description=f"Partition {partition_id} healed; all edges restored",
        )
        
        self.partition_events[partition_id].append(event)
        
        # Update recovery metrics
        if partition_id in self.partition_recovery:
            recovery = self.partition_recovery[partition_id]
            start_dt = datetime.fromisoformat(recovery.recovery_start_time.replace('Z', '+00:00'))
            end_dt = datetime.fromisoformat(now.replace('Z', '+00:00'))
            start_ms = int(start_dt.timestamp() * 1000)
            end_ms = int(end_dt.timestamp() * 1000)
            
            self.partition_recovery[partition_id] = PartitionRecoveryMetrics(
                partition_id=partition_id,
                recovery_start_time=recovery.recovery_start_time,
                recovery_end_time=now,
                nodes_recovered=len(partition.affected_nodes),
                edges_recovered=len(partition.partition_edges),
                total_recovery_time_ms=end_ms - start_ms,
                cascading_failures=recovery.cascading_failures,
                recovery_success=True,
                recovery_obstacles=recovery.recovery_obstacles,
            )
        
        return event
    
    def is_edge_partitioned(self, source_node: str, target_node: str) -> bool:
        """Check if edge is blocked by ANY active partition (union of blocks)."""
        edge_key = (source_node, target_node)
        
        if edge_key not in self.edge_partition_map:
            return False
        
        # Check if ANY active partition blocks this edge
        for partition_id in self.edge_partition_map[edge_key]:
            if self.partition_status.get(partition_id) == PartitionStatus.ACTIVE:
                partition = self.partitions[partition_id]
                
                # Check if this edge is blocked in this partition
                for edge in partition.partition_edges:
                    if edge.source_node == source_node and edge.target_node == target_node:
                        if not edge.visibility:  # If blocked, return True immediately
                            return True
                        break  # Edge found but not blocked in this partition, check next
        
        return False
    
    def get_partition_latency_spike(self, source_node: str, target_node: str) -> int:
        """Get latency spike for edge due to active partitions."""
        edge_key = (source_node, target_node)
        max_spike = 0
        
        if edge_key not in self.edge_partition_map:
            return 0
        
        for partition_id in self.edge_partition_map[edge_key]:
            if self.partition_status.get(partition_id) == PartitionStatus.ACTIVE:
                partition = self.partitions[partition_id]
                
                for edge in partition.partition_edges:
                    if edge.source_node == source_node and edge.target_node == target_node:
                        max_spike = max(max_spike, edge.latency_spike_ms)
        
        return max_spike
    
    def get_partitions_for_node(self, node_id: str) -> List[str]:
        """Get all partitions affecting a node."""
        return list(self.node_partition_map.get(node_id, set()))
    
    async def list_active_partitions(self) -> List[PartitionConfig]:
        """List all active partitions."""
        return [
            p for p in self.partitions.values()
            if self.partition_status.get(p.partition_id) == PartitionStatus.ACTIVE
        ]


# Global singleton
_partition_simulator: Optional[PartitionSimulator] = None

def get_partition_simulator() -> PartitionSimulator:
    """Get global partition simulator."""
    global _partition_simulator
    if _partition_simulator is None:
        _partition_simulator = PartitionSimulator()
    return _partition_simulator

def reset_partition_simulator() -> None:
    """Reset global partition simulator for testing."""
    global _partition_simulator
    _partition_simulator = PartitionSimulator()
