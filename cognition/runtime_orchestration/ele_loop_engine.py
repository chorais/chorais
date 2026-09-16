"""ELE Loop Engine - Full loop lifecycle management."""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any, Tuple
import uuid
from datetime import datetime
import json

from cognition.runtime_orchestration.ele_loop_model import (
    ELELoop, LoopPhase, CycleState, ExecutionContext, RoutingContext,
    SchedulerState, DeterminismState, FailureState
)
from cognition.runtime_orchestration.ele_loop_state import ELEStateManager
from cognition.runtime_orchestration.ele_drift_detector import ELEDriftDetector


@dataclass
class LoopExecutionResult:
    """Result of loop execution."""
    execution_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    loop_id: str = ""
    total_cycles: int = 0
    completed_cycles: int = 0
    success: bool = False
    stop_reason: str = ""
    final_determinism: float = 0.0
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "execution_id": self.execution_id,
            "loop_id": self.loop_id,
            "total_cycles": self.total_cycles,
            "completed_cycles": self.completed_cycles,
            "success": self.success,
            "stop_reason": self.stop_reason,
            "final_determinism": self.final_determinism,
            "timestamp": self.timestamp,
        }


class ELELoopEngine:
    """Execution Loop Engine - manages continuous cognition loop."""
    
    def __init__(self):
        """Initialize loop engine."""
        self.current_loop: Optional[ELELoop] = None
        self.state_manager: Optional[ELEStateManager] = None
        self.drift_detector = ELEDriftDetector()
        self.execution_history: List[LoopExecutionResult] = []
    
    def initialize_loop(self, max_cycles: int = 1000, mode: str = "normal") -> ELELoop:
        """Initialize new loop."""
        loop = ELELoop(
            max_cycles=max_cycles,
            mode=mode,
            phase=LoopPhase.INITIALIZING,
        )
        
        self.current_loop = loop
        self.state_manager = ELEStateManager(loop)
        self.drift_detector.reset_baselines(loop)
        
        loop.phase = LoopPhase.EXECUTING
        return loop
    
    def execute_cycle(self) -> Tuple[bool, Optional[str]]:
        """Execute single cycle."""
        if not self.current_loop or not self.state_manager:
            return False, "No active loop"
        
        loop = self.current_loop
        
        if loop.cycle_index >= loop.max_cycles:
            return False, "Max cycles reached"
        
        try:
            # Update cycle state
            cycle = CycleState(
                cycle_index=loop.cycle_index,
                determinism_score=loop.determinism_state.cycle_determinism,
            )
            
            self.state_manager.update_cycle_state(cycle)
            
            # Increment cycle
            loop.cycle_index += 1
            
            return True, None
            
        except Exception as e:
            return False, str(e)
    
    def propagate_state(self) -> Tuple[bool, Optional[str]]:
        """Propagate state across cycles."""
        if not self.current_loop or not self.state_manager:
            return False, "No active loop"
        
        try:
            loop = self.current_loop
            
            # Validate state consistency
            passed, error = self.state_manager.validate_state_propagation()
            if not passed:
                return False, error
            
            return True, None
            
        except Exception as e:
            return False, str(e)
    
    def evaluate_drift(self, envelope_hash: str = "") -> Tuple[bool, List[Any]]:
        """Evaluate drift across dimensions."""
        if not self.current_loop:
            return False, []
        
        loop = self.current_loop
        
        try:
            drifts = self.drift_detector.detect_all_drifts(loop, envelope_hash)
            
            # Check if any drift blocks loop
            if self.drift_detector.has_blocking_drifts():
                loop.failure_state.routing_drift = True
                loop.failure_state.scheduling_drift = True
                return False, drifts
            
            return True, drifts
            
        except Exception as e:
            return False, []
    
    def evaluate_failure_gates(self) -> Tuple[bool, Optional[str]]:
        """Evaluate all failure gates."""
        if not self.current_loop:
            return False, "No active loop"
        
        loop = self.current_loop
        failure_state = loop.failure_state
        
        # Check all 7 failure gates
        if failure_state.critical_invariant_broken:
            return False, "Critical invariant broken"
        
        if failure_state.critical_fault_detected:
            return False, "Critical fault detected"
        
        if failure_state.determinism_mismatch:
            return False, "Determinism mismatch"
        
        if failure_state.envelope_violation:
            return False, "Envelope violation"
        
        if failure_state.provider_certification_failed:
            return False, "Provider certification failed"
        
        if failure_state.determinism_below_threshold:
            return False, "Determinism below threshold"
        
        if failure_state.routing_drift or failure_state.scheduling_drift:
            return False, "Routing or scheduling drift detected"
        
        return True, None
    
    def execute_loop(self, max_cycles: int = 1000, mode: str = "normal") -> LoopExecutionResult:
        """Execute complete loop."""
        loop = self.initialize_loop(max_cycles, mode)
        result = LoopExecutionResult(
            loop_id=loop.loop_id,
            total_cycles=max_cycles,
        )
        
        try:
            while loop.cycle_index < loop.max_cycles:
                # Execute cycle
                success, error = self.execute_cycle()
                if not success:
                    result.stop_reason = error or "Cycle execution failed"
                    break
                
                # Propagate state
                success, error = self.propagate_state()
                if not success:
                    result.stop_reason = error or "State propagation failed"
                    break
                
                # Evaluate drift
                success, drifts = self.evaluate_drift()
                if not success:
                    result.stop_reason = "Drift detected"
                    break
                
                # Evaluate failure gates
                success, error = self.evaluate_failure_gates()
                if not success:
                    result.stop_reason = error or "Failure gate triggered"
                    break
            
            result.completed_cycles = loop.cycle_index
            result.final_determinism = loop.determinism_state.loop_determinism
            result.success = (loop.cycle_index >= loop.max_cycles)
            
        except Exception as e:
            result.stop_reason = str(e)
        
        self.execution_history.append(result)
        return result
    
    def finalize_loop(self) -> Tuple[bool, Optional[str]]:
        """Finalize loop execution."""
        if not self.current_loop:
            return False, "No active loop"
        
        try:
            self.current_loop.phase = LoopPhase.COMPLETE
            return True, None
        except Exception as e:
            return False, str(e)
    
    def get_current_loop(self) -> Optional[ELELoop]:
        """Get current loop."""
        return self.current_loop
    
    def get_execution_history(self) -> List[LoopExecutionResult]:
        """Get execution history."""
        return self.execution_history


class ELELoopEngineValidator:
    """Validator for loop engine."""
    
    @staticmethod
    def validate_execution_result(result: LoopExecutionResult) -> Tuple[bool, Optional[str]]:
        """Validate execution result."""
        if result.completed_cycles > result.total_cycles:
            return False, "Completed cycles exceed total cycles"
        if result.final_determinism < 0.0 or result.final_determinism > 1.0:
            return False, f"Invalid final determinism: {result.final_determinism}"
        return True, None
    
    @staticmethod
    def validate_engine_state(engine: ELELoopEngine) -> Tuple[bool, Optional[str]]:
        """Validate engine state."""
        if engine.current_loop and engine.state_manager is None:
            return False, "State manager required when loop is active"
        return True, None
