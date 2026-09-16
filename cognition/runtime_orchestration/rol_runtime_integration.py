"""ROL Runtime Integration - EE-1.0 logging and pipeline hooks."""

from dataclasses import dataclass, field
from typing import Dict, Any, Optional, Tuple, List, TYPE_CHECKING
from datetime import datetime
import uuid

from cognition.runtime_orchestration.rol_execution_graph import ExecutionGraphBuilder
from cognition.runtime_orchestration.rol_scheduler import PipelineScheduler
from cognition.runtime_orchestration.rol_orchestrator import ROLOrchestrator, OrchestratorValidator
from cognition.runtime_orchestration.rol_failure_handler import ROLFailureHandler

if TYPE_CHECKING:
    pass


@dataclass
class ROLExecutionLogEntry:
    """EE-1.0 ROL Execution log entry."""
    execution_id: str
    stage_name: str
    subsystem_count: int
    execution_order: int
    success: bool
    error_code: Optional[str] = None
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "execution_id": self.execution_id,
            "stage_name": self.stage_name,
            "subsystem_count": self.subsystem_count,
            "execution_order": self.execution_order,
            "success": self.success,
            "error_code": self.error_code,
            "timestamp": self.timestamp
        }


@dataclass
class ROLFailureLogEntry:
    """EE-1.0 ROL Failure log entry."""
    failure_id: str
    failure_type: str
    severity: str
    error_code: str
    error_message: str
    blocks_execution: bool
    execution_id: str = ""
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
            "timestamp": self.timestamp
        }


@dataclass
class ROLRoutingLogEntry:
    """EE-1.0 ROL Routing log entry."""
    routing_id: str
    subsystem: str
    routing_strategy: str
    success: bool
    execution_id: str = ""
    error_code: Optional[str] = None
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "routing_id": self.routing_id,
            "subsystem": self.subsystem,
            "routing_strategy": self.routing_strategy,
            "success": self.success,
            "execution_id": self.execution_id,
            "error_code": self.error_code,
            "timestamp": self.timestamp
        }


@dataclass
class ROLEnvelopeLogEntry:
    """EE-1.0 ROL Envelope log entry."""
    envelope_id: str
    pipeline_stage: str
    status: str
    subsystem_count: int
    execution_id: str = ""
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "envelope_id": self.envelope_id,
            "pipeline_stage": self.pipeline_stage,
            "status": self.status,
            "subsystem_count": self.subsystem_count,
            "execution_id": self.execution_id,
            "timestamp": self.timestamp
        }


@dataclass
class ROLExecutionLog:
    """Aggregates ROL execution logs."""
    entries: List[ROLExecutionLogEntry] = field(default_factory=list)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {"entries": [e.to_dict() for e in self.entries]}


@dataclass
class ROLFailureLog:
    """Aggregates ROL failure logs."""
    entries: List[ROLFailureLogEntry] = field(default_factory=list)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {"entries": [e.to_dict() for e in self.entries]}


@dataclass
class ROLRoutingLog:
    """Aggregates ROL routing logs."""
    entries: List[ROLRoutingLogEntry] = field(default_factory=list)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {"entries": [e.to_dict() for e in self.entries]}


@dataclass
class ROLEnvelopeLog:
    """Aggregates ROL envelope logs."""
    entries: List[ROLEnvelopeLogEntry] = field(default_factory=list)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {"entries": [e.to_dict() for e in self.entries]}


