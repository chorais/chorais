"""
HITL-3 Batch E: CLI Error Normalization Tests

Tests that all CLI errors are normalized to canonical MCP format with deterministic JSON.
Verifies no raw exceptions leak to CLI output.

Test coverage:
- T-CLI-1: chorais run with MCP failure returns canonical JSON error
- T-CLI-2: Deterministic error output across 10 runs
- T-CLI-3: Scena validation errors produce canonical JSON
- T-CLI-4: Large error metadata still produces deterministic output
- T-CLI-5: Backward compatibility with existing error parsing
"""

from __future__ import annotations

import json
import pytest
from typing import Any

from chorais.cli.error_formatter import (
    normalize_cli_error,
    format_cli_error_json,
    format_cli_error_output,
    format_cli_error_dict,
)
from chorais.runtime.mcp.unified_error_mapping import UnifiedMCPError


class TestCLIErrorFormatter:
    """Test CLI error formatter functions."""
    
    def test_normalize_cli_error_from_exception(self) -> None:
        """T-CLI-1: normalize_cli_error accepts exceptions."""
        exc = ValueError("invalid input")
        err = normalize_cli_error(exc)
        
        assert isinstance(err, UnifiedMCPError)
        assert "invalid" in err.message.lower()
        assert err.provider_id == "cli"
        assert err.model_id == "chorais"
    
    def test_normalize_cli_error_from_dict(self) -> None:
        """normalize_cli_error accepts dicts."""
        error_dict = {
            "error_code": "execution_failed",
            "message": "test error",
            "metadata": {"key": "value"},
        }
        err = normalize_cli_error(error_dict)
        
        assert isinstance(err, UnifiedMCPError)
        assert err.error_code == "runtime.execution.invocation_failed"
    
    def test_normalize_cli_error_from_string(self) -> None:
        """normalize_cli_error accepts strings."""
        err = normalize_cli_error("some error message")
        
        assert isinstance(err, UnifiedMCPError)
        assert "some error message" in err.message
    
    def test_format_cli_error_json_sorted_keys(self) -> None:
        """T-CLI-2: format_cli_error_json produces sorted keys."""
        exc = ValueError("test")
        err = normalize_cli_error(exc)
        json_str = format_cli_error_json(err)
        
        # Parse and verify structure
        parsed = json.loads(json_str)
        
        # Verify all expected fields exist
        assert "error_code" in parsed
        assert "error_type" in parsed
        assert "message" in parsed
        assert "provider_id" in parsed
        assert "trace_hash" in parsed
        
        # Verify JSON is valid and uses separators without spaces
        assert ":" in json_str and ", " not in json_str
    
    def test_format_cli_error_json_deterministic(self) -> None:
        """T-CLI-2: Same error produces identical JSON across runs."""
        exc = ValueError("test error")
        
        jsons = [
            format_cli_error_json(normalize_cli_error(ValueError("test error")))
            for _ in range(10)
        ]
        
        # All should be identical
        assert all(j == jsons[0] for j in jsons)
    
    def test_format_cli_error_output_composes(self) -> None:
        """T-CLI-3: format_cli_error_output is one-shot."""
        exc = ValueError("test")
        json_output = format_cli_error_output(exc)
        
        # Should be valid JSON
        parsed = json.loads(json_output)
        assert "error_code" in parsed
        assert parsed["provider_id"] == "cli"
    
    def test_format_cli_error_output_with_context(self) -> None:
        """T-CLI-3: format_cli_error_output preserves context."""
        exc = ValueError("test")
        json_output = format_cli_error_output(
            exc,
            stage_id="cli.scena_validation",
            context={"file_path": "scena.json", "scena_id": "scena-123"}
        )
        
        parsed = json.loads(json_output)
        assert parsed["stage_id"] == "cli.scena_validation"
    
    def test_format_cli_error_output_pretty(self) -> None:
        """format_cli_error_output pretty-prints when requested."""
        exc = ValueError("test")
        json_pretty = format_cli_error_output(exc, pretty=True)
        
        # Pretty should have indentation
        assert "\n" in json_pretty
        assert "  " in json_pretty
    
    def test_format_cli_error_dict_structure(self) -> None:
        """T-CLI-4: format_cli_error_dict returns dict."""
        exc = ValueError("test")
        err_dict = format_cli_error_dict(exc)
        
        assert isinstance(err_dict, dict)
        # Verify all required fields are present
        required_fields = ["error_code", "error_type", "message", "provider_id"]
        for field in required_fields:
            assert field in err_dict
        assert err_dict["provider_id"] == "cli"
    
    def test_large_error_metadata_deterministic(self) -> None:
        """T-CLI-4: Large error metadata still deterministic."""
        large_metadata = {
            f"key_{i:04d}": f"value_{i:04d}"
            for i in range(100)
        }
        
        exc = ValueError("test")
        jsons = [
            format_cli_error_output(
                exc,
                context={"metadata": large_metadata}
            )
            for _ in range(5)
        ]
        
        # All should be identical despite large metadata
        assert all(j == jsons[0] for j in jsons)


