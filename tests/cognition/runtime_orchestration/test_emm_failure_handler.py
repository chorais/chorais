"""Tests for EMM Failure Handler - 30 tests."""

import pytest
from cognition.runtime_orchestration.emm_failure_handler import (
    EMMFailure, EMMFailureLog, EMMFailureHandler, EMMFailureType, FailureSeverity,
    EMMFailureValidator
)


class TestEMMFailureCreation:
    """Tests for failure creation."""
    
    def test_create_failure(self):
        failure = EMMFailure(
            failure_type=EMMFailureType.INVALID_MODE,
            error_code="EMM_001",
            error_message="Mode is invalid"
        )
        assert failure.failure_type == EMMFailureType.INVALID_MODE
    
    def test_failure_to_dict(self):
        failure = EMMFailure(
            execution_id="exec1",
            failure_type=EMMFailureType.INVALID_MODE,
            severity=FailureSeverity.CRITICAL,
            error_code="EMM_001",
            error_message="Invalid mode"
        )
        d = failure.to_dict()
        assert d["failure_type"] == "invalid_mode"
        assert d["severity"] == "critical"


class TestFailureTypes:
    """Tests for failure types."""
    
    def test_all_failure_types_exist(self):
        types = [
            EMMFailureType.INVALID_MODE,
            EMMFailureType.CONFLICTING_MODES,
            EMMFailureType.UNSAFE_MODE_SELECTION,
            EMMFailureType.DETERMINISM_THRESHOLD_BREACH,
            EMMFailureType.PROVIDER_CERTIFICATION_FAILURE,
            EMMFailureType.MODE_ENFORCEMENT_FAILURE,
        ]
        assert len(types) == 6


class TestFailureSeverity:
    """Tests for failure severity."""
    
    def test_severity_levels(self):
        assert FailureSeverity.LOW.value == "low"
        assert FailureSeverity.MEDIUM.value == "medium"
        assert FailureSeverity.HIGH.value == "high"
        assert FailureSeverity.CRITICAL.value == "critical"


class TestEMMFailureLog:
    """Tests for failure log."""
    
    def test_create_log(self):
        log = EMMFailureLog()
        assert len(log.entries) == 0
    
    def test_add_failure_to_log(self):
        log = EMMFailureLog()
        failure = EMMFailure(
            failure_type=EMMFailureType.INVALID_MODE,
            error_code="EMM_001",
            error_message="Test"
        )
        log.add_failure(failure)
        assert len(log.entries) == 1
    
    def test_get_blocking_failures(self):
        log = EMMFailureLog()
        failure1 = EMMFailure(
            failure_type=EMMFailureType.INVALID_MODE,
            error_code="EMM_001",
            error_message="Test",
            blocks_orchestration=True
        )
        failure2 = EMMFailure(
            failure_type=EMMFailureType.CONFLICTING_MODES,
            error_code="EMM_002",
            error_message="Test",
            blocks_orchestration=False
        )
        log.add_failure(failure1)
        log.add_failure(failure2)
        
        blocking = log.get_blocking_failures()
        assert len(blocking) == 1
    
    def test_get_critical_failures(self):
        log = EMMFailureLog()
        failure1 = EMMFailure(
            failure_type=EMMFailureType.INVALID_MODE,
            error_code="EMM_001",
            error_message="Test",
            severity=FailureSeverity.CRITICAL
        )
        log.add_failure(failure1)
        
        critical = log.get_critical_failures()
        assert len(critical) == 1


