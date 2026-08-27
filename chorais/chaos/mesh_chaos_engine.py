"""
Mesh Chaos Engine — CEIT-2.8.5.4

Orchestrates execution of chaos scenarios with:
- Node failure simulation
- Routing disruption
- Provenance corruption
- Certification revocation
- Fastlane cache poisoning
- Real-time telemetry integration
- Non-destructive mutations
"""

import asyncio
import random
from datetime import datetime
from typing import Dict, List, Optional

from chorais.chaos.chaos_models import (
    ChaosScenario, ChaosStatus, ChaosEvent, ChaosEventType, ChaosSeverity
)
from chorais.chaos.chaos_adapter import (
    add_chaos_scenario, update_chaos_scenario, record_chaos_event,
    compute_chaos_result, get_chaos_events
)


class MeshChaosEngine:
    """Orchestrates chaos testing across mesh subsystems."""
    
    def __init__(self):
        """Initialize the chaos engine."""
        self.active_scenarios: Dict[str, ChaosScenario] = {}
        self.events_history: List[ChaosEvent] = []
        
    async def run_scenario(self, scenario: ChaosScenario) -> ChaosScenario:
        """Execute a chaos scenario and return completed scenario with results."""
        add_chaos_scenario(scenario)
        
        # Mark as running
        running_scenario = scenario.__class__(
            **{**scenario.__dict__, 'status': ChaosStatus.RUNNING, 'started_at_utc': datetime.utcnow()}
        )
        update_chaos_scenario(running_scenario)
        
        try:
            if scenario.node_config:
                completed = await self._run_node_chaos(running_scenario)
            elif scenario.routing_config:
                completed = await self._run_routing_chaos(running_scenario)
            elif scenario.provenance_config:
                completed = await self._run_provenance_chaos(running_scenario)
            elif scenario.certification_config:
                completed = await self._run_certification_chaos(running_scenario)
            elif scenario.fastlane_config:
                completed = await self._run_fastlane_chaos(running_scenario)
            else:
                raise ValueError("Scenario must have one chaos config")
            
            return completed
        except Exception as e:
            failed_scenario = scenario.__class__(
                **{**running_scenario.__dict__, 'status': ChaosStatus.FAILED}
            )
            update_chaos_scenario(failed_scenario)
            raise
    
    async def _run_node_chaos(self, scenario: ChaosScenario) -> ChaosScenario:
        """Execute node chaos scenario."""
        config = scenario.node_config
        
        successful = 0
        failed = 0
        events = []
        
        # Simulate chaos events over duration
        duration = config.duration_seconds
        start_time = datetime.utcnow()
        end_time = start_time + __import__('datetime').timedelta(seconds=duration)
        
        iteration = 0
        while datetime.utcnow() < end_time:
            # Generate chaos event for random node
            for node_id in config.affected_nodes:
                if random.random() * 100 < config.failure_rate_percent:
                    try:
                        event = await self._create_node_chaos_event(config.chaos_type, node_id)
                        await record_chaos_event(event)
                        events.append(event)
                        successful += 1
                    except Exception:
                        failed += 1
            
            iteration += 1
            await asyncio.sleep(0.1)
        
        # Compute result
        result = compute_chaos_result(
            scenario,
            successful_events=successful,
            failed_events=failed,
            nodes_affected=len(config.affected_nodes),
            affected_nodes=config.affected_nodes,
        )
        
        # Complete scenario
        completed_scenario = scenario.__class__(
            **{
                **scenario.__dict__,
                'status': ChaosStatus.COMPLETED,
                'completed_at_utc': datetime.utcnow(),
                'event_count': len(events),
                'events': events,
            }
        )
        update_chaos_scenario(completed_scenario)
        
        from chorais.chaos.chaos_adapter import add_chaos_result
        add_chaos_result(result)
        
        return completed_scenario
    
    async def _run_routing_chaos(self, scenario: ChaosScenario) -> ChaosScenario:
        """Execute routing chaos scenario."""
        config = scenario.routing_config
        
        successful = 0
        failed = 0
        events = []
        
        duration = config.duration_seconds
        start_time = datetime.utcnow()
        end_time = start_time + __import__('datetime').timedelta(seconds=duration)
        
        iteration = 0
        affected_edges = set()
        
        while datetime.utcnow() < end_time:
            # Generate routing chaos events
            for edge in config.affected_edges:
                if random.random() * 100 < config.corruption_rate_percent:
                    try:
                        event = await self._create_routing_chaos_event(config.chaos_type, edge)
                        await record_chaos_event(event)
                        events.append(event)
                        affected_edges.add(edge)
                        successful += 1
                    except Exception:
                        failed += 1
            
            iteration += 1
            await asyncio.sleep(0.1)
        
        result = compute_chaos_result(
            scenario,
            successful_events=successful,
            failed_events=failed,
            edges_affected=len(affected_edges),
        )
        
        completed_scenario = scenario.__class__(
            **{
                **scenario.__dict__,
                'status': ChaosStatus.COMPLETED,
                'completed_at_utc': datetime.utcnow(),
                'event_count': len(events),
                'events': events,
            }
        )
        update_chaos_scenario(completed_scenario)
        
        from chorais.chaos.chaos_adapter import add_chaos_result
        add_chaos_result(result)
        
        return completed_scenario
    
    async def _run_provenance_chaos(self, scenario: ChaosScenario) -> ChaosScenario:
        """Execute provenance chaos scenario."""
        config = scenario.provenance_config
        
        successful = 0
        failed = 0
        events = []
        
        duration = config.duration_seconds
        start_time = datetime.utcnow()
        end_time = start_time + __import__('datetime').timedelta(seconds=duration)
        
        iteration = 0
        affected_chains = set()
        
        while datetime.utcnow() < end_time:
            if config.chaos_type == "event_storm":
                # Generate rapid-fire events
                for _ in range(int(config.event_storm_rate_eps / 10)):
                    try:
                        event = await self._create_provenance_chaos_event(config.chaos_type, "")
                        await record_chaos_event(event)
                        events.append(event)
                        successful += 1
                    except Exception:
                        failed += 1
            else:
                # Generate corruption events for affected chains
                for chain_id in config.affected_chains:
                    if random.random() * 100 < config.corruption_rate_percent:
                        try:
                            event = await self._create_provenance_chaos_event(config.chaos_type, chain_id)
                            await record_chaos_event(event)
                            events.append(event)
                            affected_chains.add(chain_id)
                            successful += 1
                        except Exception:
                            failed += 1
            
            iteration += 1
            await asyncio.sleep(0.1)
        
        result = compute_chaos_result(
            scenario,
            successful_events=successful,
            failed_events=failed,
            chains_affected=len(affected_chains),
        )
        
        completed_scenario = scenario.__class__(
            **{
                **scenario.__dict__,
                'status': ChaosStatus.COMPLETED,
                'completed_at_utc': datetime.utcnow(),
                'event_count': len(events),
                'events': events,
            }
        )
        update_chaos_scenario(completed_scenario)
        
        from chorais.chaos.chaos_adapter import add_chaos_result
        add_chaos_result(result)
        
        return completed_scenario
    
    async def _run_certification_chaos(self, scenario: ChaosScenario) -> ChaosScenario:
        """Execute certification chaos scenario."""
        config = scenario.certification_config
        
        successful = 0
        failed = 0
        events = []
        
        duration = config.duration_seconds
        start_time = datetime.utcnow()
        end_time = start_time + __import__('datetime').timedelta(seconds=duration)
        
        iteration = 0
        affected_certs = set()
        
        while datetime.utcnow() < end_time:
            for node_id in config.affected_nodes:
                if random.random() * 100 < config.revocation_rate_percent:
                    try:
                        event = await self._create_certification_chaos_event(config.chaos_type, node_id)
                        await record_chaos_event(event)
                        events.append(event)
                        affected_certs.add(node_id)
                        successful += 1
                    except Exception:
                        failed += 1
            
            iteration += 1
            await asyncio.sleep(0.1)
        
        result = compute_chaos_result(
            scenario,
            successful_events=successful,
            failed_events=failed,
            certs_affected=len(affected_certs),
            affected_nodes=config.affected_nodes,
        )
        
        completed_scenario = scenario.__class__(
            **{
                **scenario.__dict__,
                'status': ChaosStatus.COMPLETED,
                'completed_at_utc': datetime.utcnow(),
                'event_count': len(events),
                'events': events,
            }
        )
        update_chaos_scenario(completed_scenario)
        
        from chorais.chaos.chaos_adapter import add_chaos_result
        add_chaos_result(result)
        
        return completed_scenario
    
    async def _run_fastlane_chaos(self, scenario: ChaosScenario) -> ChaosScenario:
        """Execute fastlane chaos scenario."""
        config = scenario.fastlane_config
        
        successful = 0
        failed = 0
        events = []
        
        duration = config.duration_seconds
        start_time = datetime.utcnow()
        end_time = start_time + __import__('datetime').timedelta(seconds=duration)
        
        iteration = 0
        
        while datetime.utcnow() < end_time:
            for node_id in config.affected_nodes:
                if random.random() * 100 < config.poison_rate_percent:
                    try:
                        event = await self._create_fastlane_chaos_event(config.chaos_type, node_id)
                        await record_chaos_event(event)
                        events.append(event)
                        successful += 1
                    except Exception:
                        failed += 1
            
            iteration += 1
            await asyncio.sleep(0.1)
        
        result = compute_chaos_result(
            scenario,
            successful_events=successful,
            failed_events=failed,
            affected_nodes=config.affected_nodes,
        )
        
        completed_scenario = scenario.__class__(
            **{
                **scenario.__dict__,
                'status': ChaosStatus.COMPLETED,
                'completed_at_utc': datetime.utcnow(),
                'event_count': len(events),
                'events': events,
            }
        )
        update_chaos_scenario(completed_scenario)
        
        from chorais.chaos.chaos_adapter import add_chaos_result
        add_chaos_result(result)
        
        return completed_scenario
    
    # Event creation helpers
    async def _create_node_chaos_event(self, chaos_type: str, node_id: str) -> ChaosEvent:
        """Create a node chaos event."""
        event_type_map = {
            "failure": ChaosEventType.NODE_FAILURE,
            "restart": ChaosEventType.NODE_RESTART,
            "partition": ChaosEventType.NODE_PARTITION,
            "isolation": ChaosEventType.NODE_ISOLATION,
            "flapping": ChaosEventType.NODE_FLAPPING,
            "trust_collapse": ChaosEventType.NODE_TRUST_COLLAPSE,
            "posture_degrade": ChaosEventType.NODE_POSTURE_DEGRADE,
        }
        
        return ChaosEvent(
            event_type=event_type_map.get(chaos_type, ChaosEventType.NODE_FAILURE),
            severity=ChaosSeverity.CRITICAL if chaos_type == "failure" else ChaosSeverity.WARN,
            affected_nodes=[node_id],
            affected_subsystems=["node"],
            description=f"Node {chaos_type}: {node_id}",
        )
    
    async def _create_routing_chaos_event(self, chaos_type: str, edge: tuple) -> ChaosEvent:
        """Create a routing chaos event."""
        event_type_map = {
            "edge_removal": ChaosEventType.EDGE_REMOVAL,
            "corruption": ChaosEventType.EDGE_CORRUPTION,
            "plan_corruption": ChaosEventType.ROUTING_PLAN_CORRUPTION,
            "graph_mutation": ChaosEventType.ROUTING_GRAPH_MUTATION,
            "misdirection": ChaosEventType.ROUTING_MISDIRECTION,
        }
        
        return ChaosEvent(
            event_type=event_type_map.get(chaos_type, ChaosEventType.EDGE_REMOVAL),
            severity=ChaosSeverity.CRITICAL if chaos_type == "edge_removal" else ChaosSeverity.WARN,
            affected_edges=[edge],
            affected_subsystems=["routing"],
            description=f"Routing {chaos_type}: {edge[0]} → {edge[1]}",
        )
    
    async def _create_provenance_chaos_event(self, chaos_type: str, chain_id: str) -> ChaosEvent:
        """Create a provenance chaos event."""
        event_type_map = {
            "chain_corruption": ChaosEventType.CHAIN_CORRUPTION,
            "replay_failure": ChaosEventType.CHAIN_REPLAY_FAILURE,
            "event_storm": ChaosEventType.EVENT_STORM,
            "poisoning": ChaosEventType.PROVENANCE_POISONING,
        }
        
        return ChaosEvent(
            event_type=event_type_map.get(chaos_type, ChaosEventType.CHAIN_CORRUPTION),
            severity=ChaosSeverity.CRITICAL,
            affected_subsystems=["provenance"],
            description=f"Provenance {chaos_type}" + (f": {chain_id}" if chain_id else ""),
        )
    
    async def _create_certification_chaos_event(self, chaos_type: str, node_id: str) -> ChaosEvent:
        """Create a certification chaos event."""
        event_type_map = {
            "revocation_storm": ChaosEventType.CERT_REVOCATION_STORM,
            "expiry_cascade": ChaosEventType.CERT_EXPIRY_CASCADE,
            "invalid_signature": ChaosEventType.CERT_INVALID_SIGNATURE,
        }
        
        return ChaosEvent(
            event_type=event_type_map.get(chaos_type, ChaosEventType.CERT_REVOCATION_STORM),
            severity=ChaosSeverity.CRITICAL,
            affected_nodes=[node_id],
            affected_subsystems=["certification"],
            description=f"Certification {chaos_type}: {node_id}",
        )
    
    async def _create_fastlane_chaos_event(self, chaos_type: str, node_id: str) -> ChaosEvent:
        """Create a fastlane chaos event."""
        event_type_map = {
            "cache_poisoning": ChaosEventType.CACHE_POISONING,
            "ttl_collapse": ChaosEventType.CACHE_TTL_COLLAPSE,
            "mtime_corruption": ChaosEventType.CACHE_MTIME_CORRUPTION,
            "invalidation_storm": ChaosEventType.CACHE_INVALIDATION_STORM,
        }
        
        return ChaosEvent(
            event_type=event_type_map.get(chaos_type, ChaosEventType.CACHE_POISONING),
            severity=ChaosSeverity.WARN,
            affected_nodes=[node_id],
            affected_subsystems=["fastlane"],
            description=f"Fastlane {chaos_type}: {node_id}",
        )


