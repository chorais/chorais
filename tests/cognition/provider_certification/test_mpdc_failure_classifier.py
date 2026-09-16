"""Test suite for mpdc_failure_classifier.py - MPDC 1.0 failure classifier."""

import pytest
from cognition.provider_certification.mpdc_failure_classifier import (
    FailureSeverity, MPDCFailureGate, ProviderFailure, FailureClassification,
    FailureClassifier
)


class TestFailureSeverity:
    """Test failure severity."""
    
    def test_severity_levels(self):
        assert FailureSeverity.CRITICAL.value == "critical"
        assert FailureSeverity.HIGH.value == "high"
        assert FailureSeverity.MEDIUM.value == "medium"
        assert FailureSeverity.LOW.value == "low"


class TestMPDCFailureGate:
    """Test MPDC failure gates."""
    
    def test_gate_definitions(self):
        assert MPDCFailureGate.CRITICAL_PROVIDER_FAILURE
        assert MPDCFailureGate.MULTIPLE_HIGH_FAILURES
        assert MPDCFailureGate.DETERMINISTIC_MISMATCH
        assert MPDCFailureGate.REPLAY_MISMATCH
        assert MPDCFailureGate.DRIFT_VIOLATION
    
    def test_gate_count(self):
        assert len(list(MPDCFailureGate)) == 5


class TestProviderFailure:
    """Test provider failure."""
    
    def test_failure_creation(self):
        failure = ProviderFailure(
            failure_id="MPDC_CRITICAL_001",
            failure_gate=MPDCFailureGate.CRITICAL_PROVIDER_FAILURE,
            severity=FailureSeverity.CRITICAL,
            provider_pair="openai_to_claude",
            error_code="CRIT_001",
            error_message="Critical provider failure"
        )
        
        assert failure.failure_id == "MPDC_CRITICAL_001"
        assert failure.severity == FailureSeverity.CRITICAL
    
    def test_failure_to_dict(self):
        failure = ProviderFailure(
            failure_id="MPDC_CRITICAL_001",
            failure_gate=MPDCFailureGate.CRITICAL_PROVIDER_FAILURE,
            severity=FailureSeverity.CRITICAL,
            provider_pair="openai_to_claude",
            error_code="CRIT_001",
            error_message="Critical provider failure"
        )
        
        d = failure.to_dict()
        assert d["failure_id"] == "MPDC_CRITICAL_001"
        assert d["severity"] == "critical"


class TestFailureClassification:
    """Test failure classification."""
    
    def test_classification_creation(self):
        classification = FailureClassification()
        
        assert classification.critical_count == 0
        assert classification.high_count == 0
        assert classification.certification_blocked is False
    
    def test_add_critical_failure(self):
        classification = FailureClassification()
        
        failure = ProviderFailure(
            failure_id="MPDC_CRITICAL_001",
            failure_gate=MPDCFailureGate.CRITICAL_PROVIDER_FAILURE,
            severity=FailureSeverity.CRITICAL,
            provider_pair="openai_to_claude",
            error_code="CRIT_001",
            error_message="Critical failure"
        )
        
        classification.add_failure(failure)
        
        assert classification.critical_count == 1
    
    def test_add_high_failure(self):
        classification = FailureClassification()
        
        failure = ProviderFailure(
            failure_id="MPDC_HIGH_001",
            failure_gate=MPDCFailureGate.MULTIPLE_HIGH_FAILURES,
            severity=FailureSeverity.HIGH,
            provider_pair="openai_to_claude",
            error_code="HIGH_001",
            error_message="High failure"
        )
        
        classification.add_failure(failure)
        
        assert classification.high_count == 1
    
    def test_classification_to_dict(self):
        classification = FailureClassification()
        
        failure = ProviderFailure(
            failure_id="MPDC_CRITICAL_001",
            failure_gate=MPDCFailureGate.CRITICAL_PROVIDER_FAILURE,
            severity=FailureSeverity.CRITICAL,
            provider_pair="openai_to_claude",
            error_code="CRIT_001",
            error_message="Critical failure"
        )
        
        classification.add_failure(failure)
        
        d = classification.to_dict()
        assert d["critical_count"] == 1
        assert d["certification_blocked"] is False


