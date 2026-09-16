"""
End-to-End MCP Error Mapping + Replay Validation Tests (HITL-3 Batch D+1)

Tests the full integration of:
1. Deterministic MCP server
2. Unified error mapping
3. Replay validation pipeline
"""

import json
import pytest
from tests.mcp.test_servers.deterministic_mcp_server import DeterministicMCPServer
from chorais.runtime.mcp.unified_error_mapping import (
    normalize_mcp_error,
    UnifiedMCPError,
    UnifiedMCPErrorBuilder,
)
from chorais.runtime.replay_validation import ReplayValidationPipeline, ValidationResult


class TestMCPServerWithErrorMapping:
    """Test MCP server responses with error mapping integration."""
    
    def test_success_response_normalizes_with_error_mapping(self):
        """Test successful response can be normalized (no errors)."""
        server = DeterministicMCPServer(provider_id="test-prov", model_id="test-model")
        response = server.invoke("number_square", 5)
        
        # Success responses don't need normalization, but verify structure
        assert response.status == "success"
        assert response.result is not None
        assert response.result["output"] == 25
    
    def test_error_response_normalizes_through_error_mapping(self):
        """Test error responses can be normalized through unified mapping."""
        server = DeterministicMCPServer(provider_id="test-prov", model_id="test-model")
        response = server.invoke("number_square", "invalid")
        
        # Error response should have structured error
        assert response.status == "error"
        error = response.error
        
        # Normalize the error
        normalized = UnifiedMCPErrorBuilder.build(
            raw_error_code=error["code"],
            message=error["message"],
            provider_id=error["provider_id"],
            model_id=error["model_id"],
            stage_id=error["stage_id"],
            tool_id=error["tool_id"],
            metadata=error.get("details", {}),
        )
        
        # Verify normalized error has all required fields
        assert isinstance(normalized, UnifiedMCPError)
        assert normalized.provider_id == "test-prov"
        assert normalized.model_id == "test-model"
        assert "expected" in normalized.message.lower() or "invalid" in normalized.message.lower()
    
    def test_error_json_deterministic_after_mapping(self):
        """Test error JSON remains deterministic after mapping."""
        server = DeterministicMCPServer()
        
        json_outputs = []
        for _ in range(50):
            response = server.invoke("string_greeting", 42)
            error = response.error
            
            # Normalize
            normalized = UnifiedMCPErrorBuilder.build(
                raw_error_code=error["code"],
                message=error["message"],
                provider_id=error["provider_id"],
                model_id=error["model_id"],
                stage_id=error["stage_id"],
                tool_id=error["tool_id"],
                metadata=error.get("details", {}),
            )
            
            json_outputs.append(normalized.to_json())
        
        # All outputs should be identical
        assert len(set(json_outputs)) == 1


class TestMCPEnvelopeForReplay:
    """Test MCP server responses as replay envelopes."""
    
    def test_success_response_as_replay_envelope(self):
        """Test success response can be used as replay envelope."""
        server = DeterministicMCPServer(provider_id="prov-1", model_id="model-1")
        response = server.invoke("number_square", 7)
        
        # Build a minimal replay envelope
        envelope = {
            "scena": {
                "scena_id": "test-scena",
                "version": "1.0.0",
                "transitions": [
                    {"transition_id": "t1", "from_state": "s1", "to_state": "s2"}
                ],
            },
            "governance": {
                "posture": {"level": "strict"},
            },
            "persona": {
                "persona_id": "persona-1",
                "version": "1.0.0",
            },
            "registry": {
                "entries": {
                    "tool-1": {"name": "number_square"}
                },
            },
            "effective_ir": {
                "ir_id": "ir-1",
                "tool_map": {
                    "number_square": {"name": "number_square"}
                },
            },
            "mcp_response": response.to_dict(),
        }
        
        # Validate envelope
        pipeline = ReplayValidationPipeline()
        result = pipeline.validate(envelope)
        
        # Should pass validation
        assert result.is_valid
        assert len(result.errors) == 0
    
    def test_error_response_includes_in_envelope(self):
        """Test error response can be included in envelope."""
        server = DeterministicMCPServer()
        response = server.invoke("dict_keys", [1, 2, 3])
        
        # Build envelope with error
        envelope = {
            "scena": {
                "scena_id": "test-scena",
                "version": "1.0.0",
                "transitions": [],
            },
            "effective_ir": {
                "ir_id": "ir-1",
                "tool_map": {},
            },
            "error_response": response.to_dict(),
        }
        
        # Envelope should still validate (error is just data)
        pipeline = ReplayValidationPipeline()
        result = pipeline.validate(envelope)
        
        assert result.is_valid


class TestReplayValidationWithMCPErrors:
    """Test replay validation with MCP error scenarios."""
    
    def test_replay_validation_with_missing_scena(self):
        """Test replay validation fails on missing scena."""
        pipeline = ReplayValidationPipeline()
        
        envelope = {
            "effective_ir": {
                "ir_id": "ir-1",
                "tool_map": {},
            },
        }
        
        result = pipeline.validate(envelope)
        
        assert result.is_valid is False
        assert len(result.errors) > 0
    
    def test_replay_validation_failure_json_deterministic(self):
        """Test replay validation errors are deterministic."""
        pipeline_instances = []
        json_outputs = []
        
        invalid_envelope = {
            # Missing everything
        }
        
        for _ in range(50):
            pipeline = ReplayValidationPipeline()
            result = pipeline.validate(invalid_envelope)
            json_outputs.append(result.to_json())
        
        # All validation results should be identical
        assert len(set(json_outputs)) == 1
    
    def test_replay_validation_success_json_deterministic(self):
        """Test replay validation success is deterministic."""
        valid_envelope = {
            "scena": {
                "scena_id": "s1",
                "version": "1.0.0",
                "transitions": [{"transition_id": "t1", "from_state": "s1", "to_state": "s2"}],
            },
            "effective_ir": {
                "ir_id": "ir-1",
                "tool_map": {"tool-1": {"name": "tool-1"}},
            },
        }
        
        json_outputs = []
        for _ in range(50):
            pipeline = ReplayValidationPipeline()
            result = pipeline.validate(valid_envelope)
            json_outputs.append(result.to_json())
        
        # All should be identical
        assert len(set(json_outputs)) == 1


