"""
Mesh Chaos Adapter — CEIT-2.8.5.4

Factory functions and global store for:
- Creating chaos scenarios
- Managing chaos state
- Recording chaos events
- Computing chaos results
"""

from datetime import datetime
from typing import Dict, List, Optional
import asyncio

from chorais.chaos.chaos_models import (
    ChaosEventType, ChaosSeverity, ChaosStatus,
    ChaosScenario, ChaosEvent,
    NodeChaosConfig, RoutingChaosConfig, ProvenanceChaosConfig,
    CertificationChaosConfig, FastlaneChaosConfig,
    ChaosTestResult, ChaosTestStats
)

# Global store for chaos scenarios
_chaos_scenarios: Dict[str, ChaosScenario] = {}
_chaos_results: Dict[str, ChaosTestResult] = {}
_chaos_events: List[ChaosEvent] = []
_events_lock = asyncio.Lock()


# ==============================================================================
# SCENARIO FACTORY FUNCTIONS
# ==============================================================================

def create_node_chaos_scenario(
    name: str,
    description: str = "",
    chaos_type: str = "failure",  # failure, restart, partition, isolation, flapping, trust_collapse, posture_degrade
    affected_nodes: Optional[List[str]] = None,
    duration_seconds: int = 60,
    failure_rate_percent: int = 100,
    tags: Optional[Dict[str, str]] = None,
) -> ChaosScenario:
    """Create a node chaos scenario."""
    return ChaosScenario(
        name=name,
        description=description,
        node_config=NodeChaosConfig(
            chaos_type=chaos_type,
            affected_nodes=affected_nodes or [],
            duration_seconds=duration_seconds,
            failure_rate_percent=failure_rate_percent,
        ),
        tags=tags or {},
    )


def create_routing_chaos_scenario(
    name: str,
    description: str = "",
    chaos_type: str = "edge_removal",  # edge_removal, corruption, plan_corruption, graph_mutation, misdirection
    affected_edges: Optional[List[tuple]] = None,
    corruption_rate_percent: int = 50,
    duration_seconds: int = 60,
    latency_spike_ms: Optional[float] = None,
    tags: Optional[Dict[str, str]] = None,
) -> ChaosScenario:
    """Create a routing chaos scenario."""
    return ChaosScenario(
        name=name,
        description=description,
        routing_config=RoutingChaosConfig(
            chaos_type=chaos_type,
            affected_edges=affected_edges or [],
            corruption_rate_percent=corruption_rate_percent,
            duration_seconds=duration_seconds,
            latency_spike_ms=latency_spike_ms,
        ),
        tags=tags or {},
    )


def create_provenance_chaos_scenario(
    name: str,
    description: str = "",
    chaos_type: str = "chain_corruption",  # chain_corruption, replay_failure, event_storm, poisoning
    affected_chains: Optional[List[str]] = None,
    corruption_rate_percent: int = 50,
    event_storm_rate_eps: float = 1000.0,
    duration_seconds: int = 60,
    tags: Optional[Dict[str, str]] = None,
) -> ChaosScenario:
    """Create a provenance chaos scenario."""
    return ChaosScenario(
        name=name,
        description=description,
        provenance_config=ProvenanceChaosConfig(
            chaos_type=chaos_type,
            affected_chains=affected_chains or [],
            corruption_rate_percent=corruption_rate_percent,
            event_storm_rate_eps=event_storm_rate_eps,
            duration_seconds=duration_seconds,
        ),
        tags=tags or {},
    )


def create_certification_chaos_scenario(
    name: str,
    description: str = "",
    chaos_type: str = "revocation_storm",  # revocation_storm, expiry_cascade, invalid_signature
    affected_nodes: Optional[List[str]] = None,
    revocation_rate_percent: int = 100,
    duration_seconds: int = 60,
    tags: Optional[Dict[str, str]] = None,
) -> ChaosScenario:
    """Create a certification chaos scenario."""
    return ChaosScenario(
        name=name,
        description=description,
        certification_config=CertificationChaosConfig(
            chaos_type=chaos_type,
            affected_nodes=affected_nodes or [],
            revocation_rate_percent=revocation_rate_percent,
            duration_seconds=duration_seconds,
        ),
        tags=tags or {},
    )


def create_fastlane_chaos_scenario(
    name: str,
    description: str = "",
    chaos_type: str = "cache_poisoning",  # cache_poisoning, ttl_collapse, mtime_corruption, invalidation_storm
    poison_rate_percent: int = 50,
    affected_nodes: Optional[List[str]] = None,
    duration_seconds: int = 60,
    tags: Optional[Dict[str, str]] = None,
) -> ChaosScenario:
    """Create a fastlane chaos scenario."""
    return ChaosScenario(
        name=name,
        description=description,
        fastlane_config=FastlaneChaosConfig(
            chaos_type=chaos_type,
            poison_rate_percent=poison_rate_percent,
            affected_nodes=affected_nodes or [],
            duration_seconds=duration_seconds,
        ),
        tags=tags or {},
    )


# ==============================================================================
# STORE MANAGEMENT
# ==============================================================================

def add_chaos_scenario(scenario: ChaosScenario) -> None:
    """Add a chaos scenario to the global store."""
    _chaos_scenarios[scenario.scenario_id] = scenario


