"""
Tests for Deterministic MCP Test Server (HITL-3 Batch D+1)

Tests the deterministic MCP server with error mapping and replay validation.
"""

import json
import pytest
from tests.mcp.test_servers.deterministic_mcp_server import (
    DeterministicMCPServer,
    DeterministicMCPResponse,
    ErrorCode,
)
from chorais.runtime.mcp.unified_error_mapping import normalize_mcp_error


class TestDeterministicMCPServer:
    """Test deterministic MCP server basic functionality."""
    
    def test_server_initialization(self):
        """Test server initializes with correct provider and model IDs."""
        server = DeterministicMCPServer(provider_id="test-prov", model_id="test-model")
        
        assert server.provider_id == "test-prov"
        assert server.model_id == "test-model"
        assert server.call_count == 0
    
    def test_health_endpoint(self):
        """Test health check endpoint."""
        server = DeterministicMCPServer()
        health = server.health()
        
        assert health["status"] == "healthy"
        assert "provider_id" in health
        assert "model_id" in health
    
    def test_metadata_endpoint(self):
        """Test metadata endpoint."""
        server = DeterministicMCPServer()
        metadata = server.metadata()
        
        assert metadata["version"] == "1.0.0"
        assert "capabilities" in metadata
        assert "number_square" in metadata["capabilities"]
        assert "string_greeting" in metadata["capabilities"]
        assert "dict_keys" in metadata["capabilities"]
        assert "null_handler" in metadata["capabilities"]


class TestNumberSquareTool:
    """Test number_square tool."""
    
    def test_number_square_positive(self):
        """Test squaring a positive number."""
        server = DeterministicMCPServer()
        response = server.invoke("number_square", 5)
        
        assert response.status == "success"
        assert response.result["input"] == 5
        assert response.result["output"] == 25
        assert response.error is None
    
    def test_number_square_negative(self):
        """Test squaring a negative number."""
        server = DeterministicMCPServer()
        response = server.invoke("number_square", -3)
        
        assert response.status == "success"
        assert response.result["input"] == -3
        assert response.result["output"] == 9
    
    def test_number_square_zero(self):
        """Test squaring zero."""
        server = DeterministicMCPServer()
        response = server.invoke("number_square", 0)
        
        assert response.status == "success"
        assert response.result["output"] == 0
    
    def test_number_square_float(self):
        """Test squaring a float."""
        server = DeterministicMCPServer()
        response = server.invoke("number_square", 2.5)
        
        assert response.status == "success"
        assert response.result["output"] == 6.25
    
    def test_number_square_invalid_string(self):
        """Test error when passing string."""
        server = DeterministicMCPServer()
        response = server.invoke("number_square", "not a number")
        
        assert response.status == "error"
        assert response.error is not None
        assert "Expected a number" in response.error["message"]
        assert response.error["code"] == ErrorCode.INVALID_INPUT.value
    
    def test_number_square_invalid_null(self):
        """Test error when passing null."""
        server = DeterministicMCPServer()
        response = server.invoke("number_square", None)
        
        assert response.status == "error"
        assert "null" in response.error["message"].lower()


class TestStringGreetingTool:
    """Test string_greeting tool."""
    
    def test_string_greeting_simple(self):
        """Test greeting with simple string."""
        server = DeterministicMCPServer()
        response = server.invoke("string_greeting", "Alice")
        
        assert response.status == "success"
        assert response.result["input"] == "Alice"
        assert response.result["output"] == "Hello, Alice!"
    
    def test_string_greeting_empty_string(self):
        """Test greeting with empty string."""
        server = DeterministicMCPServer()
        response = server.invoke("string_greeting", "")
        
        assert response.status == "success"
        assert response.result["output"] == "Hello, !"
    
    def test_string_greeting_invalid_number(self):
        """Test error when passing number."""
        server = DeterministicMCPServer()
        response = server.invoke("string_greeting", 42)
        
        assert response.status == "error"
        assert "Expected a string" in response.error["message"]
    
    def test_string_greeting_invalid_null(self):
        """Test error when passing null."""
        server = DeterministicMCPServer()
        response = server.invoke("string_greeting", None)
        
        assert response.status == "error"
        assert "null" in response.error["message"].lower()


class TestDictKeysTool:
    """Test dict_keys tool."""
    
    def test_dict_keys_simple(self):
        """Test extracting keys from simple dict."""
        server = DeterministicMCPServer()
        response = server.invoke("dict_keys", {"z": 1, "a": 2, "m": 3})
        
        assert response.status == "success"
        assert response.result["keys"] == ["a", "m", "z"]  # Sorted
        assert response.result["key_count"] == 3
    
    def test_dict_keys_empty(self):
        """Test extracting keys from empty dict."""
        server = DeterministicMCPServer()
        response = server.invoke("dict_keys", {})
        
        assert response.status == "success"
        assert response.result["keys"] == []
        assert response.result["key_count"] == 0
    
    def test_dict_keys_invalid_list(self):
        """Test error when passing list."""
        server = DeterministicMCPServer()
        response = server.invoke("dict_keys", [1, 2, 3])
        
        assert response.status == "error"
        assert "Expected a dict" in response.error["message"]


