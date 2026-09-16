"""Tests for ODE Failure Handler - 30 tests."""

import pytest
from cognition.runtime_orchestration.ode_failure_handler import (
    ODEFailureType, FailureSeverity, ODEFailure, ODEFailureLog, ODEFailureHandler, ODEFailureValidator
)


class TestODEFailureType:
    """Tests for ODE failure types."""
    
    def test_all_failure_types(self):
        types = [
            ODEFailureType.DETERMINISM_BELOW_THRESHOLD,
            ODEFailureType.REPLAY_ALIGNMENT_FAILED,
            ODEFailureType.DRIFT_EXCEEDS_THRESHOLD,
            ODEFailureType.INVARIANT_VIOLATION,
            ODEFailureType.ENVELOPE_MISMATCH,
            ODEFailureType.ROUTING_DETERMINISM_FAILURE,
            ODEFailureType.SCHEDULING_DETERMINISM_FAILURE,
        ]
        assert len(types) == 7


class TestFailureSeverity:
    """Tests for failure severity."""
    
    def test_all_severity_levels(self):
        levels = [
            FailureSeverity.LOW,
            FailureSeverity.MEDIUM,
            FailureSeverity.HIGH,
            FailureSeverity.CRITICAL,
        ]
        assert len(levels) == 4


class TestODEFailure:
    """Tests for ODE failure."""
    
    def test_create_failure(self):
        failure = ODEFailure(execution_id="exec1", failure_type=ODEFailureType.DETERMINISM_BELOW_THRESHOLD)
        assert failure.execution_id == "exec1"
        assert failure.failure_type == ODEFailureType.DETERMINISM_BELOW_THRESHOLD
    
    def test_failure_to_dict(self):
        failure = ODEFailure(failure_type=ODEFailureType.ENVELOPE_MISMATCH, severity=FailureSeverity.CRITICAL)
        d = failure.to_dict()
        assert d["failure_type"] == "envelope_mismatch"
        assert d["severity"] == "critical"


class TestODEFailureLog:
    """Tests for ODE failure log."""
    
    def test_create_log(self):
        log = ODEFailureLog()
        assert len(log.entries) == 0
    
    def test_add_failure(self):
        log = ODEFailureLog()
        failure = ODEFailure(failure_type=ODEFailureType.DETERMINISM_BELOW_THRESHOLD)
        log.add_failure(failure)
        assert len(log.entries) == 1
    
    def test_get_blocking_failures(self):
        log = ODEFailureLog()
        f1 = ODEFailure(failure_type=ODEFailureType.DETERMINISM_BELOW_THRESHOLD, blocks_pipeline=True)
        f2 = ODEFailure(failure_type=ODEFailureType.ROUTING_DETERMINISM_FAILURE, blocks_pipeline=False)
        log.add_failure(f1)
        log.add_failure(f2)
        
        blocking = log.get_blocking_failures()
        assert len(blocking) == 1


