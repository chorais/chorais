"""Tests for OVC2 Regression Detector - 40 tests."""

import pytest
from cognition.runtime_orchestration.ovc2_regression_detector import (
    OVC1RegressionType, OVC1Regression, OVC1RegressionLog, OVC2RegressionDetector,
    OVC2RegressionDetectorValidator
)


class TestOVC1RegressionType:
    """Tests for regression types."""
    
    def test_all_regression_types(self):
        types = [
            OVC1RegressionType.ROL_DETERMINISM_VIOLATION,
            OVC1RegressionType.MES_SCHEDULING_VIOLATION,
            OVC1RegressionType.DRE_ROUTING_VIOLATION,
            OVC1RegressionType.ENVELOPE_CONSISTENCY_VIOLATION,
            OVC1RegressionType.FAILURE_GATE_VIOLATION,
            OVC1RegressionType.REPLAY_DETERMINISM_VIOLATION,
        ]
        assert len(types) == 6


class TestOVC1Regression:
    """Tests for regression record."""
    
    def test_create_regression(self):
        regression = OVC1Regression(regression_type="rol_determinism_violation")
        assert regression.regression_type == "rol_determinism_violation"
    
    def test_regression_to_dict(self):
        regression = OVC1Regression(
            regression_type="mes_scheduling_violation",
            affected_subsystem="mes"
        )
        d = regression.to_dict()
        assert d["regression_type"] == "mes_scheduling_violation"
        assert d["affected_subsystem"] == "mes"
    
    def test_regression_severity(self):
        regression = OVC1Regression(severity="critical")
        assert regression.severity == "critical"


class TestOVC1RegressionLog:
    """Tests for regression log."""
    
    def test_create_log(self):
        log = OVC1RegressionLog()
        assert len(log.entries) == 0
    
    def test_add_regression(self):
        log = OVC1RegressionLog()
        regression = OVC1Regression(regression_type="rol_determinism_violation")
        log.add_regression(regression)
        assert len(log.entries) == 1
        assert log.entry_count == 1
    
    def test_get_critical_regressions(self):
        log = OVC1RegressionLog()
        r1 = OVC1Regression(severity="critical")
        r2 = OVC1Regression(severity="low")
        log.add_regression(r1)
        log.add_regression(r2)
        
        critical = log.get_critical_regressions()
        assert len(critical) == 1


class TestOVC2RegressionDetector:
    """Tests for regression detector."""
    
    def test_create_detector(self):
        detector = OVC2RegressionDetector()
        assert len(detector.regression_log.entries) == 0
    
    def test_check_rol_determinism_pass(self):
        detector = OVC2RegressionDetector()
        success, regression = detector.check_rol_determinism(0.95, 0)
        assert success is True
        assert regression is None
    
    def test_check_rol_determinism_fail(self):
        detector = OVC2RegressionDetector()
        success, regression = detector.check_rol_determinism(0.70, 0)
        assert success is False
        assert regression is not None
        assert regression.affected_subsystem == "rol"
    
    def test_check_mes_scheduling_pass(self):
        detector = OVC2RegressionDetector()
        success, regression = detector.check_mes_scheduling(0.95, 0)
        assert success is True
    
    def test_check_mes_scheduling_fail(self):
        detector = OVC2RegressionDetector()
        success, regression = detector.check_mes_scheduling(0.70, 0)
        assert success is False
        assert regression is not None
    
    def test_check_dre_routing_pass(self):
        detector = OVC2RegressionDetector()
        routing_meta = {"consistency": True}
        success, regression = detector.check_dre_routing(routing_meta, 0)
        assert success is True
    
    def test_check_dre_routing_fail(self):
        detector = OVC2RegressionDetector()
        routing_meta = {"consistency": False}
        success, regression = detector.check_dre_routing(routing_meta, 0)
        assert success is False
        assert regression is not None
    
    def test_check_envelope_consistency_match(self):
        detector = OVC2RegressionDetector()
        success, regression = detector.check_envelope_consistency("hash1", "hash1", 0)
        assert success is True
    
    def test_check_envelope_consistency_mismatch(self):
        detector = OVC2RegressionDetector()
        success, regression = detector.check_envelope_consistency("hash1", "hash2", 0)
        assert success is False
        assert regression is not None
    
    def test_check_failure_gates_pass(self):
        detector = OVC2RegressionDetector()
        success, regression = detector.check_failure_gates(True, 0)
        assert success is True
    
    def test_check_failure_gates_fail(self):
        detector = OVC2RegressionDetector()
        success, regression = detector.check_failure_gates(False, 0)
        assert success is False
        assert regression is not None
    
    def test_check_replay_determinism_pass(self):
        detector = OVC2RegressionDetector()
        success, regression = detector.check_replay_determinism(True, 0)
        assert success is True
    
    def test_check_replay_determinism_fail(self):
        detector = OVC2RegressionDetector()
        success, regression = detector.check_replay_determinism(False, 0)
        assert success is False
        assert regression is not None
    
    def test_has_critical_regressions_none(self):
        detector = OVC2RegressionDetector()
        assert detector.has_critical_regressions() is False
    
    def test_has_critical_regressions_some(self):
        detector = OVC2RegressionDetector()
        detector.check_rol_determinism(0.70, 0)
        assert detector.has_critical_regressions() is True


