"""
PWI 1.0: Pipeline-Wide Invariants - Pipeline Invariant Engine

Implements the core pipeline invariant checking engine.
"""

from dataclasses import dataclass, field
from typing import Dict, List, Any, Optional, Tuple, Callable
from enum import Enum
from cognition.pipeline_invariants.pipeline_invariant_graph import (
    PipelineInvariantGraph, PipelineInvariantOrdering
)


class InvariantPhase(Enum):
    """Invariant execution phase."""
    PRE_EXECUTION = "pre_execution"
    POST_EXECUTION = "post_execution"


class InvariantSeverity(Enum):
    """Severity levels for invariant violations."""
    CRITICAL = "critical"
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"


@dataclass
class InvariantResult:
    """Result of an invariant check."""
    stage_id: str
    invariant_name: str
    passed: bool
    error_code: Optional[str] = None
    error_message: Optional[str] = None
    severity: InvariantSeverity = InvariantSeverity.MEDIUM
    context: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "stage_id": self.stage_id,
            "invariant_name": self.invariant_name,
            "passed": self.passed,
            "error_code": self.error_code,
            "error_message": self.error_message,
            "severity": self.severity.value,
            "context": self.context
        }


@dataclass
class PipelineInvariantCheckResult:
    """Result of pipeline-wide invariant checking."""
    phase: InvariantPhase
    results: List[InvariantResult] = field(default_factory=list)
    all_passed: bool = True
    failure_count: int = 0
    warning_count: int = 0
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "phase": self.phase.value,
            "results": [r.to_dict() for r in self.results],
            "all_passed": self.all_passed,
            "failure_count": self.failure_count,
            "warning_count": self.warning_count
        }


class PipelineInvariantChecker:
    """Base class for pipeline invariant checkers."""
    
    def __init__(self, stage_id: str):
        """Initialize with stage ID."""
        self.stage_id = stage_id
    
    def check_pre_execution(self, context: Dict[str, Any]) -> InvariantResult:
        """Run pre-execution invariant check."""
        raise NotImplementedError
    
    def check_post_execution(self, context: Dict[str, Any]) -> InvariantResult:
        """Run post-execution invariant check."""
        raise NotImplementedError


class DefaultPipelineInvariantChecker(PipelineInvariantChecker):
    """Default invariant checker for all stages."""
    
    def check_pre_execution(self, context: Dict[str, Any]) -> InvariantResult:
        """Default pre-execution check."""
        return InvariantResult(
            stage_id=self.stage_id,
            invariant_name=f"default_pre_{self.stage_id}",
            passed=True,
            severity=InvariantSeverity.LOW
        )
    
    def check_post_execution(self, context: Dict[str, Any]) -> InvariantResult:
        """Default post-execution check."""
        return InvariantResult(
            stage_id=self.stage_id,
            invariant_name=f"default_post_{self.stage_id}",
            passed=True,
            severity=InvariantSeverity.LOW
        )