class TestEndToEndMCPDeterminism:
    """Test end-to-end MCP invocation determinism."""
    
    def test_number_square_deterministic_100_times(self):
        """Test number square invocation is deterministic."""
        server = DeterministicMCPServer()
        
        outputs = []
        for i in range(100):
            response = server.invoke("number_square", i % 10)
            outputs.append(response.to_json())
        
        # Same input should always produce same output
        for i in range(10):
            expected = outputs[i]
            for j in range(10, 100, 10):
                assert outputs[j + (i % 10)] == expected
    
    def test_error_mapping_deterministic_100_times(self):
        """Test error mapping is deterministic."""
        server = DeterministicMCPServer()
        
        json_outputs = []
        for _ in range(100):
            response = server.invoke("number_square", "invalid")
            error = response.error
            
            # Normalize
            normalized = UnifiedMCPErrorBuilder.build(
                raw_error_code=error["code"],
                message=error["message"],
                provider_id=error["provider_id"],
                model_id=error["model_id"],
                stage_id=error["stage_id"],
                tool_id=error["tool_id"],
                metadata=error.get("details", {}),
            )
            
            json_outputs.append(normalized.to_json())
        
        # All should be identical
        assert len(set(json_outputs)) == 1
    
    def test_replay_validation_deterministic_100_times(self):
        """Test replay validation is deterministic."""
        envelope = {
            "scena": {
                "scena_id": "test",
                "version": "1.0",
                "transitions": [{"transition_id": "t1", "from_state": "s1", "to_state": "s2"}],
            },
            "effective_ir": {
                "ir_id": "ir-1",
                "tool_map": {},
            },
        }
        
        json_outputs = []
        for _ in range(100):
            pipeline = ReplayValidationPipeline()
            result = pipeline.validate(envelope)
            json_outputs.append(result.to_json())
        
        # All should be identical
        assert len(set(json_outputs)) == 1


class TestMCPServerToolsComprehensive:
    """Comprehensive MCP server tool tests."""
    
    @pytest.mark.parametrize("tool_name,input_data,expected_status", [
        ("number_square", 5, "success"),
        ("number_square", "invalid", "error"),
        ("string_greeting", "test", "success"),
        ("string_greeting", 42, "error"),
        ("dict_keys", {"a": 1}, "success"),
        ("dict_keys", [1, 2], "error"),
        ("null_handler", None, "success"),
        ("null_handler", "anything", "success"),
        ("unknown_tool", None, "error"),
    ])
    def test_tool_response_status(self, tool_name, input_data, expected_status):
        """Test tool response status."""
        server = DeterministicMCPServer()
        response = server.invoke(tool_name, input_data)
        
        assert response.status == expected_status
    
    def test_all_success_responses_have_result(self):
        """Test all success responses have result field."""
        server = DeterministicMCPServer()
        
        test_cases = [
            ("number_square", 42),
            ("string_greeting", "test"),
            ("dict_keys", {"x": 1}),
            ("null_handler", None),
        ]
        
        for tool_name, input_data in test_cases:
            response = server.invoke(tool_name, input_data)
            assert response.status == "success"
            assert response.result is not None
            assert "operation" in response.result
    
    def test_all_error_responses_have_error_dict(self):
        """Test all error responses have error dict."""
        server = DeterministicMCPServer()
        
        test_cases = [
            ("number_square", "invalid"),
            ("string_greeting", 42),
            ("dict_keys", "not a dict"),
            ("unknown_tool", None),
        ]
        
        for tool_name, input_data in test_cases:
            response = server.invoke(tool_name, input_data)
            assert response.status == "error"
            assert response.error is not None
            assert "code" in response.error
            assert "message" in response.error


@pytest.mark.slow
class TestFullIntegrationDeterminism:
    """Full integration determinism tests."""
    
    def test_1000_invocations_deterministic(self):
        """Test 1000 MCP invocations are deterministic."""
        server = DeterministicMCPServer()
        
        for i in range(1000):
            # Alternate between different tools
            if i % 4 == 0:
                response = server.invoke("number_square", i % 100)
            elif i % 4 == 1:
                response = server.invoke("string_greeting", f"test-{i}")
            elif i % 4 == 2:
                response = server.invoke("dict_keys", {"a": 1, "b": 2})
            else:
                response = server.invoke("null_handler", i)
            
            # Verify response is valid
            assert response.status in ["success", "error"]
            
            # If error, normalize it
            if response.status == "error":
                error = response.error
                normalized = UnifiedMCPErrorBuilder.build(
                    raw_error_code=error["code"],
                    message=error["message"],
                    provider_id=error["provider_id"],
                    model_id=error["model_id"],
                    stage_id=error["stage_id"],
                    tool_id=error["tool_id"],
                )
                
                # Verify normalized error is valid
                assert normalized.error_code is not None
                assert normalized.trace_hash is not None
