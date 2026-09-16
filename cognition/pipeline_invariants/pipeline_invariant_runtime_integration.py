"""
PWI 1.0: Pipeline-Wide Invariants - Runtime Integration

Integrates PWI 1.0 into the runtime with EE-1.0 extensions.
"""

from dataclasses import dataclass, field
from typing import Dict, List, Any, Tuple, Optional
from datetime import datetime
from cognition.pipeline_invariants.pipeline_invariant_graph import PipelineInvariantGraph
from cognition.pipeline_invariants.pipeline_invariant_engine import (
    PipelineInvariantEngine, PipelineInvariantCheckResult, InvariantPhase
)
from cognition.pipeline_invariants.pipeline_violation_envelope import (
    PipelineViolationEnvelope, PipelineViolationEnvelopeList, ViolationSeverity, 
    PipelineViolationAnalyzer
)


@dataclass
class PipelineInvariantLogEntry:
    """EE-1.0 extension: pipeline invariant log entry."""
    stage_id: str
    invariant_name: str
    phase: str  # 'pre_execution', 'post_execution'
    passed: bool
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "stage_id": self.stage_id,
            "invariant_name": self.invariant_name,
            "phase": self.phase,
            "passed": self.passed,
            "timestamp": self.timestamp
        }


@dataclass
class PipelineViolationLogEntry:
    """EE-1.0 extension: pipeline violation log entry."""
    violation_id: str
    stage_id: str
    invariant_name: str
    severity: str  # 'critical', 'high', 'medium', 'low'
    error_code: str
    error_message: str
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "violation_id": self.violation_id,
            "stage_id": self.stage_id,
            "invariant_name": self.invariant_name,
            "severity": self.severity,
            "error_code": self.error_code,
            "error_message": self.error_message,
            "timestamp": self.timestamp
        }


@dataclass
class PipelineInvariantGraphLogEntry:
    """EE-1.0 extension: pipeline invariant graph log entry."""
    stage_count: int
    topological_order: List[str]
    is_acyclic: bool
    is_deterministic: bool
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "stage_count": self.stage_count,
            "topological_order": self.topological_order,
            "is_acyclic": self.is_acyclic,
            "is_deterministic": self.is_deterministic,
            "timestamp": self.timestamp
        }


@dataclass
class PipelineInvariantLog:
    """EE-1.0 extension: pipeline invariant log."""
    entries: List[PipelineInvariantLogEntry] = field(default_factory=list)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "entries": [e.to_dict() for e in self.entries]
        }


@dataclass
class PipelineViolationLog:
    """EE-1.0 extension: pipeline violation log."""
    entries: List[PipelineViolationLogEntry] = field(default_factory=list)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "entries": [e.to_dict() for e in self.entries]
        }


@dataclass
class PipelineInvariantGraphLog:
    """EE-1.0 extension: pipeline invariant graph log."""
    entries: List[PipelineInvariantGraphLogEntry] = field(default_factory=list)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "entries": [e.to_dict() for e in self.entries]
        }


