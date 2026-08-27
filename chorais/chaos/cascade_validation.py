"""
Chaos Cascade Validation — CEIT-2.8.5.4 Phase 6
Tracks and validates chaos event propagation across distributed mesh.
"""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Dict, List, Set, Optional, Tuple
from enum import Enum
import json
import uuid


class CascadePhase(str, Enum):
    """Phases of cascade propagation."""
    TRIGGERED = "triggered"
    NODE_IMPACT = "node_impact"
    EDGE_IMPACT = "edge_impact"
    ROUTING_IMPACT = "routing_impact"
    PROVENANCE_IMPACT = "provenance_impact"
    CERTIFICATION_IMPACT = "certification_impact"
    FASTLANE_IMPACT = "fastlane_impact"
    RESOLVED = "resolved"


@dataclass(frozen=True)
class CascadeImpact:
    """Impact of chaos event on specific subsystem."""
    subsystem: str
    event_count: int
    affected_entities: List[str]
    latency_ms: float
    error_rate_percent: float
    timestamp_utc: str


@dataclass
class ChaosEventCascade:
    """Tracks complete cascade of a chaos event through system."""
    cascade_id: str
    scenario_id: str
    initial_event_type: str
    triggered_at: str
    phases: Dict[CascadePhase, List[CascadeImpact]] = field(default_factory=dict)
    total_events_generated: int = 0
    total_latency_added_ms: float = 0.0
    total_error_rate_added_percent: float = 0.0
    entities_affected: Set[str] = field(default_factory=set)
    resolved_at: Optional[str] = None
    validation_passed: bool = False
    validation_errors: List[str] = field(default_factory=list)
    
    def to_dict(self) -> Dict:
        """Convert to dict."""
        return {
            "cascade_id": self.cascade_id,
            "scenario_id": self.scenario_id,
            "initial_event_type": self.initial_event_type,
            "triggered_at": self.triggered_at,
            "phases": {
                phase.value: [
                    {
                        "subsystem": impact.subsystem,
                        "event_count": impact.event_count,
                        "affected_entities": impact.affected_entities,
                        "latency_ms": impact.latency_ms,
                        "error_rate_percent": impact.error_rate_percent,
                        "timestamp_utc": impact.timestamp_utc,
                    }
                    for impact in impacts
                ]
                for phase, impacts in self.phases.items()
            },
            "total_events_generated": self.total_events_generated,
            "total_latency_added_ms": self.total_latency_added_ms,
            "total_error_rate_added_percent": self.total_error_rate_added_percent,
            "entities_affected": list(self.entities_affected),
            "resolved_at": self.resolved_at,
            "validation_passed": self.validation_passed,
            "validation_errors": self.validation_errors,
        }


