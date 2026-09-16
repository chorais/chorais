"""DRE Runtime Integration - EE-1.0 logging and ROL/MES integration."""

from dataclasses import dataclass, field
from typing import Dict, Any, List, Optional
import uuid
from datetime import datetime

from cognition.runtime_orchestration.dre_router import DRERouter, RoutingTrace
from cognition.runtime_orchestration.dre_failure_handler import DREFailureHandler, DREFailure
from cognition.runtime_orchestration.dre_routing_context import DRERoutingContext


@dataclass
class DRERoutingLogEntry:
    """Log entry for DRE routing decision."""
    execution_id: str
    routing_id: str
    source_subsystem: str
    target_subsystem: str
    routing_dimension: str
    confidence: float
    success: bool
    error_code: Optional[str] = None
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "execution_id": self.execution_id,
            "routing_id": self.routing_id,
            "source_subsystem": self.source_subsystem,
            "target_subsystem": self.target_subsystem,
            "routing_dimension": self.routing_dimension,
            "confidence": self.confidence,
            "success": self.success,
            "error_code": self.error_code,
            "timestamp": self.timestamp
        }


@dataclass
class DREFailureLogEntry:
    """Log entry for DRE failure gate."""
    failure_id: str
    failure_type: str
    severity: str
    error_code: str
    error_message: str
    blocks_routing: bool
    execution_id: str
    routing_dimension: str
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "failure_id": self.failure_id,
            "failure_type": self.failure_type,
            "severity": self.severity,
            "error_code": self.error_code,
            "error_message": self.error_message,
            "blocks_routing": self.blocks_routing,
            "execution_id": self.execution_id,
            "routing_dimension": self.routing_dimension,
            "timestamp": self.timestamp
        }


@dataclass
class DREDecisionLogEntry:
    """Log entry for DRE routing decision context."""
    decision_id: str
    routing_id: str
    execution_id: str
    persona_state: str
    safety_state: str
    memory_state: str
    tool_state: str
    provider_state: str
    invariant_state: str
    fault_state: str
    stress_state: str
    replay_state: str
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "decision_id": self.decision_id,
            "routing_id": self.routing_id,
            "execution_id": self.execution_id,
            "persona_state": self.persona_state,
            "safety_state": self.safety_state,
            "memory_state": self.memory_state,
            "tool_state": self.tool_state,
            "provider_state": self.provider_state,
            "invariant_state": self.invariant_state,
            "fault_state": self.fault_state,
            "stress_state": self.stress_state,
            "replay_state": self.replay_state,
            "timestamp": self.timestamp
        }


@dataclass
class DRERoutingLog:
    """Aggregator for DRE routing logs."""
    log_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    entries: List[DRERoutingLogEntry] = field(default_factory=list)
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def add_entry(self, entry: DRERoutingLogEntry) -> None:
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
class DREFailureLog:
    """Aggregator for DRE failure logs."""
    log_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    entries: List[DREFailureLogEntry] = field(default_factory=list)
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def add_entry(self, entry: DREFailureLogEntry) -> None:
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
class DREDecisionLog:
    """Aggregator for DRE decision context logs."""
    log_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    entries: List[DREDecisionLogEntry] = field(default_factory=list)
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def add_entry(self, entry: DREDecisionLogEntry) -> None:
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


