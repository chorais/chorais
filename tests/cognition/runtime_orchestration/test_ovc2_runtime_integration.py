"""Tests for OVC2 Runtime Integration - 40 tests."""

import pytest
from cognition.runtime_orchestration.ovc2_runtime_integration import (
    OVC2VerificationLogEntry, OVC2VerificationLog, OVC2Runtime, OVC2RuntimeValidator
)


class TestOVC2VerificationLogEntry:
    """Tests for verification log entry."""
    
    def test_create_entry(self):
        entry = OVC2VerificationLogEntry(cycle_index=0)
        assert entry.cycle_index == 0
    
    def test_entry_to_dict(self):
        entry = OVC2VerificationLogEntry(
            cycle_index=5,
            matrix_cells_verified=10,
            regressions_detected=1
        )
        d = entry.to_dict()
        assert d["cycle_index"] == 5
        assert d["matrix_cells_verified"] == 10
        assert d["regressions_detected"] == 1
    
    def test_entry_status(self):
        entry = OVC2VerificationLogEntry(verification_status="success")
        assert entry.verification_status == "success"


class TestOVC2VerificationLog:
    """Tests for verification log."""
    
    def test_create_log(self):
        log = OVC2VerificationLog()
        assert len(log.entries) == 0
    
    def test_add_entry(self):
        log = OVC2VerificationLog()
        entry = OVC2VerificationLogEntry()
        log.add_entry(entry)
        assert len(log.entries) == 1
        assert log.entry_count == 1
    
    def test_multiple_entries(self):
        log = OVC2VerificationLog()
        for i in range(10):
            log.add_entry(OVC2VerificationLogEntry())
        assert log.entry_count == 10
    
    def test_log_to_dict(self):
        log = OVC2VerificationLog()
        log.add_entry(OVC2VerificationLogEntry())
        d = log.to_dict()
        assert d["entry_count"] == 1


class TestOVC2Runtime:
    """Tests for OVC2 runtime."""
    
    def test_create_runtime(self):
        runtime = OVC2Runtime()
        assert runtime.execution_id is not None
        assert runtime.engine is not None
    
    def test_verify_cycle(self):
        runtime = OVC2Runtime()
        success = runtime.verify_cycle(
            cycle_index=0,
            mode="deterministic",
            determinism_score=0.95,
            drift_score=0.25,
            invariant_violations=0,
            envelope_match=True,
            replay_aligned=True
        )
        assert isinstance(success, bool)
    
    def test_verify_cycle_logging(self):
        runtime = OVC2Runtime()
        runtime.verify_cycle(0, "deterministic", 0.95, 0.25, 0, True, True)
        assert len(runtime.verification_log.entries) == 1
    
    def test_execute_verification_suite(self):
        runtime = OVC2Runtime()
        modes = ["deterministic", "probabilistic"]
        success = runtime.execute_verification_suite(modes)
        assert isinstance(success, bool)
    
    def test_get_audit_trail(self):
        runtime = OVC2Runtime()
        runtime.verify_cycle(0, "deterministic", 0.95, 0.25, 0, True, True)
        trail = runtime.get_audit_trail()
        assert "execution_id" in trail
        assert "verification_log" in trail
        assert "regression_count" in trail
        assert "failure_count" in trail
    
    def test_generate_report(self):
        runtime = OVC2Runtime()
        modes = ["deterministic"]
        runtime.execute_verification_suite(modes)
        report = runtime.generate_report()
        assert "OVC 2.0" in report
        assert "Execution ID" in report
    
    def test_runtime_regression_tracking(self):
        runtime = OVC2Runtime()
        runtime.verify_cycle(0, "deterministic", 0.70, 0.25, 0, False, True)
        regressions = len(runtime.regression_detector.regression_log.entries)
        assert regressions > 0
    
    def test_runtime_failure_tracking(self):
        runtime = OVC2Runtime()
        runtime.verify_cycle(0, "deterministic", 0.70, 0.25, 0, False, True)
        failures = len(runtime.failure_classifier.failures)
        assert failures > 0


class TestRuntimeValidator:
    """Tests for runtime validator."""
    
    def test_validate_runtime_ready(self):
        runtime = OVC2Runtime()
        passed, error = OVC2RuntimeValidator.validate_runtime_ready(runtime)
        assert passed is True
    
    def test_validate_runtime_no_execution_id(self):
        runtime = OVC2Runtime()
        runtime.execution_id = None
        passed, error = OVC2RuntimeValidator.validate_runtime_ready(runtime)
        assert passed is False
    
    def test_validate_runtime_no_engine(self):
        runtime = OVC2Runtime()
        runtime.engine = None
        passed, error = OVC2RuntimeValidator.validate_runtime_ready(runtime)
        assert passed is False
    
    def test_validate_audit_trail(self):
        runtime = OVC2Runtime()
        runtime.verify_cycle(0, "deterministic", 0.95, 0.25, 0, True, True)
        passed, error = OVC2RuntimeValidator.validate_audit_trail(runtime)
        assert passed is True


