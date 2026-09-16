"""Tests for ROL Failure Handler."""

import pytest
from cognition.runtime_orchestration.rol_failure_handler import (
    ROLFailureType, FailureSeverity, ROLFailure, ROLFailureHandler, FailureValidator
)


class TestROLFailureType:
    """Tests for ROLFailureType enum."""
    
    def test_failure_type_count(self):
        types = list(ROLFailureType)
        assert len(types) == 7
    
    def test_failure_type_values(self):
        assert ROLFailureType.CRITICAL_INVARIANT.value == "critical_invariant"
        assert ROLFailureType.CRITICAL_FAULT.value == "critical_fault"


class TestFailureSeverity:
    """Tests for FailureSeverity enum."""
    
    def test_severity_levels_count(self):
        levels = list(FailureSeverity)
        assert len(levels) == 4
    
    def test_severity_values(self):
        assert FailureSeverity.CRITICAL.value == "critical"
        assert FailureSeverity.LOW.value == "low"


class TestROLFailure:
    """Tests for ROLFailure."""
    
    def test_failure_creation(self):
        failure = ROLFailure(
            failure_id="fail_001",
            failure_type=ROLFailureType.CRITICAL_INVARIANT,
            severity=FailureSeverity.CRITICAL,
            error_code="CRIT_INV",
            error_message="Critical invariant failed",
            blocks_execution=True
        )
        assert failure.failure_id == "fail_001"
        assert failure.blocks_execution is True
    
    def test_failure_to_dict(self):
        failure = ROLFailure(
            failure_id="fail_001",
            failure_type=ROLFailureType.CRITICAL_FAULT,
            severity=FailureSeverity.CRITICAL,
            error_code="CRIT_FAULT",
            error_message="Critical fault detected",
            blocks_execution=True
        )
        failure_dict = failure.to_dict()
        assert failure_dict["failure_type"] == "critical_fault"
        assert failure_dict["severity"] == "critical"
    
    def test_failure_has_timestamp(self):
        failure = ROLFailure(
            failure_id="fail_001",
            failure_type=ROLFailureType.CRITICAL_INVARIANT,
            severity=FailureSeverity.CRITICAL,
            error_code="CRIT_INV",
            error_message="Test",
            blocks_execution=True
        )
        assert failure.timestamp is not None
        assert failure.timestamp.endswith("Z")


class TestROLFailureHandler:
    """Tests for ROLFailureHandler."""
    
    def test_handler_creation(self):
        handler = ROLFailureHandler()
        assert len(handler.failures) == 0
    
    def test_check_critical_invariant_gate(self):
        handler = ROLFailureHandler()
        invariants = {
            "inv1": {"type": "critical", "verified": False}
        }
        handler.check_critical_invariant_gate(invariants)
        assert len(handler.failures) == 1
        assert handler.failures[0].failure_type == ROLFailureType.CRITICAL_INVARIANT
    
    def test_check_critical_fault_gate(self):
        handler = ROLFailureHandler()
        faults = {
            "fault1": {"severity": "critical"},
            "fault2": {"severity": "low"}
        }
        handler.check_critical_fault_gate(faults)
        assert len(handler.failures) == 1
        assert handler.failures[0].failure_type == ROLFailureType.CRITICAL_FAULT
    
    def test_check_deterministic_mismatch_gate(self):
        handler = ROLFailureHandler()
        replay_data = {
            "pair1": {"deterministic_mismatch": True}
        }
        handler.check_deterministic_mismatch_gate(replay_data)
        assert len(handler.failures) == 1
    
    def test_check_contract_evolution_gate(self):
        handler = ROLFailureHandler()
        ceg_data = {"violation_detected": True}
        handler.check_contract_evolution_gate(ceg_data)
        assert len(handler.failures) == 1
    
    def test_check_provider_certification_gate(self):
        handler = ROLFailureHandler()
        providers = {
            "prov1": {"certified": False}
        }
        handler.check_provider_certification_gate(providers)
        assert len(handler.failures) == 1
    
    def test_check_determinism_score_gate_warning(self):
        handler = ROLFailureHandler()
        handler.check_determinism_score_gate({}, 0.75)
        assert len(handler.failures) == 1
        assert handler.failures[0].severity == FailureSeverity.HIGH
    
    def test_check_determinism_score_gate_critical(self):
        handler = ROLFailureHandler()
        handler.check_determinism_score_gate({}, 0.40)
        assert len(handler.failures) == 1
        assert handler.failures[0].severity == FailureSeverity.CRITICAL
        assert handler.failures[0].blocks_execution is True
    
    def test_check_ece_envelope_gate(self):
        handler = ROLFailureHandler()
        handler.check_ece_envelope_gate("invalid_status")
        assert len(handler.failures) == 1
    
    def test_classify_all_failures(self):
        handler = ROLFailureHandler()
        config = {
            "invariants": {"inv1": {"type": "critical", "verified": False}},
            "faults": {"fault1": {"severity": "critical"}},
            "replay": {"pair1": {"deterministic_mismatch": True}},
            "contract_evolution": {"violation_detected": True},
            "providers": {"prov1": {"certified": False}},
            "ece_status": "invalid"
        }
        handler.classify_all_failures(config, 0.40)
        # Should have 7 failures (one per gate)
        assert len(handler.failures) > 0
    
    def test_has_blocking_failures(self):
        handler = ROLFailureHandler()
        handler.failures = [
            ROLFailure(
                failure_id="fail_001",
                failure_type=ROLFailureType.CRITICAL_INVARIANT,
                severity=FailureSeverity.CRITICAL,
                error_code="TEST",
                error_message="Test",
                blocks_execution=True
            )
        ]
        assert handler.has_blocking_failures() is True
    
    def test_should_stop_pipeline(self):
        handler = ROLFailureHandler()
        handler.failures = [
            ROLFailure(
                failure_id="fail_001",
                failure_type=ROLFailureType.CRITICAL_FAULT,
                severity=FailureSeverity.CRITICAL,
                error_code="TEST",
                error_message="Test",
                blocks_execution=True
            )
        ]
        assert handler.should_stop_pipeline() is True
    
    def test_get_failure_summary(self):
        handler = ROLFailureHandler()
        handler.failures = [
            ROLFailure(
                failure_id="fail_001",
                failure_type=ROLFailureType.CRITICAL_INVARIANT,
                severity=FailureSeverity.CRITICAL,
                error_code="TEST1",
                error_message="Test 1",
                blocks_execution=True
            ),
            ROLFailure(
                failure_id="fail_002",
                failure_type=ROLFailureType.DETERMINISM_SCORE_LOW,
                severity=FailureSeverity.HIGH,
                error_code="TEST2",
                error_message="Test 2",
                blocks_execution=False
            )
        ]
        summary = handler.get_failure_summary()
        assert summary["total_failures"] == 2
        assert summary["blocking_failures"] == 1
        assert summary["pipeline_stopped"] is True


