"""MES Runtime Integration - EE-1.0 logging and pipeline hooks for MES 1.0."""

from dataclasses import dataclass, field
from typing import Dict, Any, List, Optional, TYPE_CHECKING
import uuid
from datetime import datetime

from cognition.runtime_orchestration.mes_stage_model import MESStage, StageValidator
from cognition.runtime_orchestration.mes_scheduler import MESScheduler, SchedulerValidator
from cognition.runtime_orchestration.mes_failure_handler import MESFailureHandler, FailureValidator
from cognition.runtime_orchestration.rol_execution_context import ExecutionContext

if TYPE_CHECKING:
    pass


@dataclass
class MESStageLogEntry:
    """Log entry for MES stage execution."""
    execution_id: str
    stage_name: str
    stage_order: int
    subsystem_count: int
    success: bool
    execution_time_ms: int
    error_code: Optional[str] = None
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "execution_id": self.execution_id,
            "stage_name": self.stage_name,
            "stage_order": self.stage_order,
            "subsystem_count": self.subsystem_count,
            "success": self.success,
            "execution_time_ms": self.execution_time_ms,
            "error_code": self.error_code,
            "timestamp": self.timestamp
        }


@dataclass
class MESScheduleLogEntry:
    """Log entry for MES schedule execution."""
    schedule_id: str
    stage_count: int
    node_count: int
    deterministic: bool
    replay_stable: bool
    execution_id: str
    success: bool
    error_code: Optional[str] = None
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "schedule_id": self.schedule_id,
            "stage_count": self.stage_count,
            "node_count": self.node_count,
            "deterministic": self.deterministic,
            "replay_stable": self.replay_stable,
            "execution_id": self.execution_id,
            "success": self.success,
            "error_code": self.error_code,
            "timestamp": self.timestamp
        }


@dataclass
class MESFailureLogEntry:
    """Log entry for MES failure gate."""
    failure_id: str
    failure_type: str
    severity: str
    error_code: str
    error_message: str
    blocks_execution: bool
    execution_id: str
    stage_name: str
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "failure_id": self.failure_id,
            "failure_type": self.failure_type,
            "severity": self.severity,
            "error_code": self.error_code,
            "error_message": self.error_message,
            "blocks_execution": self.blocks_execution,
            "execution_id": self.execution_id,
            "stage_name": self.stage_name,
            "timestamp": self.timestamp
        }


@dataclass
class MESStageLog:
    """Aggregator for MES stage logs."""
    log_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    entries: List[MESStageLogEntry] = field(default_factory=list)
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def add_entry(self, entry: MESStageLogEntry) -> None:
        """Add log entry."""
        self.entries.append(entry)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "log_id": self.log_id,
            "entry_count": len(self.entries),
            "entries": [e.to_dict() for e in self.entries],
            "timestamp": self.timestamp
        }


@dataclass
class MESScheduleLog:
    """Aggregator for MES schedule logs."""
    log_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    entries: List[MESScheduleLogEntry] = field(default_factory=list)
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def add_entry(self, entry: MESScheduleLogEntry) -> None:
        """Add log entry."""
        self.entries.append(entry)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "log_id": self.log_id,
            "entry_count": len(self.entries),
            "entries": [e.to_dict() for e in self.entries],
            "timestamp": self.timestamp
        }


@dataclass
class MESFailureLog:
    """Aggregator for MES failure logs."""
    log_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    entries: List[MESFailureLogEntry] = field(default_factory=list)
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def add_entry(self, entry: MESFailureLogEntry) -> None:
        """Add log entry."""
        self.entries.append(entry)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "log_id": self.log_id,
            "entry_count": len(self.entries),
            "entries": [e.to_dict() for e in self.entries],
            "timestamp": self.timestamp
        }


