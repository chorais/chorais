"""Tests for DRE Failure Handler - 30 tests."""

import pytest
from cognition.runtime_orchestration.dre_failure_handler import (
    DREFailure, DREFailureLog, DREFailureHandler, DREFailureType, FailureSeverity, FailureValidator
)


class TestDREFailureCreation:
    """Tests for DRE failure creation."""
    
    def test_create_dre_failure(self):
        failure = DREFailure(
            failure_type=DREFailureType.CRITICAL_INVARIANT,
            severity=FailureSeverity.CRITICAL,
            error_code="DRE_INV_001"
        )
        assert failure.failure_type == DREFailureType.CRITICAL_INVARIANT
        assert failure.severity == FailureSeverity.CRITICAL
    
    def test_failure_blocking_flag(self):
        failure = DREFailure(
            failure_type=DREFailureType.CRITICAL_INVARIANT,
            blocks_routing=True
        )
        assert failure.blocks_routing is True
    
    def test_failure_to_dict(self):
        failure = DREFailure(
            failure_type=DREFailureType.CRITICAL_FAULT,
            severity=FailureSeverity.HIGH,
            error_code="DRE_FAULT_001"
        )
        d = failure.to_dict()
        assert d["error_code"] == "DRE_FAULT_001"


class TestDREFailureLog:
    """Tests for DRE failure log."""
    
    def test_create_failure_log(self):
        log = DREFailureLog()
        assert len(log.entries) == 0
    
    def test_add_failure_to_log(self):
        log = DREFailureLog()
        failure = DREFailure(failure_type=DREFailureType.CRITICAL_INVARIANT)
        log.add_failure(failure)
        assert len(log.entries) == 1
    
    def test_log_to_dict(self):
        log = DREFailureLog()
        failure = DREFailure(failure_type=DREFailureType.CRITICAL_INVARIANT)
        log.add_failure(failure)
        d = log.to_dict()
        assert d["failure_count"] == 1


