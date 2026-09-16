"""ROL Orchestrator - Runtime orchestration and subsystem integration."""

from dataclasses import dataclass, field
from typing import Dict, Any, Optional, Tuple, List
from enum import Enum
import uuid
from datetime import datetime

from cognition.runtime_orchestration.rol_execution_graph import ExecutionGraph, ExecutionGraphBuilder
from cognition.runtime_orchestration.rol_execution_context import ExecutionContext, ExecutionContextBuilder
from cognition.runtime_orchestration.rol_scheduler import PipelineSchedule, PipelineScheduler


class RoutingStrategy(Enum):
    """Routing strategy types."""
    PERSONA_AWARE = "persona_aware"
    SAFETY_AWARE = "safety_aware"
    MEMORY_AWARE = "memory_aware"
    TOOL_AWARE = "tool_aware"
    PROVIDER_AWARE = "provider_aware"


@dataclass
class OrchestrationResult:
    """Result of orchestration execution."""
    execution_id: str
    success: bool
    stage_results: Dict[str, Any] = field(default_factory=dict)
    error_code: Optional[str] = None
    error_message: Optional[str] = None
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "execution_id": self.execution_id,
            "success": self.success,
            "stage_results": self.stage_results,
            "error_code": self.error_code,
            "error_message": self.error_message,
            "timestamp": self.timestamp
        }


