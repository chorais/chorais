"""Tests for ROL Orchestrator."""

import pytest
from cognition.runtime_orchestration.rol_orchestrator import (
    RoutingStrategy, OrchestrationResult, ROLOrchestrator, OrchestratorValidator
)
from cognition.runtime_orchestration.rol_execution_context import ExecutionContext


class TestRoutingStrategy:
    """Tests for RoutingStrategy enum."""
    
    def test_routing_strategies_count(self):
        strategies = list(RoutingStrategy)
        assert len(strategies) == 5
    
    def test_routing_strategy_values(self):
        assert RoutingStrategy.PERSONA_AWARE.value == "persona_aware"
        assert RoutingStrategy.PROVIDER_AWARE.value == "provider_aware"


class TestOrchestrationResult:
    """Tests for OrchestrationResult."""
    
    def test_result_creation(self):
        result = OrchestrationResult(
            execution_id="exec_001",
            success=True
        )
        assert result.execution_id == "exec_001"
        assert result.success is True
    
    def test_result_to_dict(self):
        result = OrchestrationResult(
            execution_id="exec_001",
            success=True,
            stage_results={"stage1": {"status": "ok"}}
        )
        result_dict = result.to_dict()
        assert result_dict["execution_id"] == "exec_001"
        assert result_dict["success"] is True


class TestROLOrchestrator:
    """Tests for ROLOrchestrator."""
    
    def test_orchestrator_creation(self):
        orchestrator = ROLOrchestrator()
        assert orchestrator.execution_graph is None
        assert orchestrator.pipeline_schedule is None
    
    def test_initialize_graph(self):
        orchestrator = ROLOrchestrator()
        passed, error = orchestrator.initialize_graph()
        assert passed is True
        assert orchestrator.execution_graph is not None
    
    def test_initialize_schedule(self):
        orchestrator = ROLOrchestrator()
        passed, error = orchestrator.initialize_schedule()
        assert passed is True
        assert orchestrator.pipeline_schedule is not None
    
    def test_initialize_context(self):
        orchestrator = ROLOrchestrator()
        config = {
            "ece_envelope": {"status": "created"},
            "persona_state": {"enabled": True}
        }
        passed, error = orchestrator.initialize_context(config)
        assert passed is True
        assert orchestrator.execution_context is not None
    
    def test_set_routing_strategy(self):
        orchestrator = ROLOrchestrator()
        orchestrator.set_routing_strategy(RoutingStrategy.SAFETY_AWARE)
        assert orchestrator.routing_strategy == RoutingStrategy.SAFETY_AWARE
    
    def test_generate_result(self):
        orchestrator = ROLOrchestrator()
        orchestrator.initialize_context({})
        result = orchestrator.generate_result()
        assert result.execution_id is not None
        assert isinstance(result, OrchestrationResult)
    
    def test_get_execution_state(self):
        orchestrator = ROLOrchestrator()
        orchestrator.initialize_graph()
        orchestrator.initialize_schedule()
        orchestrator.initialize_context({})
        
        state = orchestrator.get_execution_state()
        assert state["graph_initialized"] is True
        assert state["schedule_initialized"] is True
        assert state["context_initialized"] is True


class TestOrchestratorInitialization:
    """Tests for orchestrator initialization."""
    
    def test_full_initialization(self):
        orchestrator = ROLOrchestrator()
        
        assert orchestrator.initialize_graph()[0] is True
        assert orchestrator.initialize_schedule()[0] is True
        assert orchestrator.initialize_context({})[0] is True
        
        passed, error = OrchestratorValidator.validate_orchestrator_ready(orchestrator)
        assert passed is True
    
    def test_initialization_order_matters(self):
        orchestrator = ROLOrchestrator()
        
        passed, error = OrchestratorValidator.validate_orchestrator_ready(orchestrator)
        assert passed is False


class TestOrchestratorRouting:
    """Tests for orchestrator routing."""
    
    def test_route_to_subsystem_persona_aware(self):
        orchestrator = ROLOrchestrator()
        orchestrator.initialize_context({
            "persona_state": {"enabled": True}
        })
        orchestrator.set_routing_strategy(RoutingStrategy.PERSONA_AWARE)
        
        context = orchestrator.execution_context
        passed, error = orchestrator.route_to_subsystem("cic", context)
        assert passed is True
    
    def test_route_to_subsystem_blocked_by_persona(self):
        orchestrator = ROLOrchestrator()
        orchestrator.initialize_context({
            "persona_state": {"enabled": False}
        })
        orchestrator.set_routing_strategy(RoutingStrategy.PERSONA_AWARE)
        
        context = orchestrator.execution_context
        passed, error = orchestrator.route_to_subsystem("cic", context)
        assert passed is False
    
    def test_route_to_subsystem_records_state(self):
        orchestrator = ROLOrchestrator()
        orchestrator.initialize_context({
            "persona_state": {"enabled": True}
        })
        
        context = orchestrator.execution_context
        orchestrator.route_to_subsystem("cic", context)
        
        assert "cic" in orchestrator.subsystem_states
        assert orchestrator.subsystem_states["cic"]["executed"] is True


