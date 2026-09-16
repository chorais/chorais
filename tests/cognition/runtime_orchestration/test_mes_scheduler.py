"""Test suite for MES scheduler."""

import pytest
from cognition.runtime_orchestration.mes_scheduler import (
    SchedulerStatus, ScheduleResult, SchedulerState, MESScheduler, SchedulerValidator
)
from cognition.runtime_orchestration.rol_execution_context import ExecutionContext


class TestSchedulerStatus:
    """Test scheduler status enum."""
    
    def test_status_idle(self):
        assert SchedulerStatus.IDLE.value == "idle"
    
    def test_status_running(self):
        assert SchedulerStatus.RUNNING.value == "running"
    
    def test_status_completed(self):
        assert SchedulerStatus.COMPLETED.value == "completed"


class TestScheduleResult:
    """Test schedule result."""
    
    def test_result_creation(self):
        result = ScheduleResult(
            stage_id="stage1",
            stage_name="entry",
            success=True,
            subsystems_executed=14,
            execution_time_ms=1000
        )
        assert result.stage_id == "stage1"
        assert result.stage_name == "entry"
        assert result.success is True
    
    def test_result_to_dict(self):
        result = ScheduleResult(
            stage_id="stage1",
            stage_name="entry",
            success=True,
            subsystems_executed=14,
            execution_time_ms=1000
        )
        d = result.to_dict()
        assert d["stage_name"] == "entry"
        assert d["success"] is True
        assert d["subsystems_executed"] == 14


class TestSchedulerState:
    """Test scheduler state."""
    
    def test_state_creation(self):
        state = SchedulerState()
        assert state.status == SchedulerStatus.IDLE
        assert len(state.completed_stages) == 0
    
    def test_state_to_dict(self):
        state = SchedulerState()
        d = state.to_dict()
        assert d["status"] == "idle"
        assert d["replay_stable"] is True


class TestMESScheduler:
    """Test MES scheduler."""
    
    def test_scheduler_creation(self):
        scheduler = MESScheduler()
        assert scheduler.scheduler_id is not None
        assert scheduler.state.status == SchedulerStatus.IDLE
    
    def test_initialize_graph(self):
        scheduler = MESScheduler()
        scheduler.initialize_graph()
        assert scheduler.schedule_graph is not None
        assert len(scheduler.schedule_graph.nodes) == 70
    
    def test_initialize_stages(self):
        scheduler = MESScheduler()
        scheduler.initialize_graph()
        scheduler.initialize_stages()
        assert len(scheduler.stages) == 5
        assert "entry" in scheduler.stages
        assert "exit" in scheduler.stages
    
    def test_initialize_context(self):
        scheduler = MESScheduler()
        context = ExecutionContext()
        scheduler.initialize_context(context)
        assert scheduler.execution_context is not None
    
    def test_execute_stage_entry(self):
        scheduler = MESScheduler()
        scheduler.initialize_graph()
        scheduler.initialize_stages()
        
        result = scheduler.execute_stage("entry")
        assert result.success is True
        assert result.stage_name == "entry"
        assert result.subsystems_executed == 14
    
    def test_execute_stage_invalid(self):
        scheduler = MESScheduler()
        scheduler.initialize_graph()
        scheduler.initialize_stages()
        
        result = scheduler.execute_stage("invalid_stage")
        assert result.success is False
        assert result.error_code == "INVALID_STAGE"
    
    def test_execute_pipeline(self):
        scheduler = MESScheduler()
        scheduler.initialize_graph()
        scheduler.initialize_stages()
        
        success = scheduler.execute_pipeline()
        assert success is True
        assert scheduler.state.status == SchedulerStatus.COMPLETED
        assert len(scheduler.state.completed_stages) == 5
    
    def test_get_stage(self):
        scheduler = MESScheduler()
        scheduler.initialize_graph()
        scheduler.initialize_stages()
        
        stage = scheduler.get_stage("entry")
        assert stage is not None
        assert stage.stage_type.value == "entry"
    
    def test_get_stage_result(self):
        scheduler = MESScheduler()
        scheduler.initialize_graph()
        scheduler.initialize_stages()
        scheduler.execute_stage("entry")
        
        result = scheduler.get_stage_result("entry")
        assert result is not None
        assert result.stage_name == "entry"
    
    def test_get_execution_state(self):
        scheduler = MESScheduler()
        state_dict = scheduler.get_execution_state()
        assert "scheduler_id" in state_dict
        assert "status" in state_dict
    
    def test_set_routing_strategy(self):
        scheduler = MESScheduler()
        scheduler.set_routing_strategy("persona_aware")
        assert scheduler.state.routing_strategy == "persona_aware"
    
    def test_validate_ready_fail_no_graph(self):
        scheduler = MESScheduler()
        passed, error = scheduler.validate_ready()
        assert passed is False
        assert "graph" in error.lower()
    
    def test_validate_ready_fail_no_stages(self):
        scheduler = MESScheduler()
        scheduler.initialize_graph()
        passed, error = scheduler.validate_ready()
        assert passed is False
        assert "stage" in error.lower()
    
    def test_validate_ready_fail_no_context(self):
        scheduler = MESScheduler()
        scheduler.initialize_graph()
        scheduler.initialize_stages()
        passed, error = scheduler.validate_ready()
        assert passed is False
        assert "context" in error.lower()
    
    def test_validate_ready_pass(self):
        scheduler = MESScheduler()
        scheduler.initialize_graph()
        scheduler.initialize_stages()
        scheduler.initialize_context(ExecutionContext())
        
        passed, error = scheduler.validate_ready()
        assert passed is True
    
    def test_validate_execution_completeness_pass(self):
        scheduler = MESScheduler()
        scheduler.initialize_graph()
        scheduler.initialize_stages()
        scheduler.execute_pipeline()
        
        passed, error = scheduler.validate_execution_completeness()
        assert passed is True
    
    def test_validate_execution_completeness_fail(self):
        scheduler = MESScheduler()
        scheduler.initialize_graph()
        scheduler.initialize_stages()
        scheduler.execute_stage("entry")
        
        passed, error = scheduler.validate_execution_completeness()
        assert passed is False