def get_chaos_scenario(scenario_id: str) -> Optional[ChaosScenario]:
    """Get a chaos scenario by ID."""
    return _chaos_scenarios.get(scenario_id)


def get_all_chaos_scenarios() -> List[ChaosScenario]:
    """Get all chaos scenarios."""
    return list(_chaos_scenarios.values())


def get_active_chaos_scenarios() -> List[ChaosScenario]:
    """Get only active (running) chaos scenarios."""
    return [s for s in _chaos_scenarios.values() if s.status == ChaosStatus.RUNNING]


def update_chaos_scenario(scenario: ChaosScenario) -> None:
    """Update an existing scenario (replaces full object due to frozen dataclass)."""
    _chaos_scenarios[scenario.scenario_id] = scenario


async def record_chaos_event(event: ChaosEvent) -> None:
    """Record a chaos event."""
    async with _events_lock:
        _chaos_events.append(event)
        # Keep events circular buffer at 10K
        if len(_chaos_events) > 10000:
            _chaos_events.pop(0)


def get_chaos_events(scenario_id: Optional[str] = None, limit: int = 100) -> List[ChaosEvent]:
    """Get chaos events, optionally filtered by scenario."""
    events = _chaos_events[-limit:]
    return events


def clear_chaos_events() -> None:
    """Clear all chaos events."""
    global _chaos_events
    _chaos_events.clear()


def add_chaos_result(result: ChaosTestResult) -> None:
    """Add a completed chaos test result."""
    _chaos_results[result.scenario_id] = result


def get_chaos_result(scenario_id: str) -> Optional[ChaosTestResult]:
    """Get a chaos test result."""
    return _chaos_results.get(scenario_id)


def get_all_chaos_results() -> List[ChaosTestResult]:
    """Get all chaos test results."""
    return list(_chaos_results.values())


# ==============================================================================
# RESULT COMPUTATION
# ==============================================================================

def compute_chaos_result(
    scenario: ChaosScenario,
    successful_events: int,
    failed_events: int,
    nodes_affected: int = 0,
    edges_affected: int = 0,
    chains_affected: int = 0,
    certs_affected: int = 0,
    subsystem_failure_rates: Optional[Dict[str, float]] = None,
    affected_nodes: Optional[List[str]] = None,
) -> ChaosTestResult:
    """Compute chaos test result from scenario and execution data."""
    
    start_time = scenario.started_at_utc or scenario.created_at_utc
    end_time = scenario.completed_at_utc or datetime.utcnow()
    duration = (end_time - start_time).total_seconds()
    
    # Determine affected subsystems from config
    affected_subsystems = []
    if scenario.node_config:
        affected_subsystems.append("node")
    if scenario.routing_config:
        affected_subsystems.append("routing")
    if scenario.provenance_config:
        affected_subsystems.append("provenance")
    if scenario.certification_config:
        affected_subsystems.append("certification")
    if scenario.fastlane_config:
        affected_subsystems.append("fastlane")
    
    return ChaosTestResult(
        scenario_id=scenario.scenario_id,
        name=scenario.name,
        
        duration_seconds=duration,
        total_events=successful_events + failed_events,
        successful_events=successful_events,
        failed_events=failed_events,
        
        nodes_affected=nodes_affected,
        edges_affected=edges_affected,
        chains_affected=chains_affected,
        certs_affected=certs_affected,
        
        subsystem_failure_rates=subsystem_failure_rates or {},
        
        success=failed_events == 0,
        failure_reason="" if failed_events == 0 else f"{failed_events} events failed",
        affected_nodes=affected_nodes or [],
        affected_subsystems=affected_subsystems,
        
        completed_at_utc=end_time,
    )


def compute_chaos_stats() -> ChaosTestStats:
    """Compute aggregate chaos test statistics."""
    results = get_all_chaos_results()
    
    if not results:
        return ChaosTestStats()
    
    subsystem_failures: Dict[str, int] = {}
    
    for result in results:
        for subsystem in result.affected_subsystems:
            subsystem_failures[subsystem] = subsystem_failures.get(subsystem, 0) + (1 if not result.success else 0)
    
    return ChaosTestStats(
        total_scenarios=len(results),
        completed_scenarios=len([r for r in results if r.success]),
        failed_scenarios=len([r for r in results if not r.success]),
        
        total_events=sum(r.total_events for r in results),
        successful_events=sum(r.successful_events for r in results),
        failed_events=sum(r.failed_events for r in results),
        
        total_nodes_affected=sum(r.nodes_affected for r in results),
        total_edges_affected=sum(r.edges_affected for r in results),
        total_chains_affected=sum(r.chains_affected for r in results),
        
        subsystem_failures=subsystem_failures,
    )


# ==============================================================================
# CLEANUP
# ==============================================================================

def clear_chaos_scenarios() -> None:
    """Clear all chaos scenarios."""
    global _chaos_scenarios
    _chaos_scenarios.clear()


def reset_chaos_store() -> None:
    """Reset all chaos testing state."""
    global _chaos_scenarios, _chaos_results, _chaos_events
    _chaos_scenarios.clear()
    _chaos_results.clear()
    _chaos_events.clear()