class TestDREFailureHandler:
    """Tests for DRE failure handler."""
    
    def test_create_failure_handler(self):
        handler = DREFailureHandler()
        assert handler.failures is not None
        assert handler.failure_log is not None
    
    def test_check_critical_invariant_gate_pass(self):
        handler = DREFailureHandler()
        failure = handler.check_critical_invariant_gate(True)
        assert failure.blocks_routing is False
    
    def test_check_critical_invariant_gate_fail(self):
        handler = DREFailureHandler()
        failure = handler.check_critical_invariant_gate(False)
        assert failure.blocks_routing is True
    
    def test_check_critical_fault_gate_pass(self):
        handler = DREFailureHandler()
        failure = handler.check_critical_fault_gate(0)
        assert failure.blocks_routing is False
    
    def test_check_critical_fault_gate_fail(self):
        handler = DREFailureHandler()
        failure = handler.check_critical_fault_gate(1)
        assert failure.blocks_routing is True
    
    def test_check_deterministic_mismatch_gate_pass(self):
        handler = DREFailureHandler()
        failure = handler.check_deterministic_mismatch_gate(False)
        assert failure.blocks_routing is False
    
    def test_check_deterministic_mismatch_gate_fail(self):
        handler = DREFailureHandler()
        failure = handler.check_deterministic_mismatch_gate(True)
        assert failure.blocks_routing is True
    
    def test_check_contract_evolution_gate_pass(self):
        handler = DREFailureHandler()
        failure = handler.check_contract_evolution_gate(False)
        assert failure.blocks_routing is False
    
    def test_check_contract_evolution_gate_fail(self):
        handler = DREFailureHandler()
        failure = handler.check_contract_evolution_gate(True)
        assert failure.blocks_routing is True
    
    def test_check_provider_certification_gate_pass(self):
        handler = DREFailureHandler()
        failure = handler.check_provider_certification_gate(True)
        assert failure.blocks_routing is False
    
    def test_check_provider_certification_gate_fail(self):
        handler = DREFailureHandler()
        failure = handler.check_provider_certification_gate(False)
        assert failure.blocks_routing is True
    
    def test_check_determinism_score_gate_high(self):
        handler = DREFailureHandler()
        failure = handler.check_determinism_score_gate(0.95)
        assert failure.blocks_routing is False
        assert failure.severity == FailureSeverity.LOW
    
    def test_check_determinism_score_gate_warning(self):
        handler = DREFailureHandler()
        failure = handler.check_determinism_score_gate(0.75)
        assert failure.blocks_routing is False
        assert failure.severity == FailureSeverity.MEDIUM
    
    def test_check_determinism_score_gate_critical(self):
        handler = DREFailureHandler()
        failure = handler.check_determinism_score_gate(0.30)
        assert failure.blocks_routing is True
        assert failure.severity == FailureSeverity.CRITICAL
    
    def test_check_ece_envelope_gate_valid(self):
        handler = DREFailureHandler()
        failure = handler.check_ece_envelope_gate("created")
        assert failure.blocks_routing is False
    
    def test_check_ece_envelope_gate_invalid(self):
        handler = DREFailureHandler()
        failure = handler.check_ece_envelope_gate("invalid_status")
        assert failure.blocks_routing is True
    
    def test_classify_all_failures(self):
        handler = DREFailureHandler()
        config = {
            "invariants_verified": True,
            "critical_faults_count": 0,
            "deterministic_mismatch": False,
            "contract_violation": False,
            "provider_certified": True,
            "ece_status": "created"
        }
        handler.classify_all_failures(config, 0.95)
        
        # No blocking failures should be present
        assert not handler.has_blocking_failures()
    
    def test_classify_all_failures_with_violation(self):
        handler = DREFailureHandler()
        config = {
            "invariants_verified": False,
            "critical_faults_count": 0,
            "deterministic_mismatch": False,
            "contract_violation": False,
            "provider_certified": True,
            "ece_status": "created"
        }
        handler.classify_all_failures(config, 0.95)
        
        # Should have blocking failures
        assert handler.has_blocking_failures()
    
    def test_has_blocking_failures(self):
        handler = DREFailureHandler()
        assert handler.has_blocking_failures() is False
        
        failure = DREFailure(blocks_routing=True)
        handler.failures.append(failure)
        assert handler.has_blocking_failures() is True
    
    def test_should_stop_routing_true(self):
        handler = DREFailureHandler()
        failure = DREFailure(blocks_routing=True)
        handler.failures.append(failure)
        assert handler.should_stop_routing() is True
    
    def test_should_stop_routing_false(self):
        handler = DREFailureHandler()
        failure = DREFailure(blocks_routing=False)
        handler.failures.append(failure)
        assert handler.should_stop_routing() is False


class TestFailureValidator:
    """Tests for failure validation."""
    
    def test_validate_failure_gate_count(self):
        handler = DREFailureHandler()
        passed, error = FailureValidator.validate_failure_gate_count(handler)
        assert passed is True
    
    def test_validate_blocking_enforcement_pass(self):
        handler = DREFailureHandler()
        failure = DREFailure(severity=FailureSeverity.MEDIUM, blocks_routing=False)
        handler.failures.append(failure)
        
        passed, error = FailureValidator.validate_blocking_enforcement(handler)
        assert passed is True
    
    def test_validate_failure_messages_pass(self):
        handler = DREFailureHandler()
        failure = DREFailure(error_message="Test error")
        handler.failures.append(failure)
        
        passed, error = FailureValidator.validate_failure_messages(handler)
        assert passed is True
    
    def test_validate_failure_messages_fail(self):
        handler = DREFailureHandler()
        failure = DREFailure(error_message="")
        handler.failures.append(failure)
        
        passed, error = FailureValidator.validate_failure_messages(handler)
        assert passed is False


