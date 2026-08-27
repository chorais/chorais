"""
Chaos Telemetry WebSocket Broadcaster — CEIT-2.8.9
Real-time WebSocket broadcasting of chaos events for observability.
"""

from dataclasses import dataclass, asdict
from typing import Dict, Set, Optional, Callable, Awaitable
from enum import Enum
from datetime import datetime, timezone
import json
import uuid
from asyncio import Queue


class ChaosEventSeverity(Enum):
    """Event severity levels."""
    INFO = "info"
    WARN = "warn"
    CRITICAL = "critical"


@dataclass(frozen=True)
class ChaosEventMetadata:
    """Metadata for chaos events."""
    event_id: str
    event_type: str  # "partition_active", "denial_activated", "edge_partitioned", etc.
    scenario_type: str  # "mesh_partition", "governance_denial", "node_failure", etc.
    severity: ChaosEventSeverity
    timestamp: str  # ISO 8601 UTC
    description: str
    
    affected_nodes: tuple = ()  # Tuple for immutability
    affected_edges: int = 0
    affected_operations: tuple = ()  # Tuple for immutability
    latency_spike_ms: int = 0
    
    def to_dict(self) -> dict:
        """Convert to dict with proper typing."""
        return {
            "event_id": self.event_id,
            "event_type": self.event_type,
            "scenario_type": self.scenario_type,
            "severity": self.severity.value,
            "timestamp": self.timestamp,
            "description": self.description,
            "affected_nodes": list(self.affected_nodes),
            "affected_edges": self.affected_edges,
            "affected_operations": list(self.affected_operations),
            "latency_spike_ms": self.latency_spike_ms,
        }
    
    def to_json(self) -> str:
        """Serialize to deterministic JSON."""
        return json.dumps(self.to_dict(), sort_keys=True, default=str)


@dataclass(frozen=True)
class ChaosScenarioUpdate:
    """Scenario status update for broadcasting."""
    scenario_id: str
    scenario_type: str
    status: str  # "running", "healing", "healed", "resolving", "resolved"
    start_time: str  # ISO 8601 UTC
    duration_seconds: int
    nodes_affected: int = 0
    edges_affected: int = 0
    operations_denied: int = 0
    recovery_time_seconds: int = 0
    
    def to_dict(self) -> dict:
        """Convert to dict."""
        return {
            "scenario_id": self.scenario_id,
            "scenario_type": self.scenario_type,
            "status": self.status,
            "start_time": self.start_time,
            "duration_seconds": self.duration_seconds,
            "nodes_affected": self.nodes_affected,
            "edges_affected": self.edges_affected,
            "operations_denied": self.operations_denied,
            "recovery_time_seconds": self.recovery_time_seconds,
        }
    
    def to_json(self) -> str:
        """Serialize to deterministic JSON."""
        return json.dumps(self.to_dict(), sort_keys=True, default=str)


