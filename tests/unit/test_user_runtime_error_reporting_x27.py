"""
Unit tests for user_runtime error_reporting module.
"""

import pytest
from chorais.runtime.user_runtime.error_reporting import (
    SubstrateContext,
    StructuredError,
    ErrorReporter,
)


class TestSubstrateContext:
    """Tests for SubstrateContext."""
    
    def test_substrate_context_creation(self):
        """Test creating substrate context."""
        context = SubstrateContext(
            determinism_status="passed",
            governance_status="approved",
        )
        
        assert context.determinism_status == "passed"
        assert context.governance_status == "approved"
        assert context.replay_status is None


class TestStructuredError:
    """Tests for StructuredError."""
    
    def test_structured_error_creation(self):
        """Test creating structured error."""
        error = StructuredError(
            code="chord.validation.empty",
            message="Chord file is empty",
            severity="error",
        )
        
        assert error.code == "chord.validation.empty"
        assert error.message == "Chord file is empty"
        assert error.severity == "error"
    
    def test_structured_error_with_path(self):
        """Test error with path."""
        error = StructuredError(
            code="chord.ir.missing_run",
            message="Missing run block",
            path="scena.main",
            severity="error",
        )
        
        assert error.path == "scena.main"
    
    def test_structured_error_with_suggestion(self):
        """Test error with suggestion."""
        error = StructuredError(
            code="chord.validation.empty",
            message="Chord file is empty",
            suggestion="Add a scena or persona definition",
        )
        
        assert error.suggestion == "Add a scena or persona definition"
    
    def test_structured_error_to_dict(self):
        """Test converting error to dict."""
        context = SubstrateContext(
            governance_status="violated",
            registry_status="diverged",
        )
        error = StructuredError(
            code="chord.governance.rejected",
            message="Governance rejected",
            substrate_context=context,
        )
        
        data = error.to_dict()
        
        assert data["code"] == "chord.governance.rejected"
        assert data["substrate_context"]["governance"] == "violated"


class TestErrorReporter:
    """Tests for ErrorReporter."""
    
    def test_reporter_creation(self):
        """Test creating error reporter."""
        reporter = ErrorReporter()
        assert reporter is not None
    
    def test_report_validation_error(self):
        """Test reporting validation error."""
        reporter = ErrorReporter()
        error = reporter.report_validation_error(
            code="chord.validation.scena_empty",
            message="Scena is empty",
            suggestion="Add operations to scena",
        )
        
        assert error.code == "chord.validation.scena_empty"
        assert error.severity == "error"
        assert error.suggestion == "Add operations to scena"
    
    def test_report_routing_error(self):
        """Test reporting routing error."""
        reporter = ErrorReporter()
        error = reporter.report_routing_error(
            code="chord.routing.no_route",
            message="No route available",
            governance_status="rejected",
            registry_status="diverged",
        )
        
        assert error.code == "chord.routing.no_route"
        assert error.substrate_context.governance_status == "rejected"
    
    def test_report_execution_error(self):
        """Test reporting execution error."""
        reporter = ErrorReporter()
        error = reporter.report_execution_error(
            code="chord.execution.failed",
            message="Execution failed",
            determinism_status="failed",
            replay_status="mismatched",
        )
        
        assert error.code == "chord.execution.failed"
        assert error.substrate_context.determinism_status == "failed"
    
    def test_human_readable_error(self):
        """Test human readable error format."""
        reporter = ErrorReporter()
        error = reporter.report_validation_error(
            code="chord.validation.invalid",
            message="Chord is invalid",
            path="scena.main",
            suggestion="Fix syntax errors",
        )
        
        human = reporter.human_readable_error(error)
        
        assert "Error [chord.validation.invalid]" in human
        assert "Chord is invalid" in human
        assert "scena.main" in human
        assert "Fix syntax errors" in human
    
    def test_human_readable_with_context(self):
        """Test human readable with substrate context."""
        reporter = ErrorReporter()
        context = SubstrateContext(
            governance_status="violated",
            determinism_status="failed",
        )
        error = StructuredError(
            code="chord.governance.rejected",
            message="Governance rejected",
            substrate_context=context,
        )
        
        human = reporter.human_readable_error(error)
        
        assert "Substrate Context" in human
        assert "violated" in human
