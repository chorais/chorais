"""ELE Loop Model - Loop and cycle dataclasses."""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any
from enum import Enum
import uuid
from datetime import datetime
import json


class LoopPhase(str, Enum):
    """Loop execution phases."""
    INITIALIZING = "initializing"
    EXECUTING = "executing"
    PROPAGATING = "propagating"
    EVALUATING = "evaluating"
    FINALIZING = "finalizing"
    COMPLETE = "complete"


@dataclass
class CycleState:
    """State for a single cycle."""
    cycle_index: int = 0
    phase: LoopPhase = LoopPhase.EXECUTING
    determinism_score: float = 0.0
    envelope_hash: str = ""
    routing_hash: str = ""
    scheduler_hash: str = ""
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "cycle_index": self.cycle_index,
            "phase": self.phase.value,
            "determinism_score": self.determinism_score,
            "envelope_hash": self.envelope_hash,
            "routing_hash": self.routing_hash,
            "scheduler_hash": self.scheduler_hash,
            "timestamp": self.timestamp,
        }


@dataclass
class ExecutionContext:
    """Execution context state."""
    execution_id: str = ""
    persona_type: str = ""
    safety_level: int = 0
    provider_certified: bool = False
    replay_enabled: bool = False
    metadata: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "execution_id": self.execution_id,
            "persona_type": self.persona_type,
            "safety_level": self.safety_level,
            "provider_certified": self.provider_certified,
            "replay_enabled": self.replay_enabled,
            "metadata": self.metadata,
        }


@dataclass
class RoutingContext:
    """Routing context state."""
    routing_strategy: str = ""
    routing_nodes: int = 0
    routing_hops: int = 0
    deterministic_routing: bool = False
    metadata: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "routing_strategy": self.routing_strategy,
            "routing_nodes": self.routing_nodes,
            "routing_hops": self.routing_hops,
            "deterministic_routing": self.deterministic_routing,
            "metadata": self.metadata,
        }


@dataclass
class SchedulerState:
    """Scheduler state."""
    stage_index: int = 0
    scheduled_tasks: int = 0
    completed_tasks: int = 0
    deterministic_scheduling: bool = False
    metadata: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "stage_index": self.stage_index,
            "scheduled_tasks": self.scheduled_tasks,
            "completed_tasks": self.completed_tasks,
            "deterministic_scheduling": self.deterministic_scheduling,
            "metadata": self.metadata,
        }


@dataclass
class DeterminismState:
    """Determinism tracking state."""
    cycle_determinism: float = 0.0
    loop_determinism: float = 0.0
    replay_aligned: bool = False
    envelope_consistent: bool = False
    drift_detected: bool = False
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "cycle_determinism": self.cycle_determinism,
            "loop_determinism": self.loop_determinism,
            "replay_aligned": self.replay_aligned,
            "envelope_consistent": self.envelope_consistent,
            "drift_detected": self.drift_detected,
        }


@dataclass
class FailureState:
    """Failure tracking state."""
    critical_invariant_broken: bool = False
    critical_fault_detected: bool = False
    determinism_mismatch: bool = False
    envelope_violation: bool = False
    provider_certification_failed: bool = False
    determinism_below_threshold: bool = False
    routing_drift: bool = False
    scheduling_drift: bool = False
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "critical_invariant_broken": self.critical_invariant_broken,
            "critical_fault_detected": self.critical_fault_detected,
            "determinism_mismatch": self.determinism_mismatch,
            "envelope_violation": self.envelope_violation,
            "provider_certification_failed": self.provider_certification_failed,
            "determinism_below_threshold": self.determinism_below_threshold,
            "routing_drift": self.routing_drift,
            "scheduling_drift": self.scheduling_drift,
        }


@dataclass
class ELELoop:
    """Execution Loop Engine loop model."""
    loop_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    cycle_index: int = 0
    max_cycles: int = 1000
    mode: str = "normal"
    phase: LoopPhase = LoopPhase.INITIALIZING
    
    execution_context: ExecutionContext = field(default_factory=ExecutionContext)
    routing_context: RoutingContext = field(default_factory=RoutingContext)
    scheduler_state: SchedulerState = field(default_factory=SchedulerState)
    determinism_state: DeterminismState = field(default_factory=DeterminismState)
    failure_state: FailureState = field(default_factory=FailureState)
    
    cycle_history: List[CycleState] = field(default_factory=list)
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "loop_id": self.loop_id,
            "cycle_index": self.cycle_index,
            "max_cycles": self.max_cycles,
            "mode": self.mode,
            "phase": self.phase.value,
            "execution_context": self.execution_context.to_dict(),
            "routing_context": self.routing_context.to_dict(),
            "scheduler_state": self.scheduler_state.to_dict(),
            "determinism_state": self.determinism_state.to_dict(),
            "failure_state": self.failure_state.to_dict(),
            "cycle_count": len(self.cycle_history),
            "timestamp": self.timestamp,
        }
    
    def to_json(self) -> str:
        """Convert to JSON."""
        return json.dumps(self.to_dict(), sort_keys=True, separators=(',', ':'))


class ELELoopValidator:
    """Validator for ELE loops."""
    
    @staticmethod
    def validate_loop(loop: ELELoop) -> tuple:
        """Validate loop."""
        if not loop.loop_id:
            return False, "Loop ID required"
        if loop.max_cycles < 1:
            return False, "Max cycles must be >= 1"
        if loop.cycle_index < 0:
            return False, "Cycle index cannot be negative"
        if loop.cycle_index > loop.max_cycles:
            return False, "Cycle index exceeds max cycles"
        return True, None
    
    @staticmethod
    def validate_cycle_state(cycle: CycleState) -> tuple:
        """Validate cycle state."""
        if cycle.determinism_score < 0.0 or cycle.determinism_score > 1.0:
            return False, f"Invalid determinism score: {cycle.determinism_score}"
        if cycle.cycle_index < 0:
            return False, "Cycle index cannot be negative"
        return True, None