class DRERuntime:
    """DRE runtime orchestrator with EE-1.0 logging."""
    
    def __init__(self):
        """Initialize runtime."""
        self.execution_id = str(uuid.uuid4())
        self.router: Optional[DRERouter] = None
        self.failure_handler: Optional[DREFailureHandler] = None
        
        # Log aggregators
        self.routing_log = DRERoutingLog()
        self.failure_log = DREFailureLog()
        self.decision_log = DREDecisionLog()
        self.routing_traces: List[RoutingTrace] = []
    
    def initialize_router(self) -> bool:
        """Initialize router."""
        self.router = DRERouter()
        self.router.initialize_graph()
        self.router.initialize_rules()
        
        return True
    
    def execute_routing_entry_verification(self) -> bool:
        """Execute routing entry verification."""
        if not self.router:
            return False
        
        return True
    
    def execute_routing(self, context: DRERoutingContext, source_subsystem: str = "") -> bool:
        """Execute routing decision."""
        if not self.router:
            return False
        
        # Route
        target, trace = self.router.route(context, source_subsystem)
        
        # Log routing
        if target:
            entry = DRERoutingLogEntry(
                execution_id=self.execution_id,
                routing_id=context.routing_id,
                source_subsystem=source_subsystem or "entry",
                target_subsystem=target,
                routing_dimension="multi-dimensional",
                confidence=1.0,
                success=True
            )
            self.routing_log.add_entry(entry)
        
        # Log trace
        self.routing_traces.append(trace)
        
        # Log decision context
        decision_entry = DREDecisionLogEntry(
            decision_id=str(uuid.uuid4()),
            routing_id=context.routing_id,
            execution_id=self.execution_id,
            persona_state=str(context.persona_state.lifecycle_stage),
            safety_state=context.safety_state.safety_level,
            memory_state=context.memory_state.retention_policy,
            tool_state=str(len(context.tool_state.available_tools)),
            provider_state=context.provider_state.provider_status,
            invariant_state=str(context.invariant_state.invariants_verified),
            fault_state=str(context.fault_state.fault_count),
            stress_state=f"{context.stress_state.stress_level:.2f}",
            replay_state=str(context.replay_state.replay_mode)
        )
        self.decision_log.add_entry(decision_entry)
        
        return target is not None
    
    def classify_failures(self, config: Dict[str, Any], determinism_score: float = 1.0, dimension: str = "") -> bool:
        """Classify routing failures."""
        self.failure_handler = DREFailureHandler()
        self.failure_handler.classify_all_failures(config, determinism_score, dimension)
        
        # Log failures
        for failure in self.failure_handler.failure_log.entries:
            entry = DREFailureLogEntry(
                failure_id=failure.failure_id,
                failure_type=failure.failure_type.value,
                severity=failure.severity.value,
                error_code=failure.error_code,
                error_message=failure.error_message,
                blocks_routing=failure.blocks_routing,
                execution_id=self.execution_id,
                routing_dimension=failure.routing_dimension
            )
            self.failure_log.add_entry(entry)
        
        return not self.failure_handler.should_stop_routing()
    
    def execute_routing_exit_verification(self) -> bool:
        """Execute routing exit verification."""
        if not self.router:
            return False
        
        # Verify routing completed
        if len(self.routing_traces) == 0:
            return False
        
        return True
    
    def get_audit_trail(self) -> Dict[str, Any]:
        """Get complete audit trail."""
        return {
            "execution_id": self.execution_id,
            "routing_log": self.routing_log.to_dict(),
            "failure_log": self.failure_log.to_dict(),
            "decision_log": self.decision_log.to_dict(),
            "routing_trace_count": len(self.routing_traces),
            "timestamp": datetime.utcnow().isoformat() + "Z"
        }
    
    def generate_dre_report(self) -> str:
        """Generate DRE execution report."""
        report = f"DRE Execution Report\n"
        report += f"Execution ID: {self.execution_id}\n"
        report += f"Routing decisions: {len(self.routing_log.entries)}\n"
        report += f"Failures: {len(self.failure_log.entries)}\n"
        report += f"Routing traces: {len(self.routing_traces)}\n"
        
        success_count = sum(1 for e in self.routing_log.entries if e.success)
        report += f"Successful routings: {success_count}/{len(self.routing_log.entries)}\n"
        
        if self.failure_log.entries:
            blocking = sum(1 for e in self.failure_log.entries if e.blocks_routing)
            report += f"Blocking failures: {blocking}\n"
        
        return report
