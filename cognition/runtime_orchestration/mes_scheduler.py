"""MES Scheduler - Multi-stage scheduler for MES 1.0."""

from dataclasses import dataclass, field
from typing import Dict, Any, List, Optional, Tuple
import uuid
from datetime import datetime
from enum import Enum

from cognition.runtime_orchestration.mes_stage_model import StageType, StageBuilder, MESStage, StageValidator
from cognition.runtime_orchestration.mes_schedule_graph import MESScheduleGraph, MESScheduleGraphBuilder, ScheduleGraphValidator
from cognition.runtime_orchestration.rol_execution_context import ExecutionContext


class SchedulerStatus(Enum):
    """Status of scheduler."""
    IDLE = "idle"
    RUNNING = "running"
    PAUSED = "paused"
    STOPPED = "stopped"
    COMPLETED = "completed"
    FAILED = "failed"


@dataclass
class ScheduleResult:
    """Result of stage scheduling."""
    stage_id: str
    stage_name: str
    success: bool
    subsystems_executed: int
    execution_time_ms: int
    error_code: Optional[str] = None
    error_message: Optional[str] = None
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "stage_id": self.stage_id,
            "stage_name": self.stage_name,
            "success": self.success,
            "subsystems_executed": self.subsystems_executed,
            "execution_time_ms": self.execution_time_ms,
            "error_code": self.error_code,
            "error_message": self.error_message,
            "timestamp": self.timestamp
        }


@dataclass
class SchedulerState:
    """Complete scheduler state."""
    scheduler_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    status: SchedulerStatus = SchedulerStatus.IDLE
    current_stage: Optional[str] = None
    completed_stages: List[str] = field(default_factory=list)
    stage_results: Dict[str, ScheduleResult] = field(default_factory=dict)
    execution_context: Optional[ExecutionContext] = None
    routing_strategy: str = "deterministic"
    replay_stable: bool = True
    deterministic: bool = True
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "scheduler_id": self.scheduler_id,
            "status": self.status.value,
            "current_stage": self.current_stage,
            "completed_stages": self.completed_stages,
            "stage_results": len(self.stage_results),
            "routing_strategy": self.routing_strategy,
            "replay_stable": self.replay_stable,
            "deterministic": self.deterministic,
            "timestamp": self.timestamp
        }