class ChaosTelemetryBroadcaster:
    """
    Broadcasts chaos events via WebSocket to connected clients.
    Integrates with partition simulator, governance denial, and chaos engine.
    """
    
    _instance: Optional['ChaosTelemetryBroadcaster'] = None
    
    def __init__(self):
        """Initialize broadcaster."""
        self.connected_clients: Set[str] = set()  # WebSocket client IDs
        self.client_queues: Dict[str, Queue] = {}  # Event queues per client
        self.event_history: list = []  # Last 1000 events
        self.scenario_subscriptions: Dict[str, Set[str]] = {}  # scenario_id → client_ids
        self.enabled = True
    
    async def register_client(self, client_id: str) -> Queue:
        """Register new WebSocket client."""
        if client_id not in self.connected_clients:
            self.connected_clients.add(client_id)
            self.client_queues[client_id] = Queue()
            
            # Send event history to new client
            for event in self.event_history[-50:]:  # Last 50 events
                await self.client_queues[client_id].put({
                    "type": "chaos_event",
                    "event": event,
                })
        
        return self.client_queues[client_id]
    
    async def unregister_client(self, client_id: str) -> None:
        """Unregister WebSocket client."""
        self.connected_clients.discard(client_id)
        if client_id in self.client_queues:
            del self.client_queues[client_id]
        
        # Cleanup subscriptions
        for scenario_ids in self.scenario_subscriptions.values():
            scenario_ids.discard(client_id)
    
    async def broadcast_chaos_event(
        self,
        event_metadata: ChaosEventMetadata,
    ) -> None:
        """Broadcast chaos event to all connected clients."""
        if not self.enabled:
            return
        
        event_dict = event_metadata.to_dict()
        self.event_history.append(event_dict)
        
        # Keep only last 1000 events
        if len(self.event_history) > 1000:
            self.event_history = self.event_history[-1000:]
        
        message = {
            "type": "chaos_event",
            "event": event_dict,
        }
        
        # Broadcast to all clients
        for client_id in list(self.connected_clients):
            if client_id in self.client_queues:
                await self.client_queues[client_id].put(message)
    
    async def broadcast_scenario_update(
        self,
        update: ChaosScenarioUpdate,
    ) -> None:
        """Broadcast scenario status update."""
        if not self.enabled:
            return
        
        message = {
            "type": "scenario_update",
            "scenario": update.to_dict(),
        }
        
        # Broadcast to subscribed clients (or all if no subscriptions)
        if update.scenario_id in self.scenario_subscriptions:
            subscribed = self.scenario_subscriptions[update.scenario_id]
            for client_id in subscribed:
                if client_id in self.client_queues:
                    await self.client_queues[client_id].put(message)
        else:
            # Broadcast to all
            for client_id in list(self.connected_clients):
                if client_id in self.client_queues:
                    await self.client_queues[client_id].put(message)
    
    async def subscribe_to_scenario(
        self,
        client_id: str,
        scenario_id: str,
    ) -> None:
        """Subscribe client to scenario updates."""
        if scenario_id not in self.scenario_subscriptions:
            self.scenario_subscriptions[scenario_id] = set()
        
        self.scenario_subscriptions[scenario_id].add(client_id)
    
    async def unsubscribe_from_scenario(
        self,
        client_id: str,
        scenario_id: str,
    ) -> None:
        """Unsubscribe client from scenario updates."""
        if scenario_id in self.scenario_subscriptions:
            self.scenario_subscriptions[scenario_id].discard(client_id)
            if not self.scenario_subscriptions[scenario_id]:
                del self.scenario_subscriptions[scenario_id]
    
    def get_event_history(self, limit: int = 100) -> list:
        """Get recent event history."""
        return self.event_history[-limit:]
    
    async def emit_partition_event(
        self,
        event_type: str,  # "partition_active", "partition_healing", "partition_healed", "edge_partitioned"
        partition_id: str,
        affected_nodes: tuple,
        severity: ChaosEventSeverity = ChaosEventSeverity.WARN,
        latency_spike_ms: int = 0,
    ) -> None:
        """Emit partition simulator event."""
        descriptions = {
            "partition_active": "Mesh partition activated",
            "partition_healing": "Mesh partition healing in progress",
            "partition_healed": "Mesh partition healed successfully",
            "edge_partitioned": "Edge blocked by partition",
        }
        
        event = ChaosEventMetadata(
            event_id=str(uuid.uuid4()),
            event_type=event_type,
            scenario_type="mesh_partition",
            severity=severity,
            timestamp=datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
            description=descriptions.get(event_type, event_type),
            affected_nodes=affected_nodes,
            latency_spike_ms=latency_spike_ms,
        )
        
        await self.broadcast_chaos_event(event)
    
    async def emit_denial_event(
        self,
        event_type: str,  # "denial_activated", "denial_resolving", "denial_resolved", "operation_denied"
        denial_id: str,
        affected_operations: tuple,
        affected_nodes: tuple,
        severity: ChaosEventSeverity = ChaosEventSeverity.CRITICAL,
    ) -> None:
        """Emit governance denial event."""
        descriptions = {
            "denial_activated": "Governance denial scenario activated",
            "denial_resolving": "Governance denial scenario resolving",
            "denial_resolved": "Governance denial scenario resolved",
            "operation_denied": "Operation denied by governance policy",
        }
        
        event = ChaosEventMetadata(
            event_id=str(uuid.uuid4()),
            event_type=event_type,
            scenario_type="governance_denial",
            severity=severity,
            timestamp=datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
            description=descriptions.get(event_type, event_type),
            affected_operations=affected_operations,
            affected_nodes=affected_nodes,
        )
        
        await self.broadcast_chaos_event(event)
    
    async def emit_node_failure_event(
        self,
        node_id: str,
        failure_type: str,  # "hard_failure", "slow", "cascade"
        severity: ChaosEventSeverity = ChaosEventSeverity.CRITICAL,
    ) -> None:
        """Emit node failure event."""
        event = ChaosEventMetadata(
            event_id=str(uuid.uuid4()),
            event_type="node_failure",
            scenario_type="node_failure",
            severity=severity,
            timestamp=datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
            description=f"Node failure: {failure_type}",
            affected_nodes=(node_id,),
        )
        
        await self.broadcast_chaos_event(event)
    
    def enable(self) -> None:
        """Enable broadcasting."""
        self.enabled = True
    
    def disable(self) -> None:
        """Disable broadcasting (for testing)."""
        self.enabled = False
    
    @classmethod
    def get_instance(cls) -> 'ChaosTelemetryBroadcaster':
        """Get or create singleton instance."""
        if cls._instance is None:
            cls._instance = ChaosTelemetryBroadcaster()
        return cls._instance


# Global singleton accessor
_broadcaster: Optional[ChaosTelemetryBroadcaster] = None


def get_chaos_telemetry_broadcaster() -> ChaosTelemetryBroadcaster:
    """Get or create chaos telemetry broadcaster."""
    global _broadcaster
    if _broadcaster is None:
        _broadcaster = ChaosTelemetryBroadcaster.get_instance()
    return _broadcaster
