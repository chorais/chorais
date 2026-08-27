"""
Runtime Chaos Engine — CEIT-2.8.9
Orchestrates all chaos simulators: partitions, governance denials, 
node failures, routing degradation, schema corruption, fastlane/certification chaos.
"""

from dataclasses import dataclass, field, asdict
from typing import Optional, List, Dict, Set
from enum import Enum
from datetime import datetime, timezone
import json
import uuid


class ChaosEngineMode(Enum):
    """Chaos engine operating modes."""
    OBSERVATION = "observation"  # Read-only, no chaos
    SIMULATION = "simulation"  # Active chaos with healing
    RECOVERY = "recovery"  # Focused on recovery metrics


class ChaosEnginePhase(Enum):
    """Phases of chaos engine lifecycle."""
    INITIALIZING = "initializing"
    READY = "ready"
    INJECTING = "injecting"
    MONITORING = "monitoring"
    RESOLVING = "resolving"
    SHUTDOWN = "shutdown"


@dataclass(frozen=True)
class ChaosEngineConfig:
    """Configuration for chaos engine."""
    mode: ChaosEngineMode
    enabled: bool = True
    max_concurrent_scenarios: int = 10
    default_scenario_duration_seconds: int = 300
    chaos_propagation_delay_ms: int = 100
    deterministic_seeding: Optional[str] = None
    observability_enabled: bool = True
    dark_mode_chaos_colors_enabled: bool = True
    
    def to_json(self) -> str:
        """Serialize to deterministic JSON."""
        return json.dumps(asdict(self), sort_keys=True, default=str)


@dataclass(frozen=True)
class ChaosScenarioMetrics:
    """Metrics for a chaos scenario execution."""
    scenario_id: str
    scenario_type: str  # "partition", "denial", "node_failure", etc.
    start_time: str  # ISO 8601 UTC
    end_time: Optional[str] = None
    status: str = "running"  # "running", "completed", "failed"
    
    nodes_affected: int = 0
    edges_affected: int = 0
    operations_denied: int = 0
    latency_spike_ms: int = 0
    cascading_failures_count: int = 0
    
    recovery_time_seconds: int = 0
    recovery_success: bool = False
    
    def to_json(self) -> str:
        """Serialize to deterministic JSON."""
        return json.dumps(asdict(self), sort_keys=True, default=str)


@dataclass(frozen=True)
class ChaosEngineSnapshot:
    """Snapshot of chaos engine state."""
    timestamp: str  # ISO 8601 UTC
    phase: ChaosEnginePhase
    active_scenarios: int
    total_scenarios_executed: int
    nodes_in_failure: int
    edges_in_failure: int
    denials_active: int
    
    chaos_color_mode: str = "dark"  # "light", "dark"
    
    def to_json(self) -> str:
        """Serialize to deterministic JSON."""
        return json.dumps(asdict(self), sort_keys=True, default=str)


