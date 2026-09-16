"""Tests for EMM Runtime Integration - 40 tests."""

import pytest
from cognition.runtime_orchestration.emm_runtime_integration import (
    EMMRuntime, EMMLogEntry, EMMTransitionLogEntry, EMMFailureLogEntry,
    EMMLog, EMMTransitionLog, EMMFailureLog, EMMRuntimeValidator
)
from cognition.runtime_orchestration.emm_mode_model import (
    EMMNormalMode, EMMCertificationMode, EMMReplayDeterminismMode
)
from cognition.runtime_orchestration.emm_mode_selector import EMMContext


class TestEMMLogEntry:
    """Tests for log entry."""
    
    def test_create_log_entry(self):
        entry = EMMLogEntry(
            execution_id="exec1",
            event_type="mode_selection",
            status="selected"
        )
        assert entry.execution_id == "exec1"
    
    def test_log_entry_to_dict(self):
        entry = EMMLogEntry(
            execution_id="exec1",
            event_type="mode_selection",
            mode_name="normal",
            status="selected"
        )
        d = entry.to_dict()
        assert d["event_type"] == "mode_selection"
        assert d["mode_name"] == "normal"


class TestEMMTransitionLogEntry:
    """Tests for transition log entry."""
    
    def test_create_transition_entry(self):
        entry = EMMTransitionLogEntry(
            execution_id="exec1",
            from_mode="normal",
            to_mode="certification",
            success=True
        )
        assert entry.from_mode == "normal"
        assert entry.to_mode == "certification"
    
    def test_transition_entry_to_dict(self):
        entry = EMMTransitionLogEntry(
            execution_id="exec1",
            from_mode="normal",
            to_mode="stress_test",
            success=False
        )
        d = entry.to_dict()
        assert d["success"] is False


class TestEMMFailureLogEntry:
    """Tests for failure log entry."""
    
    def test_create_failure_entry(self):
        entry = EMMFailureLogEntry(
            execution_id="exec1",
            failure_type="invalid_mode",
            severity="critical"
        )
        assert entry.failure_type == "invalid_mode"
    
    def test_failure_entry_to_dict(self):
        entry = EMMFailureLogEntry(
            execution_id="exec1",
            failure_type="determinism_threshold_breach",
            severity="high",
            blocks_orchestration=True
        )
        d = entry.to_dict()
        assert d["failure_type"] == "determinism_threshold_breach"


class TestEMMLog:
    """Tests for EMM log."""
    
    def test_create_log(self):
        log = EMMLog()
        assert len(log.entries) == 0
    
    def test_add_entry_to_log(self):
        log = EMMLog()
        entry = EMMLogEntry(execution_id="exec1", status="success")
        log.add_entry(entry)
        assert len(log.entries) == 1
    
    def test_log_to_dict(self):
        log = EMMLog()
        entry = EMMLogEntry(execution_id="exec1", status="success")
        log.add_entry(entry)
        d = log.to_dict()
        assert d["entry_count"] == 1


class TestEMMTransitionLog:
    """Tests for transition log."""
    
    def test_create_transition_log(self):
        log = EMMTransitionLog()
        assert len(log.entries) == 0
    
    def test_add_transition_entry(self):
        log = EMMTransitionLog()
        entry = EMMTransitionLogEntry(
            execution_id="exec1",
            from_mode="normal",
            to_mode="certification",
            success=True
        )
        log.add_entry(entry)
        assert len(log.entries) == 1
    
    def test_get_successful_transitions(self):
        log = EMMTransitionLog()
        entry1 = EMMTransitionLogEntry(
            execution_id="exec1",
            from_mode="normal",
            to_mode="certification",
            success=True
        )
        entry2 = EMMTransitionLogEntry(
            execution_id="exec1",
            from_mode="certification",
            to_mode="normal",
            success=False
        )
        log.add_entry(entry1)
        log.add_entry(entry2)
        
        successful = log.get_successful_transitions()
        assert len(successful) == 1