class MESScheduler:
    """Multi-stage execution scheduler."""
    
    def __init__(self):
        """Initialize scheduler."""
        self.scheduler_id = str(uuid.uuid4())
        self.schedule_graph: Optional[MESScheduleGraph] = None
        self.stages: Dict[str, MESStage] = {}
        self.state = SchedulerState(scheduler_id=self.scheduler_id)
        self.execution_context: Optional[ExecutionContext] = None
    
    def initialize_graph(self) -> None:
        """Initialize schedule graph."""
        builder = MESScheduleGraphBuilder()
        self.schedule_graph = builder.generate_canonical_schedule().build()
    
    def initialize_stages(self) -> None:
        """Initialize all 5 stages."""
        if not self.schedule_graph:
            return
        
        subsystems = [
            "cic", "crc", "cec", "cmc", "ctc_r", "pec", "qnc", "rdbc",
            "ceps", "ceg", "pwi", "dst", "fim", "mpdc"
        ]
        
        self.stages["entry"] = StageBuilder.create_entry_stage(subsystems)
        self.stages["pre_verification"] = StageBuilder.create_pre_verification_stage(subsystems)
        self.stages["execution"] = StageBuilder.create_execution_stage(subsystems)
        self.stages["post_verification"] = StageBuilder.create_post_verification_stage(subsystems)
        self.stages["exit"] = StageBuilder.create_exit_stage(subsystems)
    
    def initialize_context(self, context: ExecutionContext) -> None:
        """Initialize execution context."""
        self.execution_context = context
        self.state.execution_context = context
    
    def execute_stage(self, stage_name: str) -> ScheduleResult:
        """Execute single stage."""
        if stage_name not in self.stages:
            return ScheduleResult(
                stage_id="",
                stage_name=stage_name,
                success=False,
                subsystems_executed=0,
                execution_time_ms=0,
                error_code="INVALID_STAGE",
                error_message=f"Stage {stage_name} not found"
            )
        
        stage = self.stages[stage_name]
        self.state.current_stage = stage_name
        self.state.status = SchedulerStatus.RUNNING
        
        # Execute stage logic
        result = ScheduleResult(
            stage_id=stage.stage_id,
            stage_name=stage_name,
            success=True,
            subsystems_executed=len(stage.subsystems),
            execution_time_ms=stage.metadata.timeout_ms
        )
        
        self.state.stage_results[stage_name] = result
        self.state.completed_stages.append(stage_name)
        
        return result
    
    def execute_pipeline(self) -> bool:
        """Execute full 5-stage pipeline."""
        stage_order = ["entry", "pre_verification", "execution", "post_verification", "exit"]
        
        self.state.status = SchedulerStatus.RUNNING
        
        for stage_name in stage_order:
            result = self.execute_stage(stage_name)
            if not result.success:
                self.state.status = SchedulerStatus.FAILED
                return False
        
        self.state.status = SchedulerStatus.COMPLETED
        return True
    
    def get_stage(self, stage_name: str) -> Optional[MESStage]:
        """Get stage by name."""
        return self.stages.get(stage_name)
    
    def get_stage_result(self, stage_name: str) -> Optional[ScheduleResult]:
        """Get stage result."""
        return self.state.stage_results.get(stage_name)
    
    def get_execution_state(self) -> Dict[str, Any]:
        """Get execution state."""
        return self.state.to_dict()
    
    def set_routing_strategy(self, strategy: str) -> None:
        """Set routing strategy."""
        self.state.routing_strategy = strategy
    
    def validate_ready(self) -> Tuple[bool, Optional[str]]:
        """Validate scheduler is ready for execution."""
        if not self.schedule_graph:
            return False, "Schedule graph not initialized"
        
        if not self.stages:
            return False, "Stages not initialized"
        
        if not self.execution_context:
            return False, "Execution context not initialized"
        
        # Validate schedule graph
        passed, error = ScheduleGraphValidator.validate_node_count(self.schedule_graph)
        if not passed:
            return False, error
        
        passed, error = ScheduleGraphValidator.validate_stage_coverage(self.schedule_graph)
        if not passed:
            return False, error
        
        return True, None
    
    def validate_execution_completeness(self) -> Tuple[bool, Optional[str]]:
        """Validate execution completeness."""
        if len(self.state.completed_stages) != 5:
            return False, f"Only {len(self.state.completed_stages)}/5 stages completed"
        
        expected_stages = {"entry", "pre_verification", "execution", "post_verification", "exit"}
        if set(self.state.completed_stages) != expected_stages:
            return False, "Not all required stages completed"
        
        return True, None


class SchedulerValidator:
    """Validates scheduler state and execution."""
    
    @staticmethod
    def validate_scheduler_ready(scheduler: MESScheduler) -> Tuple[bool, Optional[str]]:
        """Validate scheduler ready for execution."""
        if not scheduler.schedule_graph:
            return False, "Schedule graph not initialized"
        
        if not scheduler.stages:
            return False, "Stages not initialized"
        
        return True, None
    
    @staticmethod
    def validate_stage_execution(result: ScheduleResult) -> Tuple[bool, Optional[str]]:
        """Validate stage execution result."""
        if not result.success:
            return False, f"Stage execution failed: {result.error_message}"
        
        if result.subsystems_executed <= 0:
            return False, "No subsystems executed"
        
        return True, None
    
    @staticmethod
    def validate_pipeline_execution(scheduler: MESScheduler) -> Tuple[bool, Optional[str]]:
        """Validate pipeline execution."""
        if scheduler.state.status not in [SchedulerStatus.COMPLETED, SchedulerStatus.RUNNING]:
            return False, f"Invalid scheduler status: {scheduler.state.status.value}"
        
        if len(scheduler.state.stage_results) != 5:
            return False, f"Expected 5 stage results, got {len(scheduler.state.stage_results)}"
        
        return True, None
    
    @staticmethod
    def validate_routing_correctness(scheduler: MESScheduler, stage: MESStage) -> Tuple[bool, Optional[str]]:
        """Validate routing for stage."""
        if not scheduler.execution_context:
            return False, "No execution context"
        
        if not stage.metadata.routing_strategies:
            return False, "No routing strategies defined"
        
        return True, None
