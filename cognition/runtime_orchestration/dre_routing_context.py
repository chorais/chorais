"""DRE Routing Context - Routing context with 9 state dimensions."""

from dataclasses import dataclass, field
from typing import Dict, Any, List, Optional, Tuple
import uuid
from datetime import datetime

from cognition.runtime_orchestration.rol_execution_context import ExecutionContext


@dataclass
class PersonaRoutingState:
    """Persona routing state."""
    persona_id: str = ""
    lifecycle_stage: str = ""
    capabilities: List[str] = field(default_factory=list)
    bindings: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "persona_id": self.persona_id,
            "lifecycle_stage": self.lifecycle_stage,
            "capabilities": self.capabilities,
            "bindings": self.bindings
        }


@dataclass
class SafetyRoutingState:
    """Safety routing state."""
    safety_level: str = "nominal"
    violations: List[str] = field(default_factory=list)
    restrictions: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "safety_level": self.safety_level,
            "violations": self.violations,
            "restrictions": self.restrictions
        }


@dataclass
class MemoryRoutingState:
    """Memory routing state."""
    memory_context: Dict[str, Any] = field(default_factory=dict)
    retention_policy: str = "standard"
    usage_bytes: int = 0
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "memory_context": self.memory_context,
            "retention_policy": self.retention_policy,
            "usage_bytes": self.usage_bytes
        }


@dataclass
class ToolRoutingState:
    """Tool routing state."""
    available_tools: List[str] = field(default_factory=list)
    tool_context: Dict[str, Any] = field(default_factory=dict)
    invocation_count: int = 0
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "available_tools": self.available_tools,
            "tool_context": self.tool_context,
            "invocation_count": self.invocation_count
        }


@dataclass
class ProviderRoutingState:
    """Provider routing state."""
    provider_name: str = ""
    provider_status: str = "available"
    certification_status: str = "certified"
    capabilities: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "provider_name": self.provider_name,
            "provider_status": self.provider_status,
            "certification_status": self.certification_status,
            "capabilities": self.capabilities
        }


@dataclass
class InvariantRoutingState:
    """Invariant routing state."""
    invariants_verified: bool = True
    violations: List[str] = field(default_factory=list)
    critical_invariants: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "invariants_verified": self.invariants_verified,
            "violations": self.violations,
            "critical_invariants": self.critical_invariants
        }


@dataclass
class FaultRoutingState:
    """Fault routing state."""
    fault_count: int = 0
    fault_history: List[str] = field(default_factory=list)
    fault_threshold: int = 1
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "fault_count": self.fault_count,
            "fault_history": self.fault_history,
            "fault_threshold": self.fault_threshold
        }


@dataclass
class StressRoutingState:
    """Stress routing state."""
    stress_level: float = 0.0
    stress_threshold: float = 0.8
    load_metrics: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "stress_level": self.stress_level,
            "stress_threshold": self.stress_threshold,
            "load_metrics": self.load_metrics
        }


@dataclass
class ReplayRoutingState:
    """Replay routing state."""
    replay_mode: bool = False
    determinism_score: float = 1.0
    replay_history: List[str] = field(default_factory=list)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "replay_mode": self.replay_mode,
            "determinism_score": self.determinism_score,
            "replay_history": self.replay_history
        }


