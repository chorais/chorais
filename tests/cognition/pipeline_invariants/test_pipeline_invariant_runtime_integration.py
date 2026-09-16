"""Test suite for pipeline_invariant_runtime_integration.py - PWI 1.0 runtime."""

import pytest
from cognition.pipeline_invariants.pipeline_invariant_runtime_integration import (
    PipelineInvariantLogEntry, PipelineViolationLogEntry, PipelineInvariantGraphLogEntry,
    PipelineInvariantLog, PipelineViolationLog, PipelineInvariantGraphLog,
    PipelineInvariantExecutor, ReplayStablePipelineInvariantExecutor
)
from cognition.pipeline_invariants.pipeline_invariant_engine import (
    PipelineInvariantChecker, InvariantResult, InvariantSeverity
)


class TestPipelineInvariantLogEntry:
    """Test invariant log entry."""
    
    def test_log_entry_creation(self):
        entry = PipelineInvariantLogEntry(
            stage_id="CIC",
            invariant_name="test",
            phase="pre_execution",
            passed=True
        )
        
        assert entry.stage_id == "CIC"
        assert entry.passed is True


class TestPipelineViolationLogEntry:
    """Test violation log entry."""
    
    def test_violation_log_entry_creation(self):
        entry = PipelineViolationLogEntry(
            violation_id="v123",
            stage_id="CIC",
            invariant_name="test",
            severity="critical",
            error_code="PWI_001",
            error_message="Test"
        )
        
        assert entry.violation_id == "v123"
        assert entry.severity == "critical"


class TestPipelineInvariantGraphLogEntry:
    """Test graph log entry."""
    
    def test_graph_log_entry_creation(self):
        entry = PipelineInvariantGraphLogEntry(
            stage_count=10,
            topological_order=["CIC", "CRC"],
            is_acyclic=True,
            is_deterministic=True
        )
        
        assert entry.stage_count == 10
        assert entry.is_acyclic is True


class TestPipelineInvariantExecutor:
    """Test pipeline invariant executor."""
    
    def test_executor_creation(self):
        executor = PipelineInvariantExecutor()
        
        assert executor.engine is not None
        assert len(executor.invariant_log.entries) == 0
    
    def test_executor_check_all_passing(self):
        executor = PipelineInvariantExecutor()
        
        all_passed, violations = executor.check_pipeline_invariants({})
        
        assert all_passed is True
        assert violations is None
    
    def test_executor_with_failures(self):
        executor = PipelineInvariantExecutor()
        
        class FailingChecker(PipelineInvariantChecker):
            def check_pre_execution(self, context):
                return InvariantResult(
                    stage_id=self.stage_id,
                    invariant_name="failing",
                    passed=False,
                    severity=InvariantSeverity.CRITICAL,
                    error_code="PWI_001",
                    error_message="Test failure"
                )
            
            def check_post_execution(self, context):
                return InvariantResult(
                    stage_id=self.stage_id,
                    invariant_name="failing_post",
                    passed=True
                )
        
        executor.engine.register_checker("CIC", FailingChecker("CIC"))
        
        all_passed, violations = executor.check_pipeline_invariants({})
        
        assert all_passed is False
        assert violations is not None
        assert violations.violation_count() > 0
    
    def test_executor_get_audit_trail(self):
        executor = PipelineInvariantExecutor()
        executor.check_pipeline_invariants({})
        
        trail = executor.get_audit_trail()
        
        assert "invariant_log" in trail
        assert "violation_log" in trail
        assert "graph_log" in trail
    
    def test_executor_get_violations(self):
        executor = PipelineInvariantExecutor()
        executor.check_pipeline_invariants({})
        
        violations = executor.get_violations()
        assert violations is not None
    
    def test_executor_has_critical_violations(self):
        executor = PipelineInvariantExecutor()
        executor.check_pipeline_invariants({})
        
        assert executor.has_critical_violations() is False
    
    def test_executor_get_blocking_violations(self):
        executor = PipelineInvariantExecutor()
        executor.check_pipeline_invariants({})
        
        blocking = executor.get_blocking_violations()
        assert isinstance(blocking, list)


