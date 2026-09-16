"""Tests for ODE Runtime Integration - 30 tests."""

import pytest
from cognition.runtime_orchestration.ode_runtime_integration import (
    ODEDeterminismLogEntry, ODEDriftLogEntry, ODEInvariantLogEntry, ODECertificationLogEntry,
    ODEDeterminismLog, ODEDriftLog, ODEInvariantLog, ODECertificationLog,
    ODERuntime, ODERuntimeValidator
)


class TestODEDeterminismLogEntry:
    """Tests for determinism log entry."""
    
    def test_create_entry(self):
        entry = ODEDeterminismLogEntry(execution_id="exec1", cycle_index=0)
        assert entry.execution_id == "exec1"
        assert entry.cycle_index == 0
    
    def test_entry_to_dict(self):
        entry = ODEDeterminismLogEntry(determinism_score=0.95, status="success")
        d = entry.to_dict()
        assert d["determinism_score"] == 0.95
        assert d["status"] == "success"


class TestODEDriftLogEntry:
    """Tests for drift log entry."""
    
    def test_create_entry(self):
        entry = ODEDriftLogEntry(drift_type="routing", drift_magnitude=0.5)
        assert entry.drift_type == "routing"
        assert entry.drift_magnitude == 0.5
    
    def test_entry_to_dict(self):
        entry = ODEDriftLogEntry(severity="high")
        d = entry.to_dict()
        assert d["severity"] == "high"


class TestODEInvariantLogEntry:
    """Tests for invariant log entry."""
    
    def test_create_entry(self):
        entry = ODEInvariantLogEntry(invariant_type="routing", blocking=True)
        assert entry.invariant_type == "routing"
        assert entry.blocking is True
    
    def test_entry_to_dict(self):
        entry = ODEInvariantLogEntry(violation_message="test")
        d = entry.to_dict()
        assert d["violation_message"] == "test"


class TestODECertificationLogEntry:
    """Tests for certification log entry."""
    
    def test_create_entry(self):
        entry = ODECertificationLogEntry(certification_type="determinism", passed=True)
        assert entry.certification_type == "determinism"
        assert entry.passed is True
    
    def test_entry_to_dict(self):
        entry = ODECertificationLogEntry(details="certification passed")
        d = entry.to_dict()
        assert d["details"] == "certification passed"


class TestODEDeterminismLog:
    """Tests for determinism log."""
    
    def test_create_log(self):
        log = ODEDeterminismLog()
        assert len(log.entries) == 0
    
    def test_add_entry(self):
        log = ODEDeterminismLog()
        entry = ODEDeterminismLogEntry(cycle_index=0)
        log.add_entry(entry)
        assert len(log.entries) == 1
        assert log.entry_count == 1


class TestODEDriftLog:
    """Tests for drift log."""
    
    def test_create_log(self):
        log = ODEDriftLog()
        assert len(log.entries) == 0
    
    def test_add_entry(self):
        log = ODEDriftLog()
        entry = ODEDriftLogEntry(cycle_index=0)
        log.add_entry(entry)
        assert len(log.entries) == 1


class TestODEInvariantLog:
    """Tests for invariant log."""
    
    def test_create_log(self):
        log = ODEInvariantLog()
        assert len(log.entries) == 0
    
    def test_add_entry(self):
        log = ODEInvariantLog()
        entry = ODEInvariantLogEntry(cycle_index=0)
        log.add_entry(entry)
        assert len(log.entries) == 1


class TestODECertificationLog:
    """Tests for certification log."""
    
    def test_create_log(self):
        log = ODECertificationLog()
        assert len(log.entries) == 0
    
    def test_add_entry(self):
        log = ODECertificationLog()
        entry = ODECertificationLogEntry(cycle_index=0)
        log.add_entry(entry)
        assert len(log.entries) == 1


class TestODERuntime:
    """Tests for ODE runtime."""
    
    def test_create_runtime(self):
        runtime = ODERuntime()
        assert runtime.execution_id is not None
        assert runtime.engine is not None
    
    def test_score_determinism_cycle(self):
        runtime = ODERuntime()
        success = runtime.score_determinism_cycle(0, 0.9, 0.92, 0.95, 0.88, 0.91)
        assert success is True
        assert len(runtime.determinism_log.entries) == 1
    
    def test_record_drift(self):
        runtime = ODERuntime()
        runtime.record_drift(0, "routing", 0.5, "high")
        assert len(runtime.drift_log.entries) == 1
    
    def test_record_invariant_violation(self):
        runtime = ODERuntime()
        runtime.record_invariant_violation(0, "routing", "Strategy changed", True)
        assert len(runtime.invariant_log.entries) == 1
    
    def test_record_certification(self):
        runtime = ODERuntime()
        runtime.record_certification(0, "determinism", True, "Score >= 0.95")
        assert len(runtime.certification_log.entries) == 1
    
    def test_get_audit_trail(self):
        runtime = ODERuntime()
        runtime.score_determinism_cycle(0, 0.9, 0.92, 0.95, 0.88, 0.91)
        trail = runtime.get_audit_trail()
        assert "execution_id" in trail
        assert "determinism_log" in trail
        assert "drift_log" in trail
        assert "invariant_log" in trail
        assert "certification_log" in trail
    
    def test_generate_report(self):
        runtime = ODERuntime()
        runtime.score_determinism_cycle(0, 0.9, 0.92, 0.95, 0.88, 0.91)
        report = runtime.generate_report()
        assert "ODE 1.0" in report
        assert "Execution ID" in report
    
    def test_report_contains_metrics(self):
        runtime = ODERuntime()
        runtime.score_determinism_cycle(0, 0.9, 0.92, 0.95, 0.88, 0.91)
        runtime.score_determinism_cycle(1, 0.88, 0.90, 0.93, 0.86, 0.89)
        report = runtime.generate_report()
        assert "Cycle Count" in report
        assert "Average Determinism" in report


