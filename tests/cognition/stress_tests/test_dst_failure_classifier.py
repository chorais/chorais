"""Test suite for dst_failure_classifier.py - DST 1.0 failure classification."""

import pytest
from cognition.stress_tests.dst_failure_classifier import (
    FailureSeverity, FailureGate, DSTFailure, FailureClassification, DSTFailureClassifier
)


class TestFailureSeverity:
    """Test failure severity."""
    
    def test_severity_levels(self):
        assert FailureSeverity.CRITICAL.value == "critical"
        assert FailureSeverity.HIGH.value == "high"
        assert FailureSeverity.MEDIUM.value == "medium"
        assert FailureSeverity.LOW.value == "low"
        assert FailureSeverity.WARNING.value == "warning"


class TestFailureGate:
    """Test failure gates."""
    
    def test_gate_definitions(self):
        assert FailureGate.CRITICAL_FAILURE.value == "critical_failure"
        assert FailureGate.MULTIPLE_HIGH_FAILURES.value == "multiple_high_failures"
        assert FailureGate.LOW_DETERMINISM_SCORE.value == "low_determinism_score"


class TestDSTFailure:
    """Test DST failure."""
    
    def test_failure_creation(self):
        failure = DSTFailure(
            failure_gate=FailureGate.CRITICAL_FAILURE,
            severity=FailureSeverity.CRITICAL,
            scenario_id=1,
            cycle_number=0,
            error_code="DST_001",
            error_message="Test error"
        )
        
        assert failure.scenario_id == 1
        assert failure.error_code == "DST_001"
    
    def test_failure_to_dict(self):
        failure = DSTFailure(
            failure_gate=FailureGate.CRITICAL_FAILURE,
            severity=FailureSeverity.CRITICAL,
            scenario_id=1,
            cycle_number=0,
            error_code="DST_001",
            error_message="Test error"
        )
        
        d = failure.to_dict()
        assert d["failure_gate"] == "critical_failure"
        assert d["severity"] == "critical"


class TestFailureClassification:
    """Test failure classification."""
    
    def test_classification_creation(self):
        classification = FailureClassification()
        
        assert classification.critical_count == 0
        assert classification.high_count == 0
        assert classification.pipeline_blocked is False
    
    def test_add_critical_failure(self):
        classification = FailureClassification()
        
        failure = DSTFailure(
            failure_gate=FailureGate.CRITICAL_FAILURE,
            severity=FailureSeverity.CRITICAL,
            scenario_id=1,
            cycle_number=0,
            error_code="DST_001",
            error_message="Test error"
        )
        
        classification.add_failure(failure)
        
        assert classification.critical_count == 1
    
    def test_add_high_failure(self):
        classification = FailureClassification()
        
        failure = DSTFailure(
            failure_gate=FailureGate.MULTIPLE_HIGH_FAILURES,
            severity=FailureSeverity.HIGH,
            scenario_id=1,
            cycle_number=0,
            error_code="DST_002",
            error_message="Test error"
        )
        
        classification.add_failure(failure)
        
        assert classification.high_count == 1


class TestDSTFailureClassifier:
    """Test DST failure classifier."""
    
    def test_classifier_creation(self):
        classifier = DSTFailureClassifier()
        
        assert classifier.CRITICAL_FAILURE_GATE == 1
        assert classifier.MULTIPLE_HIGH_FAILURES_GATE == 5
        assert classifier.DETERMINISM_SCORE_GATE == 0.80
    
    def test_critical_failure_gate_pass(self):
        classifier = DSTFailureClassifier()
        
        passed, error = classifier.check_critical_failure_gate(0)
        
        assert passed is True
        assert error is None
    
    def test_critical_failure_gate_fail(self):
        classifier = DSTFailureClassifier()
        
        passed, error = classifier.check_critical_failure_gate(1)
        
        assert passed is False
        assert error == "CRITICAL_FAILURE_GATE_TRIGGERED"
    
    def test_high_failures_gate_pass(self):
        classifier = DSTFailureClassifier()
        
        passed, error = classifier.check_high_failures_gate(5)
        
        assert passed is True
        assert error is None
    
    def test_high_failures_gate_fail(self):
        classifier = DSTFailureClassifier()
        
        passed, error = classifier.check_high_failures_gate(6)
        
        assert passed is False
        assert error == "MULTIPLE_HIGH_FAILURES_GATE_TRIGGERED"
    
    def test_determinism_score_gate_pass(self):
        classifier = DSTFailureClassifier()
        
        passed, error = classifier.check_determinism_score_gate(0.85)
        
        assert passed is True
        assert error is None
    
    def test_determinism_score_gate_fail(self):
        classifier = DSTFailureClassifier()
        
        passed, error = classifier.check_determinism_score_gate(0.75)
        
        assert passed is False
        assert error == "DETERMINISM_SCORE_GATE_TRIGGERED"
    
    def test_provider_mismatch_gate(self):
        classifier = DSTFailureClassifier()
        
        # Deterministic provider with non-deterministic output
        passed, error = classifier.check_deterministic_provider_mismatch("openai", False)
        
        assert passed is False
        assert error == "DETERMINISTIC_PROVIDER_MISMATCH"
    
    def test_contract_mismatch_gate(self):
        classifier = DSTFailureClassifier()
        
        passed, error = classifier.check_contract_evolution_mismatch("1.0.0", "2.0.0")
        
        assert passed is False
        assert error == "CONTRACT_EVOLUTION_MISMATCH"


@pytest.mark.slow
class TestDSTFailureClassifierIntegration:
    """Integration tests for failure classifier."""
    
    def test_classify_no_failures(self):
        classifier = DSTFailureClassifier()
        
        metrics = {
            "determinism_score": 0.95,
            "critical_count": 0,
            "high_count": 0,
            "provider_type": "openai",
            "deterministic": True,
            "baseline_contract_version": "1.0.0",
            "observed_contract_version": "1.0.0"
        }
        
        classification = classifier.classify_failures(1, 0, metrics)
        
        assert classification.pipeline_blocked is False
        assert len(classification.failures) == 0
    
    def test_classify_critical_failure(self):
        classifier = DSTFailureClassifier()
        
        metrics = {
            "determinism_score": 0.95,
            "critical_count": 1,
            "high_count": 0,
            "provider_type": "openai",
            "deterministic": True,
            "baseline_contract_version": "1.0.0",
            "observed_contract_version": "1.0.0"
        }
        
        classification = classifier.classify_failures(1, 0, metrics)
        
        assert classification.pipeline_blocked is True
        assert classification.critical_count == 1
    
    def test_classify_multiple_failures(self):
        classifier = DSTFailureClassifier()
        
        metrics = {
            "determinism_score": 0.70,
            "critical_count": 0,
            "high_count": 10,
            "provider_type": "claude",
            "deterministic": False,
            "baseline_contract_version": "1.0.0",
            "observed_contract_version": "2.0.0"
        }
        
        classification = classifier.classify_failures(1, 0, metrics)
        
        assert classification.pipeline_blocked is True
        assert len(classification.failures) >= 3
    
    def test_classification_summary(self):
        classifier = DSTFailureClassifier()
        
        metrics = {
            "determinism_score": 0.85,
            "critical_count": 0,
            "high_count": 3,
            "provider_type": "openai",
            "deterministic": True,
            "baseline_contract_version": "1.0.0",
            "observed_contract_version": "1.0.0"
        }
        
        classification = classifier.classify_failures(1, 0, metrics)
        
        d = classification.to_dict()
        assert d["pipeline_blocked"] is False
        assert d["determinism_score"] == 0.85