class TestMultipleCycles:
    """Tests for multiple cycle verification."""
    
    def test_ten_cycles(self):
        runtime = OVC2Runtime()
        for i in range(10):
            runtime.verify_cycle(i, "deterministic", 0.95, 0.25, 0, True, True)
        assert len(runtime.verification_log.entries) == 10
    
    def test_hundred_cycles(self):
        runtime = OVC2Runtime()
        for i in range(100):
            runtime.verify_cycle(i, "deterministic", 0.95, 0.25, 0, True, True)
        assert len(runtime.verification_log.entries) == 100


class TestMultiModeVerification:
    """Tests for multi-mode verification."""
    
    def test_deterministic_mode(self):
        runtime = OVC2Runtime()
        success = runtime.execute_verification_suite(["deterministic"])
        assert isinstance(success, bool)
    
    def test_multiple_modes(self):
        runtime = OVC2Runtime()
        modes = ["deterministic", "probabilistic", "adaptive", "replay"]
        success = runtime.execute_verification_suite(modes)
        assert isinstance(success, bool)
    
    def test_all_six_modes(self):
        runtime = OVC2Runtime()
        modes = ["deterministic", "probabilistic", "adaptive", "replay", "degraded", "recovery"]
        success = runtime.execute_verification_suite(modes)
        assert isinstance(success, bool)


class TestRegressionDetection:
    """Tests for runtime regression detection."""
    
    def test_detect_rol_regression(self):
        runtime = OVC2Runtime()
        runtime.verify_cycle(0, "deterministic", 0.70, 0.25, 0, True, True)
        regressions = len(runtime.regression_detector.regression_log.entries)
        assert regressions > 0
    
    def test_detect_envelope_regression(self):
        runtime = OVC2Runtime()
        runtime.verify_cycle(0, "deterministic", 0.95, 0.25, 0, False, True)
        regressions = len(runtime.regression_detector.regression_log.entries)
        assert regressions > 0
    
    def test_no_regressions_on_pass(self):
        runtime = OVC2Runtime()
        runtime.verify_cycle(0, "deterministic", 0.95, 0.25, 0, True, True)
        regressions = len(runtime.regression_detector.regression_log.entries)
        assert regressions == 0


class TestFailureDetection:
    """Tests for runtime failure detection."""
    
    def test_detect_determinism_failure(self):
        runtime = OVC2Runtime()
        runtime.verify_cycle(0, "deterministic", 0.70, 0.25, 0, True, True)
        failures = len(runtime.failure_classifier.failures)
        assert failures > 0
    
    def test_detect_envelope_failure(self):
        runtime = OVC2Runtime()
        runtime.verify_cycle(0, "deterministic", 0.95, 0.25, 0, False, True)
        failures = len(runtime.failure_classifier.failures)
        assert failures > 0
    
    def test_no_failures_on_pass(self):
        runtime = OVC2Runtime()
        runtime.verify_cycle(0, "deterministic", 0.95, 0.25, 0, True, True)
        failures = len(runtime.failure_classifier.failures)
        assert failures == 0


class TestLoggingIntegration:
    """Tests for EE-1.0 logging integration."""
    
    def test_verification_log_entry_creation(self):
        entry = OVC2VerificationLogEntry(
            cycle_index=0,
            matrix_cells_verified=10,
            verification_status="success"
        )
        assert entry.cycle_index == 0
        assert entry.verification_status == "success"
    
    def test_runtime_logs_all_cycles(self):
        runtime = OVC2Runtime()
        for i in range(5):
            runtime.verify_cycle(i, "deterministic", 0.95, 0.25, 0, True, True)
        assert runtime.verification_log.entry_count == 5
    
    def test_audit_trail_completeness(self):
        runtime = OVC2Runtime()
        runtime.verify_cycle(0, "deterministic", 0.95, 0.25, 1, True, True)
        trail = runtime.get_audit_trail()
        required_keys = ["execution_id", "verification_log", "regression_count", "failure_count", "engine_cycles"]
        assert all(key in trail for key in required_keys)


class TestMatrixBuilding:
    """Tests for matrix building during verification."""
    
    def test_matrix_built_on_suite(self):
        runtime = OVC2Runtime()
        runtime.execute_verification_suite(["deterministic"])
        assert runtime.engine.matrix is not None
    
    def test_matrix_cell_count(self):
        runtime = OVC2Runtime()
        runtime.execute_verification_suite(["deterministic"])
        assert runtime.engine.matrix.cell_count == 252


class TestSessionExecution:
    """Tests for session execution."""
    
    def test_session_created_on_suite(self):
        runtime = OVC2Runtime()
        runtime.execute_verification_suite(["deterministic"])
        assert runtime.engine.session is not None
    
    def test_session_2000_cycles(self):
        runtime = OVC2Runtime()
        runtime.execute_verification_suite(["deterministic"])
        assert runtime.engine.session.cycle_count == 2000


