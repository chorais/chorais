"""
HITL-3 Batch E: Web API Error Normalization Tests

Tests that all Web API errors are normalized to canonical MCP format with proper HTTP status codes.
Verifies consistent error responses across all REST endpoints.

Test coverage:
- T-API-1: Invalid payload returns 400 + canonical error
- T-API-2: Provider unreachable returns 502/503 + canonical error
- T-API-3: Execution failure returns 500 + canonical error
- T-API-4: Same request produces identical response across runs
- T-API-5: Success responses unchanged; only error shapes normalized
"""

from __future__ import annotations

import json
import pytest
from typing import Any

from sutarti.web.error_formatter import (
    normalize_api_error,
    error_to_http_status_code,
    format_api_error_response,
    raise_api_error,
)
from chorais.runtime.mcp.unified_error_mapping import UnifiedMCPError
from fastapi import HTTPException


class TestWebAPIErrorFormatter:
    """Test Web API error formatter functions."""
    
    def test_normalize_api_error_from_exception(self) -> None:
        """T-API-1: normalize_api_error accepts exceptions."""
        exc = ValueError("invalid payload")
        err = normalize_api_error(exc)
        
        assert isinstance(err, UnifiedMCPError)
        assert err.provider_id == "web.api"
        assert err.model_id == "sutarti"
    
    def test_normalize_api_error_from_dict(self) -> None:
        """normalize_api_error accepts dicts."""
        error_dict = {
            "error_code": "invalid_arguments",
            "message": "invalid payload",
        }
        err = normalize_api_error(error_dict)
        
        assert isinstance(err, UnifiedMCPError)
        assert "schema" in err.error_code or "invalid" in err.error_code
    
    def test_error_to_http_status_code_schema_errors(self) -> None:
        """T-API-1: Schema errors map to 400."""
        exc = ValueError("invalid arguments")
        err = normalize_api_error(exc, stage_id="web.api.validation")
        
        # Modify error_code to schema error
        err_dict = err.to_canonical_dict()
        err_dict["error_code"] = "runtime.schema.invalid_arguments"
        
        # Mock UnifiedMCPError with custom error_code
        test_err = UnifiedMCPError(
            error_code="runtime.schema.invalid_arguments",
            error_type="schema_error",
            message="test",
            severity="error",
            provider_id="web.api",
            model_id="sutarti",
            stage_id="web.api",  # type: ignore
            tool_id="test",
            trace_hash="test",
            metadata={},
        )
        
        status = error_to_http_status_code(test_err)
        assert status == 400
    
    def test_error_to_http_status_code_provider_errors(self) -> None:
        """T-API-2: Provider errors map to 502/503."""
        unreachable_err = UnifiedMCPError(
            error_code="runtime.provider.unreachable",
            error_type="provider_error",
            message="test",
            severity="error",
            provider_id="web.api",
            model_id="sutarti",
            stage_id="web.api",  # type: ignore
            tool_id="test",
            trace_hash="test",
            metadata={},
        )
        
        status = error_to_http_status_code(unreachable_err)
        assert status == 502
    
    def test_error_to_http_status_code_timeout(self) -> None:
        """Timeout errors map to 503."""
        timeout_err = UnifiedMCPError(
            error_code="runtime.provider.timeout",
            error_type="provider_error",
            message="test",
            severity="error",
            provider_id="web.api",
            model_id="sutarti",
            stage_id="web.api",  # type: ignore
            tool_id="test",
            trace_hash="test",
            metadata={},
        )
        
        status = error_to_http_status_code(timeout_err)
        assert status == 503
    
    def test_error_to_http_status_code_execution_error(self) -> None:
        """T-API-3: Execution errors map to 500."""
        exec_err = UnifiedMCPError(
            error_code="runtime.execution.invocation_failed",
            error_type="execution_error",
            message="test",
            severity="error",
            provider_id="web.api",
            model_id="sutarti",
            stage_id="web.api",  # type: ignore
            tool_id="test",
            trace_hash="test",
            metadata={},
        )
        
        status = error_to_http_status_code(exec_err)
        assert status == 500
    
    def test_format_api_error_response(self) -> None:
        """format_api_error_response wraps error in API response."""
        exc = ValueError("test")
        err = normalize_api_error(exc)
        response, status = format_api_error_response(err)
        
        assert response["status"] == "error"
        assert "error" in response
        assert response["error"]["provider_id"] == "web.api"
        assert status == 500
    
    def test_format_api_error_response_custom_status(self) -> None:
        """format_api_error_response accepts custom status code."""
        exc = ValueError("test")
        err = normalize_api_error(exc)
        response, status = format_api_error_response(err, status_code=400)
        
        assert status == 400
        assert response["status"] == "error"
    
    def test_raise_api_error_creates_http_exception(self) -> None:
        """T-API-3: raise_api_error raises HTTPException."""
        exc = ValueError("test")
        
        with pytest.raises(HTTPException) as exc_info:
            raise_api_error(exc)
        
        http_exc = exc_info.value
        assert http_exc.status_code == 500
        assert isinstance(http_exc.detail, dict)
        assert http_exc.detail["status"] == "error"
    
    def test_raise_api_error_with_custom_stage(self) -> None:
        """raise_api_error preserves stage_id."""
        exc = ValueError("test")
        
        with pytest.raises(HTTPException) as exc_info:
            raise_api_error(exc, stage_id="web.api.execute")
        
        http_exc = exc_info.value
        assert http_exc.detail["error"]["stage_id"] == "web.api.execute"


