"""Tests for ELE Loop Model - 40 tests."""

import pytest
from cognition.runtime_orchestration.ele_loop_model import (
    LoopPhase, CycleState, ExecutionContext, RoutingContext, SchedulerState,
    DeterminismState, FailureState, ELELoop, ELELoopValidator
)


class TestLoopPhase:
    """Tests for loop phase enum."""
    
    def test_loop_phases_exist(self):
        phases = [
            LoopPhase.INITIALIZING,
            LoopPhase.EXECUTING,
            LoopPhase.PROPAGATING,
            LoopPhase.EVALUATING,
            LoopPhase.FINALIZING,
            LoopPhase.COMPLETE,
        ]
        assert len(phases) == 6


class TestCycleState:
    """Tests for cycle state."""
    
    def test_create_cycle_state(self):
        cycle = CycleState(cycle_index=0, determinism_score=0.9)
        assert cycle.cycle_index == 0
        assert cycle.determinism_score == 0.9
    
    def test_cycle_state_to_dict(self):
        cycle = CycleState(cycle_index=1, determinism_score=0.85)
        d = cycle.to_dict()
        assert d["cycle_index"] == 1
        assert d["determinism_score"] == 0.85


class TestExecutionContext:
    """Tests for execution context."""
    
    def test_create_execution_context(self):
        ctx = ExecutionContext(execution_id="exec1", safety_level=3)
        assert ctx.execution_id == "exec1"
        assert ctx.safety_level == 3
    
    def test_execution_context_to_dict(self):
        ctx = ExecutionContext(persona_type="test", safety_level=2)
        d = ctx.to_dict()
        assert d["persona_type"] == "test"
        assert d["safety_level"] == 2


class TestRoutingContext:
    """Tests for routing context."""
    
    def test_create_routing_context(self):
        ctx = RoutingContext(routing_strategy="deterministic", routing_nodes=10)
        assert ctx.routing_strategy == "deterministic"
        assert ctx.routing_nodes == 10
    
    def test_routing_context_to_dict(self):
        ctx = RoutingContext(routing_hops=5)
        d = ctx.to_dict()
        assert d["routing_hops"] == 5


class TestSchedulerState:
    """Tests for scheduler state."""
    
    def test_create_scheduler_state(self):
        state = SchedulerState(stage_index=1, scheduled_tasks=10)
        assert state.stage_index == 1
        assert state.scheduled_tasks == 10
    
    def test_scheduler_state_to_dict(self):
        state = SchedulerState(completed_tasks=8)
        d = state.to_dict()
        assert d["completed_tasks"] == 8


class TestDeterminismState:
    """Tests for determinism state."""
    
    def test_create_determinism_state(self):
        state = DeterminismState(cycle_determinism=0.95, loop_determinism=0.92)
        assert state.cycle_determinism == 0.95
        assert state.loop_determinism == 0.92
    
    def test_determinism_state_to_dict(self):
        state = DeterminismState(replay_aligned=True)
        d = state.to_dict()
        assert d["replay_aligned"] is True


class TestFailureState:
    """Tests for failure state."""
    
    def test_create_failure_state(self):
        state = FailureState(critical_invariant_broken=False)
        assert state.critical_invariant_broken is False
    
    def test_failure_state_to_dict(self):
        state = FailureState(determinism_mismatch=True)
        d = state.to_dict()
        assert d["determinism_mismatch"] is True


class TestELELoop:
    """Tests for ELE loop."""
    
    def test_create_loop(self):
        loop = ELELoop(max_cycles=100, mode="normal")
        assert loop.max_cycles == 100
        assert loop.mode == "normal"
        assert loop.cycle_index == 0
    
    def test_loop_has_components(self):
        loop = ELELoop()
        assert loop.execution_context is not None
        assert loop.routing_context is not None
        assert loop.scheduler_state is not None
        assert loop.determinism_state is not None
        assert loop.failure_state is not None
    
    def test_loop_to_dict(self):
        loop = ELELoop(max_cycles=50)
        d = loop.to_dict()
        assert d["max_cycles"] == 50
        assert d["cycle_index"] == 0
    
    def test_loop_to_json(self):
        loop = ELELoop(mode="stress_test")
        json_str = loop.to_json()
        assert "stress_test" in json_str
    
    def test_loop_initializing_phase(self):
        loop = ELELoop()
        assert loop.phase == LoopPhase.INITIALIZING


