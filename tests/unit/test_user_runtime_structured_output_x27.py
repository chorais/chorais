"""
Unit tests for user_runtime structured_output module.
"""

import pytest
import json
from chorais.runtime.user_runtime.structured_output import (
    OutputFormat,
    StructuredOutput,
    StructuredOutputGenerator,
)


class TestOutputFormat:
    """Tests for OutputFormat enum."""
    
    def test_output_formats_exist(self):
        """Test all output formats exist."""
        assert OutputFormat.JSON.value == "json"
        assert OutputFormat.YAML.value == "yaml"
        assert OutputFormat.QUIET.value == "quiet"
        assert OutputFormat.VERBOSE.value == "verbose"
        assert OutputFormat.DEBUG.value == "debug"
        assert OutputFormat.TABLE.value == "table"


class TestStructuredOutput:
    """Tests for StructuredOutput."""
    
    def test_structured_output_creation(self):
        """Test creating structured output."""
        output = StructuredOutput(
            format=OutputFormat.JSON,
            data={"key": "value"},
        )
        
        assert output.format == OutputFormat.JSON
        assert output.data["key"] == "value"
    
    def test_to_json_string(self):
        """Test converting to JSON string."""
        output = StructuredOutput(
            format=OutputFormat.JSON,
            data={"key": "value", "number": 42},
        )
        
        json_str = output.to_json_string()
        
        # Verify it's valid JSON
        parsed = json.loads(json_str)
        assert parsed["key"] == "value"
        assert parsed["number"] == 42
    
    def test_to_quiet_string(self):
        """Test quiet format."""
        output = StructuredOutput(
            format=OutputFormat.QUIET,
            data={"status": "success"},
        )
        
        quiet_str = output.to_quiet_string()
        
        assert "SUCCESS" in quiet_str
    
    def test_to_verbose_string(self):
        """Test verbose format."""
        output = StructuredOutput(
            format=OutputFormat.VERBOSE,
            data={
                "status": "success",
                "result": {"id": "123"},
            },
        )
        
        verbose_str = output.to_verbose_string()
        
        assert "status" in verbose_str
        assert "result" in verbose_str
        assert "123" in verbose_str
    
    def test_format_method_json(self):
        """Test format method with JSON."""
        output = StructuredOutput(
            data={"test": "data"},
            format=OutputFormat.JSON,
        )
        
        result = output.render()
        parsed = json.loads(result)
        assert parsed["test"] == "data"
    
    def test_format_method_quiet(self):
        """Test format method with QUIET."""
        output = StructuredOutput(
            data={"status": "failure"},
            format=OutputFormat.QUIET,
        )
        
        result = output.render()
        assert "FAILURE" in result


class TestStructuredOutputGenerator:
    """Tests for StructuredOutputGenerator."""
    
    def test_generator_creation(self):
        """Test creating generator."""
        generator = StructuredOutputGenerator(OutputFormat.JSON)
        assert generator.format == OutputFormat.JSON
    
    def test_create_output(self):
        """Test creating output."""
        generator = StructuredOutputGenerator(OutputFormat.JSON)
        output = generator.create_output({"key": "value"})
        
        assert output.format == OutputFormat.JSON
        assert output.data["key"] == "value"
    
    def test_create_execution_output(self):
        """Test creating execution output."""
        generator = StructuredOutputGenerator(OutputFormat.JSON)
        output = generator.create_execution_output(
            status="success",
            chord_path="test.chord",
            execution_target="scena",
            duration_ms=100.0,
            result={"id": "123"},
        )
        
        assert output.data["status"] == "success"
        assert output.data["chord_path"] == "test.chord"
        assert output.data["result"]["id"] == "123"
    
    def test_create_execution_output_with_error(self):
        """Test creating execution output with error."""
        generator = StructuredOutputGenerator(OutputFormat.JSON)
        output = generator.create_execution_output(
            status="failure",
            chord_path="test.chord",
            execution_target="scena",
            duration_ms=50.0,
            error_message="Execution failed",
        )
        
        assert output.data["status"] == "failure"
        assert output.data["error"] == "Execution failed"
    
    def test_create_validation_output(self):
        """Test creating validation output."""
        generator = StructuredOutputGenerator(OutputFormat.JSON)
        output = generator.create_validation_output(
            is_valid=True,
            chord_path="test.chord",
            error_count=0,
            warning_count=1,
            issues=[{"code": "W001", "message": "Minor issue"}],
        )
        
        assert output.data["valid"] is True
        assert output.data["error_count"] == 0
        assert output.data["warning_count"] == 1
        assert len(output.data["issues"]) == 1
    
    def test_generator_with_different_formats(self):
        """Test generator with different formats."""
        data = {"status": "success", "value": 42}
        
        generators = {
            OutputFormat.JSON: StructuredOutputGenerator(OutputFormat.JSON),
            OutputFormat.QUIET: StructuredOutputGenerator(OutputFormat.QUIET),
            OutputFormat.VERBOSE: StructuredOutputGenerator(OutputFormat.VERBOSE),
            OutputFormat.DEBUG: StructuredOutputGenerator(OutputFormat.DEBUG),
        }
        
        for format_type, generator in generators.items():
            output = generator.create_output(data)
            result = output.render()
            assert isinstance(result, str)
            assert len(result) > 0