class PipelineInvariantEngine:
    """Orchestrates pipeline-wide invariant checking."""
    
    def __init__(self):
        """Initialize the pipeline invariant engine."""
        self.graph = PipelineInvariantGraph()
        self.ordering = PipelineInvariantOrdering(self.graph)
        self.checkers: Dict[str, PipelineInvariantChecker] = {}
        
        # Initialize default checkers
        for stage_id in self.graph.get_all_stages():
            self.checkers[stage_id] = DefaultPipelineInvariantChecker(stage_id)
    
    def register_checker(self, stage_id: str, checker: PipelineInvariantChecker) -> Tuple[bool, Optional[str]]:
        """
        Register a custom invariant checker for a stage.
        Returns (success, error_message).
        """
        if stage_id not in self.graph.stages:
            return False, f"Stage {stage_id} does not exist in pipeline graph"
        
        self.checkers[stage_id] = checker
        return True, None
    
    def check_pre_execution(self, context: Dict[str, Any]) -> PipelineInvariantCheckResult:
        """
        Run all pre-execution invariants in topological order.
        """
        result = PipelineInvariantCheckResult(phase=InvariantPhase.PRE_EXECUTION)
        
        for stage_id in self.ordering.get_pre_execution_order():
            checker = self.checkers.get(stage_id)
            if checker is None:
                continue
            
            invariant_result = checker.check_pre_execution(context)
            result.results.append(invariant_result)
            
            if not invariant_result.passed:
                result.all_passed = False
                if invariant_result.severity in [InvariantSeverity.CRITICAL, InvariantSeverity.HIGH]:
                    result.failure_count += 1
                else:
                    result.warning_count += 1
        
        return result
    
    def check_post_execution(self, context: Dict[str, Any]) -> PipelineInvariantCheckResult:
        """
        Run all post-execution invariants in reverse topological order.
        """
        result = PipelineInvariantCheckResult(phase=InvariantPhase.POST_EXECUTION)
        
        for stage_id in self.ordering.get_post_execution_order():
            checker = self.checkers.get(stage_id)
            if checker is None:
                continue
            
            invariant_result = checker.check_post_execution(context)
            result.results.append(invariant_result)
            
            if not invariant_result.passed:
                result.all_passed = False
                if invariant_result.severity in [InvariantSeverity.CRITICAL, InvariantSeverity.HIGH]:
                    result.failure_count += 1
                else:
                    result.warning_count += 1
        
        return result
    
    def check_full_pipeline(self, context: Dict[str, Any]) -> Tuple[PipelineInvariantCheckResult, PipelineInvariantCheckResult]:
        """
        Run both pre and post execution invariants.
        Returns (pre_result, post_result).
        """
        pre_result = self.check_pre_execution(context)
        post_result = self.check_post_execution(context)
        return pre_result, post_result
    
    def get_pipeline_graph(self) -> PipelineInvariantGraph:
        """Get the pipeline invariant graph."""
        return self.graph
    
    def get_ordering(self) -> PipelineInvariantOrdering:
        """Get the pipeline invariant ordering."""
        return self.ordering
    
    def is_deterministic(self) -> bool:
        """Check if pipeline invariant ordering is deterministic."""
        return self.ordering.is_deterministic()


class SeverityEscalator:
    """Escalates invariant violation severity based on context."""
    
    @staticmethod
    def escalate_severity(result: InvariantResult, context: Dict[str, Any]) -> InvariantSeverity:
        """
        Escalate severity based on context.
        Rules:
        - If stage is in critical path (CIC, CEC, CTC-R): escalate to HIGH minimum
        - If multiple failures in same stage: escalate by one level
        - If violation involves frozen contracts: escalate to CRITICAL
        """
        current = result.severity
        
        # Critical path stages
        critical_path = ["CIC", "CEC", "CTC-R"]
        if result.stage_id in critical_path and current == InvariantSeverity.LOW:
            current = InvariantSeverity.MEDIUM
        
        # Frozen contract violations
        if context.get("involves_frozen_contract", False):
            current = InvariantSeverity.CRITICAL
        
        # Multiple failures
        if context.get("failure_count", 0) > 1:
            if current == InvariantSeverity.LOW:
                current = InvariantSeverity.MEDIUM
            elif current == InvariantSeverity.MEDIUM:
                current = InvariantSeverity.HIGH
        
        return current


class PipelineInvariantAggregator:
    """Aggregates pipeline invariant results."""
    
    @staticmethod
    def aggregate_results(pre_result: PipelineInvariantCheckResult, post_result: PipelineInvariantCheckResult) -> Dict[str, Any]:
        """
        Aggregate pre and post execution results.
        """
        all_results = pre_result.results + post_result.results
        
        failures = [r for r in all_results if not r.passed]
        critical_failures = [r for r in failures if r.severity == InvariantSeverity.CRITICAL]
        high_failures = [r for r in failures if r.severity == InvariantSeverity.HIGH]
        
        return {
            "total_checks": len(all_results),
            "passed": len(all_results) - len(failures),
            "failed": len(failures),
            "critical_failures": len(critical_failures),
            "high_failures": len(high_failures),
            "all_passed": len(failures) == 0,
            "failure_summary": [r.to_dict() for r in failures]
        }
    
    @staticmethod
    def get_most_severe_failure(results: List[InvariantResult]) -> Optional[InvariantResult]:
        """Get the most severe failure."""
        failures = [r for r in results if not r.passed]
        if not failures:
            return None
        
        severity_order = {
            InvariantSeverity.CRITICAL: 4,
            InvariantSeverity.HIGH: 3,
            InvariantSeverity.MEDIUM: 2,
            InvariantSeverity.LOW: 1
        }
        
        return max(failures, key=lambda r: severity_order.get(r.severity, 0))
