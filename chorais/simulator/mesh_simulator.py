"""Mesh simulator for fault injection and condition testing (CEIT-2.8.5.2).

Enables simulation of mesh degradation scenarios, routing failures, and
provenance/fastlane state changes.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Any, Dict, List, Optional

from chorais.web.mesh.models import (
    MeshNode,
    MeshTopology,
    NodeHealth,
    NodePosture,
    NodeTrustRank,
    RoutingEdge,
    CertificationStatus,
    FastlaneStatus,
)


class SimulationEventType(str, Enum):
    """Type of simulation event."""

    # Node events
    NODE_HEALTH_DEGRADE = "node_health_degrade"
    NODE_HEALTH_RECOVER = "node_health_recover"
    NODE_POSTURE_CHANGE = "node_posture_change"
    NODE_TRUST_RANK_CHANGE = "node_trust_rank_change"
    NODE_CAPABILITY_ADD = "node_capability_add"
    NODE_CAPABILITY_REMOVE = "node_capability_remove"
    NODE_SCHEMA_DRIFT = "node_schema_drift"
    NODE_CERTIFICATION_EXPIRE = "node_certification_expire"
    NODE_CACHE_INVALIDATE = "node_cache_invalidate"

    # Routing events
    ROUTING_EDGE_ADD = "routing_edge_add"
    ROUTING_EDGE_REMOVE = "routing_edge_remove"
    ROUTING_LATENCY_SPIKE = "routing_latency_spike"
    ROUTING_PLAN_FAILURE = "routing_plan_failure"

    # Provenance events
    PROVENANCE_EVENT_STORM = "provenance_event_storm"
    PROVENANCE_CHAIN_CORRUPTION = "provenance_chain_corruption"
    PROVENANCE_REPLAY_DELAY = "provenance_replay_delay"

    # Fastlane events
    FASTLANE_CACHE_INVALIDATE = "fastlane_cache_invalidate"
    FASTLANE_TTL_EXPIRE = "fastlane_ttl_expire"
    FASTLANE_POISONING_ATTEMPT = "fastlane_poisoning_attempt"


@dataclass(frozen=True)
class SimulationEvent:
    """Single simulation event."""

    event_id: str
    event_type: SimulationEventType
    node_id: str
    timestamp_utc: str
    parameters: Dict[str, Any] = field(default_factory=dict)
    applied: bool = False
    duration_seconds: int = 0  # If 0, permanent until manually reverted
    metadata: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dict."""
        return {
            "event_id": self.event_id,
            "event_type": self.event_type.value,
            "node_id": self.node_id,
            "timestamp_utc": self.timestamp_utc,
            "parameters": dict(self.parameters),
            "applied": self.applied,
            "duration_seconds": self.duration_seconds,
            "metadata": dict(self.metadata),
        }


@dataclass(frozen=True)
class SimulationScenario:
    """Named scenario with multiple events."""

    scenario_id: str
    scenario_name: str
    description: str
    events: List[SimulationEvent] = field(default_factory=list)
    created_at: str = ""
    active: bool = False
    total_duration_seconds: int = 0

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dict."""
        return {
            "scenario_id": self.scenario_id,
            "scenario_name": self.scenario_name,
            "description": self.description,
            "events": [e.to_dict() for e in self.events],
            "created_at": self.created_at,
            "active": self.active,
            "total_duration_seconds": self.total_duration_seconds,
        }


@dataclass(frozen=True)
class SimulationState:
    """State of active simulations."""

    topology_id: str
    active_scenarios: List[SimulationScenario] = field(default_factory=list)
    completed_scenarios: List[SimulationScenario] = field(default_factory=list)
    total_events_applied: int = 0
    start_time_utc: str = ""
    timestamp_utc: str = ""

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dict."""
        return {
            "topology_id": self.topology_id,
            "active_scenarios": [s.to_dict() for s in self.active_scenarios],
            "completed_scenarios": [s.to_dict() for s in self.completed_scenarios],
            "total_events_applied": self.total_events_applied,
            "start_time_utc": self.start_time_utc,
            "timestamp_utc": self.timestamp_utc,
        }