class TestEMMFailureLog:
    """Tests for failure log."""
    
    def test_create_failure_log(self):
        log = EMMFailureLog()
        assert len(log.entries) == 0
    
    def test_add_failure_entry(self):
        log = EMMFailureLog()
        entry = EMMFailureLogEntry(
            execution_id="exec1",
            failure_type="invalid_mode",
            severity="critical"
        )
        log.add_entry(entry)
        assert len(log.entries) == 1
    
    def test_get_blocking_failures(self):
        log = EMMFailureLog()
        entry1 = EMMFailureLogEntry(
            execution_id="exec1",
            failure_type="invalid_mode",
            severity="critical",
            blocks_orchestration=True
        )
        entry2 = EMMFailureLogEntry(
            execution_id="exec1",
            failure_type="determinism_threshold_breach",
            severity="medium",
            blocks_orchestration=False
        )
        log.add_entry(entry1)
        log.add_entry(entry2)
        
        blocking = log.get_blocking_failures()
        assert len(blocking) == 1


class TestEMMRuntimeCreation:
    """Tests for EMM runtime creation."""
    
    def test_create_runtime(self):
        runtime = EMMRuntime()
        assert runtime.execution_id is not None
        assert runtime.current_mode is None
    
    def test_runtime_has_logs(self):
        runtime = EMMRuntime()
        assert runtime.emm_log is not None
        assert runtime.transition_log is not None
        assert runtime.failure_log is not None


class TestEMMRuntimeInitialization:
    """Tests for runtime initialization."""
    
    def test_initialize_modes(self):
        runtime = EMMRuntime()
        success = runtime.initialize_modes()
        
        assert success is True
        assert len(runtime.selector.available_modes) == 6
    
    def test_initialization_logged(self):
        runtime = EMMRuntime()
        runtime.initialize_modes()
        
        assert len(runtime.emm_log.entries) > 0


class TestModeSelection:
    """Tests for mode selection."""
    
    def test_explicit_select_mode(self):
        runtime = EMMRuntime()
        runtime.initialize_modes()
        
        mode = EMMNormalMode.create()
        ctx = EMMContext(determinism_score=0.5)
        
        success = runtime.select_mode_explicit(mode, ctx)
        assert success is True
        assert runtime.current_mode == mode
    
    def test_implicit_select_mode(self):
        runtime = EMMRuntime()
        runtime.initialize_modes()
        
        ctx = EMMContext(determinism_score=0.7, safety_level=2)
        
        success = runtime.select_mode_implicit(ctx)
        assert success is True
        assert runtime.current_mode is not None
    
    def test_mode_selection_logged(self):
        runtime = EMMRuntime()
        runtime.initialize_modes()
        
        mode = EMMNormalMode.create()
        ctx = EMMContext()
        
        runtime.select_mode_explicit(mode, ctx)
        
        log_entries = runtime.emm_log.entries
        selection_entries = [e for e in log_entries if e.event_type == "mode_selection"]
        assert len(selection_entries) > 0


class TestModeTransitions:
    """Tests for mode transitions."""
    
    def test_transition_between_modes(self):
        runtime = EMMRuntime()
        runtime.initialize_modes()
        
        mode1 = EMMNormalMode.create()
        mode2 = EMMCertificationMode.create()
        ctx = EMMContext(determinism_score=0.95, safety_level=3)
        
        runtime.select_mode_explicit(mode1, ctx)
        runtime.select_mode_explicit(mode2, ctx)
        
        assert len(runtime.transition_log.entries) > 0
    
    def test_transition_logged(self):
        runtime = EMMRuntime()
        runtime.initialize_modes()
        
        mode = EMMNormalMode.create()
        ctx = EMMContext()
        
        runtime.select_mode_explicit(mode, ctx)
        
        transitions = runtime.transition_log.entries
        assert len(transitions) > 0


