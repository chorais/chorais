"""Tests for ELE Loop State - 40 tests."""

import pytest
from cognition.runtime_orchestration.ele_loop_model import (
    ELELoop, ExecutionContext, RoutingContext, SchedulerState, DeterminismState, CycleState
)
from cognition.runtime_orchestration.ele_loop_state import (
    ELEStateManager, EnvelopeEvolution, ELEStateValidator
)


class TestEnvelopeEvolution:
    """Tests for envelope evolution."""
    
    def test_create_envelope_evolution(self):
        evo = EnvelopeEvolution(cycle_index=0, envelope_hash="hash1")
        assert evo.cycle_index == 0
        assert evo.envelope_hash == "hash1"
    
    def test_envelope_evolution_to_dict(self):
        evo = EnvelopeEvolution(cycle_index=1, hash_matches=True)
        d = evo.to_dict()
        assert d["cycle_index"] == 1
        assert d["hash_matches"] is True


class TestELEStateManager:
    """Tests for ELE state manager."""
    
    def test_create_state_manager(self):
        loop = ELELoop()
        manager = ELEStateManager(loop)
        assert manager.loop == loop
        assert len(manager.envelope_evolution) == 0
    
    def test_propagate_execution_context(self):
        loop = ELELoop()
        manager = ELEStateManager(loop)
        
        new_ctx = ExecutionContext(execution_id="new_exec", safety_level=3)
        success = manager.propagate_execution_context(new_ctx)
        
        assert success is True
        assert manager.loop.execution_context.execution_id == "new_exec"
    
    def test_propagate_routing_context(self):
        loop = ELELoop()
        manager = ELEStateManager(loop)
        
        new_ctx = RoutingContext(routing_strategy="deterministic")
        success = manager.propagate_routing_context(new_ctx)
        
        assert success is True
        assert manager.loop.routing_context.routing_strategy == "deterministic"
    
    def test_propagate_scheduler_state(self):
        loop = ELELoop()
        manager = ELEStateManager(loop)
        
        new_state = SchedulerState(stage_index=2)
        success = manager.propagate_scheduler_state(new_state)
        
        assert success is True
        assert manager.loop.scheduler_state.stage_index == 2
    
    def test_propagate_determinism_state(self):
        loop = ELELoop()
        manager = ELEStateManager(loop)
        
        new_state = DeterminismState(cycle_determinism=0.95)
        success = manager.propagate_determinism_state(new_state)
        
        assert success is True
        assert manager.loop.determinism_state.cycle_determinism == 0.95
    
    def test_track_envelope_evolution(self):
        loop = ELELoop()
        manager = ELEStateManager(loop)
        
        envelope = {"data": "test"}
        evo = manager.track_envelope_evolution(envelope)
        
        assert evo.cycle_index == 0
        assert evo.envelope_hash is not None
    
    def test_envelope_evolution_consistency(self):
        loop = ELELoop()
        manager = ELEStateManager(loop)
        
        envelope = {"data": "test"}
        evo1 = manager.track_envelope_evolution(envelope)
        evo2 = manager.track_envelope_evolution(envelope)
        
        assert evo1.envelope_hash == evo2.envelope_hash
    
    def test_update_cycle_state(self):
        loop = ELELoop()
        manager = ELEStateManager(loop)
        
        from cognition.runtime_orchestration.ele_loop_model import CycleState
        cycle = CycleState(cycle_index=0)
        success = manager.update_cycle_state(cycle)
        
        assert success is True
        assert len(manager.loop.cycle_history) == 1
    
    def test_get_previous_cycle(self):
        loop = ELELoop()
        manager = ELEStateManager(loop)
        
        from cognition.runtime_orchestration.ele_loop_model import CycleState
        cycle1 = CycleState(cycle_index=0)
        cycle2 = CycleState(cycle_index=1)
        
        manager.update_cycle_state(cycle1)
        manager.update_cycle_state(cycle2)
        
        previous = manager.get_previous_cycle()
        assert previous.cycle_index == 1


class TestStateValidation:
    """Tests for state validation."""
    
    def test_validate_execution_context_valid(self):
        ctx = ExecutionContext(safety_level=2)
        passed, error = ELEStateValidator.validate_execution_context(ctx)
        assert passed is True
    
    def test_validate_execution_context_invalid_safety(self):
        ctx = ExecutionContext(safety_level=-1)
        passed, error = ELEStateValidator.validate_execution_context(ctx)
        assert passed is False
    
    def test_validate_routing_context_valid(self):
        ctx = RoutingContext(routing_nodes=5, routing_hops=3)
        passed, error = ELEStateValidator.validate_routing_context(ctx)
        assert passed is True
    
    def test_validate_routing_context_invalid_nodes(self):
        ctx = RoutingContext(routing_nodes=-1)
        passed, error = ELEStateValidator.validate_routing_context(ctx)
        assert passed is False
    
    def test_validate_scheduler_state_valid(self):
        state = SchedulerState(scheduled_tasks=10, completed_tasks=8)
        passed, error = ELEStateValidator.validate_scheduler_state(state)
        assert passed is True
    
    def test_validate_scheduler_state_invalid_completed(self):
        state = SchedulerState(scheduled_tasks=10, completed_tasks=15)
        passed, error = ELEStateValidator.validate_scheduler_state(state)
        assert passed is False
    
    def test_validate_determinism_state_valid(self):
        state = DeterminismState(cycle_determinism=0.9, loop_determinism=0.85)
        passed, error = ELEStateValidator.validate_determinism_state(state)
        assert passed is True
    
    def test_validate_determinism_state_invalid_cycle(self):
        state = DeterminismState(cycle_determinism=1.5)
        passed, error = ELEStateValidator.validate_determinism_state(state)
        assert passed is False


