"""
Chaos Telemetry Models & Broadcasting — CEIT-2.8.5.4 Phase 5
Integrates chaos events with live telemetry WebSocket stream.
"""

from dataclasses import dataclass, asdict
from datetime import datetime
from typing import Dict, List, Optional, Any
from enum import Enum
import json


class TelemetrySubscriptionType(str, Enum):
    """Telemetry subscription types."""
    MESH = "mesh"
    ROUTING = "routing"
    PROVENANCE = "provenance"
    CERTIFICATION = "certification"
    FASTLANE = "fastlane"
    CHAOS = "chaos"  # NEW: Chaos subscription type
    STRESS = "stress"
    SIMULATOR = "simulator"


@dataclass(frozen=True)
class ChaosTelemetryEvent:
    """Chaos event for telemetry streaming."""
    event_id: str
    scenario_id: str
    event_type: str  # node_failure, edge_removal, chain_corruption, etc.
    severity: str  # info, warn, critical
    timestamp_utc: str
    affected_nodes: List[str]
    affected_edges: List[tuple]
    affected_chains: List[str]
    affected_subsystems: List[str]
    description: str
    
    def to_json(self) -> str:
        """Serialize to deterministic JSON."""
        data = asdict(self)
        # Convert tuples to lists for JSON serialization
        data['affected_edges'] = [list(e) for e in self.affected_edges]
        return json.dumps(data, sort_keys=True)


@dataclass(frozen=True)
class ChaosMetricsUpdate:
    """Chaos metrics update for dashboard."""
    timestamp_utc: str
    active_scenarios: int
    total_events_since_start: int
    total_nodes_affected: int
    total_edges_affected: int
    total_chains_affected: int
    total_certs_affected: int
    failure_rate_percent: float
    subsystem_failure_rates: Dict[str, float]  # subsystem -> failure rate %
    
    def to_json(self) -> str:
        """Serialize to deterministic JSON."""
        return json.dumps(asdict(self), sort_keys=True)


class ChaosTelemetryBroadcaster:
    """Broadcasts chaos events to connected WebSocket clients."""
    
    def __init__(self, connection_manager: 'ConnectionManager'):
        """Initialize broadcaster with connection manager reference."""
        self.connection_manager = connection_manager
    
    async def broadcast_chaos_event(
        self,
        event: ChaosTelemetryEvent,
        client_ids: Optional[List[str]] = None,
    ) -> None:
        """
        Broadcast a chaos event to subscribed clients.
        
        Args:
            event: The chaos telemetry event
            client_ids: Optional list of specific client IDs. If None, broadcasts to all subscribed.
        """
        message = {
            "type": "chaos_event",
            "subscription_type": TelemetrySubscriptionType.CHAOS.value,
            "data": json.loads(event.to_json()),
            "timestamp_utc": event.timestamp_utc,
        }
        
        message_str = json.dumps(message, sort_keys=True)
        
        if client_ids is None:
            # Broadcast to all clients subscribed to chaos
            subscribed_clients = self._get_chaos_subscribers()
        else:
            subscribed_clients = client_ids
        
        await self.connection_manager.broadcast(subscribed_clients, message_str)
    
    async def broadcast_chaos_metrics(
        self,
        metrics: ChaosMetricsUpdate,
        client_ids: Optional[List[str]] = None,
    ) -> None:
        """
        Broadcast chaos metrics update to subscribed clients.
        
        Args:
            metrics: The chaos metrics update
            client_ids: Optional list of specific client IDs. If None, broadcasts to all subscribed.
        """
        message = {
            "type": "chaos_metrics",
            "subscription_type": TelemetrySubscriptionType.CHAOS.value,
            "data": json.loads(metrics.to_json()),
            "timestamp_utc": metrics.timestamp_utc,
        }
        
        message_str = json.dumps(message, sort_keys=True)
        
        if client_ids is None:
            subscribed_clients = self._get_chaos_subscribers()
        else:
            subscribed_clients = client_ids
        
        await self.connection_manager.broadcast(subscribed_clients, message_str)
    
    def _get_chaos_subscribers(self) -> List[str]:
        """Get list of clients subscribed to chaos events."""
        # This would be implemented based on connection manager's subscription tracking
        chaos_subscribers = []
        
        for client_id, subscriptions in self.connection_manager.subscriptions.items():
            if any(
                sub.subscription_type == TelemetrySubscriptionType.CHAOS
                for sub in subscriptions
            ):
                chaos_subscribers.append(client_id)
        
        return chaos_subscribers


async def integrate_chaos_with_simulator(
    chaos_event: ChaosTelemetryEvent,
    simulator: 'MeshSimulator',
) -> None:
    """
    Integrate chaos event with simulator state updates.
    
    Args:
        chaos_event: The chaos telemetry event to integrate
        simulator: The mesh simulator instance
    """
    # Update simulator node states based on chaos event
    if 'node' in chaos_event.event_type:
        for node_id in chaos_event.affected_nodes:
            if chaos_event.event_type == 'node_failure':
                simulator.set_node_state(node_id, 'unhealthy')
            elif chaos_event.event_type == 'node_restart':
                simulator.set_node_state(node_id, 'recovering')
            elif chaos_event.event_type == 'node_partition':
                simulator.set_node_state(node_id, 'partitioned')
    
    # Update routing graph based on routing chaos
    if 'routing' in chaos_event.event_type or 'edge' in chaos_event.event_type:
        for edge in chaos_event.affected_edges:
            from_node, to_node = edge
            if chaos_event.event_type == 'edge_removal':
                simulator.remove_edge(from_node, to_node)
            elif chaos_event.event_type == 'edge_corruption':
                simulator.corrupt_edge(from_node, to_node)
    
    # Update provenance chains based on provenance chaos
    if 'provenance' in chaos_event.event_type or 'chain' in chaos_event.event_type:
        for chain_id in chaos_event.affected_chains:
            if chaos_event.event_type == 'chain_corruption':
                simulator.corrupt_chain(chain_id)
            elif chaos_event.event_type == 'event_storm':
                simulator.inject_event_storm(chain_id)


async def integrate_chaos_with_dashboard(
    metrics: ChaosMetricsUpdate,
    dashboard: 'PerformanceDashboard',
) -> None:
    """
    Integrate chaos metrics with performance dashboard.
    
    Args:
        metrics: The chaos metrics update
        dashboard: The performance dashboard instance
    """
    # Add chaos-induced latency spike data
    dashboard.add_metric(
        metric_name='chaos_failure_rate',
        value=metrics.failure_rate_percent,
        timestamp_utc=metrics.timestamp_utc,
    )
    
    # Add subsystem-specific failure rates
    for subsystem, failure_rate in metrics.subsystem_failure_rates.items():
        dashboard.add_metric(
            metric_name=f'chaos_{subsystem}_failure_rate',
            value=failure_rate,
            timestamp_utc=metrics.timestamp_utc,
            tags={'subsystem': subsystem},
        )
    
    # Update affected node count
    dashboard.add_metric(
        metric_name='chaos_nodes_affected',
        value=metrics.total_nodes_affected,
        timestamp_utc=metrics.timestamp_utc,
    )
