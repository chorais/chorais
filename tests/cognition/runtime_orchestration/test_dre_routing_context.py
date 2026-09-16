"""Tests for DRE Routing Context - 40 tests."""

import pytest
from cognition.runtime_orchestration.dre_routing_context import (
    DRERoutingContext, DRERoutingContextBuilder, PersonaRoutingState,
    SafetyRoutingState, MemoryRoutingState, ToolRoutingState,
    ProviderRoutingState, InvariantRoutingState, FaultRoutingState,
    StressRoutingState, ReplayRoutingState, RoutingContextValidator
)
from cognition.runtime_orchestration.rol_execution_context import ExecutionContext


class TestPersonaRoutingState:
    """Tests for persona routing state."""
    
    def test_create_persona_state(self):
        state = PersonaRoutingState()
        assert state.persona_id == ""
    
    def test_persona_state_to_dict(self):
        state = PersonaRoutingState(persona_id="p1", lifecycle_stage="active")
        d = state.to_dict()
        assert d["persona_id"] == "p1"
        assert d["lifecycle_stage"] == "active"


class TestSafetyRoutingState:
    """Tests for safety routing state."""
    
    def test_create_safety_state(self):
        state = SafetyRoutingState()
        assert state.safety_level == "nominal"
    
    def test_safety_state_to_dict(self):
        state = SafetyRoutingState(safety_level="restricted")
        d = state.to_dict()
        assert d["safety_level"] == "restricted"


class TestMemoryRoutingState:
    """Tests for memory routing state."""
    
    def test_create_memory_state(self):
        state = MemoryRoutingState()
        assert state.retention_policy == "standard"
    
    def test_memory_state_to_dict(self):
        state = MemoryRoutingState(usage_bytes=1024)
        d = state.to_dict()
        assert d["usage_bytes"] == 1024


class TestToolRoutingState:
    """Tests for tool routing state."""
    
    def test_create_tool_state(self):
        state = ToolRoutingState()
        assert state.invocation_count == 0
    
    def test_tool_state_to_dict(self):
        state = ToolRoutingState(available_tools=["tool1", "tool2"])
        d = state.to_dict()
        assert "tool1" in d["available_tools"]


class TestProviderRoutingState:
    """Tests for provider routing state."""
    
    def test_create_provider_state(self):
        state = ProviderRoutingState()
        assert state.provider_status == "available"
    
    def test_provider_state_to_dict(self):
        state = ProviderRoutingState(provider_name="openai")
        d = state.to_dict()
        assert d["provider_name"] == "openai"


class TestInvariantRoutingState:
    """Tests for invariant routing state."""
    
    def test_create_invariant_state(self):
        state = InvariantRoutingState()
        assert state.invariants_verified is True
    
    def test_invariant_state_to_dict(self):
        state = InvariantRoutingState(invariants_verified=True)
        d = state.to_dict()
        assert d["invariants_verified"] is True


class TestFaultRoutingState:
    """Tests for fault routing state."""
    
    def test_create_fault_state(self):
        state = FaultRoutingState()
        assert state.fault_count == 0
    
    def test_fault_state_to_dict(self):
        state = FaultRoutingState(fault_count=1)
        d = state.to_dict()
        assert d["fault_count"] == 1


class TestStressRoutingState:
    """Tests for stress routing state."""
    
    def test_create_stress_state(self):
        state = StressRoutingState()
        assert state.stress_level == 0.0
    
    def test_stress_state_to_dict(self):
        state = StressRoutingState(stress_level=0.5)
        d = state.to_dict()
        assert d["stress_level"] == 0.5


class TestReplayRoutingState:
    """Tests for replay routing state."""
    
    def test_create_replay_state(self):
        state = ReplayRoutingState()
        assert state.replay_mode is False
    
    def test_replay_state_to_dict(self):
        state = ReplayRoutingState(determinism_score=0.95)
        d = state.to_dict()
        assert d["determinism_score"] == 0.95


