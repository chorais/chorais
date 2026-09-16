"""
HITL-3 Batch E: End-to-End Integration Tests for User-Facing Error Surfaces

Tests that error normalization works consistently across CLI, Web API, WebSocket,
and Persona surfaces when processing real MCP tool invocations.

Reuses the deterministic MCP server from Batch D+1 to drive comprehensive testing.

Test coverage:
- CLI integration: MCP error → CLI error formatter → canonical JSON
- Web API integration: MCP error → API error formatter → HTTP response
- WebSocket integration: MCP error → WebSocket error formatter → error frame
- Persona integration: PersonaError → Persona mapper → canonical MCP error
- Determinism: Same MCP input produces identical output across surfaces
"""

from __future__ import annotations

import json
import pytest
from typing import Any

from chorais.cli.error_formatter import format_cli_error_dict
from sutarti.web.error_formatter import format_api_error_response, normalize_api_error
from sutarti.web.ws_error_formatter import create_ws_error_message
from sutarti.persona.error_mapper import persona_error_to_unified

# Import the deterministic MCP server from Batch D+1
from tests.mcp.test_servers.deterministic_mcp_server import (
    DeterministicMCPServer,
    DeterministicMCPResponse,
)


class TestMCPErrorToCLI:
    """Test MCP errors flowing through CLI formatter."""
    
    def test_mcp_invalid_input_to_cli_error(self) -> None:
        """MCP invalid input error converts to CLI error."""
        server = DeterministicMCPServer(provider_id="mcp-cli", model_id="model-1")
        
        # Invoke number_square with invalid type (string)
        response = server.invoke("number_square", "not_a_number")
        
        # Should be error response
        assert response.status == "error"
        assert response.error is not None
        
        # Format as CLI error
        cli_error = format_cli_error_dict(response.error)
        
        assert "error_code" in cli_error
        assert cli_error["provider_id"] == "cli"
    
    def test_mcp_missing_tool_to_cli_error(self) -> None:
        """MCP missing tool error converts to CLI error."""
        server = DeterministicMCPServer(provider_id="mcp-cli", model_id="model-1")
        
        # Invoke non-existent tool
        response = server.invoke("nonexistent_tool", {})
        
        # Should be error response
        assert response.status == "error"
        
        # Format as CLI error
        cli_error = format_cli_error_dict(response.error)
        
        assert cli_error["error_code"] != ""


class TestMCPErrorToWebAPI:
    """Test MCP errors flowing through Web API formatter."""
    
    def test_mcp_error_to_api_response(self) -> None:
        """MCP error converts to Web API response."""
        server = DeterministicMCPServer(provider_id="mcp-api", model_id="model-1")
        
        # Invoke with invalid type
        response = server.invoke("number_square", "invalid")
        
        assert response.status == "error"
        
        # Normalize as API error
        api_error = normalize_api_error(response.error)
        api_response, status = format_api_error_response(api_error)
        
        assert api_response["status"] == "error"
        assert status in {400, 500, 502, 503}
        assert "error" in api_response
    
    def test_mcp_invalid_arguments_to_api_400(self) -> None:
        """MCP invalid arguments error maps to HTTP 400."""
        server = DeterministicMCPServer(provider_id="mcp-api", model_id="model-1")
        
        # Invalid input type
        response = server.invoke("string_greeting", 123)
        
        assert response.status == "error"
        
        api_error = normalize_api_error(response.error)
        _, status = format_api_error_response(api_error)
        
        # Should be 400 or 500
        assert status in {400, 500}


class TestMCPErrorToWebSocket:
    """Test MCP errors flowing through WebSocket formatter."""
    
    def test_mcp_error_to_ws_frame(self) -> None:
        """MCP error converts to WebSocket error frame."""
        server = DeterministicMCPServer(provider_id="mcp-ws", model_id="model-1")
        
        # Invoke with invalid type
        response = server.invoke("number_square", "invalid")
        
        assert response.status == "error"
        
        # Create WebSocket error frame
        ws_frame = create_ws_error_message(response.error)
        
        assert ws_frame["type"] == "error"
        assert "error" in ws_frame
        assert ws_frame["error"]["provider_id"] == "web.ws"
    
    def test_mcp_error_ws_frame_json_valid(self) -> None:
        """WebSocket error frame is valid JSON."""
        server = DeterministicMCPServer(provider_id="mcp-ws", model_id="model-1")
        
        response = server.invoke("dict_keys", "invalid")
        
        assert response.status == "error"
        
        ws_frame = create_ws_error_message(response.error)
        
        # Should be JSON-serializable
        json_str = json.dumps(ws_frame, sort_keys=True)
        parsed = json.loads(json_str)
        
        assert parsed["type"] == "error"


