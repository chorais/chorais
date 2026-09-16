"""Tests for OVC2 Failure Classifier - 40 tests."""

import pytest
from cognition.runtime_orchestration.ovc2_failure_classifier import (
    OVC2FailureType, OVC2FailureSeverity, OVC2Failure, OVC2FailureLog, OVC2FailureClassifier,
    OVC2FailureClassifierValidator
)


class TestOVC2FailureType:
    """Tests for failure types."""
    
    def test_all_failure_types(self):
        types = [
            OVC2FailureType.EMM_VERIFICATION_FAILED,
            OVC2FailureType.ELE_VERIFICATION_FAILED,
            OVC2FailureType.ODE_VERIFICATION_FAILED,
            OVC2FailureType.DETERMINISM_THRESHOLD_FAILED,
            OVC2FailureType.DRIFT_THRESHOLD_FAILED,
            OVC2FailureType.INVARIANT_CHECK_FAILED,
            OVC2FailureType.ENVELOPE_EVOLUTION_FAILED,
        ]
        assert len(types) == 7


class TestOVC2FailureSeverity:
    """Tests for failure severity."""
    
    def test_all_severity_levels(self):
        levels = [
            OVC2FailureSeverity.LOW,
            OVC2FailureSeverity.MEDIUM,
            OVC2FailureSeverity.HIGH,
            OVC2FailureSeverity.CRITICAL,
        ]
        assert len(levels) == 4


class TestOVC2Failure:
    """Tests for failure record."""
    
    def test_create_failure(self):
        failure = OVC2Failure(failure_type="emm_verification_failed")
        assert failure.failure_type == "emm_verification_failed"
    
    def test_failure_to_dict(self):
        failure = OVC2Failure(failure_type="ele_verification_failed", severity="critical")
        d = failure.to_dict()
        assert d["failure_type"] == "ele_verification_failed"
        assert d["severity"] == "critical"
    
    def test_failure_blocking(self):
        failure = OVC2Failure(blocks_verification=True)
        assert failure.blocks_verification is True


class TestOVC2FailureLog:
    """Tests for failure log."""
    
    def test_create_log(self):
        log = OVC2FailureLog()
        assert len(log.entries) == 0
    
    def test_add_failure(self):
        log = OVC2FailureLog()
        failure = OVC2Failure(failure_type="emm_verification_failed")
        log.add_failure(failure)
        assert len(log.entries) == 1
        assert log.entry_count == 1
    
    def test_get_blocking_failures(self):
        log = OVC2FailureLog()
        f1 = OVC2Failure(blocks_verification=True)
        f2 = OVC2Failure(blocks_verification=False)
        log.add_failure(f1)
        log.add_failure(f2)
        
        blocking = log.get_blocking_failures()
        assert len(blocking) == 1
    
    def test_get_critical_failures(self):
        log = OVC2FailureLog()
        f1 = OVC2Failure(severity="critical")
        f2 = OVC2Failure(severity="high")
        log.add_failure(f1)
        log.add_failure(f2)
        
        critical = log.get_critical_failures()
        assert len(critical) == 1


class TestOVC2FailureClassifier:
    """Tests for failure classifier."""
    
    def test_create_classifier(self):
        classifier = OVC2FailureClassifier()
        assert len(classifier.failures) == 0
    
    def test_classify_emm_failure(self):
        classifier = OVC2FailureClassifier()
        success, failure = classifier.classify_emm_failure("EMM check failed", 0)
        assert success is False
        assert failure is not None
        assert failure.blocks_verification is True
    
    def test_classify_ele_failure(self):
        classifier = OVC2FailureClassifier()
        success, failure = classifier.classify_ele_failure("ELE check failed", 0)
        assert success is False
        assert failure is not None
    
    def test_classify_ode_failure(self):
        classifier = OVC2FailureClassifier()
        success, failure = classifier.classify_ode_failure("ODE check failed", 0)
        assert success is False
        assert failure is not None
    
    def test_classify_determinism_failure_critical(self):
        classifier = OVC2FailureClassifier()
        success, failure = classifier.classify_determinism_failure(0.70, 0)
        assert success is False
        assert failure is not None
        assert failure.blocks_verification is True
    
    def test_classify_determinism_failure_high(self):
        classifier = OVC2FailureClassifier()
        success, failure = classifier.classify_determinism_failure(0.76, 0)
        assert success is False
        assert failure is not None
        assert failure.blocks_verification is False
    
    def test_classify_drift_failure_critical(self):
        classifier = OVC2FailureClassifier()
        success, failure = classifier.classify_drift_failure(0.65, 0)
        assert success is False
        assert failure is not None
        assert failure.blocks_verification is True
    
    def test_classify_drift_failure_high(self):
        classifier = OVC2FailureClassifier()
        success, failure = classifier.classify_drift_failure(0.55, 0)
        assert success is False
        assert failure is not None
        assert failure.blocks_verification is False
    
    def test_classify_invariant_failure(self):
        classifier = OVC2FailureClassifier()
        success, failure = classifier.classify_invariant_failure("routing", 0)
        assert success is False
        assert failure is not None
        assert failure.blocks_verification is True
    
    def test_classify_envelope_failure(self):
        classifier = OVC2FailureClassifier()
        success, failure = classifier.classify_envelope_failure("Hash mismatch", 0)
        assert success is False
        assert failure is not None
    
    def test_has_blocking_failures_none(self):
        classifier = OVC2FailureClassifier()
        assert classifier.has_blocking_failures() is False
    
    def test_has_blocking_failures_some(self):
        classifier = OVC2FailureClassifier()
        classifier.classify_emm_failure("EMM failed", 0)
        assert classifier.has_blocking_failures() is True


