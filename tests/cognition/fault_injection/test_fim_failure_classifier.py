"""Test suite for fim_failure_classifier.py - FIM 1.0 failure classifier."""

import pytest
from cognition.fault_injection.fim_failure_classifier import (
    FaultSeverity, FIMFailureGate, FIMFault, FIMFailureClassification, FIMFailureClassifier
)


class TestFaultSeverity:
    """Test fault severity."""
    
    def test_severity_levels(self):
        assert FaultSeverity.CRITICAL.value == "critical"
        assert FaultSeverity.HIGH.value == "high"
        assert FaultSeverity.MEDIUM.value == "medium"
        assert FaultSeverity.LOW.value == "low"


class TestFIMFailureGate:
    """Test FIM failure gates."""
    
    def test_gates(self):
        assert FIMFailureGate.CRITICAL_FAULT_DETECTED
        assert FIMFailureGate.MULTIPLE_HIGH_FAULTS
        assert FIMFailureGate.RECOVERY_FAILURE
        assert FIMFailureGate.REPLAY_MISMATCH
        assert FIMFailureGate.CONTRACT_VIOLATION


class TestFIMFault:
    """Test FIM fault."""
    
    def test_creation(self):
        fault = FIMFault(
            fault_id="FIM_001",
            failure_gate=FIMFailureGate.CRITICAL_FAULT_DETECTED,
            severity=FaultSeverity.CRITICAL,
            scenario_id=1,
            fault_type="provider",
            error_code="ERROR_001",
            error_message="Test error"
        )
        
        assert fault.fault_id == "FIM_001"
        assert fault.scenario_id == 1
    
    def test_to_dict(self):
        fault = FIMFault(
            fault_id="FIM_001",
            failure_gate=FIMFailureGate.CRITICAL_FAULT_DETECTED,
            severity=FaultSeverity.CRITICAL,
            scenario_id=1,
            fault_type="provider",
            error_code="ERROR_001",
            error_message="Test error"
        )
        
        d = fault.to_dict()
        assert d["fault_id"] == "FIM_001"
        assert d["severity"] == "critical"


class TestFIMFailureClassification:
    """Test FIM failure classification."""
    
    def test_creation(self):
        classification = FIMFailureClassification()
        
        assert classification.critical_count == 0
        assert classification.high_count == 0
        assert classification.pipeline_blocked is False
    
    def test_add_critical_fault(self):
        classification = FIMFailureClassification()
        
        fault = FIMFault(
            fault_id="FIM_001",
            failure_gate=FIMFailureGate.CRITICAL_FAULT_DETECTED,
            severity=FaultSeverity.CRITICAL,
            scenario_id=1,
            fault_type="provider",
            error_code="ERROR_001",
            error_message="Test error"
        )
        
        classification.add_fault(fault)
        
        assert classification.critical_count == 1
    
    def test_add_high_fault(self):
        classification = FIMFailureClassification()
        
        fault = FIMFault(
            fault_id="FIM_002",
            failure_gate=FIMFailureGate.MULTIPLE_HIGH_FAULTS,
            severity=FaultSeverity.HIGH,
            scenario_id=1,
            fault_type="provider",
            error_code="ERROR_002",
            error_message="Test error"
        )
        
        classification.add_fault(fault)
        
        assert classification.high_count == 1


class TestFIMFailureClassifier:
    """Test FIM failure classifier."""
    
    def test_creation(self):
        classifier = FIMFailureClassifier()
        
        assert classifier.CRITICAL_FAULT_GATE == 1
        assert classifier.MULTIPLE_HIGH_FAULTS_GATE == 3
    
    def test_critical_fault_gate_pass(self):
        classifier = FIMFailureClassifier()
        
        passed, error = classifier.check_critical_fault_gate(0)
        
        assert passed is True
        assert error is None
    
    def test_critical_fault_gate_fail(self):
        classifier = FIMFailureClassifier()
        
        passed, error = classifier.check_critical_fault_gate(1)
        
        assert passed is False
        assert error == "CRITICAL_FAULT_DETECTED"
    
    def test_high_faults_gate_pass(self):
        classifier = FIMFailureClassifier()
        
        passed, error = classifier.check_high_faults_gate(3)
        
        assert passed is True
    
    def test_high_faults_gate_fail(self):
        classifier = FIMFailureClassifier()
        
        passed, error = classifier.check_high_faults_gate(4)
        
        assert passed is False
    
    def test_recovery_failure_gate_pass(self):
        classifier = FIMFailureClassifier()
        
        passed, error = classifier.check_recovery_failure_gate(0.75)
        
        assert passed is True
    
    def test_recovery_failure_gate_fail(self):
        classifier = FIMFailureClassifier()
        
        passed, error = classifier.check_recovery_failure_gate(0.30)
        
        assert passed is False
    
    def test_replay_mismatch_gate_pass(self):
        classifier = FIMFailureClassifier()
        
        passed, error = classifier.check_replay_mismatch_gate(False)
        
        assert passed is True
    
    def test_replay_mismatch_gate_fail(self):
        classifier = FIMFailureClassifier()
        
        passed, error = classifier.check_replay_mismatch_gate(True)
        
        assert passed is False
    
    def test_contract_violation_gate_pass(self):
        classifier = FIMFailureClassifier()
        
        passed, error = classifier.check_contract_violation_gate(False)
        
        assert passed is True
    
    def test_contract_violation_gate_fail(self):
        classifier = FIMFailureClassifier()
        
        passed, error = classifier.check_contract_violation_gate(True)
        
        assert passed is False


@pytest.mark.slow
class TestFIMFailureClassifierIntegration:
    """Integration tests for failure classifier."""
    
    def test_classify_no_failures(self):
        classifier = FIMFailureClassifier()
        
        metrics = {
            "critical_count": 0,
            "high_count": 0,
            "recovery_success_rate": 0.95,
            "replay_mismatch_detected": False,
            "contract_violation_detected": False
        }
        
        classification = classifier.classify_faults(1, metrics)
        
        assert classification.pipeline_blocked is False
        assert len(classification.faults) == 0
    
    def test_classify_critical_failure(self):
        classifier = FIMFailureClassifier()
        
        metrics = {
            "critical_count": 1,
            "high_count": 0,
            "recovery_success_rate": 0.95,
            "replay_mismatch_detected": False,
            "contract_violation_detected": False
        }
        
        classification = classifier.classify_faults(1, metrics)
        
        assert classification.pipeline_blocked is True
        assert classification.critical_count == 1
    
    def test_classify_multiple_failures(self):
        classifier = FIMFailureClassifier()
        
        metrics = {
            "critical_count": 0,
            "high_count": 5,
            "recovery_success_rate": 0.30,
            "replay_mismatch_detected": True,
            "contract_violation_detected": True
        }
        
        classification = classifier.classify_faults(1, metrics)
        
        assert classification.pipeline_blocked is True
        assert len(classification.faults) >= 3
