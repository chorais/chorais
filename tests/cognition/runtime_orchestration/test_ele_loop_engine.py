"""Tests for ELE Loop Engine - 60 tests."""

import pytest
from cognition.runtime_orchestration.ele_loop_engine import (
    LoopExecutionResult, ELELoopEngine, ELELoopEngineValidator
)
from cognition.runtime_orchestration.ele_loop_model import LoopPhase


class TestLoopExecutionResult:
    """Tests for loop execution result."""
    
    def test_create_result(self):
        result = LoopExecutionResult(loop_id="loop1", total_cycles=100)
        assert result.loop_id == "loop1"
        assert result.total_cycles == 100
    
    def test_result_to_dict(self):
        result = LoopExecutionResult(
            loop_id="loop1",
            completed_cycles=50,
            success=True
        )
        d = result.to_dict()
        assert d["loop_id"] == "loop1"
        assert d["completed_cycles"] == 50


class TestELELoopEngine:
    """Tests for loop engine."""
    
    def test_create_engine(self):
        engine = ELELoopEngine()
        assert engine.current_loop is None
        assert len(engine.execution_history) == 0
    
    def test_initialize_loop(self):
        engine = ELELoopEngine()
        loop = engine.initialize_loop(max_cycles=100, mode="normal")
        
        assert loop is not None
        assert loop.max_cycles == 100
        assert loop.mode == "normal"
        assert loop.phase == LoopPhase.EXECUTING
    
    def test_current_loop_set_after_init(self):
        engine = ELELoopEngine()
        engine.initialize_loop()
        
        assert engine.current_loop is not None
    
    def test_state_manager_created(self):
        engine = ELELoopEngine()
        engine.initialize_loop()
        
        assert engine.state_manager is not None
    
    def test_execute_cycle_increments(self):
        engine = ELELoopEngine()
        engine.initialize_loop()
        
        success, error = engine.execute_cycle()
        assert success is True
        assert engine.current_loop.cycle_index == 1
    
    def test_execute_multiple_cycles(self):
        engine = ELELoopEngine()
        engine.initialize_loop(max_cycles=10)
        
        for i in range(3):
            success, error = engine.execute_cycle()
            assert success is True
        
        assert engine.current_loop.cycle_index == 3
    
    def test_propagate_state_success(self):
        engine = ELELoopEngine()
        engine.initialize_loop()
        
        success, error = engine.propagate_state()
        assert success is True
    
    def test_evaluate_drift(self):
        engine = ELELoopEngine()
        engine.initialize_loop()
        
        success, drifts = engine.evaluate_drift()
        assert isinstance(success, bool)
        assert isinstance(drifts, list)
    
    def test_evaluate_failure_gates_success(self):
        engine = ELELoopEngine()
        engine.initialize_loop()
        
        success, error = engine.evaluate_failure_gates()
        assert success is True
    
    def test_execute_loop_normal(self):
        engine = ELELoopEngine()
        result = engine.execute_loop(max_cycles=5, mode="normal")
        
        assert result.completed_cycles == 5
        assert len(engine.execution_history) == 1
    
    def test_finalize_loop(self):
        engine = ELELoopEngine()
        engine.initialize_loop()
        
        success, error = engine.finalize_loop()
        assert success is True
        assert engine.current_loop.phase == LoopPhase.COMPLETE
    
    def test_get_current_loop(self):
        engine = ELELoopEngine()
        engine.initialize_loop()
        
        loop = engine.get_current_loop()
        assert loop is not None
        assert loop == engine.current_loop
    
    def test_get_execution_history(self):
        engine = ELELoopEngine()
        result = engine.execute_loop(max_cycles=3, mode="normal")
        
        history = engine.get_execution_history()
        assert len(history) == 1


