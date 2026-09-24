"""Tests for CLI Output Wrapper and NatosEnvelope Integration.

Tests the CLIOutputWrapper and CHORAIS_OUTPUT_FORMAT support.
"""

import pytest
import json
import os
from unittest.mock import patch

from chorais.cli.cli_output_wrapper import (
    CLIOutputWrapper,
    OutputFormat,
    initialize_cli_output,
    get_cli_output,
)
from chorais.natos import (
    NatosEnvelopeType,
    NatosFragment,
)


@pytest.mark.slow
class TestCLIOutputWrapper:
    """Test CLI output wrapper functionality."""

    def test_output_format_defaults_to_text(self):
        """Test default output format is text."""
        wrapper = CLIOutputWrapper()
        assert wrapper.output_format == OutputFormat.TEXT

    def test_output_format_from_cli_arg(self):
        """Test output format from CLI argument."""
        wrapper = CLIOutputWrapper(output_format="json")
        assert wrapper.output_format == OutputFormat.JSON

    def test_output_format_from_env_var(self):
        """Test output format from environment variable."""
        with patch.dict(os.environ, {"CHORAIS_OUTPUT_FORMAT": "yaml"}):
            wrapper = CLIOutputWrapper(output_format=None)
            assert wrapper.output_format == OutputFormat.YAML

    def test_output_format_precedence_cli_over_env(self):
        """Test CLI argument takes precedence over environment."""
        with patch.dict(os.environ, {"CHORAIS_OUTPUT_FORMAT": "yaml"}):
            wrapper = CLIOutputWrapper(output_format="json")
            assert wrapper.output_format == OutputFormat.JSON

    def test_output_success_returns_string(self):
        """Test success output returns formatted string."""
        wrapper = CLIOutputWrapper()
        output = wrapper.output_success(
            data={"result": "ok"},
            execution_id="test-exec-001",
        )
        assert isinstance(output, str)
        assert "JSON Output" in output  # Type-identifiable header
        assert "result" in output  # Payload is readable

    def test_output_error_returns_string(self):
        """Test error output returns formatted string."""
        wrapper = CLIOutputWrapper()
        output = wrapper.output_error(
            error_type="TestError",
            error_message="Test error message",
        )
        assert isinstance(output, str)
        assert "Execution Failed" in output  # Type-identifiable header
        assert "TestError" in output  # Error type is identified

    def test_output_text_returns_string(self):
        """Test text output returns formatted string."""
        wrapper = CLIOutputWrapper()
        output = wrapper.output_text(text="Hello, world!")
        assert isinstance(output, str)
        assert "Text Output" in output  # Type-identifiable header
        assert "Hello, world!" in output  # Payload is readable

    def test_json_format_produces_valid_json(self):
        """Test JSON format produces valid JSON."""
        wrapper = CLIOutputWrapper(output_format="json")
        output = wrapper.output_success(
            data={"result": "ok"},
            execution_id="test-exec-001",
        )
        # Should be valid JSON
        parsed = json.loads(output)
        assert "natos_version" in parsed
        assert "envelope_kind" in parsed

    def test_json_format_sorted_keys(self):
        """Test JSON format has sorted keys."""
        wrapper = CLIOutputWrapper(output_format="json")
        output = wrapper.output_success(
            data={"z": 1, "a": 2},
            execution_id="test-exec-001",
        )
        parsed = json.loads(output)
        # Top-level keys should be sorted
        keys = list(parsed.keys())
        assert keys == sorted(keys)

    def test_output_with_fragments(self):
        """Test output with fragments."""
        wrapper = CLIOutputWrapper(output_format="json")
        fragment = NatosFragment(
            fragment_kind="governance",
            data={"policy": "strict"},
        )
        output = wrapper.output_success(
            data={"result": "ok"},
            execution_id="test-exec-001",
            fragments={"governance": fragment},
        )
        parsed = json.loads(output)
        assert "fragments" in parsed
        assert "governance" in parsed["fragments"]

    def test_text_format_readable(self):
        """Test text format is human-readable."""
        wrapper = CLIOutputWrapper(output_format="text")
        output = wrapper.output_success(
            data={"result": "ok"},
            execution_id="test-exec-001",
        )
        # Should contain readable header and payload
        assert "JSON Output" in output
        assert "result" in output

    def test_initialize_and_get_cli_output(self):
        """Test global wrapper initialization and retrieval."""
        # Initialize
        wrapper1 = initialize_cli_output(cli_name="chorais", output_format="json")
        assert wrapper1.cli_name == "chorais"
        assert wrapper1.output_format == OutputFormat.JSON

        # Retrieve
        wrapper2 = get_cli_output()
        assert wrapper2.cli_name == wrapper1.cli_name
        assert wrapper2.output_format == wrapper1.output_format

    def test_invalid_format_defaults_to_text(self):
        """Test invalid format defaults to text."""
        wrapper = CLIOutputWrapper(output_format="invalid")
        assert wrapper.output_format == OutputFormat.TEXT