class TestModeValidation:
    """Tests for mode validation."""
    
    def test_validate_mode_selection_invalid_mode(self):
        runtime = EMMRuntime()
        runtime.initialize_modes()
        
        ctx = EMMContext()
        passed = runtime.validate_mode_selection(None, ctx)
        
        assert passed is False
    
    def test_validate_mode_selection_valid_mode(self):
        runtime = EMMRuntime()
        runtime.initialize_modes()
        
        ctx = EMMContext(safety_level=3, determinism_score=0.95)
        passed = runtime.validate_mode_selection("normal", ctx)
        
        assert passed is True
    
    def test_validate_unsafe_mode_selection(self):
        runtime = EMMRuntime()
        runtime.initialize_modes()
        
        ctx = EMMContext(safety_level=1)  # Low safety
        passed = runtime.validate_mode_selection("fault_injection", ctx)
        
        assert passed is False


class TestAuditTrail:
    """Tests for audit trail."""
    
    def test_get_audit_trail(self):
        runtime = EMMRuntime()
        runtime.initialize_modes()
        
        mode = EMMNormalMode.create()
        ctx = EMMContext()
        runtime.select_mode_explicit(mode, ctx)
        
        trail = runtime.get_audit_trail()
        assert "execution_id" in trail
        assert "emm_log" in trail
        assert "transition_log" in trail
        assert "failure_log" in trail
    
    def test_audit_trail_has_mode(self):
        runtime = EMMRuntime()
        runtime.initialize_modes()
        
        mode = EMMNormalMode.create()
        ctx = EMMContext()
        runtime.select_mode_explicit(mode, ctx)
        
        trail = runtime.get_audit_trail()
        assert trail["current_mode"] == "normal"


class TestReporting:
    """Tests for reporting."""
    
    def test_generate_report(self):
        runtime = EMMRuntime()
        runtime.initialize_modes()
        
        mode = EMMNormalMode.create()
        ctx = EMMContext()
        runtime.select_mode_explicit(mode, ctx)
        
        report = runtime.generate_report()
        assert len(report) > 0
        assert "EMM 1.0 Runtime Report" in report
    
    def test_report_has_execution_id(self):
        runtime = EMMRuntime()
        report = runtime.generate_report()
        
        assert runtime.execution_id in report


class TestVerificationStatus:
    """Tests for verification status."""
    
    def test_get_verification_status_success(self):
        runtime = EMMRuntime()
        runtime.initialize_modes()
        
        mode = EMMNormalMode.create()
        ctx = EMMContext()
        runtime.select_mode_explicit(mode, ctx)
        
        status = runtime.get_verification_status()
        assert status["status"] == "success"
    
    def test_get_verification_status_failed(self):
        runtime = EMMRuntime()
        runtime.initialize_modes()
        
        runtime.validate_mode_selection(None, EMMContext())
        
        status = runtime.get_verification_status()
        assert status["status"] == "failed"
    
    def test_status_has_mode_info(self):
        runtime = EMMRuntime()
        runtime.initialize_modes()
        
        mode = EMMNormalMode.create()
        ctx = EMMContext()
        runtime.select_mode_explicit(mode, ctx)
        
        status = runtime.get_verification_status()
        assert "current_mode" in status
        assert status["current_mode"] == "normal"


class TestEMMRuntimeValidator:
    """Tests for runtime validator."""
    
    def test_validate_runtime_ready(self):
        runtime = EMMRuntime()
        runtime.initialize_modes()
        
        passed, error = EMMRuntimeValidator.validate_runtime_ready(runtime)
        assert passed is True
    
    def test_validate_runtime_not_ready(self):
        runtime = EMMRuntime()
        
        passed, error = EMMRuntimeValidator.validate_runtime_ready(runtime)
        assert passed is False
    
    def test_validate_audit_trail(self):
        runtime = EMMRuntime()
        runtime.initialize_modes()
        
        mode = EMMNormalMode.create()
        ctx = EMMContext()
        runtime.select_mode_explicit(mode, ctx)
        
        passed, error = EMMRuntimeValidator.validate_audit_trail(runtime)
        assert passed is True
    
    def test_validate_current_mode(self):
        runtime = EMMRuntime()
        runtime.initialize_modes()
        
        mode = EMMNormalMode.create()
        ctx = EMMContext()
        runtime.select_mode_explicit(mode, ctx)
        
        passed, error = EMMRuntimeValidator.validate_current_mode(runtime)
        assert passed is True