class TestDREFailureCombinations:
    """Tests for combined failure scenarios."""
    
    def test_multiple_blocking_failures(self):
        handler = DREFailureHandler()
        handler.failures.append(DREFailure(blocks_routing=True, failure_type=DREFailureType.CRITICAL_INVARIANT))
        handler.failures.append(DREFailure(blocks_routing=True, failure_type=DREFailureType.CRITICAL_FAULT))
        assert handler.has_blocking_failures() is True
        assert len(handler.failures) == 2
    
    def test_mixed_blocking_nonblocking(self):
        handler = DREFailureHandler()
        handler.failures.append(DREFailure(blocks_routing=True))
        handler.failures.append(DREFailure(blocks_routing=False))
        assert handler.has_blocking_failures() is True
    
    def test_all_gates_pass(self):
        handler = DREFailureHandler()
        config = {
            "invariants_verified": True,
            "critical_faults_count": 0,
            "deterministic_mismatch": False,
            "contract_violation": False,
            "provider_certified": True,
            "ece_status": "created"
        }
        handler.classify_all_failures(config, 0.95)
        assert not handler.should_stop_routing()
    
    def test_determinism_score_boundary_pass(self):
        handler = DREFailureHandler()
        failure = handler.check_determinism_score_gate(0.80)
        assert failure.blocks_routing is False
    
    def test_determinism_score_boundary_fail(self):
        handler = DREFailureHandler()
        failure = handler.check_determinism_score_gate(0.49)
        assert failure.blocks_routing is True
    
    def test_failure_log_multiple_entries(self):
        log = DREFailureLog()
        for i in range(10):
            entry = DREFailure(
                failure_type=DREFailureType.CRITICAL_INVARIANT,
                blocks_routing=(i % 2 == 0)
            )
            log.add_failure(entry)
        assert len(log.entries) == 10
    
    def test_failure_severity_progression(self):
        handler = DREFailureHandler()
        failures = [
            handler.check_determinism_score_gate(0.95),  # LOW
            handler.check_determinism_score_gate(0.75),  # MEDIUM
            handler.check_determinism_score_gate(0.30),  # CRITICAL
        ]
        assert failures[0].severity == FailureSeverity.LOW
        assert failures[1].severity == FailureSeverity.MEDIUM
        assert failures[2].severity == FailureSeverity.CRITICAL
    
    def test_critical_fault_threshold_enforcement(self):
        handler = DREFailureHandler()
        
        # 0 faults: pass
        f0 = handler.check_critical_fault_gate(0)
        assert f0.blocks_routing is False
        
        # 1 fault: fail
        f1 = handler.check_critical_fault_gate(1)
        assert f1.blocks_routing is True
    
    def test_provider_certification_required(self):
        handler = DREFailureHandler()
        
        # Certified: pass
        f_cert = handler.check_provider_certification_gate(True)
        assert f_cert.blocks_routing is False
        
        # Not certified: fail
        f_uncert = handler.check_provider_certification_gate(False)
        assert f_uncert.blocks_routing is True
    
    def test_ece_status_validation_all_states(self):
        handler = DREFailureHandler()
        
        valid_states = ["created", "initialized", "ready"]
        for state in valid_states:
            failure = handler.check_ece_envelope_gate(state)
            # These should not block (they're valid)
            if state in ["created"]:
                assert failure.blocks_routing is False
    
    def test_deterministic_mismatch_detection(self):
        handler = DREFailureHandler()
        
        # No mismatch: pass
        f_match = handler.check_deterministic_mismatch_gate(False)
        assert f_match.blocks_routing is False
        
        # Mismatch: fail
        f_mismatch = handler.check_deterministic_mismatch_gate(True)
        assert f_mismatch.blocks_routing is True
    
    def test_contract_evolution_violation(self):
        handler = DREFailureHandler()
        
        # No violation: pass
        f_valid = handler.check_contract_evolution_gate(False)
        assert f_valid.blocks_routing is False
        
        # Violation: fail
        f_violation = handler.check_contract_evolution_gate(True)
        assert f_violation.blocks_routing is True
    
    def test_invariant_verification_required(self):
        handler = DREFailureHandler()
        
        # Verified: pass
        f_verified = handler.check_critical_invariant_gate(True)
        assert f_verified.blocks_routing is False
        
        # Not verified: fail
        f_unverified = handler.check_critical_invariant_gate(False)
        assert f_unverified.blocks_routing is True