class TestReplayStablePipelineInvariantExecutor:
    """Test replay-stable executor."""
    
    def test_replay_stable_creation(self):
        executor = ReplayStablePipelineInvariantExecutor()
        
        assert executor.replay_count == 0
    
    def test_first_replay_check(self):
        executor = ReplayStablePipelineInvariantExecutor()
        
        is_stable, error = executor.check_replay_stable({})
        
        assert is_stable is True
        assert error is None
    
    def test_multiple_replays_deterministic(self):
        executor = ReplayStablePipelineInvariantExecutor()
        
        # First execution
        is_stable, error = executor.check_replay_stable({})
        assert is_stable is True
        
        # Second execution
        is_stable, error = executor.check_replay_stable({})
        assert is_stable is True
        
        # Verify replay count
        assert executor.replay_count == 2
    
    def test_get_replay_statistics(self):
        executor = ReplayStablePipelineInvariantExecutor()
        
        executor.check_replay_stable({})
        executor.check_replay_stable({})
        
        stats = executor.get_replay_statistics()
        
        assert stats["replay_count"] == 2
        assert stats["first_execution_order"] is not None


@pytest.mark.slow
class TestPipelineInvariantRuntimeIntegration:
    """Integration tests for runtime integration."""
    
    def test_full_execution_workflow(self):
        executor = PipelineInvariantExecutor()
        
        context = {"pipeline_id": "test_pipeline", "execution_id": "exec_1"}
        
        all_passed, violations = executor.check_pipeline_invariants(context)
        
        # Verify logging
        invariant_logs = executor.get_invariant_log()
        assert len(invariant_logs) == 20  # 10 stages * 2 phases
        
        # Verify graph log
        graph_logs = executor.get_graph_log()
        assert len(graph_logs) == 1  # Should log graph on first check
    
    def test_replay_stable_workflow(self):
        executor = ReplayStablePipelineInvariantExecutor()
        
        context = {"test": "data"}
        
        # Multiple replays
        for i in range(3):
            is_stable, error = executor.check_replay_stable(context)
            assert is_stable is True
        
        # Verify determinism
        assert executor.replay_count == 3
        stats = executor.get_replay_statistics()
        assert stats["is_deterministic"] is True
    
    def test_executor_with_custom_checkers(self):
        executor = PipelineInvariantExecutor()
        
        class CustomChecker(PipelineInvariantChecker):
            def __init__(self, stage_id, fail_on_stage=None):
                super().__init__(stage_id)
                self.fail_on_stage = fail_on_stage
            
            def check_pre_execution(self, context):
                if self.stage_id == self.fail_on_stage:
                    return InvariantResult(
                        stage_id=self.stage_id,
                        invariant_name="custom_check",
                        passed=False,
                        severity=InvariantSeverity.HIGH,
                        error_code="CUSTOM_001"
                    )
                return InvariantResult(
                    stage_id=self.stage_id,
                    invariant_name="custom_check",
                    passed=True
                )
            
            def check_post_execution(self, context):
                return InvariantResult(
                    stage_id=self.stage_id,
                    invariant_name="custom_check_post",
                    passed=True
                )
        
        # Register custom checkers
        executor.engine.register_checker("CIC", CustomChecker("CIC", fail_on_stage="CIC"))
        executor.engine.register_checker("CRC", CustomChecker("CRC"))
        
        all_passed, violations = executor.check_pipeline_invariants({})
        
        # Should have failures
        assert all_passed is False
        assert violations is not None
        
        # Check violation logging
        violation_logs = executor.get_violation_log()
        assert len(violation_logs) >= 1
    
    def test_full_audit_trail(self):
        executor = PipelineInvariantExecutor()
        executor.check_pipeline_invariants({})
        
        trail = executor.get_audit_trail()
        
        # All components should have logs
        assert trail["invariant_log"] is not None
        assert trail["violation_log"] is not None
        assert trail["graph_log"] is not None
        
        # Verify structure
        assert len(trail["invariant_log"]) > 0
        assert len(trail["graph_log"]) > 0