@dataclass
class DRERoutingContext:
    """Routing context with 9 state dimensions."""
    routing_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    execution_context: Optional[ExecutionContext] = None
    persona_state: PersonaRoutingState = field(default_factory=PersonaRoutingState)
    safety_state: SafetyRoutingState = field(default_factory=SafetyRoutingState)
    memory_state: MemoryRoutingState = field(default_factory=MemoryRoutingState)
    tool_state: ToolRoutingState = field(default_factory=ToolRoutingState)
    provider_state: ProviderRoutingState = field(default_factory=ProviderRoutingState)
    invariant_state: InvariantRoutingState = field(default_factory=InvariantRoutingState)
    fault_state: FaultRoutingState = field(default_factory=FaultRoutingState)
    stress_state: StressRoutingState = field(default_factory=StressRoutingState)
    replay_state: ReplayRoutingState = field(default_factory=ReplayRoutingState)
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "routing_id": self.routing_id,
            "persona_state": self.persona_state.to_dict(),
            "safety_state": self.safety_state.to_dict(),
            "memory_state": self.memory_state.to_dict(),
            "tool_state": self.tool_state.to_dict(),
            "provider_state": self.provider_state.to_dict(),
            "invariant_state": self.invariant_state.to_dict(),
            "fault_state": self.fault_state.to_dict(),
            "stress_state": self.stress_state.to_dict(),
            "replay_state": self.replay_state.to_dict(),
            "timestamp": self.timestamp
        }
    
    def get_state(self, dimension: str) -> Any:
        """Get state for dimension."""
        state_map = {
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
            "fault": self.fault_state,
            "fault_state": self.fault_state,
            "stress": self.stress_state,
            "stress_state": self.stress_state,
            "replay": self.replay_state,
            "replay_state": self.replay_state
        }
        return state_map.get(dimension)
    
    def validate(self) -> Tuple[bool, Optional[str]]:
        """Validate routing context."""
        if not self.routing_id:
            return False, "routing_id required"
        
        return True, None


class DRERoutingContextBuilder:
    """Builder for routing context."""
    
    def __init__(self):
        """Initialize builder."""
        self.context = DRERoutingContext()
    
    def with_execution_context(self, exec_context: ExecutionContext) -> "DRERoutingContextBuilder":
        """Set execution context."""
        self.context.execution_context = exec_context
        return self
    
    def with_persona_state(self, state: PersonaRoutingState) -> "DRERoutingContextBuilder":
        """Set persona state."""
        self.context.persona_state = state
        return self
    
    def with_safety_state(self, state: SafetyRoutingState) -> "DRERoutingContextBuilder":
        """Set safety state."""
        self.context.safety_state = state
        return self
    
    def with_memory_state(self, state: MemoryRoutingState) -> "DRERoutingContextBuilder":
        """Set memory state."""
        self.context.memory_state = state
        return self
    
    def with_tool_state(self, state: ToolRoutingState) -> "DRERoutingContextBuilder":
        """Set tool state."""
        self.context.tool_state = state
        return self
    
    def with_provider_state(self, state: ProviderRoutingState) -> "DRERoutingContextBuilder":
        """Set provider state."""
        self.context.provider_state = state
        return self
    
    def with_invariant_state(self, state: InvariantRoutingState) -> "DRERoutingContextBuilder":
        """Set invariant state."""
        self.context.invariant_state = state
        return self
    
    def with_fault_state(self, state: FaultRoutingState) -> "DRERoutingContextBuilder":
        """Set fault state."""
        self.context.fault_state = state
        return self
    
    def with_stress_state(self, state: StressRoutingState) -> "DRERoutingContextBuilder":
        """Set stress state."""
        self.context.stress_state = state
        return self
    
    def with_replay_state(self, state: ReplayRoutingState) -> "DRERoutingContextBuilder":
        """Set replay state."""
        self.context.replay_state = state
        return self
    
    def build(self) -> DRERoutingContext:
        """Build routing context."""
        self.context.validate()
        return self.context


class RoutingContextValidator:
    """Validates routing context."""
    
    @staticmethod
    def validate_context_completeness(context: DRERoutingContext) -> Tuple[bool, Optional[str]]:
        """Validate all 9 dimensions present."""
        if not context.persona_state:
            return False, "persona_state missing"
        if not context.safety_state:
            return False, "safety_state missing"
        if not context.memory_state:
            return False, "memory_state missing"
        if not context.tool_state:
            return False, "tool_state missing"
        if not context.provider_state:
            return False, "provider_state missing"
        if not context.invariant_state:
            return False, "invariant_state missing"
        if not context.fault_state:
            return False, "fault_state missing"
        if not context.stress_state:
            return False, "stress_state missing"
        if not context.replay_state:
            return False, "replay_state missing"
        
        return True, None