class TestLoopCycleProgression:
    """Tests for loop cycle progression."""
    
    def test_cycle_index_increments(self):
        loop = ELELoop(max_cycles=10)
        assert loop.cycle_index == 0
        loop.cycle_index = 1
        assert loop.cycle_index == 1
    
    def test_cycle_history_grows(self):
        loop = ELELoop()
        assert len(loop.cycle_history) == 0
        cycle = CycleState(cycle_index=0)
        loop.cycle_history.append(cycle)
        assert len(loop.cycle_history) == 1


class TestLoopModes:
    """Tests for loop modes."""
    
    def test_normal_mode(self):
        loop = ELELoop(mode="normal")
        assert loop.mode == "normal"
    
    def test_stress_test_mode(self):
        loop = ELELoop(mode="stress_test")
        assert loop.mode == "stress_test"
    
    def test_certification_mode(self):
        loop = ELELoop(mode="certification")
        assert loop.mode == "certification"
    
    def test_replay_determinism_mode(self):
        loop = ELELoop(mode="replay_determinism")
        assert loop.mode == "replay_determinism"


class TestELELoopValidator:
    """Tests for ELE loop validator."""
    
    def test_validate_valid_loop(self):
        loop = ELELoop(max_cycles=100)
        passed, error = ELELoopValidator.validate_loop(loop)
        assert passed is True
    
    def test_validate_invalid_max_cycles(self):
        loop = ELELoop(max_cycles=0)
        passed, error = ELELoopValidator.validate_loop(loop)
        assert passed is False
    
    def test_validate_negative_cycle_index(self):
        loop = ELELoop()
        loop.cycle_index = -1
        passed, error = ELELoopValidator.validate_loop(loop)
        assert passed is False
    
    def test_validate_cycle_exceeds_max(self):
        loop = ELELoop(max_cycles=10)
        loop.cycle_index = 20
        passed, error = ELELoopValidator.validate_loop(loop)
        assert passed is False


class TestCycleStateValidator:
    """Tests for cycle state validator."""
    
    def test_validate_valid_cycle(self):
        cycle = CycleState(cycle_index=0, determinism_score=0.9)
        passed, error = ELELoopValidator.validate_cycle_state(cycle)
        assert passed is True
    
    def test_validate_invalid_determinism(self):
        cycle = CycleState(determinism_score=1.5)
        passed, error = ELELoopValidator.validate_cycle_state(cycle)
        assert passed is False
    
    def test_validate_negative_cycle_index(self):
        cycle = CycleState(cycle_index=-1)
        passed, error = ELELoopValidator.validate_cycle_state(cycle)
        assert passed is False


class TestLoopStateConsistency:
    """Tests for loop state consistency."""
    
    def test_loop_starts_initializing(self):
        loop = ELELoop()
        assert loop.phase == LoopPhase.INITIALIZING
    
    def test_determinism_state_valid_range(self):
        loop = ELELoop()
        loop.determinism_state.cycle_determinism = 0.5
        passed, _ = ELELoopValidator.validate_cycle_state(
            CycleState(determinism_score=loop.determinism_state.cycle_determinism)
        )
        assert passed is True
    
    def test_execution_context_defaults(self):
        loop = ELELoop()
        assert loop.execution_context.execution_id == ""
        assert loop.execution_context.safety_level == 0
    
    def test_routing_context_defaults(self):
        loop = ELELoop()
        assert loop.routing_context.routing_strategy == ""
        assert loop.routing_context.routing_nodes == 0


class TestLoopMetadata:
    """Tests for loop metadata."""
    
    def test_loop_has_unique_id(self):
        loop1 = ELELoop()
        loop2 = ELELoop()
        assert loop1.loop_id != loop2.loop_id
    
    def test_loop_has_timestamp(self):
        loop = ELELoop()
        assert loop.timestamp is not None
        assert "T" in loop.timestamp  # ISO format
    
    def test_cycle_has_timestamp(self):
        cycle = CycleState()
        assert cycle.timestamp is not None