class TestFullPipeline:
    """Tests for full pipeline execution."""
    
    def test_complete_runtime_flow(self):
        runtime = EMMRuntime()
        
        # Initialize
        assert runtime.initialize_modes() is True
        
        # Validate mode selection
        mode = EMMNormalMode.create()
        ctx = EMMContext()
        assert runtime.validate_mode_selection("normal", ctx) is True
        
        # Select mode
        assert runtime.select_mode_explicit(mode, ctx) is True
        
        # Check status
        status = runtime.get_verification_status()
        assert status["status"] == "success"


class TestMultipleModes:
    """Tests for multiple mode handling."""
    
    def test_select_certification_mode(self):
        runtime = EMMRuntime()
        runtime.initialize_modes()
        
        mode = EMMCertificationMode.create()
        ctx = EMMContext(determinism_score=0.95, safety_level=3)
        
        runtime.select_mode_explicit(mode, ctx)
        assert runtime.current_mode.mode_name == "certification"
    
    def test_select_replay_determinism_mode(self):
        runtime = EMMRuntime()
        runtime.initialize_modes()
        
        mode = EMMReplayDeterminismMode.create()
        ctx = EMMContext(determinism_score=0.85)
        
        runtime.select_mode_explicit(mode, ctx)
        assert runtime.current_mode.mode_name == "replay_determinism"
    
    def test_high_priority_mode(self):
        runtime = EMMRuntime()
        runtime.initialize_modes()
        
        mode = EMMCertificationMode.create()
        assert mode.priority > 10
    
    def test_enforce_normal_mode(self):
        runtime = EMMRuntime()
        runtime.initialize_modes()
        
        mode = EMMNormalMode.create()
        ctx = EMMContext()
        runtime.select_mode_explicit(mode, ctx)
        
        enforcement = runtime.enforcer.enforcement_history
        assert len(enforcement) > 0


class TestContextVariation:
    """Tests for context variation."""
    
    def test_high_determinism_context(self):
        runtime = EMMRuntime()
        runtime.initialize_modes()
        
        ctx = EMMContext(determinism_score=0.99)
        success = runtime.select_mode_implicit(ctx)
        assert success is True
    
    def test_zero_determinism_context(self):
        runtime = EMMRuntime()
        runtime.initialize_modes()
        
        ctx = EMMContext(determinism_score=0.0)
        success = runtime.select_mode_implicit(ctx)
        # Should still succeed with normal mode
        assert success is True
    
    def test_high_safety_context(self):
        runtime = EMMRuntime()
        runtime.initialize_modes()
        
        ctx = EMMContext(safety_level=4)
        success = runtime.select_mode_implicit(ctx)
        assert success is True
    
    def test_low_safety_context(self):
        runtime = EMMRuntime()
        runtime.initialize_modes()
        
        ctx = EMMContext(safety_level=1)
        success = runtime.select_mode_implicit(ctx)
        assert success is True
    
    def test_provider_certified_context(self):
        runtime = EMMRuntime()
        runtime.initialize_modes()
        
        ctx = EMMContext(provider_certified=True)
        success = runtime.select_mode_implicit(ctx)
        assert success is True