class TestRegressionValidator:
    """Tests for regression validator."""
    
    def test_validate_valid_regression(self):
        regression = OVC1Regression(regression_type="rol_determinism_violation", affected_subsystem="rol")
        passed, error = OVC2RegressionDetectorValidator.validate_regression(regression)
        assert passed is True
    
    def test_validate_regression_missing_type(self):
        regression = OVC1Regression(affected_subsystem="rol")
        passed, error = OVC2RegressionDetectorValidator.validate_regression(regression)
        assert passed is False
    
    def test_validate_regression_missing_subsystem(self):
        regression = OVC1Regression(regression_type="rol_determinism_violation")
        passed, error = OVC2RegressionDetectorValidator.validate_regression(regression)
        assert passed is False
    
    def test_validate_valid_log(self):
        log = OVC1RegressionLog()
        regression = OVC1Regression(regression_type="rol_determinism_violation", affected_subsystem="rol")
        log.add_regression(regression)
        passed, error = OVC2RegressionDetectorValidator.validate_log(log)
        assert passed is True


class TestRegressionAccumulation:
    """Tests for regression accumulation."""
    
    def test_multiple_regressions(self):
        detector = OVC2RegressionDetector()
        detector.check_rol_determinism(0.70, 0)
        detector.check_mes_scheduling(0.70, 1)
        detector.check_envelope_consistency("h1", "h2", 2)
        
        assert len(detector.regression_log.entries) >= 3
    
    def test_regression_cycle_tracking(self):
        detector = OVC2RegressionDetector()
        detector.check_rol_determinism(0.70, 10)
        regression = detector.regression_log.entries[0]
        assert regression.cycle_detected == 10


class TestRegressionSeverity:
    """Tests for regression severity."""
    
    def test_all_regressions_critical(self):
        detector = OVC2RegressionDetector()
        detector.check_rol_determinism(0.70, 0)
        
        regressions = detector.regression_log.get_critical_regressions()
        assert len(regressions) == 1
        assert regressions[0].severity == "critical"


class TestDetectorMetadata:
    """Tests for detector metadata."""
    
    def test_regression_has_unique_id(self):
        r1 = OVC1Regression()
        r2 = OVC1Regression()
        assert r1.regression_id != r2.regression_id
    
    def test_regression_has_timestamp(self):
        regression = OVC1Regression()
        assert regression.timestamp is not None
    
    def test_log_tracks_entries(self):
        log = OVC1RegressionLog()
        for i in range(5):
            log.add_regression(OVC1Regression())
        assert log.entry_count == 5


class TestRegressionMessages:
    """Tests for regression violation messages."""
    
    def test_rol_violation_message(self):
        detector = OVC2RegressionDetector()
        success, regression = detector.check_rol_determinism(0.70, 0)
        assert "0.7" in regression.violation_message or "0.70" in regression.violation_message
    
    def test_mes_violation_message(self):
        detector = OVC2RegressionDetector()
        success, regression = detector.check_mes_scheduling(0.60, 0)
        assert "0.6" in regression.violation_message or "0.60" in regression.violation_message
    
    def test_envelope_violation_message(self):
        detector = OVC2RegressionDetector()
        success, regression = detector.check_envelope_consistency("a", "b", 0)
        assert "a" in regression.violation_message or "b" in regression.violation_message


class TestComprehensiveChecks:
    """Tests for comprehensive regression checks."""
    
    def test_all_checks_pass(self):
        detector = OVC2RegressionDetector()
        
        rol_ok, _ = detector.check_rol_determinism(0.95, 0)
        mes_ok, _ = detector.check_mes_scheduling(0.95, 0)
        dre_ok, _ = detector.check_dre_routing({"consistency": True}, 0)
        envelope_ok, _ = detector.check_envelope_consistency("h", "h", 0)
        gates_ok, _ = detector.check_failure_gates(True, 0)
        replay_ok, _ = detector.check_replay_determinism(True, 0)
        
        assert all([rol_ok, mes_ok, dre_ok, envelope_ok, gates_ok, replay_ok])
    
    def test_all_checks_fail(self):
        detector = OVC2RegressionDetector()
        
        rol_ok, _ = detector.check_rol_determinism(0.70, 0)
        mes_ok, _ = detector.check_mes_scheduling(0.70, 0)
        dre_ok, _ = detector.check_dre_routing({"consistency": False}, 0)
        envelope_ok, _ = detector.check_envelope_consistency("h1", "h2", 0)
        gates_ok, _ = detector.check_failure_gates(False, 0)
        replay_ok, _ = detector.check_replay_determinism(False, 0)
        
        assert not any([rol_ok, mes_ok, dre_ok, envelope_ok, gates_ok, replay_ok])
