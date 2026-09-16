"""Tests for FVC Failure Classifier."""

import pytest
from cognition.final_verification.fvc_failure_classifier import (
    FVCFailureType, FailureSeverity, FVCFailure, FVCFailureClassifier
)


class TestFVCFailure:
    """Tests for FVCFailure."""
    
    def test_failure_creation(self):
        failure = FVCFailure(
            failure_id="FVC_001",
            failure_type=FVCFailureType.CRITICAL_INVARIANT,
            severity=FailureSeverity.CRITICAL,
            error_code="CRIT_INV",
            error_message="Critical invariant failed",
            blocks_execution=True
        )
        assert failure.failure_id == "FVC_001"
        assert failure.blocks_execution is True
    
    def test_failure_to_dict(self):
        failure = FVCFailure(
            failure_id="FVC_001",
            failure_type=FVCFailureType.CRITICAL_INVARIANT,
            severity=FailureSeverity.CRITICAL,
            error_code="CRIT_INV",
            error_message="Critical invariant failed",
            blocks_execution=True
        )
        failure_dict = failure.to_dict()
        assert failure_dict["failure_id"] == "FVC_001"
        assert failure_dict["blocks_execution"] is True


class TestFVCFailureClassifier:
    """Tests for FVCFailureClassifier."""
    
    def test_classifier_initialization(self):
        classifier = FVCFailureClassifier()
        assert len(classifier.failures) == 0
    
    def test_check_critical_invariant_gate_pass(self):
        classifier = FVCFailureClassifier()
        invariants = {"inv_001": {"verified": True, "type": "critical"}}
        classifier.check_critical_invariant_gate(invariants)
        assert len(classifier.failures) == 0
    
    def test_check_critical_invariant_gate_fail(self):
        classifier = FVCFailureClassifier()
        invariants = {"inv_001": {"verified": False, "type": "critical_invariant"}}
        classifier.check_critical_invariant_gate(invariants)
        assert len(classifier.failures) == 1
        assert classifier.failures[0].blocks_execution is True
    
    def test_check_critical_fault_gate_pass(self):
        classifier = FVCFailureClassifier()
        faults = {"fault_001": {"severity": "low"}}
        classifier.check_critical_fault_gate(faults)
        assert len(classifier.failures) == 0
    
    def test_check_critical_fault_gate_fail(self):
        classifier = FVCFailureClassifier()
        faults = {"fault_001": {"severity": "critical"}}
        classifier.check_critical_fault_gate(faults)
        assert len(classifier.failures) == 1
    
    def test_check_deterministic_mismatch_gate_pass(self):
        classifier = FVCFailureClassifier()
        replay = {"pair_001": {"deterministic_mismatch": False}}
        classifier.check_deterministic_mismatch_gate(replay)
        assert len(classifier.failures) == 0
    
    def test_check_deterministic_mismatch_gate_fail(self):
        classifier = FVCFailureClassifier()
        replay = {"pair_001": {"deterministic_mismatch": True}}
        classifier.check_deterministic_mismatch_gate(replay)
        assert len(classifier.failures) == 1
        assert classifier.failures[0].blocks_execution is True
    
    def test_check_contract_evolution_gate_pass(self):
        classifier = FVCFailureClassifier()
        ceg = {"violation_detected": False}
        classifier.check_contract_evolution_gate(ceg)
        assert len(classifier.failures) == 0
    
    def test_check_contract_evolution_gate_fail(self):
        classifier = FVCFailureClassifier()
        ceg = {"violation_detected": True}
        classifier.check_contract_evolution_gate(ceg)
        assert len(classifier.failures) == 1
    
    def test_check_provider_certification_gate_pass(self):
        classifier = FVCFailureClassifier()
        providers = {"openai": {"certified": True}}
        classifier.check_provider_certification_gate(providers)
        assert len(classifier.failures) == 0
    
    def test_check_provider_certification_gate_fail(self):
        classifier = FVCFailureClassifier()
        providers = {"openai": {"certified": False}}
        classifier.check_provider_certification_gate(providers)
        assert len(classifier.failures) == 1
    
    def test_check_determinism_score_gate_pass(self):
        classifier = FVCFailureClassifier()
        stress = {}
        classifier.check_determinism_score_gate(stress, 0.95)
        assert len(classifier.failures) == 0
    
    def test_check_determinism_score_gate_warning(self):
        classifier = FVCFailureClassifier()
        stress = {}
        classifier.check_determinism_score_gate(stress, 0.75)
        assert len(classifier.failures) == 1
        assert classifier.failures[0].blocks_execution is False
    
    def test_check_determinism_score_gate_critical(self):
        classifier = FVCFailureClassifier()
        stress = {}
        classifier.check_determinism_score_gate(stress, 0.45)
        assert len(classifier.failures) == 1
        assert classifier.failures[0].blocks_execution is True
    
    def test_check_ece_envelope_gate_pass(self):
        classifier = FVCFailureClassifier()
        classifier.check_ece_envelope_gate("validated")
        assert len(classifier.failures) == 0
    
    def test_check_ece_envelope_gate_fail(self):
        classifier = FVCFailureClassifier()
        classifier.check_ece_envelope_gate("invalid")
        assert len(classifier.failures) == 1
    
    def test_classify_all_failures(self):
        classifier = FVCFailureClassifier()
        config = {
            "invariants": {},
            "faults": {},
            "replay": {},
            "contract_evolution": {},
            "providers": {},
            "ece_status": "validated"
        }
        classifier.classify_all_failures(config, 0.95)
        assert classifier.has_blocking_failures() is False
    
    def test_has_blocking_failures_true(self):
        classifier = FVCFailureClassifier()
        failure = FVCFailure(
            failure_id="FVC_001",
            failure_type=FVCFailureType.CRITICAL_INVARIANT,
            severity=FailureSeverity.CRITICAL,
            error_code="CRIT",
            error_message="Critical failure",
            blocks_execution=True
        )
        classifier.failures.append(failure)
        assert classifier.has_blocking_failures() is True
    
    def test_get_failure_summary_empty(self):
        classifier = FVCFailureClassifier()
        summary = classifier.get_failure_summary()
        assert summary["total_failures"] == 0
        assert summary["blocking_failures"] == 0


class TestFailureGateIntegration:
    """Integration tests for failure gates."""
    
    def test_all_gates_pass(self):
        classifier = FVCFailureClassifier()
        config = {
            "invariants": {"inv_001": {"verified": True, "type": "standard"}},
            "faults": {"fault_001": {"severity": "low"}},
            "replay": {"pair_001": {"deterministic_mismatch": False}},
            "contract_evolution": {"violation_detected": False},
            "providers": {"openai": {"certified": True}},
            "ece_status": "validated"
        }
        classifier.classify_all_failures(config, 0.95)
        assert classifier.has_blocking_failures() is False
    
    def test_multiple_gate_failures(self):
        classifier = FVCFailureClassifier()
        config = {
            "invariants": {"inv_001": {"verified": False, "type": "critical_invariant"}},
            "faults": {"fault_001": {"severity": "critical"}},
            "replay": {"pair_001": {"deterministic_mismatch": True}},
            "contract_evolution": {"violation_detected": True},
            "providers": {"openai": {"certified": False}},
            "ece_status": "invalid"
        }
        classifier.classify_all_failures(config, 0.45)
        assert classifier.has_blocking_failures() is True
        summary = classifier.get_failure_summary()
        assert summary["blocking_failures"] > 0
