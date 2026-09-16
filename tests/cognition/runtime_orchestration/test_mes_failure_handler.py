"""Test suite for MES failure handler."""

import pytest
from cognition.runtime_orchestration.mes_failure_handler import (
    MESFailureType, FailureSeverity, MESFailure, MESFailureLog, MESFailureHandler, FailureValidator
)


class TestMESFailureType:
    """Test MES failure type enum."""
    
    def test_failure_type_critical_invariant(self):
        assert MESFailureType.CRITICAL_INVARIANT.value == "critical_invariant"
    
    def test_failure_type_critical_fault(self):
        assert MESFailureType.CRITICAL_FAULT.value == "critical_fault"
    
    def test_failure_type_deterministic_mismatch(self):
        assert MESFailureType.DETERMINISTIC_MISMATCH.value == "deterministic_mismatch"


class TestFailureSeverity:
    """Test failure severity enum."""
    
    def test_severity_low(self):
        assert FailureSeverity.LOW.value == "low"
    
    def test_severity_critical(self):
        assert FailureSeverity.CRITICAL.value == "critical"


class TestMESFailure:
    """Test MES failure."""
    
    def test_failure_creation(self):
        failure = MESFailure(
            failure_type=MESFailureType.CRITICAL_INVARIANT,
            severity=FailureSeverity.CRITICAL,
            error_code="INV_001",
            error_message="Test failure"
        )
        assert failure.failure_type == MESFailureType.CRITICAL_INVARIANT
        assert failure.blocks_execution is False
    
    def test_failure_to_dict(self):
        failure = MESFailure(
            failure_type=MESFailureType.CRITICAL_INVARIANT,
            severity=FailureSeverity.CRITICAL,
            error_code="INV_001",
            error_message="Test failure"
        )
        d = failure.to_dict()
        assert d["failure_type"] == "critical_invariant"
        assert d["severity"] == "critical"


class TestMESFailureLog:
    """Test MES failure log."""
    
    def test_log_creation(self):
        log = MESFailureLog()
        assert len(log.entries) == 0
    
    def test_log_add_failure(self):
        log = MESFailureLog()
        failure = MESFailure(
            failure_type=MESFailureType.CRITICAL_INVARIANT,
            severity=FailureSeverity.CRITICAL
        )
        log.add_failure(failure)
        assert len(log.entries) == 1
    
    def test_log_to_dict(self):
        log = MESFailureLog()
        failure = MESFailure(
            failure_type=MESFailureType.CRITICAL_INVARIANT,
            severity=FailureSeverity.CRITICAL
        )
        log.add_failure(failure)
        d = log.to_dict()
        assert d["failure_count"] == 1


class TestMESFailureHandler:
    """Test MES failure handler."""
    
    def test_handler_creation(self):
        handler = MESFailureHandler()
        assert len(handler.failures) == 0
    
    def test_check_critical_invariant_gate_pass(self):
        handler = MESFailureHandler()
        failure = handler.check_critical_invariant_gate(True)
        assert failure.blocks_execution is False
    
    def test_check_critical_invariant_gate_fail(self):
        handler = MESFailureHandler()
        failure = handler.check_critical_invariant_gate(False)
        assert failure.blocks_execution is True
        assert len(handler.failures) == 1
    
    def test_check_critical_fault_gate_no_faults(self):
        handler = MESFailureHandler()
        failure = handler.check_critical_fault_gate(0)
        assert failure.blocks_execution is False
    
    def test_check_critical_fault_gate_with_faults(self):
        handler = MESFailureHandler()
        failure = handler.check_critical_fault_gate(1)
        assert failure.blocks_execution is True
        assert len(handler.failures) == 1
    
    def test_check_deterministic_mismatch_gate_pass(self):
        handler = MESFailureHandler()
        failure = handler.check_deterministic_mismatch_gate(False)
        assert failure.blocks_execution is False
    
    def test_check_deterministic_mismatch_gate_fail(self):
        handler = MESFailureHandler()
        failure = handler.check_deterministic_mismatch_gate(True)
        assert failure.blocks_execution is True
    
    def test_check_contract_evolution_gate_pass(self):
        handler = MESFailureHandler()
        failure = handler.check_contract_evolution_gate(False)
        assert failure.blocks_execution is False
    
    def test_check_contract_evolution_gate_fail(self):
        handler = MESFailureHandler()
        failure = handler.check_contract_evolution_gate(True)
        assert failure.blocks_execution is True
    
    def test_check_provider_certification_gate_pass(self):
        handler = MESFailureHandler()
        failure = handler.check_provider_certification_gate(True)
        assert failure.blocks_execution is False
    
    def test_check_provider_certification_gate_fail(self):
        handler = MESFailureHandler()
        failure = handler.check_provider_certification_gate(False)
        assert failure.blocks_execution is True
    
    def test_check_determinism_score_gate_high_score(self):
        handler = MESFailureHandler()
        failure = handler.check_determinism_score_gate(0.95)
        assert failure.blocks_execution is False
    
    def test_check_determinism_score_gate_warning_score(self):
        handler = MESFailureHandler()
        failure = handler.check_determinism_score_gate(0.75)
        assert len(handler.failures) >= 1
    
    def test_check_determinism_score_gate_critical_score(self):
        handler = MESFailureHandler()
        failure = handler.check_determinism_score_gate(0.40)
        assert failure.blocks_execution is True
    
    def test_check_ece_envelope_gate_valid(self):
        handler = MESFailureHandler()
        failure = handler.check_ece_envelope_gate("created")
        assert failure.blocks_execution is False
    
    def test_check_ece_envelope_gate_invalid(self):
        handler = MESFailureHandler()
        failure = handler.check_ece_envelope_gate("invalid")
        assert failure.blocks_execution is True
    
    def test_classify_all_failures(self):
        handler = MESFailureHandler()
        config = {
            "invariants_verified": True,
            "critical_faults_count": 0,
            "deterministic_mismatch": False,
            "contract_violation": False,
            "provider_certified": True,
            "ece_status": "created"
        }
        handler.classify_all_failures(config, 0.95)
        # No blocking failures with valid config
        assert not handler.should_stop_pipeline()
    
    def test_has_blocking_failures_true(self):
        handler = MESFailureHandler()
        config = {
            "invariants_verified": False,
            "critical_faults_count": 0,
            "deterministic_mismatch": False,
            "contract_violation": False,
            "provider_certified": True,
            "ece_status": "created"
        }
        handler.classify_all_failures(config)
        assert handler.has_blocking_failures() is True
    
    def test_should_stop_pipeline_true(self):
        handler = MESFailureHandler()
        config = {
            "invariants_verified": False,
            "critical_faults_count": 0,
            "deterministic_mismatch": False,
            "contract_violation": False,
            "provider_certified": True,
            "ece_status": "created"
        }
        handler.classify_all_failures(config)
        assert handler.should_stop_pipeline() is True
    
    def test_get_failure_summary(self):
        handler = MESFailureHandler()
        config = {
            "invariants_verified": False,
            "critical_faults_count": 0,
            "deterministic_mismatch": False,
            "contract_violation": False,
            "provider_certified": True,
            "ece_status": "created"
        }
        handler.classify_all_failures(config)
        summary = handler.get_failure_summary()
        assert summary["total_failures"] >= 1
        assert summary["blocking_failures"] >= 1