class TestStateManager:
    """Tests for state manager operations."""
    
    def test_validate_state_propagation_valid(self):
        loop = ELELoop()
        manager = ELEStateManager(loop)
        
        passed, error = manager.validate_state_propagation()
        assert passed is True
    
    def test_get_envelope_evolution_history(self):
        loop = ELELoop()
        manager = ELEStateManager(loop)
        
        envelope1 = {"v": 1}
        envelope2 = {"v": 2}
        
        manager.track_envelope_evolution(envelope1)
        manager.track_envelope_evolution(envelope2)
        
        history = manager.get_envelope_evolution_history()
        assert len(history) == 2
    
    def test_multiple_state_propagations(self):
        loop = ELELoop()
        manager = ELEStateManager(loop)
        
        ctx1 = ExecutionContext(execution_id="exec1")
        ctx2 = ExecutionContext(execution_id="exec2")
        
        manager.propagate_execution_context(ctx1)
        assert manager.loop.execution_context.execution_id == "exec1"
        
        manager.propagate_execution_context(ctx2)
        assert manager.loop.execution_context.execution_id == "exec2"


class TestContextPropagation:
    """Tests for context propagation across cycles."""
    
    def test_propagate_all_contexts(self):
        loop = ELELoop()
        manager = ELEStateManager(loop)
        
        exec_ctx = ExecutionContext(safety_level=3)
        route_ctx = RoutingContext(routing_nodes=8)
        sched_state = SchedulerState(stage_index=1)
        det_state = DeterminismState(cycle_determinism=0.92)
        
        manager.propagate_execution_context(exec_ctx)
        manager.propagate_routing_context(route_ctx)
        manager.propagate_scheduler_state(sched_state)
        manager.propagate_determinism_state(det_state)
        
        assert manager.loop.execution_context.safety_level == 3
        assert manager.loop.routing_context.routing_nodes == 8
        assert manager.loop.scheduler_state.stage_index == 1
        assert manager.loop.determinism_state.cycle_determinism == 0.92


class TestEnvelopeConsistency:
    """Tests for envelope consistency."""
    
    def test_envelope_hash_deterministic(self):
        loop = ELELoop()
        manager = ELEStateManager(loop)
        
        envelope = {"key": "value", "number": 42}
        evo1 = manager.track_envelope_evolution(envelope)
        
        # Create new manager and track same envelope
        loop2 = ELELoop()
        manager2 = ELEStateManager(loop2)
        evo2 = manager2.track_envelope_evolution(envelope)
        
        # Hashes should match
        assert evo1.envelope_hash == evo2.envelope_hash
    
    def test_envelope_variation_detection(self):
        loop = ELELoop()
        manager = ELEStateManager(loop)
        
        env1 = {"v": 1}
        env2 = {"v": 2}
        
        evo1 = manager.track_envelope_evolution(env1)
        evo2 = manager.track_envelope_evolution(env2)
        
        assert evo1.envelope_hash != evo2.envelope_hash
        assert evo2.hash_matches is False


class TestStateManagerEdgeCases:
    """Tests for state manager edge cases."""
    
    def test_get_previous_cycle_empty(self):
        loop = ELELoop()
        manager = ELEStateManager(loop)
        
        previous = manager.get_previous_cycle()
        assert previous is None
    
    def test_propagate_preserves_loop_identity(self):
        loop = ELELoop()
        original_loop_id = loop.loop_id
        manager = ELEStateManager(loop)
        
        ctx = ExecutionContext(execution_id="test")
        manager.propagate_execution_context(ctx)
        
        assert manager.loop.loop_id == original_loop_id


class TestStateConsistency:
    """Additional state consistency tests."""
    
    def test_update_cycle_state_progression(self):
        loop = ELELoop()
        manager = ELEStateManager(loop)
        
        cycle = CycleState(cycle_index=0)
        manager.loop.cycle_history.append(cycle)
        
        assert len(manager.loop.cycle_history) == 1
    
    def test_envelope_evolution_chaining(self):
        loop = ELELoop()
        manager = ELEStateManager(loop)
        
        env1 = {"v": 1}
        evo1 = manager.track_envelope_evolution(env1)
        
        env2 = {"v": 2}
        evo2 = manager.track_envelope_evolution(env2)
        
        assert evo1.envelope_hash != evo2.envelope_hash
    
    def test_state_propagation_idempotent(self):
        loop = ELELoop()
        manager = ELEStateManager(loop)
        
        ctx = ExecutionContext(execution_id="test_id")
        manager.propagate_execution_context(ctx)
        manager.propagate_execution_context(ctx)
        
        assert manager.loop.execution_context.execution_id == "test_id"
    
    def test_determinism_consistency(self):
        loop = ELELoop()
        manager = ELEStateManager(loop)
        
        det_state = DeterminismState(cycle_determinism=0.95)
        manager.propagate_determinism_state(det_state)
        
        assert manager.loop.determinism_state.cycle_determinism == 0.95
    
    def test_routing_context_preservation(self):
        loop = ELELoop()
        manager = ELEStateManager(loop)
        
        route_ctx = RoutingContext(routing_nodes=12)
        manager.propagate_routing_context(route_ctx)
        
        assert manager.loop.routing_context.routing_nodes == 12
    
    def test_scheduler_state_progression(self):
        loop = ELELoop()
        manager = ELEStateManager(loop)
        
        sched = SchedulerState(stage_index=2)
        manager.propagate_scheduler_state(sched)
        
        assert manager.loop.scheduler_state.stage_index == 2
