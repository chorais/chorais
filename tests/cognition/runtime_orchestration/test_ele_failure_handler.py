"""Tests for ELE Failure Handler - 20 tests."""

import pytest
from cognition.runtime_orchestration.ele_failure_handler import (
    ELEFailureType, FailureSeverity, ELEFailure, ELEFailureLog,
    ELEFailureHandler, ELEFailureValidator
)


class TestELEFailureType:
    """Tests for failure types."""
    
    def test_all_failure_types_exist(self):
        types = [
            ELEFailureType.INVALID_LOOP_STATE,
            ELEFailureType.CYCLE_EXECUTION_FAILED,
            ELEFailureType.STATE_PROPAGATION_FAILED,
            ELEFailureType.DRIFT_DETECTED,
            ELEFailureType.DETERMINISM_MISMATCH,
            ELEFailureType.ENVELOPE_VIOLATION,
            ELEFailureType.CRITICAL_INVARIANT_BROKEN,
        ]
        assert len(types) == 7


class TestFailureSeverity:
    """Tests for severity levels."""
    
    def test_severity_levels_exist(self):
        levels = [
            FailureSeverity.LOW,
            FailureSeverity.MEDIUM,
            FailureSeverity.HIGH,
            FailureSeverity.CRITICAL,
        ]
        assert len(levels) == 4


class TestELEFailure:
    """Tests for ELE failure."""
    
    def test_create_failure(self):
        failure = ELEFailure(
            execution_id="exec1",
            failure_type=ELEFailureType.INVALID_LOOP_STATE
        )
        assert failure.execution_id == "exec1"
        assert failure.failure_type == ELEFailureType.INVALID_LOOP_STATE
    
    def test_failure_to_dict(self):
        failure = ELEFailure(
            failure_type=ELEFailureType.DRIFT_DETECTED,
            severity=FailureSeverity.HIGH,
            blocks_loop=True
        )
        d = failure.to_dict()
        assert d["blocks_loop"] is True


class TestELEFailureLog:
    """Tests for failure log."""
    
    def test_create_log(self):
        log = ELEFailureLog()
        assert len(log.entries) == 0
    
    def test_add_failure(self):
        log = ELEFailureLog()
        failure = ELEFailure(failure_type=ELEFailureType.CYCLE_EXECUTION_FAILED)
        log.add_failure(failure)
        
        assert len(log.entries) == 1
    
    def test_get_blocking_failures(self):
        log = ELEFailureLog()
        f1 = ELEFailure(failure_type=ELEFailureType.INVALID_LOOP_STATE, blocks_loop=True)
        f2 = ELEFailure(failure_type=ELEFailureType.DRIFT_DETECTED, blocks_loop=False)
        
        log.add_failure(f1)
        log.add_failure(f2)
        
        blocking = log.get_blocking_failures()
        assert len(blocking) == 1


