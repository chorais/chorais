"""Tests for ODE Drift Quantifier - 40 tests."""

import pytest
from cognition.runtime_orchestration.ode_drift_quantifier import (
    DriftType, DriftQuantification, DriftLog, ODEDriftQuantifier, ODEDriftQuantifierValidator
)


class TestDriftType:
    """Tests for drift types."""
    
    def test_all_drift_types(self):
        types = [
            DriftType.ROUTING_DRIFT,
            DriftType.SCHEDULING_DRIFT,
            DriftType.ENVELOPE_DRIFT,
            DriftType.REPLAY_DRIFT,
            DriftType.DETERMINISM_DRIFT,
        ]
        assert len(types) == 5


class TestDriftQuantification:
    """Tests for drift quantification."""
    
    def test_create_drift(self):
        drift = DriftQuantification(cycle_index=0, drift_type="routing", drift_magnitude=0.5)
        assert drift.cycle_index == 0
        assert drift.drift_type == "routing"
        assert drift.drift_magnitude == 0.5
    
    def test_drift_severity(self):
        drift = DriftQuantification(severity="critical")
        assert drift.severity == "critical"
    
    def test_drift_to_dict(self):
        drift = DriftQuantification(cycle_index=1, drift_magnitude=0.3)
        d = drift.to_dict()
        assert d["cycle_index"] == 1
        assert d["drift_magnitude"] == 0.3


class TestDriftLog:
    """Tests for drift log."""
    
    def test_create_drift_log(self):
        log = DriftLog()
        assert len(log.entries) == 0
    
    def test_add_drift_entry(self):
        log = DriftLog()
        drift = DriftQuantification(drift_type="routing")
        log.add_drift(drift)
        assert len(log.entries) == 1
        assert log.entry_count == 1
    
    def test_get_critical_drifts(self):
        log = DriftLog()
        d1 = DriftQuantification(severity="critical")
        d2 = DriftQuantification(severity="high")
        log.add_drift(d1)
        log.add_drift(d2)
        
        critical = log.get_critical_drifts()
        assert len(critical) == 1


class TestODEDriftQuantifier:
    """Tests for drift quantifier."""
    
    def test_create_quantifier(self):
        quantifier = ODEDriftQuantifier()
        assert len(quantifier.drift_log.entries) == 0
    
    def test_quantify_routing_drift_first(self):
        quantifier = ODEDriftQuantifier()
        success, drift = quantifier.quantify_routing_drift("deterministic", 10, 0)
        assert success is True
        assert drift is None
    
    def test_quantify_routing_drift_change(self):
        quantifier = ODEDriftQuantifier()
        quantifier.quantify_routing_drift("strategy1", 10, 0)
        success, drift = quantifier.quantify_routing_drift("strategy2", 10, 1)
        assert success is False
        assert drift is not None
    
    def test_quantify_scheduling_drift_first(self):
        quantifier = ODEDriftQuantifier()
        success, drift = quantifier.quantify_scheduling_drift(1, 5, 0)
        assert success is True
    
    def test_quantify_scheduling_drift_regression(self):
        quantifier = ODEDriftQuantifier()
        quantifier.quantify_scheduling_drift(5, 10, 0)
        success, drift = quantifier.quantify_scheduling_drift(2, 10, 1)
        assert success is False
        assert drift is not None
    
    def test_quantify_envelope_drift_first(self):
        quantifier = ODEDriftQuantifier()
        success, drift = quantifier.quantify_envelope_drift("hash1", 0)
        assert success is True
    
    def test_quantify_envelope_drift_mismatch(self):
        quantifier = ODEDriftQuantifier()
        quantifier.quantify_envelope_drift("hash1", 0)
        success, drift = quantifier.quantify_envelope_drift("hash2", 1)
        assert success is False
        assert drift is not None
        assert drift.severity == "critical"
    
    def test_quantify_replay_drift_first(self):
        quantifier = ODEDriftQuantifier()
        success, drift = quantifier.quantify_replay_drift(True, 0)
        assert success is True
    
    def test_quantify_replay_drift_change(self):
        quantifier = ODEDriftQuantifier()
        quantifier.quantify_replay_drift(True, 0)
        success, drift = quantifier.quantify_replay_drift(False, 1)
        assert success is False
        assert drift is not None
    
    def test_quantify_determinism_drift_first(self):
        quantifier = ODEDriftQuantifier()
        success, drift = quantifier.quantify_determinism_drift(0.95, 0)
        assert success is True
    
    def test_quantify_determinism_drift_large_drop(self):
        quantifier = ODEDriftQuantifier()
        quantifier.quantify_determinism_drift(0.95, 0)
        success, drift = quantifier.quantify_determinism_drift(0.70, 1)
        assert success is False
        assert drift is not None
    
    def test_quantify_all_drifts(self):
        quantifier = ODEDriftQuantifier()
        drifts = quantifier.quantify_all_drifts(
            routing_strategy="strategy1",
            routing_nodes=10,
            stage_index=1,
            completed_tasks=5,
            envelope_hash="hash1",
            replay_aligned=True,
            determinism_score=0.95,
            cycle_index=0
        )
        assert isinstance(drifts, list)


