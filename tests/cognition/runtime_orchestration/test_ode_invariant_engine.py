"""Tests for ODE Invariant Engine - 40 tests."""

import pytest
from cognition.runtime_orchestration.ode_invariant_engine import (
    InvariantType, InvariantViolation, InvariantLog, ODEInvariantEngine, ODEInvariantEngineValidator
)


class TestInvariantType:
    """Tests for invariant types."""
    
    def test_all_invariant_types(self):
        types = [
            InvariantType.ROUTING_DETERMINISM,
            InvariantType.SCHEDULING_DETERMINISM,
            InvariantType.ENVELOPE_DETERMINISM,
            InvariantType.REPLAY_DETERMINISM,
            InvariantType.CYCLE_TO_CYCLE,
        ]
        assert len(types) == 5


class TestInvariantViolation:
    """Tests for invariant violation."""
    
    def test_create_violation(self):
        viol = InvariantViolation(invariant_type="routing", cycle_index=5)
        assert viol.invariant_type == "routing"
        assert viol.cycle_index == 5
    
    def test_violation_blocking(self):
        viol = InvariantViolation(blocking=True)
        assert viol.blocking is True
    
    def test_violation_to_dict(self):
        viol = InvariantViolation(invariant_type="scheduling", violation_message="test")
        d = viol.to_dict()
        assert d["invariant_type"] == "scheduling"
        assert d["violation_message"] == "test"


class TestInvariantLog:
    """Tests for invariant log."""
    
    def test_create_log(self):
        log = InvariantLog()
        assert len(log.entries) == 0
    
    def test_add_violation(self):
        log = InvariantLog()
        viol = InvariantViolation(invariant_type="routing")
        log.add_violation(viol)
        assert len(log.entries) == 1
        assert log.entry_count == 1
    
    def test_get_blocking_violations(self):
        log = InvariantLog()
        v1 = InvariantViolation(blocking=True)
        v2 = InvariantViolation(blocking=False)
        log.add_violation(v1)
        log.add_violation(v2)
        
        blocking = log.get_blocking_violations()
        assert len(blocking) == 1


class TestODEInvariantEngine:
    """Tests for invariant engine."""
    
    def test_create_engine(self):
        engine = ODEInvariantEngine()
        assert len(engine.invariant_log.entries) == 0
    
    def test_check_routing_determinism_first(self):
        engine = ODEInvariantEngine()
        success, viol = engine.check_routing_determinism_invariant("strategy1", 0)
        assert success is True
        assert viol is None
    
    def test_check_routing_determinism_change(self):
        engine = ODEInvariantEngine()
        engine.check_routing_determinism_invariant("strategy1", 0)
        success, viol = engine.check_routing_determinism_invariant("strategy2", 1)
        assert success is False
        assert viol is not None
        assert viol.blocking is True
    
    def test_check_scheduling_determinism_first(self):
        engine = ODEInvariantEngine()
        success, viol = engine.check_scheduling_determinism_invariant(1, 0)
        assert success is True
    
    def test_check_scheduling_determinism_regression(self):
        engine = ODEInvariantEngine()
        engine.check_scheduling_determinism_invariant(5, 0)
        success, viol = engine.check_scheduling_determinism_invariant(2, 1)
        assert success is False
        assert viol is not None
        assert viol.severity == "critical"
    
    def test_check_envelope_determinism_first(self):
        engine = ODEInvariantEngine()
        success, viol = engine.check_envelope_determinism_invariant("hash1", 0)
        assert success is True
    
    def test_check_envelope_determinism_mismatch(self):
        engine = ODEInvariantEngine()
        engine.check_envelope_determinism_invariant("hash1", 0)
        success, viol = engine.check_envelope_determinism_invariant("hash2", 1)
        assert success is False
        assert viol is not None
        assert viol.blocking is True
    
    def test_check_replay_determinism_first(self):
        engine = ODEInvariantEngine()
        success, viol = engine.check_replay_determinism_invariant(True, 0)
        assert success is True
    
    def test_check_replay_determinism_change(self):
        engine = ODEInvariantEngine()
        engine.check_replay_determinism_invariant(True, 0)
        success, viol = engine.check_replay_determinism_invariant(False, 1)
        assert success is False
        assert viol is not None
    
    def test_check_cycle_to_cycle_first(self):
        engine = ODEInvariantEngine()
        success, viol = engine.check_cycle_to_cycle_invariant(0.95, 0)
        assert success is True
    
    def test_check_cycle_to_cycle_large_drop(self):
        engine = ODEInvariantEngine()
        engine.check_cycle_to_cycle_invariant(0.95, 0)
        success, viol = engine.check_cycle_to_cycle_invariant(0.50, 1)
        assert success is False
        assert viol is not None
    
    def test_check_all_invariants(self):
        engine = ODEInvariantEngine()
        violations = engine.check_all_invariants(
            routing_strategy="s1",
            stage_index=1,
            envelope_hash="h1",
            replay_aligned=True,
            determinism_score=0.95,
            cycle_index=0
        )
        assert isinstance(violations, list)
    
    def test_has_blocking_violations_none(self):
        engine = ODEInvariantEngine()
        assert engine.has_blocking_violations() is False
    
    def test_has_blocking_violations_some(self):
        engine = ODEInvariantEngine()
        engine.check_routing_determinism_invariant("s1", 0)
        engine.check_routing_determinism_invariant("s2", 1)
        assert engine.has_blocking_violations() is True