class TestEMMFailureHandler:
    """Tests for failure handler."""
    
    def test_create_handler(self):
        handler = EMMFailureHandler()
        assert len(handler.failures) == 0
    
    def test_check_invalid_mode_fails(self):
        handler = EMMFailureHandler()
        passed, failure = handler.check_invalid_mode(None, "exec1")
        
        assert passed is False
        assert failure is not None
        assert failure.blocks_orchestration is True
    
    def test_check_invalid_mode_passes(self):
        handler = EMMFailureHandler()
        passed, failure = handler.check_invalid_mode("normal", "exec1")
        
        assert passed is True
        assert failure is None
    
    def test_check_conflicting_modes(self):
        handler = EMMFailureHandler()
        passed, failure = handler.check_conflicting_modes(["normal", "stress_test"], "exec1")
        
        assert passed is False
        assert failure is not None
    
    def test_check_no_conflicting_modes(self):
        handler = EMMFailureHandler()
        passed, failure = handler.check_conflicting_modes(["normal"], "exec1")
        
        assert passed is True
        assert failure is None
    
    def test_check_unsafe_mode_selection_fails(self):
        handler = EMMFailureHandler()
        passed, failure = handler.check_unsafe_mode_selection("fault_injection", 2, "exec1")
        
        assert passed is False
        assert failure is not None
    
    def test_check_unsafe_mode_selection_passes(self):
        handler = EMMFailureHandler()
        passed, failure = handler.check_unsafe_mode_selection("fault_injection", 3, "exec1")
        
        assert passed is True
        assert failure is None
    
    def test_check_determinism_threshold_low(self):
        handler = EMMFailureHandler()
        passed, failure = handler.check_determinism_threshold("replay_determinism", 0.5, "exec1")
        
        assert passed is False
        assert failure is not None
    
    def test_check_determinism_threshold_high(self):
        handler = EMMFailureHandler()
        passed, failure = handler.check_determinism_threshold("replay_determinism", 0.95, "exec1")
        
        assert passed is True
        assert failure is None
    
    def test_check_determinism_critical_low(self):
        handler = EMMFailureHandler()
        passed, failure = handler.check_determinism_threshold("certification", 0.4, "exec1")
        
        assert passed is False
        assert failure.severity == FailureSeverity.CRITICAL
    
    def test_check_provider_certification_fails(self):
        handler = EMMFailureHandler()
        passed, failure = handler.check_provider_certification("provider_certification", False, "exec1")
        
        assert passed is False
        assert failure is not None
    
    def test_check_provider_certification_passes(self):
        handler = EMMFailureHandler()
        passed, failure = handler.check_provider_certification("provider_certification", True, "exec1")
        
        assert passed is True
        assert failure is None
    
    def test_check_mode_enforcement_fails(self):
        handler = EMMFailureHandler()
        passed, failure = handler.check_mode_enforcement(False, "normal", "exec1")
        
        assert passed is False
        assert failure is not None
        assert failure.blocks_orchestration is True
    
    def test_classify_all_failures(self):
        handler = EMMFailureHandler()
        handler.check_invalid_mode(None, "exec1")
        handler.check_conflicting_modes(["a", "b"], "exec1")
        
        classification = handler.classify_all_failures()
        assert classification["invalid_mode"] > 0
        assert classification["conflicting_modes"] > 0
    
    def test_has_blocking_failures(self):
        handler = EMMFailureHandler()
        handler.check_invalid_mode(None, "exec1")
        
        assert handler.has_blocking_failures() is True
    
    def test_should_stop_orchestration(self):
        handler = EMMFailureHandler()
        handler.check_invalid_mode(None, "exec1")
        
        assert handler.should_stop_orchestration() is True
    
    def test_get_critical_failures(self):
        handler = EMMFailureHandler()
        handler.check_invalid_mode(None, "exec1")
        
        critical = handler.get_critical_failures()
        assert len(critical) > 0
    
    def test_clear_failures(self):
        handler = EMMFailureHandler()
        handler.check_invalid_mode(None, "exec1")
        
        assert len(handler.failures) > 0
        handler.clear_failures()
        assert len(handler.failures) == 0


class TestEMMFailureValidator:
    """Tests for failure validator."""
    
    def test_validate_valid_failure(self):
        failure = EMMFailure(
            failure_type=EMMFailureType.INVALID_MODE,
            error_code="EMM_001",
            error_message="Invalid mode"
        )
        passed, error = EMMFailureValidator.validate_failure(failure)
        assert passed is True
    
    def test_validate_failure_no_type(self):
        failure = EMMFailure(
            failure_type=None,
            error_code="EMM_001",
            error_message="Test"
        )
        passed, error = EMMFailureValidator.validate_failure(failure)
        assert passed is False
    
    def test_validate_failure_log(self):
        log = EMMFailureLog()
        failure = EMMFailure(
            failure_type=EMMFailureType.INVALID_MODE,
            error_code="EMM_001",
            error_message="Test"
        )
        log.add_failure(failure)
        
        passed, error = EMMFailureValidator.validate_failure_log(log)
        assert passed is True


class TestFailureImpact:
    """Tests for failure impact analysis."""
    
    def test_invalid_mode_blocks_orchestration(self):
        handler = EMMFailureHandler()
        passed, failure = handler.check_invalid_mode(None, "exec1")
        
        assert failure.blocks_orchestration is True
    
    def test_conflicting_modes_block_orchestration(self):
        handler = EMMFailureHandler()
        passed, failure = handler.check_conflicting_modes(["a", "b"], "exec1")
        
        assert failure.blocks_orchestration is True
    
    def test_determinism_low_blocks_orchestration(self):
        handler = EMMFailureHandler()
        passed, failure = handler.check_determinism_threshold("certification", 0.4, "exec1")
        
        assert failure.blocks_orchestration is True