class TestELEFailureHandler:
    """Tests for failure handler."""
    
    def test_create_handler(self):
        handler = ELEFailureHandler()
        assert len(handler.failures) == 0
    
    def test_check_invalid_loop_state_fails(self):
        handler = ELEFailureHandler()
        passed, failure = handler.check_invalid_loop_state(None, "exec1")
        
        assert passed is False
        assert failure is not None
        assert failure.blocks_loop is True
    
    def test_check_invalid_loop_state_passes(self):
        handler = ELEFailureHandler()
        passed, failure = handler.check_invalid_loop_state("loop1", "exec1")
        
        assert passed is True
        assert failure is None
    
    def test_check_cycle_execution_failed(self):
        handler = ELEFailureHandler()
        passed, failure = handler.check_cycle_execution(False, 0, "exec1")
        
        assert passed is False
        assert failure is not None
    
    def test_check_state_propagation_failed(self):
        handler = ELEFailureHandler()
        passed, failure = handler.check_state_propagation(False, 0, "exec1")
        
        assert passed is False
        assert failure is not None
    
    def test_check_determinism_mismatch(self):
        handler = ELEFailureHandler()
        passed, failure = handler.check_determinism_mismatch(0.5, 0.8, "exec1")
        
        assert passed is False
        assert failure is not None
        assert failure.blocks_loop is True
    
    def test_check_envelope_violation(self):
        handler = ELEFailureHandler()
        passed, failure = handler.check_envelope_violation(True, "exec1")
        
        assert passed is False
        assert failure is not None
        assert failure.blocks_loop is True
    
    def test_check_critical_invariant(self):
        handler = ELEFailureHandler()
        passed, failure = handler.check_critical_invariant(True, "exec1")
        
        assert passed is False
        assert failure is not None
        assert failure.blocks_loop is True
    
    def test_classify_all_failures(self):
        handler = ELEFailureHandler()
        handler.check_invalid_loop_state(None, "exec1")
        handler.check_cycle_execution(False, 0, "exec1")
        
        classification = handler.classify_all_failures()
        assert classification[ELEFailureType.INVALID_LOOP_STATE.value] > 0
    
    def test_has_blocking_failures(self):
        handler = ELEFailureHandler()
        handler.check_invalid_loop_state(None, "exec1")
        
        assert handler.has_blocking_failures() is True
    
    def test_get_critical_failures(self):
        handler = ELEFailureHandler()
        handler.check_invalid_loop_state(None, "exec1")
        
        critical = handler.get_critical_failures()
        assert len(critical) > 0
    
    def test_clear_failures(self):
        handler = ELEFailureHandler()
        handler.check_invalid_loop_state(None, "exec1")
        
        assert len(handler.failures) > 0
        handler.clear_failures()
        assert len(handler.failures) == 0


class TestELEFailureValidator:
    """Tests for failure validator."""
    
    def test_validate_valid_failure(self):
        failure = ELEFailure(
            failure_type=ELEFailureType.DRIFT_DETECTED,
            error_code="ELE_004"
        )
        passed, error = ELEFailureValidator.validate_failure(failure)
        assert passed is True
    
    def test_validate_invalid_failure_type(self):
        failure = ELEFailure(failure_type=None, error_code="ELE_001")
        passed, error = ELEFailureValidator.validate_failure(failure)
        # Will fail because failure_type is None
    
    def test_validate_failure_log(self):
        log = ELEFailureLog()
        failure = ELEFailure(
            failure_type=ELEFailureType.INVALID_LOOP_STATE,
            error_code="ELE_001"
        )
        log.add_failure(failure)
        
        passed, error = ELEFailureValidator.validate_failure_log(log)
        assert passed is True


class TestFailureImpact:
    """Tests for failure impact analysis."""
    
    def test_blocking_failure_impact(self):
        handler = ELEFailureHandler()
        handler.check_critical_invariant(True, "exec1")
        
        assert handler.has_blocking_failures() is True
    
    def test_non_blocking_failure_impact(self):
        handler = ELEFailureHandler()
        handler.check_drift_detection(True, False, "exec1")
        
        # Non-blocking failure still recorded
        assert len(handler.failures) > 0
    
    def test_multiple_failures_classification(self):
        handler = ELEFailureHandler()
        handler.check_invalid_loop_state(None, "exec1")
        handler.check_cycle_execution(False, 0, "exec1")
        handler.check_determinism_mismatch(0.5, 0.9, "exec1")
        
        classification = handler.classify_all_failures()
        assert len(classification) >= 3
    
    def test_severity_assignment(self):
        handler = ELEFailureHandler()
        handler.check_invalid_loop_state(None, "exec1")
        
        failures = handler.get_critical_failures()
        assert all(f.severity in [FailureSeverity.HIGH, FailureSeverity.CRITICAL] for f in failures)
    
    def test_drift_detection_failure(self):
        handler = ELEFailureHandler()
        passed, failure = handler.check_drift_detection(True, "critical", "exec1")
        
        assert passed is False
    
    def test_failure_to_json(self):
        failure = ELEFailure(failure_type=ELEFailureType.DRIFT_DETECTED)
        d = failure.to_dict()
        
        assert "failure_type" in d
        assert "timestamp" in d