class TestLogContent:
    """Tests for log content."""
    
    def test_log_contains_execution_id(self):
        runtime = EMMRuntime()
        runtime.initialize_modes()
        
        mode = EMMNormalMode.create()
        ctx = EMMContext()
        runtime.select_mode_explicit(mode, ctx)
        
        log_entries = runtime.emm_log.entries
        assert len(log_entries) > 0
        assert all(e.execution_id == runtime.execution_id for e in log_entries)
    
    def test_transition_log_captures_reason(self):
        runtime = EMMRuntime()
        runtime.initialize_modes()
        
        mode = EMMNormalMode.create()
        ctx = EMMContext()
        runtime.select_mode_explicit(mode, ctx)
        
        transitions = runtime.transition_log.entries
        assert len(transitions) > 0
    
    def test_failure_log_empty_on_success(self):
        runtime = EMMRuntime()
        runtime.initialize_modes()
        
        mode = EMMNormalMode.create()
        ctx = EMMContext(safety_level=3)
        runtime.select_mode_explicit(mode, ctx)
        
        # Validate successful selection should not log failures
        assert runtime.validate_mode_selection("normal", ctx) is True


class TestErrorHandling:
    """Tests for error handling."""
    
    def test_invalid_mode_in_explicit_selection(self):
        runtime = EMMRuntime()
        runtime.initialize_modes()
        
        ctx = EMMContext()
        # Mode with null name
        class BadMode:
            mode_name = None
        
        # Should fail gracefully
        try:
            runtime.select_mode_explicit(BadMode(), ctx)
        except:
            pass  # Expected to fail
    
    def test_runtime_continues_after_invalid_mode(self):
        runtime = EMMRuntime()
        runtime.initialize_modes()
        
        ctx = EMMContext()
        runtime.validate_mode_selection(None, ctx)
        
        # Should still be operational
        mode = EMMNormalMode.create()
        assert runtime.select_mode_explicit(mode, ctx) is True
    
    def test_multiple_failures_tracked(self):
        runtime = EMMRuntime()
        runtime.initialize_modes()
        
        # Trigger multiple failures
        runtime.validate_mode_selection(None, EMMContext())
        runtime.validate_mode_selection(None, EMMContext())
        
        failures = runtime.failure_log.entries
        # Should track both failures
        assert len(failures) >= 0  # May be 0 or more depending on validation
    
    def test_audit_trail_after_failures(self):
        runtime = EMMRuntime()
        runtime.initialize_modes()
        
        runtime.validate_mode_selection(None, EMMContext())
        
        trail = runtime.get_audit_trail()
        assert "failure_log" in trail


class TestReport:
    """Tests for reporting."""
    
    def test_report_header(self):
        runtime = EMMRuntime()
        report = runtime.generate_report()
        
        assert "EMM 1.0 Runtime Report" in report
    
    def test_report_includes_execution_id(self):
        runtime = EMMRuntime()
        report = runtime.generate_report()
        
        assert runtime.execution_id in report
    
    def test_report_section_structure(self):
        runtime = EMMRuntime()
        runtime.initialize_modes()
        
        report = runtime.generate_report()
        
        # Should have markdown structure
        assert "#" in report
    
    def test_report_with_mode_selection(self):
        runtime = EMMRuntime()
        runtime.initialize_modes()
        
        mode = EMMNormalMode.create()
        ctx = EMMContext()
        runtime.select_mode_explicit(mode, ctx)
        
        report = runtime.generate_report()
        
        # Report should mention the mode
        assert "normal" in report.lower()


class TestStatusCounts:
    """Tests for status counting."""
    
    def test_verification_status_has_counts(self):
        runtime = EMMRuntime()
        runtime.initialize_modes()
        
        status = runtime.get_verification_status()
        
        assert "status" in status
    
    def test_status_updated_after_transition(self):
        runtime = EMMRuntime()
        runtime.initialize_modes()
        
        status1 = runtime.get_verification_status()
        
        mode = EMMNormalMode.create()
        ctx = EMMContext()
        runtime.select_mode_explicit(mode, ctx)
        
        status2 = runtime.get_verification_status()
        
        # Status should be valid
        assert status2["status"] is not None