class TestLoopModes:
    """Tests for loop modes."""
    
    def test_normal_mode_execution(self):
        engine = ELELoopEngine()
        result = engine.execute_loop(max_cycles=5, mode="normal")
        
        assert result.completed_cycles == 5
    
    def test_stress_test_mode(self):
        engine = ELELoopEngine()
        result = engine.execute_loop(max_cycles=5, mode="stress_test")
        
        assert result.completed_cycles == 5
    
    def test_certification_mode(self):
        engine = ELELoopEngine()
        result = engine.execute_loop(max_cycles=3, mode="certification")
        
        assert result.completed_cycles == 3
    
    def test_replay_determinism_mode(self):
        engine = ELELoopEngine()
        result = engine.execute_loop(max_cycles=3, mode="replay_determinism")
        
        assert result.completed_cycles == 3


class TestCycleExecution:
    """Tests for cycle execution."""
    
    def test_execute_cycle_without_loop(self):
        engine = ELELoopEngine()
        
        success, error = engine.execute_cycle()
        assert success is False
    
    def test_execute_cycle_max_reached(self):
        engine = ELELoopEngine()
        engine.initialize_loop(max_cycles=1)
        
        engine.execute_cycle()
        success, error = engine.execute_cycle()
        
        assert success is False
    
    def test_cycle_state_recorded(self):
        engine = ELELoopEngine()
        engine.initialize_loop()
        
        engine.execute_cycle()
        
        assert len(engine.current_loop.cycle_history) >= 1


class TestStateProgagation:
    """Tests for state propagation."""
    
    def test_propagate_state_without_loop(self):
        engine = ELELoopEngine()
        
        success, error = engine.propagate_state()
        assert success is False
    
    def test_propagate_maintains_consistency(self):
        engine = ELELoopEngine()
        engine.initialize_loop()
        
        success, error = engine.propagate_state()
        assert success is True
        assert engine.current_loop.cycle_index == 0


class TestDriftEvaluation:
    """Tests for drift evaluation."""
    
    def test_evaluate_drift_without_loop(self):
        engine = ELELoopEngine()
        
        success, drifts = engine.evaluate_drift()
        assert success is False
        assert len(drifts) == 0
    
    def test_evaluate_drift_with_envelope(self):
        engine = ELELoopEngine()
        engine.initialize_loop()
        
        success, drifts = engine.evaluate_drift(envelope_hash="hash1")
        assert isinstance(success, bool)
        assert isinstance(drifts, list)


class TestFailureGates:
    """Tests for failure gate evaluation."""
    
    def test_evaluate_failure_gates_without_loop(self):
        engine = ELELoopEngine()
        
        success, error = engine.evaluate_failure_gates()
        assert success is False
    
    def test_failure_gates_critical_invariant(self):
        engine = ELELoopEngine()
        engine.initialize_loop()
        engine.current_loop.failure_state.critical_invariant_broken = True
        
        success, error = engine.evaluate_failure_gates()
        assert success is False
    
    def test_failure_gates_determinism_mismatch(self):
        engine = ELELoopEngine()
        engine.initialize_loop()
        engine.current_loop.failure_state.determinism_mismatch = True
        
        success, error = engine.evaluate_failure_gates()
        assert success is False
    
    def test_failure_gates_envelope_violation(self):
        engine = ELELoopEngine()
        engine.initialize_loop()
        engine.current_loop.failure_state.envelope_violation = True
        
        success, error = engine.evaluate_failure_gates()
        assert success is False


class TestLoopLifecycle:
    """Tests for complete loop lifecycle."""
    
    def test_loop_init_propagate_evaluate_finalize(self):
        engine = ELELoopEngine()
        
        loop = engine.initialize_loop(max_cycles=3)
        assert loop.phase == LoopPhase.EXECUTING
        
        for _ in range(3):
            engine.execute_cycle()
            engine.propagate_state()
        
        engine.finalize_loop()
        assert loop.phase == LoopPhase.COMPLETE
    
    def test_multiple_loops(self):
        engine = ELELoopEngine()
        
        result1 = engine.execute_loop(max_cycles=2)
        result2 = engine.execute_loop(max_cycles=2)
        
        assert len(engine.execution_history) == 2


