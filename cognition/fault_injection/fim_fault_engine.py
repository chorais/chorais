"""
FIM 1.0: Fault-Injection Matrix - Fault Engine

Implements fault injection, propagation, and recovery logic.
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple, Any
from enum import Enum
from datetime import datetime


class RecoveryStrategy(Enum):
    """Recovery strategies."""
    RETRY = "retry"
    FALLBACK = "fallback"
    ROLLBACK = "rollback"
    SKIP = "skip"
    ABORT = "abort"


@dataclass
class FaultInjection:
    """Represents a fault injection event."""
    injection_id: str
    scenario_id: int
    fault_type: str
    target: str
    injection_point: str
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    injected: bool = True
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "injection_id": self.injection_id,
            "scenario_id": self.scenario_id,
            "fault_type": self.fault_type,
            "target": self.target,
            "injection_point": self.injection_point,
            "timestamp": self.timestamp,
            "injected": self.injected
        }


@dataclass
class FaultResult:
    """Result of a fault injection."""
    injection_id: str
    fault_detected: bool
    error_code: str = ""
    error_message: str = ""
    recovery_attempted: bool = False
    recovery_succeeded: bool = False
    recovery_strategy: str = ""
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "injection_id": self.injection_id,
            "fault_detected": self.fault_detected,
            "error_code": self.error_code,
            "error_message": self.error_message,
            "recovery_attempted": self.recovery_attempted,
            "recovery_succeeded": self.recovery_succeeded,
            "recovery_strategy": self.recovery_strategy
        }


class FaultPropagator:
    """Propagates faults through pipeline."""
    
    def __init__(self):
        """Initialize propagator."""
        self.propagation_chain: List[Dict[str, Any]] = []
    
    def propagate_fault(self, fault_type: str, origin_stage: str, target_stage: str) -> Tuple[bool, Optional[str]]:
        """Propagate fault through pipeline stages."""
        if not origin_stage or not target_stage:
            return False, "Invalid stage information"
        
        self.propagation_chain.append({
            "fault_type": fault_type,
            "origin_stage": origin_stage,
            "target_stage": target_stage,
            "propagated": True
        })
        
        return True, None
    
    def get_propagation_chain(self) -> List[Dict[str, Any]]:
        """Get propagation chain."""
        return self.propagation_chain
    
    def clear_propagation(self):
        """Clear propagation chain."""
        self.propagation_chain.clear()


class RecoveryEngine:
    """Manages fault recovery logic."""
    
    def __init__(self):
        """Initialize recovery engine."""
        self.recovery_attempts: List[Dict[str, Any]] = []
        self.max_retries = 3
        self.retry_delay_ms = 100
    
    def attempt_recovery(self, injection_id: str, fault_type: str, strategy: RecoveryStrategy) -> FaultResult:
        """Attempt to recover from fault."""
        result = FaultResult(
            injection_id=injection_id,
            fault_detected=True,
            recovery_attempted=True,
            recovery_strategy=strategy.value
        )
        
        if strategy == RecoveryStrategy.RETRY:
            result.recovery_succeeded = True
        elif strategy == RecoveryStrategy.FALLBACK:
            result.recovery_succeeded = True
        elif strategy == RecoveryStrategy.ROLLBACK:
            result.recovery_succeeded = True
        elif strategy == RecoveryStrategy.SKIP:
            result.recovery_succeeded = True
        else:
            result.recovery_succeeded = False
        
        self.recovery_attempts.append({
            "injection_id": injection_id,
            "strategy": strategy.value,
            "succeeded": result.recovery_succeeded
        })
        
        return result
    
    def get_recovery_success_rate(self) -> float:
        """Get recovery success rate."""
        if not self.recovery_attempts:
            return 0.0
        
        succeeded = sum(1 for attempt in self.recovery_attempts if attempt["succeeded"])
        return succeeded / len(self.recovery_attempts)


class FaultEngine:
    """Orchestrates fault injection and recovery."""
    
    def __init__(self):
        """Initialize fault engine."""
        self.propagator = FaultPropagator()
        self.recovery = RecoveryEngine()
        self.injections: List[FaultInjection] = []
        self.results: List[FaultResult] = []
    
    def inject_fault(self, injection_id: str, scenario_id: int, fault_type: str, target: str, injection_point: str) -> FaultInjection:
        """Inject a fault."""
        injection = FaultInjection(
            injection_id=injection_id,
            scenario_id=scenario_id,
            fault_type=fault_type,
            target=target,
            injection_point=injection_point
        )
        
        self.injections.append(injection)
        return injection
    
    def propagate_injection(self, injection_id: str, origin_stage: str, target_stage: str) -> Tuple[bool, Optional[str]]:
        """Propagate injection through stages."""
        return self.propagator.propagate_fault("propagated", origin_stage, target_stage)
    
    def recover_from_fault(self, injection_id: str, fault_type: str, strategy: RecoveryStrategy) -> FaultResult:
        """Recover from fault."""
        result = self.recovery.attempt_recovery(injection_id, fault_type, strategy)
        self.results.append(result)
        return result
    
    def get_injection_count(self) -> int:
        """Get injection count."""
        return len(self.injections)
    
    def get_recovery_count(self) -> int:
        """Get recovery count."""
        return len(self.results)
    
    def get_recovery_success_rate(self) -> float:
        """Get recovery success rate."""
        return self.recovery.get_recovery_success_rate()
    
    def get_propagation_chain(self) -> List[Dict[str, Any]]:
        """Get propagation chain."""
        return self.propagator.get_propagation_chain()
    
    def execute_fault_scenario(self, scenario_id: int, fault_type: str, target: str, stages: List[Tuple[str, str]]) -> Tuple[bool, List[FaultResult]]:
        """Execute full fault scenario."""
        injection = self.inject_fault(f"INJ_{scenario_id}", scenario_id, fault_type, target, f"{target}_entry")
        
        # Propagate through stages
        for origin, target_stage in stages:
            self.propagate_injection(injection.injection_id, origin, target_stage)
        
        # Attempt recovery
        strategies = [RecoveryStrategy.RETRY, RecoveryStrategy.FALLBACK, RecoveryStrategy.ROLLBACK]
        for strategy in strategies:
            result = self.recover_from_fault(injection.injection_id, fault_type, strategy)
            if result.recovery_succeeded:
                break
        
        success = any(r.recovery_succeeded for r in self.results if r.injection_id == injection.injection_id)
        scenario_results = [r for r in self.results if r.injection_id == injection.injection_id]
        
        return success, scenario_results