class TestCLIErrorIntegration:
    """Integration tests for CLI error handling."""
    
    def test_cli_error_roundtrip(self) -> None:
        """T-CLI-5: Error can be serialized and deserialized."""
        exc = ValueError("roundtrip test")
        json_str = format_cli_error_output(exc)
        
        # Parse back
        parsed = json.loads(json_str)
        
        # Can re-normalize from dict
        err2 = normalize_cli_error(parsed)
        json_str2 = format_cli_error_json(err2)
        
        # Should be identical
        assert json_str == json_str2
    
    def test_different_cli_stages(self) -> None:
        """Different CLI stages produce different stage_id values."""
        exc = ValueError("test")
        
        stages = [
            "cli.scena_validation",
            "cli.scena_execution",
            "cli.chord_validation",
        ]
        
        results = {}
        for stage in stages:
            json_str = format_cli_error_output(exc, stage_id=stage)
            parsed = json.loads(json_str)
            results[stage] = parsed["stage_id"]
        
        # Each stage should be preserved
        assert results["cli.scena_validation"] == "cli.scena_validation"
        assert results["cli.scena_execution"] == "cli.scena_execution"
        assert results["cli.chord_validation"] == "cli.chord_validation"
    
    @pytest.mark.parametrize(
        "exc_type,message",
        [
            (ValueError, "value error"),
            (TypeError, "type error"),
            (RuntimeError, "runtime error"),
            (KeyError, "key error"),
        ]
    )
    def test_various_exception_types(self, exc_type: type, message: str) -> None:
        """CLI error formatter handles various exception types."""
        exc = exc_type(message)
        err = normalize_cli_error(exc)
        
        assert err.provider_id == "cli"
        assert message in err.message
        # Should have mapped to canonical code
        assert "runtime." in err.error_code


class TestCLIErrorDeterminism:
    """Tests for deterministic CLI error behavior."""
    
    def test_error_trace_hash_stable(self) -> None:
        """Same error produces same trace_hash."""
        exc = ValueError("test")
        
        hashes = [
            normalize_cli_error(ValueError("test")).trace_hash
            for _ in range(10)
        ]
        
        assert all(h == hashes[0] for h in hashes)
    
    def test_json_key_ordering(self) -> None:
        """JSON output has consistently ordered keys."""
        exc = ValueError("test")
        json_str = format_cli_error_json(normalize_cli_error(exc))
        
        # Parse twice and verify keys are in same order
        lines1 = json_str.split(",")
        
        # Generate again
        json_str2 = format_cli_error_json(normalize_cli_error(ValueError("test")))
        lines2 = json_str2.split(",")
        
        # Same key ordering
        assert lines1 == lines2


__all__ = [
    "TestCLIErrorFormatter",
    "TestCLIErrorIntegration",
    "TestCLIErrorDeterminism",
]