class TestFailureValidator:
    """Test failure validator."""
    
    def test_validate_failure_gate_count_empty(self):
        handler = MESFailureHandler()
        passed, error = FailureValidator.validate_failure_gate_count(handler)
        assert passed is True
    
    def test_validate_blocking_enforcement_pass(self):
        handler = MESFailureHandler()
        handler.classify_all_failures(
            {"invariants_verified": True, "critical_faults_count": 0, 
             "deterministic_mismatch": False, "contract_violation": False,
             "provider_certified": True, "ece_status": "created"},
            0.95
        )
        passed, error = FailureValidator.validate_blocking_enforcement(handler)
        assert passed is True
    
    def test_validate_failure_messages_pass(self):
        handler = MESFailureHandler()
        handler.check_critical_invariant_gate(False)
        passed, error = FailureValidator.validate_failure_messages(handler)
        assert passed is True
    
    def test_multiple_failure_gates_triggered(self):
        handler = MESFailureHandler()
        config = {
            "invariants_verified": False,
            "critical_faults_count": 2,
            "deterministic_mismatch": True,
            "contract_violation": False,
            "provider_certified": False,
            "ece_status": "invalid"
        }
        handler.classify_all_failures(config, 0.30)
        
        assert len(handler.failures) >= 4
        assert handler.has_blocking_failures() is True
    
    def test_determinism_score_warning_not_blocking(self):
        handler = MESFailureHandler()
        failure = handler.check_determinism_score_gate(0.75)
        
        assert failure.severity.value in ["medium", "high"]
        assert failure.blocks_execution is False
    
    def test_all_gates_callable(self):
        handler = MESFailureHandler()
        
        # All gates should be callable
        handler.check_critical_invariant_gate(True)
        handler.check_critical_fault_gate(0)
        handler.check_deterministic_mismatch_gate(False)
        handler.check_contract_evolution_gate(False)
        handler.check_provider_certification_gate(True)
        handler.check_determinism_score_gate(0.95)
        handler.check_ece_envelope_gate("created")
    
    def test_failure_with_stage_and_subsystem(self):
        failure = MESFailure(
            failure_type=MESFailureType.CRITICAL_INVARIANT,
            severity=FailureSeverity.CRITICAL,
            stage_name="execution",
            subsystem="cec"
        )
        assert failure.stage_name == "execution"
        assert failure.subsystem == "cec"
    
    def test_failure_log_entries_ordered(self):
        log = MESFailureLog()
        failure1 = MESFailure(failure_type=MESFailureType.CRITICAL_INVARIANT)
        failure2 = MESFailure(failure_type=MESFailureType.CRITICAL_FAULT)
        
        log.add_failure(failure1)
        log.add_failure(failure2)
        
        assert log.entries[0].failure_type == MESFailureType.CRITICAL_INVARIANT
        assert log.entries[1].failure_type == MESFailureType.CRITICAL_FAULT
    
    def test_ece_envelope_all_valid_statuses(self):
        handler = MESFailureHandler()
        
        for status in ["created", "validated", "executed"]:
            failure = handler.check_ece_envelope_gate(status)
            assert failure.blocks_execution is False