# Global singleton
_chaos_engine: Optional[MeshChaosEngine] = None


def get_chaos_engine() -> MeshChaosEngine:
    """Get or create the global chaos engine."""
    global _chaos_engine
    if _chaos_engine is None:
        _chaos_engine = MeshChaosEngine()
    return _chaos_engine


# Factory functions for creating chaos scenarios

def create_node_chaos_scenario(
    name: str,
    chaos_type: str = "failure",
    affected_nodes: List[str] = None,
    duration_seconds: int = 60,
    failure_rate_percent: int = 100,
) -> ChaosScenario:
    """Create a node chaos scenario."""
    from chorais.chaos.chaos_models import NodeChaosConfig
    
    return ChaosScenario(
        name=name,
        description=f"Node chaos scenario: {chaos_type}",
        node_config=NodeChaosConfig(
            chaos_type=chaos_type,
            affected_nodes=affected_nodes or [],
            duration_seconds=duration_seconds,
            failure_rate_percent=failure_rate_percent,
        )
    )


def create_routing_chaos_scenario(
    name: str,
    chaos_type: str = "edge_removal",
    affected_edges: List[tuple] = None,
    duration_seconds: int = 60,
    corruption_rate_percent: int = 50,
) -> ChaosScenario:
    """Create a routing chaos scenario."""
    from chorais.chaos.chaos_models import RoutingChaosConfig
    
    return ChaosScenario(
        name=name,
        description=f"Routing chaos scenario: {chaos_type}",
        routing_config=RoutingChaosConfig(
            chaos_type=chaos_type,
            affected_edges=affected_edges or [],
            corruption_rate_percent=corruption_rate_percent,
            duration_seconds=duration_seconds,
        )
    )


