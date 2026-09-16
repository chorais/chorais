"""Test suite for pipeline_invariant_engine.py - PWI 1.0 engine."""

import pytest
from cognition.pipeline_invariants.pipeline_invariant_engine import (
    InvariantPhase, InvariantSeverity, InvariantResult, PipelineInvariantCheckResult,
    PipelineInvariantChecker, PipelineInvariantEngine, SeverityEscalator,
    PipelineInvariantAggregator
)


class TestInvariantResult:
    """Test invariant result class."""
    
    def test_result_creation(self):
        result = InvariantResult(
            stage_id="CIC",
            invariant_name="test_invariant",
            passed=True
        )
        
        assert result.stage_id == "CIC"
        assert result.invariant_name == "test_invariant"
        assert result.passed is True


class TestPipelineInvariantCheckResult:
    """Test check result class."""
    
    def test_check_result_creation(self):
        result = PipelineInvariantCheckResult(phase=InvariantPhase.PRE_EXECUTION)
        
        assert result.phase == InvariantPhase.PRE_EXECUTION
        assert result.all_passed is True
        assert result.failure_count == 0


class TestPipelineInvariantChecker:
    """Test custom invariant checker."""
    
    def test_custom_checker_pre_execution(self):
        class CustomChecker(PipelineInvariantChecker):
            def check_pre_execution(self, context):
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
        
        checker = CustomChecker("CIC")
        result = checker.check_pre_execution({})
        
        assert result.passed is True


class TestPipelineInvariantEngine:
    """Test pipeline invariant engine."""
    
    def test_engine_creation(self):
        engine = PipelineInvariantEngine()
        
        assert engine.graph is not None
        assert engine.ordering is not None
        assert len(engine.checkers) == 10
    
    def test_engine_pre_execution(self):
        engine = PipelineInvariantEngine()
        result = engine.check_pre_execution({})
        
        assert result.phase == InvariantPhase.PRE_EXECUTION
        assert result.all_passed is True
        assert len(result.results) == 10
    
    def test_engine_post_execution(self):
        engine = PipelineInvariantEngine()
        result = engine.check_post_execution({})
        
        assert result.phase == InvariantPhase.POST_EXECUTION
        assert result.all_passed is True
        assert len(result.results) == 10
    
    def test_engine_full_pipeline(self):
        engine = PipelineInvariantEngine()
        pre_result, post_result = engine.check_full_pipeline({})
        
        assert pre_result.phase == InvariantPhase.PRE_EXECUTION
        assert post_result.phase == InvariantPhase.POST_EXECUTION
        assert pre_result.all_passed is True
        assert post_result.all_passed is True
    
    def test_engine_register_custom_checker(self):
        engine = PipelineInvariantEngine()
        
        class CustomChecker(PipelineInvariantChecker):
            def check_pre_execution(self, context):
                return InvariantResult(
                    stage_id=self.stage_id,
                    invariant_name="custom",
                    passed=False,
                    severity=InvariantSeverity.CRITICAL
                )
            
            def check_post_execution(self, context):
                return InvariantResult(
                    stage_id=self.stage_id,
                    invariant_name="custom_post",
                    passed=True
                )
        
        valid, error = engine.register_checker("CIC", CustomChecker("CIC"))
        assert valid is True
        
        result = engine.check_pre_execution({})
        assert result.all_passed is False
        assert result.failure_count == 1
    
    def test_engine_is_deterministic(self):
        engine = PipelineInvariantEngine()
        
        assert engine.is_deterministic() is True


class TestSeverityEscalator:
    """Test severity escalator."""
    
    def test_escalate_low_to_medium_in_critical_path(self):
        result = InvariantResult(
            stage_id="CIC",
            invariant_name="test",
            passed=False,
            severity=InvariantSeverity.LOW
        )
        
        escalated = SeverityEscalator.escalate_severity(result, {})
        assert escalated == InvariantSeverity.MEDIUM
    
    def test_escalate_to_critical_for_frozen_contract(self):
        result = InvariantResult(
            stage_id="CIC",
            invariant_name="test",
            passed=False,
            severity=InvariantSeverity.LOW
        )
        
        escalated = SeverityEscalator.escalate_severity(
            result,
            {"involves_frozen_contract": True}
        )
        assert escalated == InvariantSeverity.CRITICAL


class TestPipelineInvariantAggregator:
    """Test invariant aggregator."""
    
    def test_aggregate_all_passed(self):
        result1 = InvariantResult("CIC", "test1", True)
        result2 = InvariantResult("CRC", "test2", True)
        
        pre_result = PipelineInvariantCheckResult(
            phase=InvariantPhase.PRE_EXECUTION,
            results=[result1]
        )
        post_result = PipelineInvariantCheckResult(
            phase=InvariantPhase.POST_EXECUTION,
            results=[result2]
        )
        
        aggregated = PipelineInvariantAggregator.aggregate_results(pre_result, post_result)
        
        assert aggregated["total_checks"] == 2
        assert aggregated["failed"] == 0
        assert aggregated["all_passed"] is True
    
    def test_aggregate_with_failures(self):
        result1 = InvariantResult("CIC", "test1", True)
        result2 = InvariantResult(
            "CRC", "test2", False,
            severity=InvariantSeverity.CRITICAL
        )
        
        pre_result = PipelineInvariantCheckResult(
            phase=InvariantPhase.PRE_EXECUTION,
            results=[result1]
        )
        post_result = PipelineInvariantCheckResult(
            phase=InvariantPhase.POST_EXECUTION,
            results=[result2]
        )
        
        aggregated = PipelineInvariantAggregator.aggregate_results(pre_result, post_result)
        
        assert aggregated["total_checks"] == 2
        assert aggregated["failed"] == 1
        assert aggregated["critical_failures"] == 1
        assert aggregated["all_passed"] is False


@pytest.mark.slow
class TestPipelineInvariantEngineIntegration:
    """Integration tests for pipeline engine."""
    
    def test_engine_ordering_consistency(self):
        engine1 = PipelineInvariantEngine()
        engine2 = PipelineInvariantEngine()
        
        pre_order1 = engine1.get_ordering().get_pre_execution_order()
        pre_order2 = engine2.get_ordering().get_pre_execution_order()
        
        assert pre_order1 == pre_order2
    
    def test_engine_full_execution_sequence(self):
        engine = PipelineInvariantEngine()
        
        pre_result, post_result = engine.check_full_pipeline({})
        
        # Pre-execution should check CIC first
        assert pre_result.results[0].stage_id == "CIC"
        
        # Post-execution should check CEG first (reverse order)
        assert post_result.results[0].stage_id == "CEG"
    
    def test_engine_with_multiple_failures(self):
        engine = PipelineInvariantEngine()
        
        class FailingChecker(PipelineInvariantChecker):
            def check_pre_execution(self, context):
                return InvariantResult(
                    stage_id=self.stage_id,
                    invariant_name="failing",
                    passed=False,
                    severity=InvariantSeverity.HIGH
                )
            
            def check_post_execution(self, context):
                return InvariantResult(
                    stage_id=self.stage_id,
                    invariant_name="failing_post",
                    passed=True
                )
        
        # Register failing checkers for multiple stages
        engine.register_checker("CIC", FailingChecker("CIC"))
        engine.register_checker("CRC", FailingChecker("CRC"))
        
        pre_result = engine.check_pre_execution({})
        
        assert pre_result.all_passed is False
        assert pre_result.failure_count == 2