class TestInvariantValidator:
    """Tests for invariant validator."""
    
    def test_validate_valid_violation(self):
        viol = InvariantViolation(invariant_type="routing", severity="high")
        passed, error = ODEInvariantEngineValidator.validate_violation(viol)
        assert passed is True
    
    def test_validate_invalid_no_type(self):
        viol = InvariantViolation(invariant_type="")
        passed, error = ODEInvariantEngineValidator.validate_violation(viol)
        assert passed is False
    
    def test_validate_invalid_severity(self):
        viol = InvariantViolation(invariant_type="routing", severity="unknown")
        passed, error = ODEInvariantEngineValidator.validate_violation(viol)
        assert passed is False
    
    def test_validate_valid_log(self):
        log = InvariantLog()
        viol = InvariantViolation(invariant_type="routing", severity="high")
        log.add_violation(viol)
        passed, error = ODEInvariantEngineValidator.validate_invariant_log(log)
        assert passed is True


class TestInvariantSeverity:
    """Tests for invariant violation severity."""
    
    def test_severity_low(self):
        viol = InvariantViolation(severity="low")
        assert viol.severity == "low"
    
    def test_severity_critical(self):
        viol = InvariantViolation(severity="critical")
        assert viol.severity == "critical"
    
    def test_all_severity_levels(self):
        levels = ["low", "medium", "high", "critical"]
        for level in levels:
            viol = InvariantViolation(invariant_type="routing", severity=level)
            passed, _ = ODEInvariantEngineValidator.validate_violation(viol)
            assert passed is True


class TestInvariantMetadata:
    """Tests for invariant violation metadata."""
    
    def test_violation_has_unique_id(self):
        v1 = InvariantViolation()
        v2 = InvariantViolation()
        assert v1.violation_id != v2.violation_id
    
    def test_violation_has_timestamp(self):
        viol = InvariantViolation()
        assert viol.timestamp is not None
    
    def test_violation_cycle_index(self):
        viol = InvariantViolation(cycle_index=5)
        assert viol.cycle_index == 5


class TestInvariantPropagation:
    """Tests for invariant propagation."""
    
    def test_routing_baseline_propagation(self):
        engine = ODEInvariantEngine()
        engine.check_routing_determinism_invariant("strategy1", 0)
        assert engine.routing_baseline == "strategy1"
    
    def test_scheduling_baseline_propagation(self):
        engine = ODEInvariantEngine()
        engine.check_scheduling_determinism_invariant(2, 0)
        assert engine.scheduling_baseline == 2
    
    def test_envelope_baseline_propagation(self):
        engine = ODEInvariantEngine()
        engine.check_envelope_determinism_invariant("hash1", 0)
        assert engine.envelope_baseline == "hash1"
    
    def test_replay_baseline_propagation(self):
        engine = ODEInvariantEngine()
        engine.check_replay_determinism_invariant(True, 0)
        assert engine.replay_baseline is True
    
    def test_determinism_baseline_propagation(self):
        engine = ODEInvariantEngine()
        engine.check_cycle_to_cycle_invariant(0.95, 0)
        assert engine.previous_cycle_determinism == 0.95


class TestInvariantLogging:
    """Tests for invariant logging."""
    
    def test_violations_logged(self):
        engine = ODEInvariantEngine()
        engine.check_routing_determinism_invariant("s1", 0)
        engine.check_routing_determinism_invariant("s2", 1)
        
        assert len(engine.invariant_log.entries) == 1
    
    def test_multiple_violations_logged(self):
        engine = ODEInvariantEngine()
        engine.check_routing_determinism_invariant("s1", 0)
        engine.check_routing_determinism_invariant("s2", 1)
        engine.check_envelope_determinism_invariant("h1", 2)
        engine.check_envelope_determinism_invariant("h2", 3)
        
        assert len(engine.invariant_log.entries) >= 2


class TestInvariantBlockingStatus:
    """Tests for invariant blocking status."""
    
    def test_routing_blocking(self):
        viol = InvariantViolation(invariant_type="routing_determinism", blocking=True)
        assert viol.blocking is True
    
    def test_cycle_to_cycle_non_blocking(self):
        viol = InvariantViolation(invariant_type="cycle_to_cycle", blocking=False)
        assert viol.blocking is False