class TestSchedulerValidator:
    """Test scheduler validator."""
    
    def test_validate_scheduler_ready_pass(self):
        scheduler = MESScheduler()
        scheduler.initialize_graph()
        scheduler.initialize_stages()
        
        passed, error = SchedulerValidator.validate_scheduler_ready(scheduler)
        assert passed is True
    
    def test_validate_scheduler_ready_fail(self):
        scheduler = MESScheduler()
        passed, error = SchedulerValidator.validate_scheduler_ready(scheduler)
        assert passed is False
    
    def test_validate_stage_execution_pass(self):
        result = ScheduleResult(
            stage_id="s1",
            stage_name="entry",
            success=True,
            subsystems_executed=14,
            execution_time_ms=1000
        )
        passed, error = SchedulerValidator.validate_stage_execution(result)
        assert passed is True
    
    def test_validate_stage_execution_fail_not_success(self):
        result = ScheduleResult(
            stage_id="s1",
            stage_name="entry",
            success=False,
            subsystems_executed=0,
            execution_time_ms=0,
            error_code="FAILED"
        )
        passed, error = SchedulerValidator.validate_stage_execution(result)
        assert passed is False
    
    def test_validate_pipeline_execution_pass(self):
        scheduler = MESScheduler()
        scheduler.initialize_graph()
        scheduler.initialize_stages()
        scheduler.execute_pipeline()
        
        passed, error = SchedulerValidator.validate_pipeline_execution(scheduler)
        assert passed is True
    
    def test_validate_routing_correctness_pass(self):
        scheduler = MESScheduler()
        scheduler.initialize_graph()
        scheduler.initialize_stages()
        scheduler.initialize_context(ExecutionContext())
        
        stage = scheduler.get_stage("entry")
        passed, error = SchedulerValidator.validate_routing_correctness(scheduler, stage)
        assert passed is True
    
    def test_scheduler_all_stages_created(self):
        scheduler = MESScheduler()
        scheduler.initialize_graph()
        scheduler.initialize_stages()
        
        expected_stages = ["entry", "pre_verification", "execution", "post_verification", "exit"]
        for stage_name in expected_stages:
            assert stage_name in scheduler.stages
    
    def test_scheduler_stage_results_updated(self):
        scheduler = MESScheduler()
        scheduler.initialize_graph()
        scheduler.initialize_stages()
        
        scheduler.execute_stage("entry")
        assert "entry" in scheduler.state.stage_results
        result = scheduler.get_stage_result("entry")
        assert result is not None
    
    def test_scheduler_completed_stages_tracking(self):
        scheduler = MESScheduler()
        scheduler.initialize_graph()
        scheduler.initialize_stages()
        
        scheduler.execute_stage("entry")
        assert "entry" in scheduler.state.completed_stages
        assert len(scheduler.state.completed_stages) == 1
    
    def test_scheduler_status_transitions(self):
        scheduler = MESScheduler()
        scheduler.initialize_graph()
        scheduler.initialize_stages()
        
        assert scheduler.state.status == SchedulerStatus.IDLE
        scheduler.execute_stage("entry")
        assert scheduler.state.status == SchedulerStatus.RUNNING
    
    def test_scheduler_pipeline_all_stages_executed(self):
        scheduler = MESScheduler()
        scheduler.initialize_graph()
        scheduler.initialize_stages()
        
        success = scheduler.execute_pipeline()
        assert success is True
        
        expected_stages = {"entry", "pre_verification", "execution", "post_verification", "exit"}
        executed = set(scheduler.state.completed_stages)
        assert executed == expected_stages
    
    def test_scheduler_stage_subsystem_counts(self):
        scheduler = MESScheduler()
        scheduler.initialize_graph()
        scheduler.initialize_stages()
        
        for stage_name, stage in scheduler.stages.items():
            assert len(stage.subsystems) == 14
    
    def test_scheduler_all_stages_have_metadata(self):
        scheduler = MESScheduler()
        scheduler.initialize_graph()
        scheduler.initialize_stages()
        
        for stage_name, stage in scheduler.stages.items():
            assert stage.metadata is not None
            assert stage.metadata.execution_order >= 0
            assert stage.metadata.timeout_ms > 0
