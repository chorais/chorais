"""Tests for ROL Execution Context."""

import pytest
from cognition.runtime_orchestration.rol_execution_context import (
    ExecutionContext, ExecutionContextBuilder, ContextValidator
)


class TestExecutionContext:
    """Tests for ExecutionContext."""
    
    def test_context_creation(self):
        context = ExecutionContext()
        assert context.execution_id is not None
        assert context.ece_envelope == {}
    
    def test_context_with_ece_envelope(self):
        context = ExecutionContext(ece_envelope={"status": "created"})
        assert context.ece_envelope["status"] == "created"
    
    def test_context_to_dict(self):
        context = ExecutionContext()
        context_dict = context.to_dict()
        assert "execution_id" in context_dict
        assert "ece_envelope" in context_dict
        assert len(context_dict) == 12
    
    def test_context_merge(self):
        context1 = ExecutionContext(persona_state={"enabled": True})
        context2 = ExecutionContext(safety_state={"blocked": False})
        context1.merge_context(context2)
        assert context1.persona_state["enabled"] is True
        assert context1.safety_state["blocked"] is False
    
    def test_context_propagate_state(self):
        context = ExecutionContext()
        context.propagate_state("persona", {"enabled": True})
        assert context.persona_state["enabled"] is True
    
    def test_context_get_state(self):
        context = ExecutionContext(persona_state={"enabled": True})
        state = context.get_state("persona")
        assert state["enabled"] is True
    
    def test_context_get_state_missing(self):
        context = ExecutionContext()
        state = context.get_state("invalid_type")
        assert state == {}


class TestExecutionContextBuilder:
    """Tests for ExecutionContextBuilder."""
    
    def test_builder_with_ece_envelope(self):
        builder = ExecutionContextBuilder()
        context = builder.with_ece_envelope({"status": "created"}).build()
        assert context.ece_envelope["status"] == "created"
    
    def test_builder_with_persona_state(self):
        builder = ExecutionContextBuilder()
        context = builder.with_persona_state({"enabled": True}).build()
        assert context.persona_state["enabled"] is True
    
    def test_builder_fluent_interface(self):
        builder = ExecutionContextBuilder()
        context = (builder
                  .with_ece_envelope({"status": "created"})
                  .with_persona_state({"enabled": True})
                  .with_safety_state({"blocked": False})
                  .build())
        
        assert context.ece_envelope["status"] == "created"
        assert context.persona_state["enabled"] is True
        assert context.safety_state["blocked"] is False
    
    def test_builder_all_states(self):
        builder = ExecutionContextBuilder()
        context = (builder
                  .with_ece_envelope({"status": "created"})
                  .with_persona_state({"id": "p1"})
                  .with_safety_state({"level": "high"})
                  .with_memory_state({"used": 100})
                  .with_tool_state({"count": 5})
                  .with_provider_state({"enabled": True})
                  .with_invariant_state({"verified": True})
                  .with_replay_state({"cycles": 2000})
                  .with_fault_state({"count": 0})
                  .with_stress_state({"score": 0.9})
                  .build())
        
        assert context.ece_envelope["status"] == "created"
        assert context.replay_state["cycles"] == 2000


class TestContextValidator:
    """Tests for ContextValidator."""
    
    def test_validate_context_completeness_pass(self):
        builder = ExecutionContextBuilder()
        # All states with at least one key to be non-empty
        context = (builder
                  .with_ece_envelope({"status": "created"})
                  .with_persona_state({"enabled": True})
                  .with_safety_state({"blocked": False})
                  .with_memory_state({"used": 0})
                  .with_tool_state({"count": 0})
                  .with_provider_state({"active": False})
                  .with_invariant_state({"checked": False})
                  .with_replay_state({"cycles": 0})
                  .with_fault_state({"detected": False})
                  .with_stress_state({"score": 0})
                  .build())
        
        passed, error = ContextValidator.validate_context_completeness(context)
        if not passed:
            print(f"Validation failed: {error}")
        assert passed is True
    
    def test_validate_context_completeness_fail(self):
        context = ExecutionContext()
        passed, error = ContextValidator.validate_context_completeness(context)
        assert passed is False
    
    def test_validate_execution_id_pass(self):
        context = ExecutionContext()
        passed, error = ContextValidator.validate_execution_id(context)
        assert passed is True
    
    def test_validate_context_timestamp_pass(self):
        context = ExecutionContext()
        passed, error = ContextValidator.validate_context_timestamp(context)
        assert passed is True
    
    def test_validate_context_timestamp_fail(self):
        context = ExecutionContext(timestamp="invalid")
        passed, error = ContextValidator.validate_context_timestamp(context)
        assert passed is False


class TestContextMerging:
    """Tests for context merging."""
    
    def test_merge_multiple_contexts(self):
        context1 = ExecutionContext(persona_state={"p1": True})
        context2 = ExecutionContext(safety_state={"s1": True})
        context3 = ExecutionContext(memory_state={"m1": True})
        
        context1.merge_context(context2)
        context1.merge_context(context3)
        
        assert context1.persona_state["p1"] is True
        assert context1.safety_state["s1"] is True
        assert context1.memory_state["m1"] is True
    
    def test_merge_overwrites_values(self):
        context1 = ExecutionContext(persona_state={"p1": True})
        context2 = ExecutionContext(persona_state={"p1": False})
        
        context1.merge_context(context2)
        assert context1.persona_state["p1"] is False


class TestContextStateManagement:
    """Tests for state management."""
    
    def test_all_state_types_independent(self):
        context = ExecutionContext()
        context.propagate_state("persona", {"p": 1})
        context.propagate_state("safety", {"s": 1})
        
        assert context.persona_state["p"] == 1
        assert "s" not in context.persona_state
        assert context.safety_state["s"] == 1
    
    def test_multiple_propagations_same_type(self):
        context = ExecutionContext()
        context.propagate_state("persona", {"p1": 1})
        context.propagate_state("persona", {"p2": 2})
        
        assert context.persona_state["p1"] == 1
        assert context.persona_state["p2"] == 2


@pytest.mark.slow
class TestContextPerformance:
    """Performance tests for execution context."""
    
    def test_context_creation_speed(self):
        for _ in range(100):
            context = ExecutionContext()
            assert context.execution_id is not None
    
    def test_builder_speed(self):
        for _ in range(100):
            builder = ExecutionContextBuilder()
            context = builder.with_ece_envelope({}).build()
            assert context is not None
    
    def test_large_state_merge(self):
        context1 = ExecutionContext()
        context2 = ExecutionContext()
        
        large_state = {f"key_{i}": i for i in range(1000)}
        context2.persona_state = large_state
        
        context1.merge_context(context2)
        assert len(context1.persona_state) == 1000


class TestContextEdgeCases:
    """Edge case tests for execution context."""
    
    def test_empty_propagation(self):
        context = ExecutionContext()
        context.propagate_state("persona", {})
        assert context.persona_state == {}
    
    def test_invalid_state_type_propagation(self):
        context = ExecutionContext()
        context.propagate_state("invalid_type", {"key": "value"})
        assert context.persona_state == {}
    
    def test_none_values_in_state(self):
        context = ExecutionContext(persona_state={"key": None})
        state = context.get_state("persona")
        assert state["key"] is None