def create_provenance_chaos_scenario(
    name: str,
    chaos_type: str = "chain_corruption",
    affected_chains: List[str] = None,
    duration_seconds: int = 60,
    corruption_rate_percent: int = 50,
) -> ChaosScenario:
    """Create a provenance chaos scenario."""
    from chorais.chaos.chaos_models import ProvenanceChaosConfig
    
    return ChaosScenario(
        name=name,
        description=f"Provenance chaos scenario: {chaos_type}",
        provenance_config=ProvenanceChaosConfig(
            chaos_type=chaos_type,
            affected_chains=affected_chains or [],
            corruption_rate_percent=corruption_rate_percent,
            duration_seconds=duration_seconds,
        )
    )


def create_certification_chaos_scenario(
    name: str,
    chaos_type: str = "revocation_storm",
    affected_nodes: List[str] = None,
    duration_seconds: int = 60,
    revocation_rate_percent: int = 100,
) -> ChaosScenario:
    """Create a certification chaos scenario."""
    from chorais.chaos.chaos_models import CertificationChaosConfig
    
    return ChaosScenario(
        name=name,
        description=f"Certification chaos scenario: {chaos_type}",
        certification_config=CertificationChaosConfig(
            chaos_type=chaos_type,
            affected_nodes=affected_nodes or [],
            revocation_rate_percent=revocation_rate_percent,
            duration_seconds=duration_seconds,
        )
    )


def create_fastlane_chaos_scenario(
    name: str,
    chaos_type: str = "cache_poisoning",
    affected_nodes: List[str] = None,
    duration_seconds: int = 60,
    poison_rate_percent: int = 50,
) -> ChaosScenario:
    """Create a fastlane chaos scenario."""
    from chorais.chaos.chaos_models import FastlaneChaosConfig
    
    return ChaosScenario(
        name=name,
        description=f"Fastlane chaos scenario: {chaos_type}",
        fastlane_config=FastlaneChaosConfig(
            chaos_type=chaos_type,
            affected_nodes=affected_nodes or [],
            poison_rate_percent=poison_rate_percent,
            duration_seconds=duration_seconds,
        )
    )