class TestNullHandlerTool:
    """Test null_handler tool."""
    
    def test_null_handler_with_null(self):
        """Test null handler with null input."""
        server = DeterministicMCPServer()
        response = server.invoke("null_handler", None)
        
        assert response.status == "success"
        assert response.result["output"] == "null"
    
    def test_null_handler_with_number(self):
        """Test null handler with number."""
        server = DeterministicMCPServer()
        response = server.invoke("null_handler", 42)
        
        assert response.status == "success"
        assert response.result["output"] == "null"
    
    def test_null_handler_with_string(self):
        """Test null handler with string."""
        server = DeterministicMCPServer()
        response = server.invoke("null_handler", "test")
        
        assert response.status == "success"
        assert response.result["output"] == "null"


class TestErrorResponses:
    """Test error response structure and normalization."""
    
    def test_error_response_has_required_fields(self):
        """Test error response contains all required fields."""
        server = DeterministicMCPServer()
        response = server.invoke("number_square", "invalid")
        
        assert response.status == "error"
        error = response.error
        
        # Check required fields
        required_fields = ["code", "message", "provider_id", "model_id", "stage_id", "tool_id", "severity"]
        for field in required_fields:
            assert field in error, f"Missing field: {field}"
    
    def test_unknown_tool_error(self):
        """Test error for unknown tool."""
        server = DeterministicMCPServer()
        response = server.invoke("unknown_tool", {})
        
        assert response.status == "error"
        assert response.error["code"] == ErrorCode.MISSING_TOOL.value
        assert "not found" in response.error["message"]
    
    def test_error_details_sorted(self):
        """Test error details have sorted keys."""
        server = DeterministicMCPServer()
        response = server.invoke("number_square", {"z": 1, "a": 2})
        
        error = response.error
        if "details" in error:
            # Check keys are sorted
            keys = list(error["details"].keys())
            assert keys == sorted(keys, key=str)


class TestResponseDeterminism:
    """Test response determinism."""
    
    def test_success_response_json_deterministic(self):
        """Test success response JSON is deterministic."""
        server = DeterministicMCPServer()
        
        json_outputs = []
        for _ in range(10):
            response = server.invoke("number_square", 42)
            json_outputs.append(response.to_json())
        
        # All JSON outputs should be identical
        assert len(set(json_outputs)) == 1
    
    def test_error_response_json_deterministic(self):
        """Test error response JSON is deterministic."""
        server = DeterministicMCPServer()
        
        json_outputs = []
        for _ in range(10):
            response = server.invoke("number_square", "invalid")
            json_outputs.append(response.to_json())
        
        # All JSON outputs should be identical
        assert len(set(json_outputs)) == 1
    
    def test_dict_response_keys_deterministic(self):
        """Test dict response with sorted keys."""
        server = DeterministicMCPServer()
        
        json_outputs = []
        for _ in range(10):
            response = server.invoke("dict_keys", {"z": 1, "a": 2, "m": 3})
            json_outputs.append(response.to_json())
        
        # All JSON outputs should be identical
        assert len(set(json_outputs)) == 1
        
        # Parse and verify keys are sorted
        parsed = json.loads(json_outputs[0])
        assert parsed["result"]["keys"] == ["a", "m", "z"]


class TestDeterministicResponseClass:
    """Test DeterministicMCPResponse class."""
    
    def test_response_to_dict(self):
        """Test response converts to dict with sorted keys."""
        response = DeterministicMCPResponse(
            status="success",
            result={"z": 1, "a": 2},
            error=None,
        )
        
        response_dict = response.to_dict()
        
        # Check structure
        assert response_dict["status"] == "success"
        assert "result" in response_dict
        
        # Check result keys are sorted
        result_keys = list(response_dict["result"].keys())
        assert result_keys == sorted(result_keys, key=str)
    
    def test_response_to_json_valid(self):
        """Test response converts to valid JSON."""
        response = DeterministicMCPResponse(
            status="error",
            error={"code": "test_error", "message": "Test message"},
        )
        
        json_str = response.to_json()
        
        # Should be valid JSON
        parsed = json.loads(json_str)
        assert parsed["status"] == "error"
        assert parsed["error"]["code"] == "test_error"


@pytest.mark.slow
class TestDeterministicMCPComprehensive:
    """Comprehensive determinism tests."""
    
    def test_1000_number_squares_deterministic(self):
        """Test 1000 number squares are deterministic."""
        server = DeterministicMCPServer()
        
        json_outputs = []
        for i in range(1000):
            response = server.invoke("number_square", i)
            json_outputs.append((i, response.to_json()))
        
        # Each number should always produce same JSON
        for i, json_output in json_outputs:
            response2 = server.invoke("number_square", i)
            assert response2.to_json() == json_output
    
    def test_100_error_responses_deterministic(self):
        """Test 100 error responses are deterministic."""
        server = DeterministicMCPServer()
        
        test_cases = [
            ("number_square", "invalid"),
            ("string_greeting", 42),
            ("dict_keys", [1, 2, 3]),
        ]
        
        for tool, input_data in test_cases:
            json_outputs = []
            for _ in range(100):
                response = server.invoke(tool, input_data)
                json_outputs.append(response.to_json())
            
            # All outputs should be identical
            assert len(set(json_outputs)) == 1
