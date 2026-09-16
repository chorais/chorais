"""
Unit tests for user_runtime summary module.
"""

import pytest
from chorais.runtime.user_runtime.summary import (
    ExecutionSummary,
    ValidationSummary,
    SummaryGenerator,
)


class TestExecutionSummary:
    """Tests for ExecutionSummary."""
    
    def test_execution_summary_creation(self):
        """Test creating execution summary."""
        summary = ExecutionSummary(
            chord_path="test.chord",
            execution_target="scena",
            status="success",
            duration_ms=100.0,
        )
        
        assert summary.chord_path == "test.chord"
        assert summary.execution_target == "scena"
        assert summary.status == "success"
        assert summary.duration_ms == 100.0
    
    def test_execution_summary_to_dict(self):
        """Test converting summary to dict."""
        summary = ExecutionSummary(
            chord_path="test.chord",
            execution_target="scena",
            status="success",
            duration_ms=100.0,
            determinism_confidence=0.95,
            governance_approval=True,
        )
        
        data = summary.to_dict()
        
        assert data["chord_path"] == "test.chord"
        assert data["status"] == "success"
        assert data["determinism_confidence"] == 0.95
        assert data["governance_approval"] is True
    
    def test_execution_summary_human_readable(self):
        """Test human readable output."""
        summary = ExecutionSummary(
            chord_path="test.chord",
            execution_target="scena",
            status="success",
            duration_ms=100.0,
        )
        
        human = summary.human_readable()
        
        assert "Chord Execution Summary" in human
        assert "test.chord" in human
        assert "success" in human.lower()
        assert "100.00ms" in human
    
    def test_execution_summary_with_error(self):
        """Test summary with error message."""
        summary = ExecutionSummary(
            chord_path="test.chord",
            execution_target="scena",
            status="failure",
            duration_ms=50.0,
            error_message="Validation failed",
        )
        
        human = summary.human_readable()
        
        assert "Validation failed" in human
        assert "failure" in human.lower()


class TestValidationSummary:
    """Tests for ValidationSummary."""
    
    def test_validation_summary_valid(self):
        """Test valid validation summary."""
        summary = ValidationSummary(
            chord_path="test.chord",
            is_valid=True,
            error_count=0,
            warning_count=0,
        )
        
        assert summary.is_valid is True
        assert summary.error_count == 0
    
    def test_validation_summary_invalid(self):
        """Test invalid validation summary."""
        summary = ValidationSummary(
            chord_path="test.chord",
            is_valid=False,
            error_count=2,
            warning_count=1,
            issues=["Issue 1", "Issue 2"],
        )
        
        assert summary.is_valid is False
        assert summary.error_count == 2
        assert len(summary.issues) == 2
    
    def test_validation_summary_to_dict(self):
        """Test converting to dict."""
        summary = ValidationSummary(
            chord_path="test.chord",
            is_valid=True,
            error_count=0,
            warning_count=0,
        )
        
        data = summary.to_dict()
        
        assert data["chord_path"] == "test.chord"
        assert data["is_valid"] is True
    
    def test_validation_summary_human_readable(self):
        """Test human readable output."""
        summary = ValidationSummary(
            chord_path="test.chord",
            is_valid=True,
            error_count=0,
            warning_count=0,
        )
        
        human = summary.human_readable()
        
        assert "Chord Validation Summary" in human
        assert "test.chord" in human
        assert "VALID" in human


class TestSummaryGenerator:
    """Tests for SummaryGenerator."""
    
    def test_generate_execution_summary(self):
        """Test generating execution summary."""
        generator = SummaryGenerator()
        
        summary = generator.generate_execution_summary(
            chord_path="test.chord",
            execution_target="scena",
            status="success",
            duration_ms=100.0,
            determinism_confidence=0.9,
            governance_approval=True,
        )
        
        assert summary.chord_path == "test.chord"
        assert summary.determinism_confidence == 0.9
        assert summary.governance_approval is True
    
    def test_generate_validation_summary(self):
        """Test generating validation summary."""
        generator = SummaryGenerator()
        
        summary = generator.generate_validation_summary(
            chord_path="test.chord",
            is_valid=True,
            error_count=0,
            warning_count=1,
            issues=["Minor issue"],
        )
        
        assert summary.is_valid is True
        assert summary.warning_count == 1
    
    def test_generator_with_all_fields(self):
        """Test generator with all optional fields."""
        generator = SummaryGenerator()
        
        summary = generator.generate_execution_summary(
            chord_path="complex.chord",
            execution_target="persona",
            status="partial",
            duration_ms=250.5,
            determinism_confidence=0.75,
            replay_confidence=0.8,
            governance_approval=False,
            registry_consistent=True,
            provenance_sealed=False,
            route_score=0.95,
            error_message="Partial failure",
        )
        
        assert summary.execution_target == "persona"
        assert summary.status == "partial"
        assert summary.determinism_confidence == 0.75
        assert summary.governance_approval is False
        assert summary.error_message == "Partial failure"