class TestFailureClassifier:
    """Test failure classifier."""
    
    def test_classifier_creation(self):
        classifier = FailureClassifier()
        
        assert classifier.CRITICAL_GATE_THRESHOLD == 1
        assert classifier.HIGH_GATE_THRESHOLD == 3
    
    def test_critical_failure_gate_pass(self):
        classifier = FailureClassifier()
        
        passed, error = classifier.check_critical_failure_gate(0)
        
        assert passed is True
        assert error is None
    
    def test_critical_failure_gate_fail(self):
        classifier = FailureClassifier()
        
        passed, error = classifier.check_critical_failure_gate(1)
        
        assert passed is False
        assert error == "CRITICAL_PROVIDER_FAILURE"
    
    def test_high_failure_gate_pass(self):
        classifier = FailureClassifier()
        
        passed, error = classifier.check_high_failure_gate(3)
        
        assert passed is True
    
    def test_high_failure_gate_fail(self):
        classifier = FailureClassifier()
        
        passed, error = classifier.check_high_failure_gate(4)
        
        assert passed is False
    
    def test_deterministic_mismatch_gate_pass(self):
        classifier = FailureClassifier()
        
        passed, error = classifier.check_deterministic_mismatch_gate(False)
        
        assert passed is True
    
    def test_deterministic_mismatch_gate_fail(self):
        classifier = FailureClassifier()
        
        passed, error = classifier.check_deterministic_mismatch_gate(True)
        
        assert passed is False
    
    def test_replay_mismatch_gate_pass(self):
        classifier = FailureClassifier()
        
        passed, error = classifier.check_replay_mismatch_gate(False)
        
        assert passed is True
    
    def test_replay_mismatch_gate_fail(self):
        classifier = FailureClassifier()
        
        passed, error = classifier.check_replay_mismatch_gate(True)
        
        assert passed is False
    
    def test_drift_violation_gate_pass(self):
        classifier = FailureClassifier()
        
        passed, error = classifier.check_drift_violation_gate(False)
        
        assert passed is True
    
    def test_drift_violation_gate_fail(self):
        classifier = FailureClassifier()
        
        passed, error = classifier.check_drift_violation_gate(True)
        
        assert passed is False


@pytest.mark.slow
class TestFailureClassifierIntegration:
    """Integration tests for failure classifier."""
    
    def test_classify_no_failures(self):
        classifier = FailureClassifier()
        
        metrics = {
            "critical_count": 0,
            "high_count": 0,
            "deterministic_mismatch": False,
            "replay_mismatch": False,
            "drift_violation": False
        }
        
        classification = classifier.classify_failures("openai_to_claude", metrics)
        
        assert classification.certification_blocked is False
        assert len(classification.failures) == 0
    
    def test_classify_critical_failure(self):
        classifier = FailureClassifier()
        
        metrics = {
            "critical_count": 1,
            "high_count": 0,
            "deterministic_mismatch": False,
            "replay_mismatch": False,
            "drift_violation": False
        }
        
        classification = classifier.classify_failures("openai_to_claude", metrics)
        
        assert classification.certification_blocked is True
        assert classification.critical_count == 1
    
    def test_classify_multiple_failures(self):
        classifier = FailureClassifier()
        
        metrics = {
            "critical_count": 0,
            "high_count": 5,
            "deterministic_mismatch": True,
            "replay_mismatch": True,
            "drift_violation": True
        }
        
        classification = classifier.classify_failures("openai_to_claude", metrics)
        
        assert classification.certification_blocked is True
        assert len(classification.failures) >= 3
    
    def test_all_gates_triggered(self):
        classifier = FailureClassifier()
        
        metrics = {
            "critical_count": 1,
            "high_count": 5,
            "deterministic_mismatch": True,
            "replay_mismatch": True,
            "drift_violation": True
        }
        
        classification = classifier.classify_failures("openai_to_claude", metrics)
        
        # Should have 5 failures (one per gate)
        assert len(classification.failures) == 5
        assert len(classification.blocking_reasons) == 5
    
    def test_failure_severity_classification(self):
        classifier = FailureClassifier()
        
        metrics = {
            "critical_count": 0,
            "high_count": 0,
            "deterministic_mismatch": False,
            "replay_mismatch": False,
            "drift_violation": True
        }
        
        classification = classifier.classify_failures("openai_to_claude", metrics)
        
        # Drift violation should be MEDIUM severity
        drift_failure = next((f for f in classification.failures 
                             if f.failure_gate == MPDCFailureGate.DRIFT_VIOLATION), None)
        assert drift_failure is not None
        assert drift_failure.severity == FailureSeverity.MEDIUM