class MeshSimulator:
    """Simulates mesh conditions and failures."""

    def __init__(self):
        """Initialize simulator."""
        self.topology: Optional[MeshTopology] = None
        self.active_scenarios: List[SimulationScenario] = []
        self.completed_scenarios: List[SimulationScenario] = []
        self.total_events_applied = 0
        self.start_time_utc = datetime.now(timezone.utc).isoformat()

    def set_topology(self, topology: MeshTopology) -> None:
        """Set mesh topology to simulate.
        
        Args:
            topology: MeshTopology to simulate
        """
        self.topology = topology

    def create_scenario(
        self,
        scenario_id: str,
        scenario_name: str,
        description: str,
        events: Optional[List[SimulationEvent]] = None,
    ) -> SimulationScenario:
        """Create new simulation scenario.
        
        Args:
            scenario_id: Unique scenario ID
            scenario_name: Human-readable name
            description: Scenario description
            events: Optional list of events
        
        Returns:
            Created SimulationScenario
        """
        scenario = SimulationScenario(
            scenario_id=scenario_id,
            scenario_name=scenario_name,
            description=description,
            events=events or [],
            created_at=datetime.now(timezone.utc).isoformat(),
            active=False,
            total_duration_seconds=max(
                (e.duration_seconds for e in (events or [])), default=0
            ),
        )
        return scenario

    def add_scenario(self, scenario: SimulationScenario) -> None:
        """Add scenario to active simulations.
        
        Args:
            scenario: SimulationScenario to activate
        """
        self.active_scenarios.append(scenario)
        self.total_events_applied += len(scenario.events)

    def stop_scenario(self, scenario_id: str) -> None:
        """Stop and move scenario to completed.
        
        Args:
            scenario_id: ID of scenario to stop
        """
        for i, scenario in enumerate(self.active_scenarios):
            if scenario.scenario_id == scenario_id:
                self.active_scenarios.pop(i)
                self.completed_scenarios.append(scenario)
                break

    def apply_node_health_degradation(
        self,
        node_id: str,
        target_health: NodeHealth,
        duration_seconds: int = 0,
    ) -> SimulationEvent:
        """Apply node health degradation.
        
        Args:
            node_id: Node ID to degrade
            target_health: Target health state
            duration_seconds: Duration in seconds (0 = permanent)
        
        Returns:
            Created SimulationEvent
        """
        event = SimulationEvent(
            event_id=f"degrade_{node_id}_{int(datetime.now(timezone.utc).timestamp())}",
            event_type=SimulationEventType.NODE_HEALTH_DEGRADE,
            node_id=node_id,
            timestamp_utc=datetime.now(timezone.utc).isoformat(),
            parameters={"target_health": target_health.value},
            duration_seconds=duration_seconds,
        )
        return event

    def apply_node_posture_change(
        self,
        node_id: str,
        target_posture: NodePosture,
        duration_seconds: int = 0,
    ) -> SimulationEvent:
        """Change node security posture.
        
        Args:
            node_id: Node ID
            target_posture: Target posture
            duration_seconds: Duration in seconds
        
        Returns:
            Created SimulationEvent
        """
        event = SimulationEvent(
            event_id=f"posture_{node_id}_{int(datetime.now(timezone.utc).timestamp())}",
            event_type=SimulationEventType.NODE_POSTURE_CHANGE,
            node_id=node_id,
            timestamp_utc=datetime.now(timezone.utc).isoformat(),
            parameters={"target_posture": target_posture.value},
            duration_seconds=duration_seconds,
        )
        return event

    def apply_node_trust_rank_change(
        self,
        node_id: str,
        target_rank: NodeTrustRank,
        duration_seconds: int = 0,
    ) -> SimulationEvent:
        """Change node trust rank.
        
        Args:
            node_id: Node ID
            target_rank: Target trust rank
            duration_seconds: Duration in seconds
        
        Returns:
            Created SimulationEvent
        """
        event = SimulationEvent(
            event_id=f"trust_{node_id}_{int(datetime.now(timezone.utc).timestamp())}",
            event_type=SimulationEventType.NODE_TRUST_RANK_CHANGE,
            node_id=node_id,
            timestamp_utc=datetime.now(timezone.utc).isoformat(),
            parameters={"target_rank": target_rank.value},
            duration_seconds=duration_seconds,
        )
        return event

    def apply_routing_latency_spike(
        self,
        node_id: str,
        spike_ms: float,
        duration_seconds: int = 60,
    ) -> SimulationEvent:
        """Simulate routing latency spike.
        
        Args:
            node_id: Node ID
            spike_ms: Latency spike in milliseconds
            duration_seconds: Duration in seconds
        
        Returns:
            Created SimulationEvent
        """
        event = SimulationEvent(
            event_id=f"latency_{node_id}_{int(datetime.now(timezone.utc).timestamp())}",
            event_type=SimulationEventType.ROUTING_LATENCY_SPIKE,
            node_id=node_id,
            timestamp_utc=datetime.now(timezone.utc).isoformat(),
            parameters={"spike_ms": spike_ms},
            duration_seconds=duration_seconds,
        )
        return event

    def apply_certification_expiry(
        self,
        node_id: str,
        status: CertificationStatus = CertificationStatus.EXPIRED,
        duration_seconds: int = 0,
    ) -> SimulationEvent:
        """Simulate certificate expiry.
        
        Args:
            node_id: Node ID
            status: Target certificate status
            duration_seconds: Duration in seconds
        
        Returns:
            Created SimulationEvent
        """
        event = SimulationEvent(
            event_id=f"cert_{node_id}_{int(datetime.now(timezone.utc).timestamp())}",
            event_type=SimulationEventType.NODE_CERTIFICATION_EXPIRE,
            node_id=node_id,
            timestamp_utc=datetime.now(timezone.utc).isoformat(),
            parameters={"cert_status": status.value},
            duration_seconds=duration_seconds,
        )
        return event

    def apply_fastlane_cache_invalidation(
        self,
        node_id: str,
        cache_size: int = 0,
        duration_seconds: int = 300,
    ) -> SimulationEvent:
        """Invalidate fastlane cache.
        
        Args:
            node_id: Node ID
            cache_size: Bytes to reclaim (0 = full)
            duration_seconds: How long until warm again
        
        Returns:
            Created SimulationEvent
        """
        event = SimulationEvent(
            event_id=f"cache_{node_id}_{int(datetime.now(timezone.utc).timestamp())}",
            event_type=SimulationEventType.NODE_CACHE_INVALIDATE,
            node_id=node_id,
            timestamp_utc=datetime.now(timezone.utc).isoformat(),
            parameters={"cache_size": cache_size},
            duration_seconds=duration_seconds,
        )
        return event

    def apply_provenance_event_storm(
        self,
        node_id: str,
        event_count: int = 10000,
        duration_seconds: int = 60,
    ) -> SimulationEvent:
        """Simulate provenance event storm.
        
        Args:
            node_id: Node ID
            event_count: Number of events in storm
            duration_seconds: Duration of storm
        
        Returns:
            Created SimulationEvent
        """
        event = SimulationEvent(
            event_id=f"storm_{node_id}_{int(datetime.now(timezone.utc).timestamp())}",
            event_type=SimulationEventType.PROVENANCE_EVENT_STORM,
            node_id=node_id,
            timestamp_utc=datetime.now(timezone.utc).isoformat(),
            parameters={"event_count": event_count},
            duration_seconds=duration_seconds,
        )
        return event

    def get_simulation_state(self) -> SimulationState:
        """Get current simulation state.
        
        Returns:
            Current SimulationState
        """
        return SimulationState(
            topology_id=self.topology.topology_id if self.topology else "unknown",
            active_scenarios=self.active_scenarios,
            completed_scenarios=self.completed_scenarios,
            total_events_applied=self.total_events_applied,
            start_time_utc=self.start_time_utc,
            timestamp_utc=datetime.now(timezone.utc).isoformat(),
        )


# Global simulator instance
_simulator: Optional[MeshSimulator] = None


def get_mesh_simulator() -> MeshSimulator:
    """Get global mesh simulator instance.
    
    Returns:
        MeshSimulator singleton
    """
    global _simulator
    if _simulator is None:
        _simulator = MeshSimulator()
    return _simulator


def reset_mesh_simulator() -> None:
    """Reset global simulator."""
    global _simulator
    _simulator = None
