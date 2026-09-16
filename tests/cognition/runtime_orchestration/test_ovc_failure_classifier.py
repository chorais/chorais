"""Tests for OVC Failure Classifier - 30 tests."""

import pytest
from cognition.runtime_orchestration.ovc_failure_classifier import (
    OVCFailure, OVCFailureLog, OVCFailureClassifier, OVCFailureType,
    FailureSeverity, OVCFailureValidator
)


class TestOVCFailureCreation:
    """Tests for OVC failure creation."""
    
    def test_create_failure(self):
        failure = OVCFailure(
            failure_type=OVCFailureType.ORCHESTRATION_MISMATCH,
            severity=FailureSeverity.CRITICAL
        )
        assert failure.failure_type == OVCFailureType.ORCHESTRATION_MISMATCH
    
    def test_failure_to_dict(self):
        failure = OVCFailure(
            failure_type=OVCFailureType.ORCHESTRATION_MISMATCH,
            severity=FailureSeverity.CRITICAL,
            error_code="OVC_001"
        )
        d = failure.to_dict()
        assert d["error_code"] == "OVC_001"
        assert d["failure_type"] == "orchestration_mismatch"


class TestOVCFailureLog:
    """Tests for failure log."""
    
    def test_create_log(self):
        log = OVCFailureLog()
        assert len(log.entries) == 0
    
    def test_add_failure_to_log(self):
        log = OVCFailureLog()
        failure = OVCFailure()
        log.add_failure(failure)
        assert len(log.entries) == 1
    
    def test_log_to_dict(self):
        log = OVCFailureLog()
        failure = OVCFailure()
        log.add_failure(failure)
        d = log.to_dict()
        assert d["failure_count"] == 1


class TestOVCFailureClassifier:
    """Tests for failure classifier."""
    
    def test_create_classifier(self):
        classifier = OVCFailureClassifier()
        assert classifier.failures is not None
    
    def test_check_orchestration_alignment_pass(self):
        classifier = OVCFailureClassifier()
        failure = classifier.check_orchestration_alignment(True, True, True)
        assert failure.blocks_orchestration is False
    
    def test_check_orchestration_alignment_fail(self):
        classifier = OVCFailureClassifier()
        failure = classifier.check_orchestration_alignment(False, True, True)
        assert failure.blocks_orchestration is True
    
    def test_check_replay_determinism_pass(self):
        classifier = OVCFailureClassifier()
        failure = classifier.check_replay_determinism(0.95)
        assert failure.blocks_orchestration is False
    
    def test_check_replay_determinism_fail(self):
        classifier = OVCFailureClassifier()
        failure = classifier.check_replay_determinism(0.30)
        assert failure.blocks_orchestration is True
    
    def test_check_replay_determinism_warning(self):
        classifier = OVCFailureClassifier()
        failure = classifier.check_replay_determinism(0.75)
        assert failure.severity == FailureSeverity.MEDIUM
    
    def test_check_envelope_consistency_pass(self):
        classifier = OVCFailureClassifier()
        failure = classifier.check_envelope_consistency("ece_1_0", "ece_1_0", "ece_1_0")
        assert failure.blocks_orchestration is False
    
    def test_check_envelope_consistency_fail(self):
        classifier = OVCFailureClassifier()
        failure = classifier.check_envelope_consistency("ece_1_0", "ece_2_0", "ece_1_0")
        assert failure.blocks_orchestration is True
    
    def test_check_failure_gate_propagation_pass(self):
        classifier = OVCFailureClassifier()
        failure = classifier.check_failure_gate_propagation(True, True, True)
        assert failure.blocks_orchestration is False
    
    def test_check_failure_gate_propagation_fail(self):
        classifier = OVCFailureClassifier()
        failure = classifier.check_failure_gate_propagation(True, False, True)
        assert failure.blocks_orchestration is True
    
    def test_check_graph_alignment_pass(self):
        classifier = OVCFailureClassifier()
        failure = classifier.check_graph_alignment(True, True, True)
        assert failure.blocks_orchestration is False
    
    def test_check_graph_alignment_fail(self):
        classifier = OVCFailureClassifier()
        failure = classifier.check_graph_alignment(False, True, True)
        assert failure.blocks_orchestration is True
    
    def test_check_determinism_verification_pass(self):
        classifier = OVCFailureClassifier()
        failure = classifier.check_determinism_verification(True, True, True)
        assert failure.blocks_orchestration is False
    
    def test_check_determinism_verification_fail(self):
        classifier = OVCFailureClassifier()
        failure = classifier.check_determinism_verification(True, False, True)
        assert failure.blocks_orchestration is True
    
    def test_has_blocking_failures(self):
        classifier = OVCFailureClassifier()
        assert classifier.has_blocking_failures() is False
        
        failure = OVCFailure(blocks_orchestration=True)
        classifier.failures.append(failure)
        assert classifier.has_blocking_failures() is True
    
    def test_should_stop_orchestration(self):
        classifier = OVCFailureClassifier()
        assert classifier.should_stop_orchestration() is False
        
        failure = OVCFailure(blocks_orchestration=True)
        classifier.failures.append(failure)
        assert classifier.should_stop_orchestration() is True
    
    def test_get_critical_failures(self):
        classifier = OVCFailureClassifier()
        classifier.failures.append(OVCFailure(severity=FailureSeverity.CRITICAL))
        classifier.failures.append(OVCFailure(severity=FailureSeverity.LOW))
        
        critical = classifier.get_critical_failures()
        assert len(critical) == 1
    
    def test_get_failure_summary(self):
        classifier = OVCFailureClassifier()
        classifier.check_orchestration_alignment(False, True, True)
        
        summary = classifier.get_failure_summary()
        assert "total_failures" in summary
        assert "critical_failures" in summary