class MESRuntime:
    """MES runtime orchestrator with EE-1.0 logging."""
    
    def __init__(self):
        """Initialize runtime."""
        self.execution_id = str(uuid.uuid4())
        self.scheduler: Optional[MESScheduler] = None
        self.failure_handler: Optional[MESFailureHandler] = None
        
        # Log aggregators
        self.stage_log = MESStageLog()
        self.schedule_log = MESScheduleLog()
        self.failure_log = MESFailureLog()
    
    def execute_pipeline_entry_verification(self, config: Dict[str, Any]) -> bool:
        """Execute pipeline entry verification."""
        # Initialize scheduler
        self.scheduler = MESScheduler()
        self.scheduler.initialize_graph()
        self.scheduler.initialize_stages()
        
        # Initialize execution context
        context = ExecutionContext()
        self.scheduler.initialize_context(context)
        
        # Validate ready state
        passed, error = self.scheduler.validate_ready()
        if not passed:
            return False
        
        return True
    
    def execute_pipeline(self, config: Dict[str, Any]) -> bool:
        """Execute full pipeline."""
        if not self.scheduler:
            return False
        
        # Execute pipeline
        success = self.scheduler.execute_pipeline()
        
        # Log stage results
        for stage_name, result in self.scheduler.state.stage_results.items():
            stage = self.scheduler.get_stage(stage_name)
            if stage:
                entry = MESStageLogEntry(
                    execution_id=self.execution_id,
                    stage_name=stage_name,
                    stage_order=stage.metadata.execution_order,
                    subsystem_count=len(stage.subsystems),
                    success=result.success,
                    execution_time_ms=result.execution_time_ms,
                    error_code=result.error_code
                )
                self.stage_log.add_entry(entry)
        
        # Log schedule
        if self.scheduler.schedule_graph:
            entry = MESScheduleLogEntry(
                schedule_id=self.scheduler.schedule_graph.graph_id,
                stage_count=len(set(n.stage for n in self.scheduler.schedule_graph.nodes)),
                node_count=len(self.scheduler.schedule_graph.nodes),
                deterministic=self.scheduler.schedule_graph.deterministic,
                replay_stable=self.scheduler.schedule_graph.replay_stable,
                execution_id=self.execution_id,
                success=success,
                error_code=None if success else "PIPELINE_FAILED"
            )
            self.schedule_log.add_entry(entry)
        
        return success
    
    def classify_failures(self, config: Dict[str, Any], determinism_score: float = 1.0) -> bool:
        """Classify all failures."""
        self.failure_handler = MESFailureHandler()
        self.failure_handler.classify_all_failures(config, determinism_score)
        
        # Log failures
        for failure in self.failure_handler.failure_log.entries:
            entry = MESFailureLogEntry(
                failure_id=failure.failure_id,
                failure_type=failure.failure_type.value,
                severity=failure.severity.value,
                error_code=failure.error_code,
                error_message=failure.error_message,
                blocks_execution=failure.blocks_execution,
                execution_id=self.execution_id,
                stage_name=failure.stage_name
            )
            self.failure_log.add_entry(entry)
        
        return not self.failure_handler.should_stop_pipeline()
    
    def execute_pipeline_exit_verification(self, config: Dict[str, Any]) -> bool:
        """Execute pipeline exit verification."""
        if not self.scheduler:
            return False
        
        # Validate execution completeness
        passed, error = self.scheduler.validate_execution_completeness()
        
        return passed
    
    def get_audit_trail(self) -> Dict[str, Any]:
        """Get complete audit trail."""
        return {
            "execution_id": self.execution_id,
            "stage_log": self.stage_log.to_dict(),
            "schedule_log": self.schedule_log.to_dict(),
            "failure_log": self.failure_log.to_dict(),
            "timestamp": datetime.utcnow().isoformat() + "Z"
        }
    
    def generate_mes_report(self) -> str:
        """Generate MES execution report."""
        report = f"MES Execution Report\n"
        report += f"Execution ID: {self.execution_id}\n"
        report += f"Stages: {len(self.stage_log.entries)}\n"
        report += f"Failures: {len(self.failure_log.entries)}\n"
        
        success_count = sum(1 for e in self.stage_log.entries if e.success)
        report += f"Successful stages: {success_count}/{len(self.stage_log.entries)}\n"
        
        if self.failure_log.entries:
            report += f"Blocking failures: {sum(1 for e in self.failure_log.entries if e.blocks_execution)}\n"
        
        return report