class TestFailureValidator:
    """Tests for failure validator."""
    
    def test_validate_valid_failure(self):
        failure = OVC2Failure(
            failure_type="emm_verification_failed",
            error_code="OVC2_EMM_001"
        )
        passed, error = OVC2FailureClassifierValidator.validate_failure(failure)
        assert passed is True
    
    def test_validate_failure_missing_type(self):
        failure = OVC2Failure(error_code="OVC2_EMM_001")
        passed, error = OVC2FailureClassifierValidator.validate_failure(failure)
        assert passed is False
    
    def test_validate_failure_missing_code(self):
        failure = OVC2Failure(failure_type="emm_verification_failed")
        passed, error = OVC2FailureClassifierValidator.validate_failure(failure)
        assert passed is False
    
    def test_validate_valid_log(self):
        log = OVC2FailureLog()
        failure = OVC2Failure(
            failure_type="emm_verification_failed",
            error_code="OVC2_EMM_001"
        )
        log.add_failure(failure)
        passed, error = OVC2FailureClassifierValidator.validate_log(log)
        assert passed is True


class TestErrorCodes:
    """Tests for error codes."""
    
    def test_emm_error_code(self):
        classifier = OVC2FailureClassifier()
        success, failure = classifier.classify_emm_failure("test", 0)
        assert failure.error_code == "OVC2_EMM_001"
    
    def test_ele_error_code(self):
        classifier = OVC2FailureClassifier()
        success, failure = classifier.classify_ele_failure("test", 0)
        assert failure.error_code == "OVC2_ELE_001"
    
    def test_ode_error_code(self):
        classifier = OVC2FailureClassifier()
        success, failure = classifier.classify_ode_failure("test", 0)
        assert failure.error_code == "OVC2_ODE_001"
    
    def test_determinism_error_code(self):
        classifier = OVC2FailureClassifier()
        success, failure = classifier.classify_determinism_failure(0.70, 0)
        assert failure.error_code == "OVC2_DET_001"
    
    def test_drift_error_code(self):
        classifier = OVC2FailureClassifier()
        success, failure = classifier.classify_drift_failure(0.65, 0)
        assert failure.error_code == "OVC2_DRF_001"
    
    def test_invariant_error_code(self):
        classifier = OVC2FailureClassifier()
        success, failure = classifier.classify_invariant_failure("routing", 0)
        assert failure.error_code == "OVC2_INV_001"
    
    def test_envelope_error_code(self):
        classifier = OVC2FailureClassifier()
        success, failure = classifier.classify_envelope_failure("test", 0)
        assert failure.error_code == "OVC2_ENV_001"


class TestFailureAccumulation:
    """Tests for failure accumulation."""
    
    def test_multiple_failures(self):
        classifier = OVC2FailureClassifier()
        classifier.classify_emm_failure("fail1", 0)
        classifier.classify_ele_failure("fail2", 1)
        classifier.classify_ode_failure("fail3", 2)
        
        assert len(classifier.failures) == 3
    
    def test_failure_cycle_tracking(self):
        classifier = OVC2FailureClassifier()
        classifier.classify_emm_failure("test", 10)
        failure = classifier.failures[0]
        assert failure.cycle_detected == 10


class TestFailureSeverityLevels:
    """Tests for failure severity levels."""
    
    def test_determinism_severity_critical(self):
        classifier = OVC2FailureClassifier()
        success, failure = classifier.classify_determinism_failure(0.70, 0)
        assert failure.severity == "critical"
    
    def test_determinism_severity_high(self):
        classifier = OVC2FailureClassifier()
        success, failure = classifier.classify_determinism_failure(0.77, 0)
        assert failure.severity == "high"
    
    def test_drift_severity_critical(self):
        classifier = OVC2FailureClassifier()
        success, failure = classifier.classify_drift_failure(0.65, 0)
        assert failure.severity == "critical"


class TestFailureMetadata:
    """Tests for failure metadata."""
    
    def test_failure_has_unique_id(self):
        f1 = OVC2Failure()
        f2 = OVC2Failure()
        assert f1.failure_id != f2.failure_id
    
    def test_failure_has_timestamp(self):
        failure = OVC2Failure()
        assert failure.timestamp is not None


class TestFailureBlocking:
    """Tests for failure blocking semantics."""
    
    def test_emm_always_blocks(self):
        classifier = OVC2FailureClassifier()
        success, failure = classifier.classify_emm_failure("test", 0)
        assert failure.blocks_verification is True
    
    def test_ele_always_blocks(self):
        classifier = OVC2FailureClassifier()
        success, failure = classifier.classify_ele_failure("test", 0)
        assert failure.blocks_verification is True
    
    def test_invariant_always_blocks(self):
        classifier = OVC2FailureClassifier()
        success, failure = classifier.classify_invariant_failure("routing", 0)
        assert failure.blocks_verification is True


class TestFailureMessages:
    """Tests for failure messages."""
    
    def test_determinism_message_contains_score(self):
        classifier = OVC2FailureClassifier()
        success, failure = classifier.classify_determinism_failure(0.70, 0)
        assert "0.7" in failure.error_message or "0.70" in failure.error_message
    
    def test_drift_message_contains_score(self):
        classifier = OVC2FailureClassifier()
        success, failure = classifier.classify_drift_failure(0.65, 0)
        assert "0.65" in failure.error_message
    
    def test_invariant_message_contains_type(self):
        classifier = OVC2FailureClassifier()
        success, failure = classifier.classify_invariant_failure("envelope", 0)
        assert "envelope" in failure.error_message