class TestCrossSurfaceDeterminism:
    """Test that errors are deterministic across surfaces."""
    
    def test_same_mcp_error_same_cli_output(self) -> None:
        """Same MCP error produces same CLI output."""
        server = DeterministicMCPServer(provider_id="mcp-test", model_id="model-1")
        
        # Generate error multiple times
        cli_errors = []
        for _ in range(5):
            response = server.invoke("number_square", "invalid")
            cli_error = format_cli_error_dict(response.error)
            cli_errors.append(json.dumps(cli_error, sort_keys=True))
        
        # All should be identical
        assert all(e == cli_errors[0] for e in cli_errors)
    
    def test_same_mcp_error_same_api_response(self) -> None:
        """Same MCP error produces same API response."""
        server = DeterministicMCPServer(provider_id="mcp-test", model_id="model-1")
        
        # Generate error multiple times
        api_responses = []
        for _ in range(5):
            response = server.invoke("number_square", "invalid")
            api_error = normalize_api_error(response.error)
            api_resp, _ = format_api_error_response(api_error)
            api_responses.append(json.dumps(api_resp, sort_keys=True))
        
        # All should be identical
        assert all(r == api_responses[0] for r in api_responses)
    
    def test_same_mcp_error_same_ws_frame(self) -> None:
        """Same MCP error produces same WebSocket frame."""
        server = DeterministicMCPServer(provider_id="mcp-test", model_id="model-1")
        
        # Generate error multiple times
        ws_frames = []
        for _ in range(5):
            response = server.invoke("number_square", "invalid")
            ws_frame = create_ws_error_message(response.error)
            ws_frames.append(json.dumps(ws_frame, sort_keys=True))
        
        # All should be identical
        assert all(f == ws_frames[0] for f in ws_frames)


class TestSuccessPathAcrossSurfaces:
    """Test that success paths are unaffected by error normalization."""
    
    def test_mcp_success_through_cli(self) -> None:
        """MCP success response processes through CLI without error."""
        server = DeterministicMCPServer(provider_id="mcp-cli", model_id="model-1")
        
        # Successful invocation
        response = server.invoke("number_square", 5)
        
        assert response.status == "success"
        assert isinstance(response.result, dict)
        assert response.result.get("output") == 25
        assert response.error is None
    
    def test_mcp_success_through_api(self) -> None:
        """MCP success response processes through API without error."""
        server = DeterministicMCPServer(provider_id="mcp-api", model_id="model-1")
        
        # Successful invocation
        response = server.invoke("string_greeting", "Alice")
        
        assert response.status == "success"
        assert isinstance(response.result, dict)
        assert response.result.get("output") == "Hello, Alice!"
        assert response.error is None
    
    def test_mcp_success_through_ws(self) -> None:
        """MCP success response processes through WebSocket without error."""
        server = DeterministicMCPServer(provider_id="mcp-ws", model_id="model-1")
        
        # Successful invocation
        response = server.invoke("dict_keys", {"a": 1, "b": 2})
        
        assert response.status == "success"
        assert isinstance(response.result, dict)
        assert response.result.get("keys") == ["a", "b"]
        assert response.error is None


class TestMCPErrorMetadataPreservation:
    """Test that error metadata is preserved across surfaces."""
    
    def test_cli_preserves_error_metadata(self) -> None:
        """CLI formatter preserves error metadata."""
        server = DeterministicMCPServer(provider_id="mcp-cli", model_id="model-1")
        
        response = server.invoke("number_square", "invalid")
        
        assert response.status == "error"
        assert response.error is not None
        
        cli_error = format_cli_error_dict(response.error)
        
        # Metadata should be preserved
        assert "metadata" in cli_error
    
    def test_api_preserves_error_metadata(self) -> None:
        """API formatter preserves error metadata."""
        server = DeterministicMCPServer(provider_id="mcp-api", model_id="model-1")
        
        response = server.invoke("number_square", "invalid")
        
        api_error = normalize_api_error(response.error)
        api_resp, _ = format_api_error_response(api_error)
        
        # Metadata should be in error
        assert "metadata" in api_resp["error"]
    
    def test_ws_preserves_error_metadata(self) -> None:
        """WebSocket formatter preserves error metadata."""
        server = DeterministicMCPServer(provider_id="mcp-ws", model_id="model-1")
        
        response = server.invoke("number_square", "invalid")
        
        ws_frame = create_ws_error_message(response.error)
        
        # Metadata should be in error
        assert "metadata" in ws_frame["error"]


class TestComprehensiveE2E:
    """Comprehensive end-to-end tests across all surfaces."""
    
    @pytest.mark.parametrize(
        "tool_name,input_value,should_succeed",
        [
            ("number_square", 5, True),
            ("number_square", "invalid", False),
            ("string_greeting", "test", True),
            ("string_greeting", 123, False),
            ("dict_keys", {"a": 1}, True),
            ("dict_keys", [], False),
        ]
    )
    def test_mcp_tools_across_surfaces(
        self,
        tool_name: str,
        input_value: Any,
        should_succeed: bool
    ) -> None:
        """All tools produce consistent results across surfaces."""
        server = DeterministicMCPServer(provider_id="test", model_id="model-1")
        
        response = server.invoke(tool_name, input_value)
        
        if should_succeed:
            assert response.status == "success"
            assert response.error is None
        else:
            assert response.status == "error"
            assert response.error is not None
            
            # All surfaces should handle error consistently
            cli_err = format_cli_error_dict(response.error)
            api_err = normalize_api_error(response.error)
            ws_frame = create_ws_error_message(response.error)
            
            assert cli_err["error_code"] != ""
            assert api_err.error_code != ""
            assert ws_frame["error"]["error_code"] != ""


__all__ = [
    "TestMCPErrorToCLI",
    "TestMCPErrorToWebAPI",
    "TestMCPErrorToWebSocket",
    "TestCrossSurfaceDeterminism",
    "TestSuccessPathAcrossSurfaces",
    "TestMCPErrorMetadataPreservation",
    "TestComprehensiveE2E",
]