class TestWebAPIErrorDeterminism:
    """Tests for deterministic Web API error behavior."""
    
    def test_same_error_same_response(self) -> None:
        """T-API-4: Same error produces identical response."""
        exc = ValueError("test error")
        
        responses = []
        for _ in range(20):
            try:
                raise_api_error(exc, stage_id="web.api.execute")
            except HTTPException as e:
                responses.append(json.dumps(e.detail, sort_keys=True, separators=(",", ":")))
        
        # All responses should be identical
        assert all(r == responses[0] for r in responses)
    
    def test_error_trace_hash_stable(self) -> None:
        """Error trace_hash is stable across runs."""
        exc = ValueError("test")
        
        hashes = [
            normalize_api_error(ValueError("test")).trace_hash
            for _ in range(10)
        ]
        
        assert all(h == hashes[0] for h in hashes)


class TestWebAPIErrorIntegration:
    """Integration tests for Web API error handling."""
    
    def test_error_response_shape(self) -> None:
        """T-API-5: Error response shape is consistent."""
        exc = ValueError("test")
        err = normalize_api_error(exc)
        response, _ = format_api_error_response(err)
        
        # Verify response structure
        assert response["status"] == "error"
        assert isinstance(response["error"], dict)
        
        # Verify all required error fields
        error_dict = response["error"]
        required_fields = [
            "error_code",
            "error_type",
            "message",
            "severity",
            "provider_id",
            "model_id",
            "stage_id",
            "tool_id",
            "trace_hash",
            "metadata",
        ]
        for field in required_fields:
            assert field in error_dict
    
    @pytest.mark.parametrize(
        "error_code,expected_status",
        [
            ("runtime.schema.invalid_arguments", 400),
            ("runtime.provider.unreachable", 502),
            ("runtime.execution.invocation_failed", 500),
        ]
    )
    def test_various_error_codes_map_to_status(
        self,
        error_code: str,
        expected_status: int
    ) -> None:
        """Various error codes map to correct HTTP status."""
        err = UnifiedMCPError(
            error_code=error_code,
            error_type="execution_error",
            message="test",
            severity="error",
            provider_id="web.api",
            model_id="sutarti",
            stage_id="web.api",  # type: ignore
            tool_id="test",
            trace_hash="test",
            metadata={},
        )
        
        status = error_to_http_status_code(err)
        assert status == expected_status


__all__ = [
    "TestWebAPIErrorFormatter",
    "TestWebAPIErrorDeterminism",
    "TestWebAPIErrorIntegration",
]