@pytest.mark.slow
class TestCHORAISOutputFormatEnv:
    """Test CHORAIS_OUTPUT_FORMAT environment variable."""

    def test_env_var_text(self):
        """Test CHORAIS_OUTPUT_FORMAT=text."""
        with patch.dict(os.environ, {"CHORAIS_OUTPUT_FORMAT": "text"}):
            wrapper = CLIOutputWrapper()
            assert wrapper.output_format == OutputFormat.TEXT

    def test_env_var_json(self):
        """Test CHORAIS_OUTPUT_FORMAT=json."""
        with patch.dict(os.environ, {"CHORAIS_OUTPUT_FORMAT": "json"}):
            wrapper = CLIOutputWrapper()
            assert wrapper.output_format == OutputFormat.JSON

    def test_env_var_yaml(self):
        """Test CHORAIS_OUTPUT_FORMAT=yaml."""
        with patch.dict(os.environ, {"CHORAIS_OUTPUT_FORMAT": "yaml"}):
            wrapper = CLIOutputWrapper()
            assert wrapper.output_format == OutputFormat.YAML

    def test_env_var_case_insensitive(self):
        """Test environment variable is case-insensitive."""
        with patch.dict(os.environ, {"CHORAIS_OUTPUT_FORMAT": "JSON"}):
            wrapper = CLIOutputWrapper()
            assert wrapper.output_format == OutputFormat.JSON

    def test_env_var_invalid_defaults_to_text(self):
        """Test invalid env var defaults to text."""
        with patch.dict(os.environ, {"CHORAIS_OUTPUT_FORMAT": "invalid"}):
            wrapper = CLIOutputWrapper()
            assert wrapper.output_format == OutputFormat.TEXT


@pytest.mark.slow
class TestCLIOutputTypes:
    """Test different CLI output envelope types."""

    def test_runtime_success_envelope(self):
        """Test runtime success envelope."""
        wrapper = CLIOutputWrapper(output_format="json")
        output = wrapper.output_success(
            data={"status": "ok"},
            envelope_type=NatosEnvelopeType.OUTPUT_JSON,
        )
        parsed = json.loads(output)
        assert parsed["envelope_kind"] == "output"
        assert parsed["envelope_type"] == "output.json"

    def test_runtime_error_envelope(self):
        """Test runtime error envelope."""
        wrapper = CLIOutputWrapper(output_format="json")
        output = wrapper.output_error(
            error_type="ValueError",
            error_message="Invalid value",
        )
        parsed = json.loads(output)
        assert parsed["envelope_kind"] == "runtime"
        assert parsed["envelope_type"] == "runtime.error"

    def test_output_text_envelope(self):
        """Test output text envelope."""
        wrapper = CLIOutputWrapper(output_format="json")
        output = wrapper.output_text(text="Hello!")
        parsed = json.loads(output)
        assert parsed["envelope_kind"] == "output"
        assert parsed["envelope_type"] == "output.text"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