class ROLOrchestrator:
    """Runtime Orchestration Layer orchestrator."""
    
    def __init__(self):
        """Initialize orchestrator."""
        self.execution_graph: Optional[ExecutionGraph] = None
        self.pipeline_schedule: Optional[PipelineSchedule] = None
        self.execution_context: Optional[ExecutionContext] = None
        self.routing_strategy = RoutingStrategy.PERSONA_AWARE
        self.subsystem_states: Dict[str, Dict[str, Any]] = {}
    
    def initialize_graph(self) -> Tuple[bool, Optional[str]]:
        """Initialize 14-node execution graph."""
        builder = ExecutionGraphBuilder()
        self.execution_graph = builder.generate_canonical_graph().build()
        
        if not self.execution_graph:
            return False, "Failed to generate execution graph"
        
        return True, None
    
    def initialize_schedule(self) -> Tuple[bool, Optional[str]]:
        """Initialize 5-stage pipeline schedule."""
        scheduler = PipelineScheduler()
        self.pipeline_schedule = scheduler.generate_canonical_schedule().build()
        
        if not self.pipeline_schedule:
            return False, "Failed to generate schedule"
        
        return True, None
    
    def initialize_context(self, initial_config: Dict[str, Any]) -> Tuple[bool, Optional[str]]:
        """Initialize execution context."""
        builder = ExecutionContextBuilder()
        
        if "ece_envelope" in initial_config:
            builder.with_ece_envelope(initial_config["ece_envelope"])
        if "persona_state" in initial_config:
            builder.with_persona_state(initial_config["persona_state"])
        if "safety_state" in initial_config:
            builder.with_safety_state(initial_config["safety_state"])
        if "memory_state" in initial_config:
            builder.with_memory_state(initial_config["memory_state"])
        if "tool_state" in initial_config:
            builder.with_tool_state(initial_config["tool_state"])
        if "provider_state" in initial_config:
            builder.with_provider_state(initial_config["provider_state"])
        if "invariant_state" in initial_config:
            builder.with_invariant_state(initial_config["invariant_state"])
        if "replay_state" in initial_config:
            builder.with_replay_state(initial_config["replay_state"])
        if "fault_state" in initial_config:
            builder.with_fault_state(initial_config["fault_state"])
        if "stress_state" in initial_config:
            builder.with_stress_state(initial_config["stress_state"])
        
        self.execution_context = builder.build()
        return True, None
    
    def route_to_subsystem(self, subsystem: str, context: ExecutionContext) -> Tuple[bool, Optional[str]]:
        """Route execution to subsystem with awareness."""
        if self.routing_strategy == RoutingStrategy.PERSONA_AWARE:
            persona_state = context.get_state("persona")
            if not persona_state.get("enabled", True):
                return False, f"Persona not enabled for {subsystem}"
        
        if self.routing_strategy == RoutingStrategy.SAFETY_AWARE:
            safety_state = context.get_state("safety")
            if safety_state.get("blocked", False):
                return False, f"Safety block for {subsystem}"
        
        if self.routing_strategy == RoutingStrategy.MEMORY_AWARE:
            memory_state = context.get_state("memory")
            if not memory_state.get("available", True):
                return False, f"Memory unavailable for {subsystem}"
        
        # Record subsystem execution
        self.subsystem_states[subsystem] = {
            "executed": True,
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "routing_strategy": self.routing_strategy.value
        }
        
        return True, None
    
    def execute_stage(self, stage_name: str, subsystems: List[str]) -> Tuple[bool, Optional[str]]:
        """Execute pipeline stage."""
        if not self.execution_context:
            return False, "Execution context not initialized"
        
        for subsystem in subsystems:
            passed, error = self.route_to_subsystem(subsystem, self.execution_context)
            if not passed:
                return False, error
        
        return True, None
    
    def execute_pipeline(self) -> Tuple[bool, Optional[str]]:
        """Execute full pipeline."""
        if not self.execution_graph or not self.pipeline_schedule or not self.execution_context:
            return False, "Orchestrator not fully initialized"
        
        # Execute each stage in order
        for stage in sorted(self.pipeline_schedule.stages, key=lambda s: s.execution_order):
            passed, error = self.execute_stage(stage.stage_name, stage.subsystems)
            if not passed:
                return False, error
        
        return True, None
    
    def generate_result(self) -> OrchestrationResult:
        """Generate orchestration result."""
        execution_id = self.execution_context.execution_id if self.execution_context else str(uuid.uuid4())
        
        return OrchestrationResult(
            execution_id=execution_id,
            success=len(self.subsystem_states) == 14,
            stage_results=self.subsystem_states,
            timestamp=datetime.utcnow().isoformat() + "Z"
        )
    
    def set_routing_strategy(self, strategy: RoutingStrategy) -> None:
        """Set routing strategy."""
        self.routing_strategy = strategy
    
    def get_execution_state(self) -> Dict[str, Any]:
        """Get current execution state."""
        return {
            "execution_id": self.execution_context.execution_id if self.execution_context else None,
            "graph_initialized": self.execution_graph is not None,
            "schedule_initialized": self.pipeline_schedule is not None,
            "context_initialized": self.execution_context is not None,
            "subsystems_executed": len(self.subsystem_states),
            "subsystem_states": self.subsystem_states
        }


class OrchestratorValidator:
    """Validates orchestrator state."""
    
    @staticmethod
    def validate_orchestrator_ready(orchestrator: ROLOrchestrator) -> Tuple[bool, Optional[str]]:
        """Validate orchestrator is ready for execution."""
        if not orchestrator.execution_graph:
            return False, "Execution graph not initialized"
        
        if not orchestrator.pipeline_schedule:
            return False, "Pipeline schedule not initialized"
        
        if not orchestrator.execution_context:
            return False, "Execution context not initialized"
        
        return True, None
    
    @staticmethod
    def validate_execution_completeness(orchestrator: ROLOrchestrator) -> Tuple[bool, Optional[str]]:
        """Validate all subsystems executed."""
        if len(orchestrator.subsystem_states) != 14:
            return False, f"Expected 14 subsystems, executed {len(orchestrator.subsystem_states)}"
        
        return True, None
    
    @staticmethod
    def validate_routing_correctness(orchestrator: ROLOrchestrator) -> Tuple[bool, Optional[str]]:
        """Validate routing correctness."""
        for subsystem, state in orchestrator.subsystem_states.items():
            if not state.get("executed", False):
                return False, f"Subsystem {subsystem} not executed"
        
        return True, None