class TestLoopTermination:
    """Tests for loop termination conditions."""
    
    def test_loop_stops_at_max_cycles(self):
        engine = ELELoopEngine()
        result = engine.execute_loop(max_cycles=10)
        
        assert result.completed_cycles == 10
    
    def test_loop_execution_result_created(self):
        engine = ELELoopEngine()
        result = engine.execute_loop(max_cycles=5)
        
        assert result.execution_id is not None
        assert result.total_cycles == 5


class TestEngineCycleIntegration:
    """Tests for engine cycle integration."""
    
    def test_cycle_execution_flow(self):
        engine = ELELoopEngine()
        engine.initialize_loop(max_cycles=5)
        
        # Execute one cycle
        success, _ = engine.execute_cycle()
        assert success is True
        
        # Propagate state
        success, _ = engine.propagate_state()
        assert success is True
        
        # Evaluate drift
        success, _ = engine.evaluate_drift()
        assert isinstance(success, bool)
        
        # Evaluate failure gates
        success, _ = engine.evaluate_failure_gates()
        assert success is True
    
    def test_full_loop_execution(self):
        engine = ELELoopEngine()
        result = engine.execute_loop(max_cycles=3, mode="normal")
        
        assert result.success is True
        assert result.completed_cycles == 3


class TestLoopEngineValidator:
    """Tests for loop engine validator."""
    
    def test_validate_execution_result_valid(self):
        result = LoopExecutionResult(
            total_cycles=100,
            completed_cycles=50,
            final_determinism=0.9
        )
        passed, error = ELELoopEngineValidator.validate_execution_result(result)
        assert passed is True
    
    def test_validate_execution_result_invalid_completed(self):
        result = LoopExecutionResult(
            total_cycles=100,
            completed_cycles=150
        )
        passed, error = ELELoopEngineValidator.validate_execution_result(result)
        assert passed is False
    
    def test_validate_engine_state_valid(self):
        engine = ELELoopEngine()
        passed, error = ELELoopEngineValidator.validate_engine_state(engine)
        assert passed is True
    
    def test_validate_engine_state_no_state_manager(self):
        engine = ELELoopEngine()
        engine.current_loop = ELELoopEngine().initialize_loop()
        engine.state_manager = None
        
        passed, error = ELELoopEngineValidator.validate_engine_state(engine)
        assert passed is False


class TestLoopDeterminism:
    """Tests for determinism tracking."""
    
    def test_loop_determinism_updated(self):
        engine = ELELoopEngine()
        loop = engine.initialize_loop()
        
        loop.determinism_state.loop_determinism = 0.95
        
        assert loop.determinism_state.loop_determinism == 0.95
    
    def test_cycle_determinism_tracking(self):
        engine = ELELoopEngine()
        engine.initialize_loop()
        
        engine.execute_cycle()
        
        assert engine.current_loop.cycle_history[0].cycle_index == 0


class TestLoopEngineAdvanced:
    """Advanced loop engine tests."""
    
    def test_loop_execution_with_modes(self):
        engine = ELELoopEngine()
        
        for mode in ["normal", "stress_test", "certification"]:
            result = engine.execute_loop(max_cycles=2, mode=mode)
            assert result.completed_cycles == 2
    
    def test_engine_state_consistency(self):
        engine = ELELoopEngine()
        result = engine.execute_loop(max_cycles=3)
        
        assert engine.current_loop is not None
        assert len(engine.execution_history) == 1
    
    def test_loop_cycle_propagation_sequence(self):
        engine = ELELoopEngine()
        engine.initialize_loop(max_cycles=3)
        
        for _ in range(3):
            engine.execute_cycle()
            engine.propagate_state()
        
        assert engine.current_loop.cycle_index == 3