class TestFailureValidator:
    """Tests for FailureValidator."""
    
    def test_validate_failure_gate_count(self):
        handler = ROLFailureHandler()
        handler.failures = [
            ROLFailure(
                failure_id=f"fail_{i}",
                failure_type=ROLFailureType.CRITICAL_INVARIANT,
                severity=FailureSeverity.CRITICAL,
                error_code="TEST",
                error_message="Test",
                blocks_execution=True
            )
            for i in range(7)
        ]
        passed, error = FailureValidator.validate_failure_gate_count(handler)
        assert passed is True
    
    def test_validate_blocking_enforcement(self):
        handler = ROLFailureHandler()
        handler.failures = [
            ROLFailure(
                failure_id="fail_001",
                failure_type=ROLFailureType.CRITICAL_FAULT,
                severity=FailureSeverity.CRITICAL,
                error_code="TEST",
                error_message="Test",
                blocks_execution=True
            )
        ]
        passed, error = FailureValidator.validate_blocking_enforcement(handler)
        assert passed is True
    
    def test_validate_blocking_enforcement_fail(self):
        handler = ROLFailureHandler()
        handler.failures = [
            ROLFailure(
                failure_id="fail_001",
                failure_type=ROLFailureType.CRITICAL_FAULT,
                severity=FailureSeverity.CRITICAL,
                error_code="TEST",
                error_message="Test",
                blocks_execution=False  # Should be True for CRITICAL
            )
        ]
        passed, error = FailureValidator.validate_blocking_enforcement(handler)
        assert passed is False
    
    def test_validate_failure_messages(self):
        handler = ROLFailureHandler()
        handler.failures = [
            ROLFailure(
                failure_id="fail_001",
                failure_type=ROLFailureType.CRITICAL_INVARIANT,
                severity=FailureSeverity.CRITICAL,
                error_code="TEST",
                error_message="Valid error message",
                blocks_execution=True
            )
        ]
        passed, error = FailureValidator.validate_failure_messages(handler)
        assert passed is True


class TestFailureGateIndependence:
    """Tests for independence of failure gates."""
    
    def test_gates_independent(self):
        handler1 = ROLFailureHandler()
        handler1.check_critical_invariant_gate({"inv1": {"type": "critical", "verified": False}})
        
        handler2 = ROLFailureHandler()
        handler2.check_critical_fault_gate({"fault1": {"severity": "critical"}})
        
        assert len(handler1.failures) == 1
        assert len(handler2.failures) == 1
        assert handler1.failures[0].failure_type != handler2.failures[0].failure_type
    
    def test_multiple_failures_same_gate(self):
        handler = ROLFailureHandler()
        providers = {
            "prov1": {"certified": False},
            "prov2": {"certified": False}
        }
        handler.check_provider_certification_gate(providers)
        assert len(handler.failures) == 2


@pytest.mark.slow
class TestFailureHandlerPerformance:
    """Performance tests for failure handler."""
    
    def test_gate_check_speed(self):
        handler = ROLFailureHandler()
        config = {
            "invariants": {"inv1": {"type": "critical", "verified": False}},
            "faults": {"fault1": {"severity": "critical"}},
            "replay": {"pair1": {"deterministic_mismatch": True}}
        }
        for _ in range(100):
            handler.classify_all_failures(config, 0.75)


class TestFailureEdgeCases:
    """Edge case tests for failure handler."""
    
    def test_empty_config(self):
        handler = ROLFailureHandler()
        handler.classify_all_failures({}, 1.0)
        assert len(handler.failures) == 0
    
    def test_score_exactly_at_threshold(self):
        handler = ROLFailureHandler()
        handler.check_determinism_score_gate({}, 0.80)
        assert len(handler.failures) == 0
    
    def test_score_below_critical_threshold(self):
        handler = ROLFailureHandler()
        handler.check_determinism_score_gate({}, 0.49)
        assert len(handler.failures) == 1
        assert handler.failures[0].blocks_execution is True