class RuntimeChaosEngine:
    """
    Orchestrates all chaos simulation subsystems.
    Integrates partition simulator, governance denial simulator,
    node failure injection, routing degradation, schema chaos, etc.
    """
    
    _instance: Optional['RuntimeChaosEngine'] = None
    
    def __init__(self):
        """Initialize chaos engine."""
        self.config = ChaosEngineConfig(mode=ChaosEngineMode.OBSERVATION)
        self.phase = ChaosEnginePhase.INITIALIZING
        self.active_scenarios: Dict[str, ChaosScenarioMetrics] = {}
        self.scenario_history: List[ChaosScenarioMetrics] = []
        self.partition_simulator = None  # Will be injected
        self.denial_simulator = None  # Will be injected
        self.chaos_telemetry_broadcaster = None  # Will be injected
        self.observability_service = None  # Will be injected
        self.dark_mode_manager = None  # Will be injected
    
    async def initialize(self) -> None:
        """Initialize and validate chaos engine."""
        self.phase = ChaosEnginePhase.READY
    
    async def start(self, config: Optional[ChaosEngineConfig] = None) -> None:
        """Start chaos engine with config."""
        if config:
            self.config = config
        
        if not self.config.enabled:
            self.phase = ChaosEnginePhase.SHUTDOWN
            return
        
        self.phase = ChaosEnginePhase.INJECTING
    
    async def inject_partition_chaos(
        self,
        partition_id: str,
        duration_seconds: int,
    ) -> ChaosScenarioMetrics:
        """Inject partition chaos scenario."""
        scenario_id = str(uuid.uuid4())
        now = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
        
        metrics = ChaosScenarioMetrics(
            scenario_id=scenario_id,
            scenario_type="mesh_partition",
            start_time=now,
        )
        
        self.active_scenarios[scenario_id] = metrics
        
        # Broadcast to telemetry
        if self.chaos_telemetry_broadcaster:
            await self.chaos_telemetry_broadcaster.broadcast_chaos_event({
                "event_type": "chaos_injected",
                "scenario_type": "mesh_partition",
                "scenario_id": scenario_id,
            })
        
        return metrics
    
    async def inject_governance_denial_chaos(
        self,
        denial_id: str,
        duration_seconds: int,
    ) -> ChaosScenarioMetrics:
        """Inject governance denial chaos scenario."""
        scenario_id = str(uuid.uuid4())
        now = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
        
        metrics = ChaosScenarioMetrics(
            scenario_id=scenario_id,
            scenario_type="governance_denial",
            start_time=now,
        )
        
        self.active_scenarios[scenario_id] = metrics
        
        if self.chaos_telemetry_broadcaster:
            await self.chaos_telemetry_broadcaster.broadcast_chaos_event({
                "event_type": "chaos_injected",
                "scenario_type": "governance_denial",
                "scenario_id": scenario_id,
            })
        
        return metrics
    
    async def inject_node_failure_chaos(
        self,
        node_id: str,
        failure_type: str,  # "hard_failure", "slow", "cascade"
        duration_seconds: int,
    ) -> ChaosScenarioMetrics:
        """Inject node failure chaos scenario."""
        scenario_id = str(uuid.uuid4())
        now = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
        
        metrics = ChaosScenarioMetrics(
            scenario_id=scenario_id,
            scenario_type="node_failure",
            start_time=now,
            nodes_affected=1,
        )
        
        self.active_scenarios[scenario_id] = metrics
        
        if self.chaos_telemetry_broadcaster:
            await self.chaos_telemetry_broadcaster.broadcast_chaos_event({
                "event_type": "chaos_injected",
                "scenario_type": "node_failure",
                "failure_type": failure_type,
                "node_id": node_id,
                "scenario_id": scenario_id,
            })
        
        return metrics
    
    async def inject_routing_degradation_chaos(
        self,
        edge_ids: List[str],
        latency_spike_ms: int,
        duration_seconds: int,
    ) -> ChaosScenarioMetrics:
        """Inject routing degradation chaos scenario."""
        scenario_id = str(uuid.uuid4())
        now = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
        
        metrics = ChaosScenarioMetrics(
            scenario_id=scenario_id,
            scenario_type="routing_degradation",
            start_time=now,
            edges_affected=len(edge_ids),
            latency_spike_ms=latency_spike_ms,
        )
        
        self.active_scenarios[scenario_id] = metrics
        
        if self.chaos_telemetry_broadcaster:
            await self.chaos_telemetry_broadcaster.broadcast_chaos_event({
                "event_type": "chaos_injected",
                "scenario_type": "routing_degradation",
                "edge_ids": edge_ids,
                "latency_spike_ms": latency_spike_ms,
                "scenario_id": scenario_id,
            })
        
        return metrics
    
    async def inject_schema_chaos(
        self,
        schema_id: str,
        corruption_type: str,  # "structural", "semantic", "version", "compatibility"
        duration_seconds: int,
    ) -> ChaosScenarioMetrics:
        """Inject schema corruption chaos scenario."""
        scenario_id = str(uuid.uuid4())
        now = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
        
        metrics = ChaosScenarioMetrics(
            scenario_id=scenario_id,
            scenario_type="schema_corruption",
            start_time=now,
        )
        
        self.active_scenarios[scenario_id] = metrics
        
        if self.chaos_telemetry_broadcaster:
            await self.chaos_telemetry_broadcaster.broadcast_chaos_event({
                "event_type": "chaos_injected",
                "scenario_type": "schema_corruption",
                "corruption_type": corruption_type,
                "schema_id": schema_id,
                "scenario_id": scenario_id,
            })
        
        return metrics
    
    async def inject_fastlane_chaos(
        self,
        cache_type: str,  # "certification", "envelope"
        operation: str,  # "invalidate", "corrupt", "slow"
        duration_seconds: int,
    ) -> ChaosScenarioMetrics:
        """Inject fastlane cache chaos scenario."""
        scenario_id = str(uuid.uuid4())
        now = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
        
        metrics = ChaosScenarioMetrics(
            scenario_id=scenario_id,
            scenario_type="fastlane_chaos",
            start_time=now,
        )
        
        self.active_scenarios[scenario_id] = metrics
        
        if self.chaos_telemetry_broadcaster:
            await self.chaos_telemetry_broadcaster.broadcast_chaos_event({
                "event_type": "chaos_injected",
                "scenario_type": "fastlane_chaos",
                "cache_type": cache_type,
                "operation": operation,
                "scenario_id": scenario_id,
            })
        
        return metrics
    
    async def resolve_scenario(self, scenario_id: str) -> ChaosScenarioMetrics:
        """Resolve and complete chaos scenario."""
        if scenario_id not in self.active_scenarios:
            raise ValueError(f"Scenario {scenario_id} not found")
        
        metrics = self.active_scenarios.pop(scenario_id)
        now = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
        
        # Calculate recovery metrics
        start = datetime.fromisoformat(metrics.start_time.replace('Z', '+00:00'))
        end = datetime.fromisoformat(now.replace('Z', '+00:00'))
        recovery_seconds = int((end - start).total_seconds())
        
        completed_metrics = ChaosScenarioMetrics(
            scenario_id=metrics.scenario_id,
            scenario_type=metrics.scenario_type,
            start_time=metrics.start_time,
            end_time=now,
            status="completed",
            nodes_affected=metrics.nodes_affected,
            edges_affected=metrics.edges_affected,
            operations_denied=metrics.operations_denied,
            latency_spike_ms=metrics.latency_spike_ms,
            cascading_failures_count=metrics.cascading_failures_count,
            recovery_time_seconds=recovery_seconds,
            recovery_success=True,
        )
        
        self.scenario_history.append(completed_metrics)
        
        if self.chaos_telemetry_broadcaster:
            await self.chaos_telemetry_broadcaster.broadcast_chaos_event({
                "event_type": "scenario_resolved",
                "scenario_id": scenario_id,
                "recovery_time_seconds": recovery_seconds,
            })
        
        return completed_metrics
    
    async def get_snapshot(self) -> ChaosEngineSnapshot:
        """Get current state snapshot."""
        now = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
        
        # Count active denials/partitions
        denials_active = 0
        if self.denial_simulator:
            denials_active = len(await self.denial_simulator.list_active_denials())
        
        snapshot = ChaosEngineSnapshot(
            timestamp=now,
            phase=self.phase,
            active_scenarios=len(self.active_scenarios),
            total_scenarios_executed=len(self.scenario_history) + len(self.active_scenarios),
            nodes_in_failure=sum(m.nodes_affected for m in self.active_scenarios.values()),
            edges_in_failure=sum(m.edges_affected for m in self.active_scenarios.values()),
            denials_active=denials_active,
            chaos_color_mode="dark",  # Get from dark_mode_manager if available
        )
        
        return snapshot
    
    def get_config_json(self) -> str:
        """Get deterministic config JSON."""
        return self.config.to_json()
    
    @classmethod
    def get_instance(cls) -> 'RuntimeChaosEngine':
        """Get or create singleton instance."""
        if cls._instance is None:
            cls._instance = RuntimeChaosEngine()
        return cls._instance


# Global singleton accessor
_chaos_engine: Optional[RuntimeChaosEngine] = None


def get_runtime_chaos_engine() -> RuntimeChaosEngine:
    """Get or create runtime chaos engine."""
    global _chaos_engine
    if _chaos_engine is None:
        _chaos_engine = RuntimeChaosEngine.get_instance()
    return _chaos_engine