class PipelineInvariantExecutor:
    """Orchestrates pipeline-wide invariant checking with EE-1.0 integration."""
    
    def __init__(self):
        """Initialize the executor."""
        self.engine = PipelineInvariantEngine()
        self.invariant_log = PipelineInvariantLog()
        self.violation_log = PipelineViolationLog()
        self.graph_log = PipelineInvariantGraphLog()
        self.violations = PipelineViolationEnvelopeList()
    
    def check_pipeline_invariants(self, context: Dict[str, Any]) -> Tuple[bool, Optional[PipelineViolationEnvelopeList]]:
        """
        Check all pipeline invariants.
        Returns (all_passed, violations).
        """
        # Get pre and post execution results
        pre_result, post_result = self.engine.check_full_pipeline(context)
        
        # Log invariant checks
        self._log_results(pre_result)
        self._log_results(post_result)
        
        # Log graph info on first check
        if len(self.graph_log.entries) == 0:
            self._log_graph_info()
        
        # Check for violations
        all_passed = pre_result.all_passed and post_result.all_passed
        
        # Create violation envelopes for failures
        if not all_passed:
            self._process_failures(pre_result)
            self._process_failures(post_result)
        
        return all_passed, self.violations if not all_passed else None
    
    def _log_results(self, result: PipelineInvariantCheckResult):
        """Log invariant check results."""
        for invariant_result in result.results:
            entry = PipelineInvariantLogEntry(
                stage_id=invariant_result.stage_id,
                invariant_name=invariant_result.invariant_name,
                phase=result.phase.value,
                passed=invariant_result.passed
            )
            self.invariant_log.entries.append(entry)
    
    def _log_graph_info(self):
        """Log pipeline graph information."""
        graph = self.engine.get_pipeline_graph()
        ordering = self.engine.get_ordering()
        
        entry = PipelineInvariantGraphLogEntry(
            stage_count=graph.stage_count(),
            topological_order=ordering.get_pre_execution_order(),
            is_acyclic=graph.is_acyclic(),
            is_deterministic=ordering.is_deterministic()
        )
        self.graph_log.entries.append(entry)
    
    def _process_failures(self, result: PipelineInvariantCheckResult):
        """Process invariant failures and create violation envelopes."""
        for invariant_result in result.results:
            if not invariant_result.passed:
                # Create violation envelope
                violation = PipelineViolationEnvelope(
                    pipeline_stage=invariant_result.stage_id,
                    invariant_name=invariant_result.invariant_name,
                    severity=ViolationSeverity(invariant_result.severity.value),
                    error_code=invariant_result.error_code or "UNKNOWN",
                    error_message=invariant_result.error_message or "Invariant violated",
                    context=invariant_result.context
                )
                self.violations.add_violation(violation)
                
                # Log violation
                log_entry = PipelineViolationLogEntry(
                    violation_id=violation.violation_id,
                    stage_id=invariant_result.stage_id,
                    invariant_name=invariant_result.invariant_name,
                    severity=violation.severity.value,
                    error_code=violation.error_code,
                    error_message=violation.error_message
                )
                self.violation_log.entries.append(log_entry)
    
    def get_invariant_log(self) -> List[Dict[str, Any]]:
        """Get invariant log entries."""
        return [e.to_dict() for e in self.invariant_log.entries]
    
    def get_violation_log(self) -> List[Dict[str, Any]]:
        """Get violation log entries."""
        return [e.to_dict() for e in self.violation_log.entries]
    
    def get_graph_log(self) -> List[Dict[str, Any]]:
        """Get graph log entries."""
        return [e.to_dict() for e in self.graph_log.entries]
    
    def get_audit_trail(self) -> Dict[str, Any]:
        """Get complete audit trail."""
        return {
            "invariant_log": self.get_invariant_log(),
            "violation_log": self.get_violation_log(),
            "graph_log": self.get_graph_log(),
            "violations": self.violations.to_dict() if self.violations.violation_count() > 0 else None
        }
    
    def get_violations(self) -> PipelineViolationEnvelopeList:
        """Get all recorded violations."""
        return self.violations
    
    def has_critical_violations(self) -> bool:
        """Check if there are critical violations."""
        return self.violations.has_critical_violations()
    
    def has_blocking_violations(self) -> bool:
        """Check if there are blocking violations."""
        blocking = PipelineViolationAnalyzer.get_blocking_violations(self.violations)
        return len(blocking) > 0
    
    def get_blocking_violations(self) -> List[PipelineViolationEnvelope]:
        """Get violations that block pipeline execution."""
        return PipelineViolationAnalyzer.get_blocking_violations(self.violations)


class ReplayStablePipelineInvariantExecutor(PipelineInvariantExecutor):
    """
    Specialized executor for replay-stable invariant evaluation.
    Ensures identical results across multiple evaluations.
    """
    
    def __init__(self):
        """Initialize replay-stable executor."""
        super().__init__()
        self.replay_count = 0
        self.first_execution_graph_order = None
        self.first_execution_violations = None
    
    def check_replay_stable(self, context: Dict[str, Any]) -> Tuple[bool, Optional[str]]:
        """
        Check if pipeline invariants are replay-stable.
        Returns (is_replay_stable, error_message).
        """
        self.replay_count += 1
        
        # First execution
        if self.replay_count == 1:
            self.first_execution_graph_order = self.engine.get_ordering().get_pre_execution_order()
            all_passed, violations = self.check_pipeline_invariants(context)
            self.first_execution_violations = violations
            return True, None
        
        # Subsequent executions - verify determinism
        current_order = self.engine.get_ordering().get_pre_execution_order()
        if current_order != self.first_execution_graph_order:
            return False, "Pipeline ordering not deterministic"
        
        all_passed, violations = self.check_pipeline_invariants(context)
        
        # Check if violations are identical
        if (self.first_execution_violations is None) != (violations is None):
            return False, "Violation presence not stable across replays"
        
        if violations is not None and self.first_execution_violations is not None:
            if (violations.violation_count() != self.first_execution_violations.violation_count()):
                return False, "Violation count not stable across replays"
        
        return True, None
    
    def get_replay_statistics(self) -> Dict[str, Any]:
        """Get replay statistics."""
        return {
            "replay_count": self.replay_count,
            "first_execution_order": self.first_execution_graph_order,
            "is_deterministic": self.replay_count > 1
        }
