"""ROL Execution Context - Full execution state model."""

from dataclasses import dataclass, field
from typing import Dict, Any, Optional, List
import uuid
from datetime import datetime


@dataclass
class ExecutionContext:
    """Complete ROL execution context."""
    execution_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    ece_envelope: Dict[str, Any] = field(default_factory=dict)
    persona_state: Dict[str, Any] = field(default_factory=dict)
    safety_state: Dict[str, Any] = field(default_factory=dict)
    memory_state: Dict[str, Any] = field(default_factory=dict)
    tool_state: Dict[str, Any] = field(default_factory=dict)
    provider_state: Dict[str, Any] = field(default_factory=dict)
    invariant_state: Dict[str, Any] = field(default_factory=dict)
    replay_state: Dict[str, Any] = field(default_factory=dict)
    fault_state: Dict[str, Any] = field(default_factory=dict)
    stress_state: Dict[str, Any] = field(default_factory=dict)
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "execution_id": self.execution_id,
            "ece_envelope": self.ece_envelope,
            "persona_state": self.persona_state,
            "safety_state": self.safety_state,
            "memory_state": self.memory_state,
            "tool_state": self.tool_state,
            "provider_state": self.provider_state,
            "invariant_state": self.invariant_state,
            "replay_state": self.replay_state,
            "fault_state": self.fault_state,
            "stress_state": self.stress_state,
            "timestamp": self.timestamp
        }
    
    def merge_context(self, other: "ExecutionContext") -> None:
        """Merge another context into this one."""
        if other.ece_envelope:
            self.ece_envelope.update(other.ece_envelope)
        if other.persona_state:
            self.persona_state.update(other.persona_state)
        if other.safety_state:
            self.safety_state.update(other.safety_state)
        if other.memory_state:
            self.memory_state.update(other.memory_state)
        if other.tool_state:
            self.tool_state.update(other.tool_state)
        if other.provider_state:
            self.provider_state.update(other.provider_state)
        if other.invariant_state:
            self.invariant_state.update(other.invariant_state)
        if other.replay_state:
            self.replay_state.update(other.replay_state)
        if other.fault_state:
            self.fault_state.update(other.fault_state)
        if other.stress_state:
            self.stress_state.update(other.stress_state)
    
    def propagate_state(self, state_type: str, state_data: Dict[str, Any]) -> None:
        """Propagate state to specified type."""
        state_map = {
            "ece_envelope": self.ece_envelope,
            "persona": self.persona_state,
            "safety": self.safety_state,
            "memory": self.memory_state,
            "tool": self.tool_state,
            "provider": self.provider_state,
            "invariant": self.invariant_state,
            "replay": self.replay_state,
            "fault": self.fault_state,
            "stress": self.stress_state
        }
        
        if state_type in state_map:
            state_map[state_type].update(state_data)
    
    def get_state(self, state_type: str) -> Dict[str, Any]:
        """Get state by type."""
        state_map = {
            "ece_envelope": self.ece_envelope,
            "persona": self.persona_state,
            "persona_state": self.persona_state,
            "safety": self.safety_state,
            "safety_state": self.safety_state,
            "memory": self.memory_state,
            "memory_state": self.memory_state,
            "tool": self.tool_state,
            "tool_state": self.tool_state,
            "provider": self.provider_state,
            "provider_state": self.provider_state,
            "invariant": self.invariant_state,
            "invariant_state": self.invariant_state,
            "replay": self.replay_state,
            "replay_state": self.replay_state,
            "fault": self.fault_state,
            "fault_state": self.fault_state,
            "stress": self.stress_state,
            "stress_state": self.stress_state
        }
        
        return state_map.get(state_type, {})


class ExecutionContextBuilder:
    """Builder for execution context."""
    
    def __init__(self):
        """Initialize builder."""
        self.context = ExecutionContext()
    
    def with_ece_envelope(self, envelope: Dict[str, Any]) -> "ExecutionContextBuilder":
        """Add ECE envelope."""
        self.context.ece_envelope = envelope
        return self
    
    def with_persona_state(self, state: Dict[str, Any]) -> "ExecutionContextBuilder":
        """Add persona state."""
        self.context.persona_state = state
        return self
    
    def with_safety_state(self, state: Dict[str, Any]) -> "ExecutionContextBuilder":
        """Add safety state."""
        self.context.safety_state = state
        return self
    
    def with_memory_state(self, state: Dict[str, Any]) -> "ExecutionContextBuilder":
        """Add memory state."""
        self.context.memory_state = state
        return self
    
    def with_tool_state(self, state: Dict[str, Any]) -> "ExecutionContextBuilder":
        """Add tool state."""
        self.context.tool_state = state
        return self
    
    def with_provider_state(self, state: Dict[str, Any]) -> "ExecutionContextBuilder":
        """Add provider state."""
        self.context.provider_state = state
        return self
    
    def with_invariant_state(self, state: Dict[str, Any]) -> "ExecutionContextBuilder":
        """Add invariant state."""
        self.context.invariant_state = state
        return self
    
    def with_replay_state(self, state: Dict[str, Any]) -> "ExecutionContextBuilder":
        """Add replay state."""
        self.context.replay_state = state
        return self
    
    def with_fault_state(self, state: Dict[str, Any]) -> "ExecutionContextBuilder":
        """Add fault state."""
        self.context.fault_state = state
        return self
    
    def with_stress_state(self, state: Dict[str, Any]) -> "ExecutionContextBuilder":
        """Add stress state."""
        self.context.stress_state = state
        return self
    
    def build(self) -> ExecutionContext:
        """Build context."""
        return self.context


class ContextValidator:
    """Validates execution context."""
    
    @staticmethod
    def validate_context_completeness(context: ExecutionContext) -> tuple:
        """Validate all required states present."""
        required_states = [
            "ece_envelope", "persona_state", "safety_state", "memory_state",
            "tool_state", "provider_state", "invariant_state", "replay_state",
            "fault_state", "stress_state"
        ]
        
        missing = []
        for state in required_states:
            state_data = context.get_state(state)
            if not state_data:
                missing.append(state)
        
        if missing:
            return False, f"Missing states: {missing}"
        
        return True, None
    
    @staticmethod
    def validate_execution_id(context: ExecutionContext) -> tuple:
        """Validate execution ID."""
        if not context.execution_id or len(context.execution_id) < 8:
            return False, "Invalid execution_id"
        
        return True, None
    
    @staticmethod
    def validate_context_timestamp(context: ExecutionContext) -> tuple:
        """Validate context timestamp."""
        if not context.timestamp or not context.timestamp.endswith("Z"):
            return False, "Invalid timestamp format"
        
        return True, None