class TestDRERoutingContext:
    """Tests for DRE routing context."""
    
    def test_create_context(self):
        context = DRERoutingContext()
        assert context.routing_id is not None
    
    def test_context_all_states_present(self):
        context = DRERoutingContext()
        assert context.persona_state is not None
        assert context.safety_state is not None
        assert context.memory_state is not None
        assert context.tool_state is not None
        assert context.provider_state is not None
        assert context.invariant_state is not None
        assert context.fault_state is not None
        assert context.stress_state is not None
        assert context.replay_state is not None
    
    def test_context_to_dict(self):
        context = DRERoutingContext()
        d = context.to_dict()
        assert "routing_id" in d
        assert "persona_state" in d
        assert "safety_state" in d
    
    def test_context_get_state_persona(self):
        context = DRERoutingContext()
        state = context.get_state("persona")
        assert state is not None
    
    def test_context_get_state_safety(self):
        context = DRERoutingContext()
        state = context.get_state("safety")
        assert state is not None
    
    def test_context_get_state_with_suffix(self):
        context = DRERoutingContext()
        state = context.get_state("persona_state")
        assert state is not None
    
    def test_context_validate(self):
        context = DRERoutingContext()
        passed, error = context.validate()
        assert passed is True
    
    def test_context_with_execution_context(self):
        exec_ctx = ExecutionContext()
        context = DRERoutingContext(execution_context=exec_ctx)
        assert context.execution_context is not None


class TestDRERoutingContextBuilder:
    """Tests for DRE routing context builder."""
    
    def test_builder_default_context(self):
        builder = DRERoutingContextBuilder()
        context = builder.build()
        assert context.routing_id is not None
    
    def test_builder_with_persona_state(self):
        builder = DRERoutingContextBuilder()
        persona = PersonaRoutingState(persona_id="p1")
        context = builder.with_persona_state(persona).build()
        assert context.persona_state.persona_id == "p1"
    
    def test_builder_with_safety_state(self):
        builder = DRERoutingContextBuilder()
        safety = SafetyRoutingState(safety_level="restricted")
        context = builder.with_safety_state(safety).build()
        assert context.safety_state.safety_level == "restricted"
    
    def test_builder_with_memory_state(self):
        builder = DRERoutingContextBuilder()
        memory = MemoryRoutingState(usage_bytes=2048)
        context = builder.with_memory_state(memory).build()
        assert context.memory_state.usage_bytes == 2048
    
    def test_builder_with_tool_state(self):
        builder = DRERoutingContextBuilder()
        tool = ToolRoutingState(available_tools=["t1"])
        context = builder.with_tool_state(tool).build()
        assert "t1" in context.tool_state.available_tools
    
    def test_builder_with_provider_state(self):
        builder = DRERoutingContextBuilder()
        provider = ProviderRoutingState(provider_name="claude")
        context = builder.with_provider_state(provider).build()
        assert context.provider_state.provider_name == "claude"
    
    def test_builder_with_invariant_state(self):
        builder = DRERoutingContextBuilder()
        invariant = InvariantRoutingState(invariants_verified=True)
        context = builder.with_invariant_state(invariant).build()
        assert context.invariant_state.invariants_verified is True
    
    def test_builder_with_fault_state(self):
        builder = DRERoutingContextBuilder()
        fault = FaultRoutingState(fault_count=2)
        context = builder.with_fault_state(fault).build()
        assert context.fault_state.fault_count == 2
    
    def test_builder_with_stress_state(self):
        builder = DRERoutingContextBuilder()
        stress = StressRoutingState(stress_level=0.7)
        context = builder.with_stress_state(stress).build()
        assert context.stress_state.stress_level == 0.7
    
    def test_builder_with_replay_state(self):
        builder = DRERoutingContextBuilder()
        replay = ReplayRoutingState(replay_mode=True)
        context = builder.with_replay_state(replay).build()
        assert context.replay_state.replay_mode is True
    
    def test_builder_fluent_chain(self):
        persona = PersonaRoutingState(persona_id="p1")
        safety = SafetyRoutingState(safety_level="nominal")
        
        context = (DRERoutingContextBuilder()
                  .with_persona_state(persona)
                  .with_safety_state(safety)
                  .build())
        
        assert context.persona_state.persona_id == "p1"
        assert context.safety_state.safety_level == "nominal"


class TestRoutingContextValidator:
    """Tests for routing context validation."""
    
    def test_validate_context_completeness_pass(self):
        context = DRERoutingContext()
        passed, error = RoutingContextValidator.validate_context_completeness(context)
        assert passed is True
    
    def test_context_all_states_have_values(self):
        context = DRERoutingContext()
        
        assert context.persona_state is not None
        assert context.safety_state is not None
        assert context.memory_state is not None
        assert context.tool_state is not None
        assert context.provider_state is not None
        assert context.invariant_state is not None
        assert context.fault_state is not None
        assert context.stress_state is not None
        assert context.replay_state is not None