class TestRuntimeValidator:
    """Tests for runtime validator."""
    
    def test_validate_runtime_ready(self):
        runtime = ODERuntime()
        passed, error = ODERuntimeValidator.validate_runtime_ready(runtime)
        assert passed is True
    
    def test_validate_runtime_ready_no_engine(self):
        runtime = ODERuntime()
        runtime.engine = None
        passed, error = ODERuntimeValidator.validate_runtime_ready(runtime)
        assert passed is False
    
    def test_validate_audit_trail(self):
        runtime = ODERuntime()
        passed, error = ODERuntimeValidator.validate_audit_trail(runtime)
        assert passed is True


class TestRuntimeLogging:
    """Tests for runtime logging."""
    
    def test_multiple_cycle_logs(self):
        runtime = ODERuntime()
        runtime.score_determinism_cycle(0, 0.9, 0.9, 0.9, 0.9, 0.9)
        runtime.score_determinism_cycle(1, 0.92, 0.92, 0.92, 0.92, 0.92)
        assert len(runtime.determinism_log.entries) == 2
    
    def test_multiple_drift_logs(self):
        runtime = ODERuntime()
        runtime.record_drift(0, "routing", 0.1, "low")
        runtime.record_drift(1, "scheduling", 0.2, "medium")
        assert len(runtime.drift_log.entries) == 2
    
    def test_multiple_invariant_logs(self):
        runtime = ODERuntime()
        runtime.record_invariant_violation(0, "routing", "msg1", True)
        runtime.record_invariant_violation(1, "scheduling", "msg2", False)
        assert len(runtime.invariant_log.entries) == 2
    
    def test_multiple_certification_logs(self):
        runtime = ODERuntime()
        runtime.record_certification(0, "determinism", True, "pass")
        runtime.record_certification(1, "envelope", False, "fail")
        assert len(runtime.certification_log.entries) == 2


class TestRuntimeIntegration:
    """Tests for runtime integration."""
    
    def test_full_runtime_flow(self):
        runtime = ODERuntime()
        
        # Score determinism
        runtime.score_determinism_cycle(0, 0.95, 0.95, 0.95, 0.95, 0.95)
        
        # Record drift
        runtime.record_drift(0, "routing", 0.1, "low")
        
        # Record invariants
        runtime.record_invariant_violation(0, "routing", "test", False)
        
        # Record certification
        runtime.record_certification(0, "determinism", True, "passed")
        
        # Get audit trail
        trail = runtime.get_audit_trail()
        assert trail is not None
    
    def test_runtime_session_computation(self):
        runtime = ODERuntime()
        for i in range(5):
            runtime.score_determinism_cycle(i, 0.95, 0.95, 0.95, 0.95, 0.95)
        
        session = runtime.engine.compute_session_determinism(runtime.execution_id)
        assert session.cycle_count == 5
        assert session.average_determinism > 0.9


class TestLogSerialization:
    """Tests for log serialization."""
    
    def test_determinism_log_to_dict(self):
        log = ODEDeterminismLog()
        entry = ODEDeterminismLogEntry(determinism_score=0.95)
        log.add_entry(entry)
        d = log.to_dict()
        assert d["entry_count"] == 1
    
    def test_drift_log_to_dict(self):
        log = ODEDriftLog()
        entry = ODEDriftLogEntry(drift_magnitude=0.5)
        log.add_entry(entry)
        d = log.to_dict()
        assert d["entry_count"] == 1
    
    def test_invariant_log_to_dict(self):
        log = ODEInvariantLog()
        entry = ODEInvariantLogEntry(invariant_type="routing")
        log.add_entry(entry)
        d = log.to_dict()
        assert d["entry_count"] == 1
    
    def test_certification_log_to_dict(self):
        log = ODECertificationLog()
        entry = ODECertificationLogEntry(certification_type="determinism", passed=True)
        log.add_entry(entry)
        d = log.to_dict()
        assert d["entry_count"] == 1
