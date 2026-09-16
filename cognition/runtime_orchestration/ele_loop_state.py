"""ELE Loop State - State propagation across cycles."""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any, Tuple
import uuid
from datetime import datetime
import json
import hashlib

from cognition.runtime_orchestration.ele_loop_model import (
    ELELoop, CycleState, ExecutionContext, RoutingContext, SchedulerState,
    DeterminismState, FailureState
)


@dataclass
class EnvelopeEvolution:
    """Track envelope evolution across cycles."""
    cycle_index: int = 0
    envelope_hash: str = ""
    previous_hash: str = ""
    hash_matches: bool = False
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "cycle_index": self.cycle_index,
            "envelope_hash": self.envelope_hash,
            "previous_hash": self.previous_hash,
            "hash_matches": self.hash_matches,
            "timestamp": self.timestamp,
        }


class ELEStateManager:
    """Manager for ELE loop state propagation."""
    
    def __init__(self, loop: ELELoop):
        """Initialize state manager."""
        self.loop = loop
        self.envelope_evolution: List[EnvelopeEvolution] = []
    
    def propagate_execution_context(self, new_context: ExecutionContext) -> bool:
        """Propagate execution context to next cycle."""
        try:
            self.loop.execution_context = new_context
            return True
        except Exception:
            return False
    
    def propagate_routing_context(self, new_context: RoutingContext) -> bool:
        """Propagate routing context to next cycle."""
        try:
            self.loop.routing_context = new_context
            return True
        except Exception:
            return False
    
    def propagate_scheduler_state(self, new_state: SchedulerState) -> bool:
        """Propagate scheduler state to next cycle."""
        try:
            self.loop.scheduler_state = new_state
            return True
        except Exception:
            return False
    
    def propagate_determinism_state(self, new_state: DeterminismState) -> bool:
        """Propagate determinism state to next cycle."""
        try:
            self.loop.determinism_state = new_state
            return True
        except Exception:
            return False
    
    def propagate_failure_state(self, new_state: FailureState) -> bool:
        """Propagate failure state to next cycle."""
        try:
            self.loop.failure_state = new_state
            return True
        except Exception:
            return False
    
    def track_envelope_evolution(self, envelope_data: Dict[str, Any]) -> EnvelopeEvolution:
        """Track envelope evolution across cycles."""
        # Hash envelope data
        envelope_str = json.dumps(envelope_data, sort_keys=True, separators=(',', ':'))
        envelope_hash = hashlib.sha256(envelope_str.encode()).hexdigest()
        
        # Get previous hash
        previous_hash = ""
        hash_matches = True
        
        if self.envelope_evolution:
            previous_evolution = self.envelope_evolution[-1]
            previous_hash = previous_evolution.envelope_hash
            hash_matches = (envelope_hash == previous_hash)
        
        evolution = EnvelopeEvolution(
            cycle_index=self.loop.cycle_index,
            envelope_hash=envelope_hash,
            previous_hash=previous_hash,
            hash_matches=hash_matches,
        )
        
        self.envelope_evolution.append(evolution)
        return evolution
    
    def update_cycle_state(self, cycle: CycleState) -> bool:
        """Update cycle state in history."""
        try:
            self.loop.cycle_history.append(cycle)
            return True
        except Exception:
            return False
    
    def get_previous_cycle(self) -> Optional[CycleState]:
        """Get previous cycle state."""
        if len(self.loop.cycle_history) > 0:
            return self.loop.cycle_history[-1]
        return None
    
    def get_envelope_evolution_history(self) -> List[EnvelopeEvolution]:
        """Get envelope evolution history."""
        return self.envelope_evolution
    
    def validate_state_propagation(self) -> Tuple[bool, Optional[str]]:
        """Validate state propagation consistency."""
        if self.loop.cycle_index < 0:
            return False, "Cycle index cannot be negative"
        if self.loop.cycle_index > self.loop.max_cycles:
            return False, "Cycle index exceeds max cycles"
        if self.loop.determinism_state.cycle_determinism < 0.0 or self.loop.determinism_state.cycle_determinism > 1.0:
            return False, "Invalid cycle determinism score"
        if self.loop.determinism_state.loop_determinism < 0.0 or self.loop.determinism_state.loop_determinism > 1.0:
            return False, "Invalid loop determinism score"
        return True, None


class ELEStateValidator:
    """Validator for ELE state."""
    
    @staticmethod
    def validate_execution_context(context: ExecutionContext) -> Tuple[bool, Optional[str]]:
        """Validate execution context."""
        if context.safety_level < 0:
            return False, "Safety level cannot be negative"
        return True, None
    
    @staticmethod
    def validate_routing_context(context: RoutingContext) -> Tuple[bool, Optional[str]]:
        """Validate routing context."""
        if context.routing_nodes < 0:
            return False, "Routing nodes cannot be negative"
        if context.routing_hops < 0:
            return False, "Routing hops cannot be negative"
        return True, None
    
    @staticmethod
    def validate_scheduler_state(state: SchedulerState) -> Tuple[bool, Optional[str]]:
        """Validate scheduler state."""
        if state.stage_index < 0:
            return False, "Stage index cannot be negative"
        if state.scheduled_tasks < 0:
            return False, "Scheduled tasks cannot be negative"
        if state.completed_tasks < 0:
            return False, "Completed tasks cannot be negative"
        if state.completed_tasks > state.scheduled_tasks:
            return False, "Completed tasks cannot exceed scheduled tasks"
        return True, None
    
    @staticmethod
    def validate_determinism_state(state: DeterminismState) -> Tuple[bool, Optional[str]]:
        """Validate determinism state."""
        if state.cycle_determinism < 0.0 or state.cycle_determinism > 1.0:
            return False, f"Invalid cycle determinism: {state.cycle_determinism}"
        if state.loop_determinism < 0.0 or state.loop_determinism > 1.0:
            return False, f"Invalid loop determinism: {state.loop_determinism}"
        return True, None