class TestOVCFailureTypes:
    """Tests for all failure types."""
    
    def test_orchestration_mismatch(self):
        failure = OVCFailure(failure_type=OVCFailureType.ORCHESTRATION_MISMATCH)
        assert failure.failure_type == OVCFailureType.ORCHESTRATION_MISMATCH
    
    def test_replay_drift(self):
        failure = OVCFailure(failure_type=OVCFailureType.REPLAY_DRIFT)
        assert failure.failure_type == OVCFailureType.REPLAY_DRIFT
    
    def test_envelope_mismatch(self):
        failure = OVCFailure(failure_type=OVCFailureType.ENVELOPE_MISMATCH)
        assert failure.failure_type == OVCFailureType.ENVELOPE_MISMATCH
    
    def test_gate_propagation_failure(self):
        failure = OVCFailure(failure_type=OVCFailureType.GATE_PROPAGATION_FAILURE)
        assert failure.failure_type == OVCFailureType.GATE_PROPAGATION_FAILURE


class TestOVCFailureSeverity:
    """Tests for failure severity."""
    
    def test_critical_severity(self):
        failure = OVCFailure(severity=FailureSeverity.CRITICAL)
        assert failure.severity == FailureSeverity.CRITICAL
    
    def test_high_severity(self):
        failure = OVCFailure(severity=FailureSeverity.HIGH)
        assert failure.severity == FailureSeverity.HIGH
    
    def test_medium_severity(self):
        failure = OVCFailure(severity=FailureSeverity.MEDIUM)
        assert failure.severity == FailureSeverity.MEDIUM
    
    def test_low_severity(self):
        failure = OVCFailure(severity=FailureSeverity.LOW)
        assert failure.severity == FailureSeverity.LOW


class TestOVCFailureValidator:
    """Tests for failure validator."""
    
    def test_validate_gate_count(self):
        classifier = OVCFailureClassifier()
        passed, error = OVCFailureValidator.validate_failure_gate_count(classifier)
        assert passed is True
    
    def test_validate_blocking_enforcement_pass(self):
        classifier = OVCFailureClassifier()
        failure = OVCFailure(severity=FailureSeverity.MEDIUM, blocks_orchestration=False)
        classifier.failures.append(failure)
        
        passed, error = OVCFailureValidator.validate_blocking_enforcement(classifier)
        assert passed is True
    
    def test_validate_failure_messages_pass(self):
        classifier = OVCFailureClassifier()
        failure = OVCFailure(error_message="Test error")
        classifier.failures.append(failure)
        
        passed, error = OVCFailureValidator.validate_failure_messages(classifier)
        assert passed is True