class TestDriftValidator:
    """Tests for drift validator."""
    
    def test_validate_valid_drift(self):
        drift = DriftQuantification(drift_magnitude=0.5, severity="medium")
        passed, error = ODEDriftQuantifierValidator.validate_drift(drift)
        assert passed is True
    
    def test_validate_invalid_magnitude(self):
        drift = DriftQuantification(drift_magnitude=1.5)
        passed, error = ODEDriftQuantifierValidator.validate_drift(drift)
        assert passed is False
    
    def test_validate_invalid_severity(self):
        drift = DriftQuantification(severity="unknown")
        passed, error = ODEDriftQuantifierValidator.validate_drift(drift)
        assert passed is False
    
    def test_validate_valid_drift_log(self):
        log = DriftLog()
        drift = DriftQuantification(drift_magnitude=0.3, severity="low")
        log.add_drift(drift)
        passed, error = ODEDriftQuantifierValidator.validate_drift_log(log)
        assert passed is True
    
    def test_validate_invalid_drift_log(self):
        log = DriftLog()
        drift = DriftQuantification(drift_magnitude=2.0)  # Invalid
        log.add_drift(drift)
        passed, error = ODEDriftQuantifierValidator.validate_drift_log(log)
        assert passed is False


class TestDriftMagnitude:
    """Tests for drift magnitude calculation."""
    
    def test_drift_ranges(self):
        drift_low = DriftQuantification(drift_magnitude=0.05, severity="low")
        drift_med = DriftQuantification(drift_magnitude=0.15, severity="medium")
        drift_high = DriftQuantification(drift_magnitude=0.5, severity="high")
        drift_crit = DriftQuantification(drift_magnitude=1.0, severity="critical")
        
        passed, _ = ODEDriftQuantifierValidator.validate_drift(drift_low)
        assert passed is True
        passed, _ = ODEDriftQuantifierValidator.validate_drift(drift_crit)
        assert passed is True


class TestDriftBaselineTracking:
    """Tests for drift baseline tracking."""
    
    def test_routing_baseline_stored(self):
        quantifier = ODEDriftQuantifier()
        quantifier.quantify_routing_drift("strategy1", 10, 0)
        assert quantifier.routing_baseline["strategy"] == "strategy1"
    
    def test_scheduling_baseline_stored(self):
        quantifier = ODEDriftQuantifier()
        quantifier.quantify_scheduling_drift(1, 5, 0)
        assert quantifier.scheduling_baseline["stage"] == 1
    
    def test_envelope_baseline_stored(self):
        quantifier = ODEDriftQuantifier()
        quantifier.quantify_envelope_drift("hash1", 0)
        assert quantifier.envelope_baseline == "hash1"
    
    def test_replay_baseline_stored(self):
        quantifier = ODEDriftQuantifier()
        quantifier.quantify_replay_drift(True, 0)
        assert quantifier.replay_baseline is True
    
    def test_determinism_baseline_stored(self):
        quantifier = ODEDriftQuantifier()
        quantifier.quantify_determinism_drift(0.95, 0)
        assert quantifier.determinism_baseline == 0.95


class TestDriftLogging:
    """Tests for drift logging."""
    
    def test_drift_logged_on_detection(self):
        quantifier = ODEDriftQuantifier()
        quantifier.quantify_routing_drift("s1", 10, 0)
        quantifier.quantify_routing_drift("s2", 10, 1)
        
        assert len(quantifier.drift_log.entries) == 1
    
    def test_multiple_drifts_logged(self):
        quantifier = ODEDriftQuantifier()
        quantifier.quantify_routing_drift("s1", 10, 0)
        quantifier.quantify_routing_drift("s2", 10, 1)
        quantifier.quantify_envelope_drift("h1", 2)
        quantifier.quantify_envelope_drift("h2", 3)
        
        assert len(quantifier.drift_log.entries) >= 2


class TestDriftSeverity:
    """Tests for drift severity levels."""
    
    def test_severity_low(self):
        drift = DriftQuantification(severity="low")
        passed, _ = ODEDriftQuantifierValidator.validate_drift(drift)
        assert passed is True
        assert drift.severity == "low"
    
    def test_severity_critical(self):
        drift = DriftQuantification(severity="critical", drift_magnitude=1.0)
        passed, _ = ODEDriftQuantifierValidator.validate_drift(drift)
        assert passed is True
        assert drift.severity == "critical"


class TestDriftAdvanced:
    """Advanced drift quantifier tests."""
    
    def test_quantify_determinism_drift_first(self):
        quantifier = ODEDriftQuantifier()
        success, drift = quantifier.quantify_determinism_drift(0.9, 0)
        assert success is True
    
    def test_drift_with_change_detected(self):
        quantifier = ODEDriftQuantifier()
        quantifier.quantify_routing_drift("s1", 1.0, 0)
        success, drift = quantifier.quantify_routing_drift("s2", 1.0, 1)
        assert success is False
        assert drift is not None
    
    def test_all_five_drifts_quantifiable(self):
        quantifier = ODEDriftQuantifier()
        
        # Establish baselines
        routing_success, _ = quantifier.quantify_routing_drift("s1", 1.0, 0)
        scheduling_success, _ = quantifier.quantify_scheduling_drift(1, 10, 0)
        envelope_success, _ = quantifier.quantify_envelope_drift("h1", 0)
        replay_success, _ = quantifier.quantify_replay_drift(True, 0)
        determinism_success, _ = quantifier.quantify_determinism_drift(0.9, 0)
        
        assert all([routing_success, scheduling_success, envelope_success, replay_success, determinism_success])
    
    def test_drift_log_accumulates(self):
        quantifier = ODEDriftQuantifier()
        quantifier.quantify_routing_drift("s1", 1.0, 0)
        quantifier.quantify_routing_drift("s2", 1.0, 1)
        quantifier.quantify_scheduling_drift(1, 10, 0)
        quantifier.quantify_scheduling_drift(2, 5, 1)
        assert len(quantifier.drift_log.entries) >= 2