class TestODEFailureHandler:
    """Tests for ODE failure handler."""
    
    def test_create_handler(self):
        handler = ODEFailureHandler()
        assert len(handler.failures) == 0
    
    def test_check_determinism_threshold_pass(self):
        handler = ODEFailureHandler()
        passed, failure = handler.check_determinism_threshold(0.95, 0.80, "exec1", 0)
        assert passed is True
        assert failure is None
    
    def test_check_determinism_threshold_fail(self):
        handler = ODEFailureHandler()
        passed, failure = handler.check_determinism_threshold(0.70, 0.80, "exec1", 0)
        assert passed is False
        assert failure is not None
        assert failure.blocks_pipeline is True
    
    def test_check_replay_alignment_pass(self):
        handler = ODEFailureHandler()
        passed, failure = handler.check_replay_alignment(0.95, 0.90, "exec1", 0)
        assert passed is True
    
    def test_check_replay_alignment_fail(self):
        handler = ODEFailureHandler()
        passed, failure = handler.check_replay_alignment(0.85, 0.90, "exec1", 0)
        assert passed is False
        assert failure is not None
    
    def test_check_drift_threshold_pass(self):
        handler = ODEFailureHandler()
        passed, failure = handler.check_drift_threshold(0.10, 0.50, "exec1", 0)
        assert passed is True
    
    def test_check_drift_threshold_fail(self):
        handler = ODEFailureHandler()
        passed, failure = handler.check_drift_threshold(0.60, 0.50, "exec1", 0)
        assert passed is False
        assert failure is not None
    
    def test_check_invariant_violation_no_violation(self):
        handler = ODEFailureHandler()
        passed, failure = handler.check_invariant_violation(False, "routing", "exec1", 0)
        assert passed is True
    
    def test_check_invariant_violation(self):
        handler = ODEFailureHandler()
        passed, failure = handler.check_invariant_violation(True, "routing", "exec1", 0)
        assert passed is False
        assert failure is not None
        assert failure.blocks_pipeline is True
    
    def test_check_envelope_mismatch_match(self):
        handler = ODEFailureHandler()
        passed, failure = handler.check_envelope_mismatch(True, "exec1", 0)
        assert passed is True
    
    def test_check_envelope_mismatch(self):
        handler = ODEFailureHandler()
        passed, failure = handler.check_envelope_mismatch(False, "exec1", 0)
        assert passed is False
        assert failure is not None
    
    def test_check_routing_determinism_ok(self):
        handler = ODEFailureHandler()
        passed, failure = handler.check_routing_determinism(True, "exec1", 0)
        assert passed is True
    
    def test_check_routing_determinism_fail(self):
        handler = ODEFailureHandler()
        passed, failure = handler.check_routing_determinism(False, "exec1", 0)
        assert passed is False
        assert failure is not None
        assert failure.blocks_pipeline is False
    
    def test_check_scheduling_determinism_ok(self):
        handler = ODEFailureHandler()
        passed, failure = handler.check_scheduling_determinism(True, "exec1", 0)
        assert passed is True
    
    def test_check_scheduling_determinism_fail(self):
        handler = ODEFailureHandler()
        passed, failure = handler.check_scheduling_determinism(False, "exec1", 0)
        assert passed is False
        assert failure is not None
    
    def test_has_blocking_failures_none(self):
        handler = ODEFailureHandler()
        assert handler.has_blocking_failures() is False
    
    def test_has_blocking_failures_some(self):
        handler = ODEFailureHandler()
        handler.check_determinism_threshold(0.70, 0.80, "exec1", 0)
        assert handler.has_blocking_failures() is True
    
    def test_get_critical_failures(self):
        handler = ODEFailureHandler()
        handler.check_determinism_threshold(0.40, 0.80, "exec1", 0)
        handler.check_replay_alignment(0.95, 0.90, "exec1", 0)
        critical = handler.get_critical_failures()
        assert len(critical) >= 1
    
    def test_clear_failures(self):
        handler = ODEFailureHandler()
        handler.check_determinism_threshold(0.70, 0.80, "exec1", 0)
        assert len(handler.failures) > 0
        handler.clear_failures()
        assert len(handler.failures) == 0


class TestFailureValidator:
    """Tests for failure validator."""
    
    def test_validate_valid_failure(self):
        failure = ODEFailure(
            failure_type=ODEFailureType.DETERMINISM_BELOW_THRESHOLD,
            error_code="ODE_001"
        )
        passed, error = ODEFailureValidator.validate_failure(failure)
        assert passed is True
    
    def test_validate_invalid_no_code(self):
        failure = ODEFailure(
            failure_type=ODEFailureType.DETERMINISM_BELOW_THRESHOLD,
            error_code=""
        )
        passed, error = ODEFailureValidator.validate_failure(failure)
        assert passed is False
    
    def test_validate_failure_log_valid(self):
        log = ODEFailureLog()
        failure = ODEFailure(
            failure_type=ODEFailureType.DETERMINISM_BELOW_THRESHOLD,
            error_code="ODE_001"
        )
        log.add_failure(failure)
        passed, error = ODEFailureValidator.validate_failure_log(log)
        assert passed is True


class TestFailureAdvanced:
    """Advanced failure handler tests."""
    
    def test_all_failure_types_checkable(self):
        handler = ODEFailureHandler()
        
        # Check each failure type
        handler.check_determinism_threshold(0.7, 0.8, "exec1", 0)
        handler.check_replay_alignment(0.8, 0.9, "exec1", 0)
        handler.check_drift_threshold(0.6, 0.5, "exec1", 0)
        handler.check_invariant_violation(True, "routing", "exec1", 0)
        handler.check_envelope_mismatch(False, "exec1", 0)
        handler.check_routing_determinism(False, "exec1", 0)
        handler.check_scheduling_determinism(False, "exec1", 0)
        
        assert len(handler.failures) >= 7