class CascadeValidator:
    """Validates chaos event cascades."""
    
    def __init__(self):
        """Initialize validator."""
        self.cascades: Dict[str, ChaosEventCascade] = {}
        self.phase_latencies: Dict[CascadePhase, float] = {}  # Expected latency per phase (ms)
        self.phase_error_rates: Dict[CascadePhase, float] = {}  # Expected error rate per phase
    
    def create_cascade(
        self,
        scenario_id: str,
        initial_event_type: str,
    ) -> ChaosEventCascade:
        """Create new cascade tracker."""
        cascade = ChaosEventCascade(
            cascade_id=f"cascade_{uuid.uuid4().hex[:12]}",
            scenario_id=scenario_id,
            initial_event_type=initial_event_type,
            triggered_at=datetime.now(timezone.utc).isoformat() + "Z",
        )
        self.cascades[cascade.cascade_id] = cascade
        return cascade
    
    def record_phase_impact(
        self,
        cascade_id: str,
        phase: CascadePhase,
        impact: CascadeImpact,
    ) -> None:
        """Record impact in cascade phase."""
        if cascade_id not in self.cascades:
            raise ValueError(f"Cascade {cascade_id} not found")
        
        cascade = self.cascades[cascade_id]
        if phase not in cascade.phases:
            cascade.phases[phase] = []
        
        cascade.phases[phase].append(impact)
        cascade.total_events_generated += impact.event_count
        cascade.total_latency_added_ms += impact.latency_ms
        cascade.total_error_rate_added_percent += impact.error_rate_percent
        cascade.entities_affected.update(impact.affected_entities)
    
    def validate_cascade(self, cascade_id: str) -> bool:
        """Validate chaos cascade against expected patterns."""
        if cascade_id not in self.cascades:
            raise ValueError(f"Cascade {cascade_id} not found")
        
        cascade = self.cascades[cascade_id]
        cascade.validation_errors = []
        
        # Rule 1: Node failures should trigger node impact
        if 'node' in cascade.initial_event_type:
            if CascadePhase.NODE_IMPACT not in cascade.phases:
                cascade.validation_errors.append(
                    "Node chaos event did not generate NODE_IMPACT phase"
                )
        
        # Rule 2: Routing chaos should trigger routing impact
        if 'routing' in cascade.initial_event_type or 'edge' in cascade.initial_event_type:
            if CascadePhase.ROUTING_IMPACT not in cascade.phases:
                cascade.validation_errors.append(
                    "Routing chaos event did not generate ROUTING_IMPACT phase"
                )
        
        # Rule 3: Provenance chaos should trigger provenance impact
        if 'provenance' in cascade.initial_event_type or 'chain' in cascade.initial_event_type:
            if CascadePhase.PROVENANCE_IMPACT not in cascade.phases:
                cascade.validation_errors.append(
                    "Provenance chaos event did not generate PROVENANCE_IMPACT phase"
                )
        
        # Rule 4: Certification chaos should trigger certification impact
        if 'certification' in cascade.initial_event_type or 'cert' in cascade.initial_event_type:
            if CascadePhase.CERTIFICATION_IMPACT not in cascade.phases:
                cascade.validation_errors.append(
                    "Certification chaos event did not generate CERTIFICATION_IMPACT phase"
                )
        
        # Rule 5: Fastlane chaos should trigger fastlane impact
        if 'fastlane' in cascade.initial_event_type or 'cache' in cascade.initial_event_type:
            if CascadePhase.FASTLANE_IMPACT not in cascade.phases:
                cascade.validation_errors.append(
                    "Fastlane chaos event did not generate FASTLANE_IMPACT phase"
                )
        
        # Rule 6: At least one impact event should have been recorded
        total_impacts = sum(len(impacts) for impacts in cascade.phases.values())
        if total_impacts == 0:
            cascade.validation_errors.append("Cascade has no recorded impacts")
        
        # Rule 7: Total events must be positive
        if cascade.total_events_generated <= 0:
            cascade.validation_errors.append("Cascade generated no events")
        
        # Rule 8: Entity set must not be empty for non-trivial cascades
        if cascade.total_events_generated > 0 and len(cascade.entities_affected) == 0:
            cascade.validation_errors.append("Cascade affected no entities despite events")
        
        cascade.validation_passed = len(cascade.validation_errors) == 0
        cascade.resolved_at = datetime.now(timezone.utc).isoformat() + "Z"
        
        return cascade.validation_passed
    
    def get_cascade_summary(self, cascade_id: str) -> Dict:
        """Get summary of cascade."""
        if cascade_id not in self.cascades:
            raise ValueError(f"Cascade {cascade_id} not found")
        
        cascade = self.cascades[cascade_id]
        return {
            "cascade_id": cascade.cascade_id,
            "scenario_id": cascade.scenario_id,
            "initial_event_type": cascade.initial_event_type,
            "total_events_generated": cascade.total_events_generated,
            "total_entities_affected": len(cascade.entities_affected),
            "total_latency_added_ms": cascade.total_latency_added_ms,
            "total_error_rate_added_percent": cascade.total_error_rate_added_percent,
            "phases_triggered": len(cascade.phases),
            "validation_passed": cascade.validation_passed,
            "triggered_at": cascade.triggered_at,
            "resolved_at": cascade.resolved_at,
        }