class TestOrchestratorExecution:
    """Tests for orchestrator execution."""
    
    def test_execute_stage(self):
        orchestrator = ROLOrchestrator()
        orchestrator.initialize_context({
            "persona_state": {"enabled": True}
        })
        orchestrator.set_routing_strategy(RoutingStrategy.PERSONA_AWARE)
        
        passed, error = orchestrator.execute_stage("Test Stage", ["cic", "crc"])
        assert passed is True
        assert "cic" in orchestrator.subsystem_states
        assert "crc" in orchestrator.subsystem_states
    
    def test_execute_stage_without_context(self):
        orchestrator = ROLOrchestrator()
        passed, error = orchestrator.execute_stage("Test Stage", ["cic"])
        assert passed is False
    
    def test_execute_pipeline_success(self):
        orchestrator = ROLOrchestrator()
        orchestrator.initialize_graph()
        orchestrator.initialize_schedule()
        orchestrator.initialize_context({
            "persona_state": {"enabled": True},
            "safety_state": {"blocked": False},
            "memory_state": {"available": True}
        })
        orchestrator.set_routing_strategy(RoutingStrategy.PERSONA_AWARE)
        
        passed, error = orchestrator.execute_pipeline()
        assert passed is True


class TestOrchestratorValidator:
    """Tests for OrchestratorValidator."""
    
    def test_validate_ready_pass(self):
        orchestrator = ROLOrchestrator()
        orchestrator.initialize_graph()
        orchestrator.initialize_schedule()
        orchestrator.initialize_context({})
        
        passed, error = OrchestratorValidator.validate_orchestrator_ready(orchestrator)
        assert passed is True
    
    def test_validate_ready_fail_no_graph(self):
        orchestrator = ROLOrchestrator()
        orchestrator.initialize_schedule()
        orchestrator.initialize_context({})
        
        passed, error = OrchestratorValidator.validate_orchestrator_ready(orchestrator)
        assert passed is False
    
    def test_validate_execution_completeness(self):
        orchestrator = ROLOrchestrator()
        orchestrator.initialize_graph()
        orchestrator.initialize_schedule()
        orchestrator.initialize_context({
            "persona_state": {"enabled": True}
        })
        orchestrator.set_routing_strategy(RoutingStrategy.PERSONA_AWARE)
        
        orchestrator.execute_pipeline()
        passed, error = OrchestratorValidator.validate_execution_completeness(orchestrator)
        assert passed is True
    
    def test_validate_routing_correctness(self):
        orchestrator = ROLOrchestrator()
        orchestrator.initialize_context({
            "persona_state": {"enabled": True}
        })
        orchestrator.set_routing_strategy(RoutingStrategy.PERSONA_AWARE)
        
        context = orchestrator.execution_context
        orchestrator.route_to_subsystem("cic", context)
        
        passed, error = OrchestratorValidator.validate_routing_correctness(orchestrator)
        assert passed is True


@pytest.mark.slow
class TestOrchestratorPerformance:
    """Performance tests for orchestrator."""
    
    def test_orchestrator_initialization_speed(self):
        for _ in range(10):
            orchestrator = ROLOrchestrator()
            assert orchestrator.initialize_graph()[0] is True
            assert orchestrator.initialize_schedule()[0] is True
    
    def test_pipeline_execution_speed(self):
        orchestrator = ROLOrchestrator()
        orchestrator.initialize_graph()
        orchestrator.initialize_schedule()
        orchestrator.initialize_context({
            "persona_state": {"enabled": True}
        })
        orchestrator.set_routing_strategy(RoutingStrategy.PERSONA_AWARE)
        
        assert orchestrator.execute_pipeline()[0] is True


class TestOrchestratorEdgeCases:
    """Edge case tests for orchestrator."""
    
    def test_execute_with_empty_subsystems_list(self):
        orchestrator = ROLOrchestrator()
        orchestrator.initialize_context({})
        
        passed, error = orchestrator.execute_stage("Test", [])
        assert passed is True
    
    def test_routing_to_same_subsystem_multiple_times(self):
        orchestrator = ROLOrchestrator()
        orchestrator.initialize_context({
            "persona_state": {"enabled": True}
        })
        orchestrator.set_routing_strategy(RoutingStrategy.PERSONA_AWARE)
        
        context = orchestrator.execution_context
        orchestrator.route_to_subsystem("cic", context)
        orchestrator.route_to_subsystem("cic", context)
        
        assert orchestrator.subsystem_states["cic"]["executed"] is True