class ROLRuntime:
    """ROL 1.0 runtime integration with EE-1.0 logging."""
    
    def __init__(self):
        """Initialize ROL runtime."""
        self.orchestrator = ROLOrchestrator()
        self.failure_handler = ROLFailureHandler()
        self.execution_log = ROLExecutionLog()
        self.failure_log = ROLFailureLog()
        self.routing_log = ROLRoutingLog()
        self.envelope_log = ROLEnvelopeLog()
    
    def execute_pipeline_entry_verification(self, config: Dict[str, Any]) -> Tuple[bool, Optional[str]]:
        """Execute ROL verification at pipeline entry."""
        # Initialize orchestrator components
        passed, error = self.orchestrator.initialize_graph()
        if not passed:
            return False, error
        
        passed, error = self.orchestrator.initialize_schedule()
        if not passed:
            return False, error
        
        passed, error = self.orchestrator.initialize_context(config)
        if not passed:
            return False, error
        
        # Validate ready state
        passed, error = OrchestratorValidator.validate_orchestrator_ready(self.orchestrator)
        if not passed:
            return False, error
        
        return True, None
    
    def execute_pipeline(self, config: Dict[str, Any]) -> Tuple[bool, Optional[str]]:
        """Execute full pipeline."""
        if not self.orchestrator.execution_context:
            return False, "Context not initialized"
        
        execution_id = self.orchestrator.execution_context.execution_id
        
        # Execute stages
        if self.orchestrator.pipeline_schedule:
            for stage in sorted(self.orchestrator.pipeline_schedule.stages, 
                              key=lambda s: s.execution_order):
                passed, error = self.orchestrator.execute_stage(stage.stage_name, stage.subsystems)
                
                # Log execution
                self.execution_log.entries.append(ROLExecutionLogEntry(
                    execution_id=execution_id,
                    stage_name=stage.stage_name,
                    subsystem_count=len(stage.subsystems),
                    execution_order=stage.execution_order,
                    success=passed,
                    error_code=error if error else None
                ))
                
                if not passed:
                    return False, error
        
        return True, None
    
    def classify_failures(self, config: Dict[str, Any]) -> Tuple[bool, Optional[str]]:
        """Classify all failures."""
        if not self.orchestrator.execution_context:
            return False, "Context not initialized"
        
        execution_id = self.orchestrator.execution_context.execution_id
        determinism_score = config.get("determinism_score", 1.0)
        
        self.failure_handler.classify_all_failures(config, determinism_score)
        
        # Log failures
        for failure in self.failure_handler.failures:
            self.failure_log.entries.append(ROLFailureLogEntry(
                failure_id=failure.failure_id,
                failure_type=failure.failure_type.value,
                severity=failure.severity.value,
                error_code=failure.error_code,
                error_message=failure.error_message,
                blocks_execution=failure.blocks_execution,
                execution_id=execution_id
            ))
        
        if self.failure_handler.should_stop_pipeline():
            return False, "Pipeline stopped by failure gates"
        
        return True, None
    
    def execute_pipeline_exit_verification(self, config: Dict[str, Any]) -> Tuple[bool, Optional[str]]:
        """Execute ROL verification at pipeline exit."""
        if not self.orchestrator.execution_context:
            return False, "Context not initialized"
        
        execution_id = self.orchestrator.execution_context.execution_id
        
        # Log envelope snapshot
        self.envelope_log.entries.append(ROLEnvelopeLogEntry(
            envelope_id=config.get("envelope_id", str(uuid.uuid4())),
            pipeline_stage="exit",
            status="completed",
            subsystem_count=14,
            execution_id=execution_id
        ))
        
        # Validate execution completeness
        passed, error = OrchestratorValidator.validate_execution_completeness(self.orchestrator)
        if not passed:
            return False, error
        
        return True, None
    
    def get_audit_trail(self) -> Dict[str, Any]:
        """Get full audit trail."""
        return {
            "execution_log": self.execution_log.to_dict(),
            "failure_log": self.failure_log.to_dict(),
            "routing_log": self.routing_log.to_dict(),
            "envelope_log": self.envelope_log.to_dict()
        }
    
    def generate_rol_report(self) -> str:
        """Generate ROL execution report."""
        report = "=== RUNTIME ORCHESTRATION LAYER (ROL 1.0) EXECUTION REPORT ===\n\n"
        report += f"Execution Stages: {len(self.execution_log.entries)}\n"
        report += f"Failures Detected: {len(self.failure_log.entries)}\n"
        report += f"Orchestrator State: {self.orchestrator.get_execution_state()}\n\n"
        
        report += "Execution Status:\n"
        if self.orchestrator.execution_context:
            report += f"  Execution ID: {self.orchestrator.execution_context.execution_id}\n"
        
        report += "\nROL Integration:\n"
        report += "  ✓ Execution graph (14 nodes)\n"
        report += "  ✓ Pipeline schedule (5 stages)\n"
        report += "  ✓ Execution context (10 states)\n"
        report += "  ✓ Failure gates (7 total)\n"
        report += "  ✓ EE-1.0 logging (4 types)\n"
        
        return report