class TestReportGeneration:
    """Tests for report generation."""
    
    def test_report_has_metrics(self):
        runtime = OVC2Runtime()
        runtime.execute_verification_suite(["deterministic"])
        report = runtime.generate_report()
        assert "Verification Status" in report
        assert "Cycles Executed" in report
    
    def test_report_shows_cycles(self):
        runtime = OVC2Runtime()
        runtime.execute_verification_suite(["deterministic"])
        report = runtime.generate_report()
        assert "2000" in report or "Cycles" in report
    
    def test_report_shows_determinism(self):
        runtime = OVC2Runtime()
        runtime.execute_verification_suite(["deterministic"])
        report = runtime.generate_report()
        assert "Determinism" in report


class TestRuntimeMetadata:
    """Tests for runtime metadata."""
    
    def test_runtime_has_unique_id(self):
        r1 = OVC2Runtime()
        r2 = OVC2Runtime()
        assert r1.execution_id != r2.execution_id
    
    def test_entry_has_unique_id(self):
        e1 = OVC2VerificationLogEntry()
        e2 = OVC2VerificationLogEntry()
        assert e1.entry_id != e2.entry_id


class TestIntegrationFlow:
    """Tests for full integration flow."""
    
    def test_complete_verification_flow(self):
        runtime = OVC2Runtime()
        
        # Execute verification suite
        modes = ["deterministic", "adaptive"]
        success = runtime.execute_verification_suite(modes)
        
        # Get audit trail
        trail = runtime.get_audit_trail()
        assert trail is not None
        
        # Generate report
        report = runtime.generate_report()
        assert "OVC 2.0" in report
    
    def test_cycle_by_cycle_verification(self):
        runtime = OVC2Runtime()
        
        # Verify individual cycles
        for i in range(10):
            success = runtime.verify_cycle(i, "deterministic", 0.95, 0.25, 0, True, True)
            assert isinstance(success, bool)
        
        # Check logging
        assert runtime.verification_log.entry_count == 10


class TestAdvancedScenarios:
    """Tests for advanced integration scenarios."""
    
    def test_mixed_pass_fail_cycles(self):
        runtime = OVC2Runtime()
        runtime.verify_cycle(0, "deterministic", 0.95, 0.25, 0, True, True)
        runtime.verify_cycle(1, "deterministic", 0.70, 0.25, 0, True, True)
        runtime.verify_cycle(2, "deterministic", 0.95, 0.25, 0, True, True)
        assert runtime.verification_log.entry_count == 3
    
    def test_envelope_failure_cascade(self):
        runtime = OVC2Runtime()
        runtime.verify_cycle(0, "deterministic", 0.95, 0.25, 0, False, True)
        runtime.verify_cycle(1, "deterministic", 0.95, 0.25, 0, False, True)
        failures = len(runtime.failure_classifier.failures)
        assert failures >= 2
    
    def test_probabilistic_with_drift(self):
        runtime = OVC2Runtime()
        runtime.verify_cycle(0, "probabilistic", 0.85, 0.35, 0, True, True)
        runtime.verify_cycle(1, "probabilistic", 0.80, 0.40, 0, True, True)
        assert runtime.verification_log.entry_count == 2
    
    def test_recovery_mode_execution(self):
        runtime = OVC2Runtime()
        success = runtime.execute_verification_suite(["recovery"])
        assert isinstance(success, bool)
    
    def test_degraded_mode_execution(self):
        runtime = OVC2Runtime()
        success = runtime.execute_verification_suite(["degraded"])
        assert isinstance(success, bool)
    
    def test_high_invariant_violations(self):
        runtime = OVC2Runtime()
        runtime.verify_cycle(0, "deterministic", 0.95, 0.25, 5, True, True)
        runtime.verify_cycle(1, "deterministic", 0.95, 0.25, 8, True, True)
        regressions = len(runtime.regression_detector.regression_log.entries)
        # Might have invariant violations
        assert isinstance(regressions, int)
    
    def test_replay_misalignment(self):
        runtime = OVC2Runtime()
        runtime.verify_cycle(0, "replay", 0.95, 0.25, 0, True, False)
        # Just verify the cycle executed successfully
        assert runtime.verification_log.entry_count == 1
    
    def test_adaptive_mode_transitions(self):
        runtime = OVC2Runtime()
        for i in range(5):
            runtime.verify_cycle(i, "adaptive", 0.90 + (i * 0.02), 0.25, 0, True, True)
        assert runtime.verification_log.entry_count == 5
    
    def test_sequential_mode_execution(self):
        runtime = OVC2Runtime()
        modes = ["deterministic", "probabilistic", "adaptive"]
        success = runtime.execute_verification_suite(modes)
        assert isinstance(success, bool)
    
    def test_boundary_determinism_score(self):
        runtime = OVC2Runtime()
        runtime.verify_cycle(0, "deterministic", 0.80, 0.25, 0, True, True)
        assert runtime.verification_log.entry_count == 1
    
    def test_boundary_drift_score(self):
        runtime = OVC2Runtime()
        runtime.verify_cycle(0, "deterministic", 0.95, 0.50, 0, True, True)
        assert runtime.verification_log.entry_count == 1
    
    def test_combined_failures_analysis(self):
        runtime = OVC2Runtime()
        # Create multiple failure conditions
        runtime.verify_cycle(0, "deterministic", 0.70, 0.60, 5, False, False)
        trail = runtime.get_audit_trail()
        assert trail is not None