class DistributedCascadeTracker:
    """Tracks cascades across distributed subsystems."""
    
    def __init__(self):
        """Initialize tracker."""
        self.validator = CascadeValidator()
        self.subsystem_graphs: Dict[str, Dict] = {}  # Subsystem -> dependency graph
    
    async def track_cascade_across_mesh(
        self,
        scenario_id: str,
        initial_event_type: str,
        initial_nodes: List[str],
    ) -> ChaosEventCascade:
        """
        Track cascade across entire mesh.
        
        Returns:
            The complete cascade record
        """
        cascade = self.validator.create_cascade(scenario_id, initial_event_type)
        
        # Phase 1: Node Impact
        await self._track_node_impact(cascade, initial_nodes)
        
        # Phase 2: Edge/Routing Impact
        await self._track_routing_impact(cascade)
        
        # Phase 3: Provenance Impact
        await self._track_provenance_impact(cascade)
        
        # Phase 4: Certification Impact
        await self._track_certification_impact(cascade)
        
        # Phase 5: Fastlane Impact
        await self._track_fastlane_impact(cascade)
        
        # Validate complete cascade
        self.validator.validate_cascade(cascade.cascade_id)
        
        return cascade
    
    async def _track_node_impact(
        self,
        cascade: ChaosEventCascade,
        affected_nodes: List[str],
    ) -> None:
        """Track impact on nodes."""
        impact = CascadeImpact(
            subsystem="nodes",
            event_count=len(affected_nodes),
            affected_entities=affected_nodes,
            latency_ms=10.0,  # Simulated: 10ms per node failure
            error_rate_percent=25.0,  # Simulated: 25% error rate
            timestamp_utc=datetime.now(timezone.utc).isoformat() + "Z",
        )
        self.validator.record_phase_impact(cascade.cascade_id, CascadePhase.NODE_IMPACT, impact)
    
    async def _track_routing_impact(
        self,
        cascade: ChaosEventCascade,
    ) -> None:
        """Track impact on routing subsystem."""
        # Routing is impacted if nodes fail
        if CascadePhase.NODE_IMPACT in cascade.phases:
            impact = CascadeImpact(
                subsystem="routing",
                event_count=5,  # 5 routing recalculation events
                affected_entities=["routing_plan_0", "routing_cache"],
                latency_ms=50.0,  # Simulated: 50ms routing recalc
                error_rate_percent=10.0,  # Simulated: 10% reroute failures
                timestamp_utc=datetime.now(timezone.utc).isoformat() + "Z",
            )
            self.validator.record_phase_impact(cascade.cascade_id, CascadePhase.ROUTING_IMPACT, impact)
    
    async def _track_provenance_impact(
        self,
        cascade: ChaosEventCascade,
    ) -> None:
        """Track impact on provenance subsystem."""
        # Provenance is impacted if routing or nodes fail
        if CascadePhase.NODE_IMPACT in cascade.phases or CascadePhase.ROUTING_IMPACT in cascade.phases:
            impact = CascadeImpact(
                subsystem="provenance",
                event_count=3,  # 3 chain integrity check failures
                affected_entities=["chain_0", "chain_1", "chain_2"],
                latency_ms=30.0,  # Simulated: 30ms chain replay
                error_rate_percent=15.0,  # Simulated: 15% replay failures
                timestamp_utc=datetime.now(timezone.utc).isoformat() + "Z",
            )
            self.validator.record_phase_impact(cascade.cascade_id, CascadePhase.PROVENANCE_IMPACT, impact)
    
    async def _track_certification_impact(
        self,
        cascade: ChaosEventCascade,
    ) -> None:
        """Track impact on certification subsystem."""
        # Certification is impacted if nodes or provenance fail
        if CascadePhase.NODE_IMPACT in cascade.phases or CascadePhase.PROVENANCE_IMPACT in cascade.phases:
            impact = CascadeImpact(
                subsystem="certification",
                event_count=2,  # 2 cert validation failures
                affected_entities=["cert_store", "revocation_list"],
                latency_ms=20.0,  # Simulated: 20ms cert check
                error_rate_percent=20.0,  # Simulated: 20% validation failures
                timestamp_utc=datetime.now(timezone.utc).isoformat() + "Z",
            )
            self.validator.record_phase_impact(cascade.cascade_id, CascadePhase.CERTIFICATION_IMPACT, impact)
    
    async def _track_fastlane_impact(
        self,
        cascade: ChaosEventCascade,
    ) -> None:
        """Track impact on fastlane subsystem."""
        # Fastlane is impacted if routing, provenance, or cert fail
        if (CascadePhase.ROUTING_IMPACT in cascade.phases or
            CascadePhase.PROVENANCE_IMPACT in cascade.phases or
            CascadePhase.CERTIFICATION_IMPACT in cascade.phases):
            impact = CascadeImpact(
                subsystem="fastlane",
                event_count=4,  # 4 cache invalidation events
                affected_entities=["fastlane_cache", "ttl_manager"],
                latency_ms=15.0,  # Simulated: 15ms cache miss
                error_rate_percent=5.0,  # Simulated: 5% cache errors
                timestamp_utc=datetime.now(timezone.utc).isoformat() + "Z",
            )
            self.validator.record_phase_impact(cascade.cascade_id, CascadePhase.FASTLANE_IMPACT, impact)


# Global tracker
_cascade_tracker: Optional[DistributedCascadeTracker] = None

def get_cascade_tracker() -> DistributedCascadeTracker:
    """Get global cascade tracker."""
    global _cascade_tracker
    if _cascade_tracker is None:
        _cascade_tracker = DistributedCascadeTracker()
    return _cascade_tracker
