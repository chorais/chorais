"""
Tests for Unified MCP Error Mapping Layer (HITL-3 Batch D)

Validates:
- All MCP errors normalize to deterministic JSON
- Consistent error structure across all runtime contexts
- No raw exceptions leak to user-facing surfaces
- Error mapping is stable across multiple runs
"""

import json
import pytest
from chorais.runtime.mcp.unified_error_mapping import (
    UnifiedMCPError,
    UnifiedMCPErrorBuilder,
    MCPErrorCodeMapping,
    normalize_mcp_error,
    RuntimeStage,
)


class TestMCPErrorCodeMapping:
    """Test error code mapping to canonical codes."""
    
    def test_schema_error_mapping(self):
        """Test schema error codes map correctly."""
        code, error_type = MCPErrorCodeMapping.map_error_code("invalid_envelope")
        assert code == "runtime.schema.invalid_envelope"
        assert error_type == "schema_error"
    
    def test_binding_error_mapping(self):
        """Test binding error codes map correctly."""
        code, error_type = MCPErrorCodeMapping.map_error_code("provider_not_found")
        assert code == "runtime.binding.provider_not_found"
        assert error_type == "binding_error"
    
    def test_provider_error_mapping(self):
        """Test provider error codes map correctly."""
        code, error_type = MCPErrorCodeMapping.map_error_code("connection_error")
        assert code == "runtime.provider.unreachable"
        assert error_type == "provider_error"
    
    def test_execution_error_mapping(self):
        """Test execution error codes map correctly."""
        code, error_type = MCPErrorCodeMapping.map_error_code("execution_failed")
        assert code == "runtime.execution.invocation_failed"
        assert error_type == "execution_error"
    
    def test_unknown_error_defaults_to_execution(self):
        """Test unknown error codes default to execution_error."""
        code, error_type = MCPErrorCodeMapping.map_error_code("unknown_code")
        assert code == "runtime.execution.invocation_failed"
        assert error_type == "execution_error"
    
    def test_case_insensitive_mapping(self):
        """Test error codes are case-insensitive."""
        code1, _ = MCPErrorCodeMapping.map_error_code("INVALID_ENVELOPE")
        code2, _ = MCPErrorCodeMapping.map_error_code("invalid_envelope")
        code3, _ = MCPErrorCodeMapping.map_error_code("Invalid_Envelope")
        assert code1 == code2 == code3


class TestUnifiedMCPErrorBuilder:
    """Test building unified MCP errors."""
    
    def test_build_error_with_all_fields(self):
        """Test building error with all required fields."""
        error = UnifiedMCPErrorBuilder.build(
            raw_error_code="provider_error",
            message="Provider unreachable",
            provider_id="provider-123",
            model_id="model-456",
            stage_id="execution",
            tool_id="tool-789",
            severity="error",
            metadata={"retry_count": 3},
        )
        
        assert error.error_code == "runtime.provider.unreachable"
        assert error.error_type == "provider_error"
        assert error.message == "Provider unreachable"
        assert error.provider_id == "provider-123"
        assert error.model_id == "model-456"
        assert error.stage_id == "execution"
        assert error.tool_id == "tool-789"
        assert error.severity == "error"
        assert error.metadata["retry_count"] == 3
    
    def test_trace_hash_deterministic(self):
        """Test trace hash is deterministic for same error."""
        error1 = UnifiedMCPErrorBuilder.build(
            raw_error_code="connection_error",
            message="Connection failed",
            provider_id="provider-1",
            model_id="model-1",
            stage_id="routing",
            tool_id="tool-1",
        )
        
        error2 = UnifiedMCPErrorBuilder.build(
            raw_error_code="connection_error",
            message="Connection failed",
            provider_id="provider-1",
            model_id="model-1",
            stage_id="routing",
            tool_id="tool-1",
        )
        
        assert error1.trace_hash == error2.trace_hash
    
    def test_trace_hash_differs_for_different_errors(self):
        """Test trace hash differs when error data changes."""
        error1 = UnifiedMCPErrorBuilder.build(
            raw_error_code="connection_error",
            message="Connection failed",
            provider_id="provider-1",
            model_id="model-1",
            stage_id="routing",
            tool_id="tool-1",
        )
        
        error2 = UnifiedMCPErrorBuilder.build(
            raw_error_code="connection_error",
            message="Connection timeout",  # Different message
            provider_id="provider-1",
            model_id="model-1",
            stage_id="routing",
            tool_id="tool-1",
        )
        
        assert error1.trace_hash != error2.trace_hash
    
    def test_metadata_sorted_keys(self):
        """Test metadata keys are sorted."""
        error = UnifiedMCPErrorBuilder.build(
            raw_error_code="execution_failed",
            message="Execution error",
            provider_id="provider-1",
            model_id="model-1",
            stage_id="execution",
            tool_id="tool-1",
            metadata={"z_field": 1, "a_field": 2, "m_field": 3},
        )
        
        keys = list(error.metadata.keys())
        assert keys == ["a_field", "m_field", "z_field"]
    
    def test_build_from_exception(self):
        """Test building error from Python exception."""
        exc = ValueError("Invalid value")
        error = UnifiedMCPErrorBuilder.from_exception(
            exception=exc,
            provider_id="provider-1",
            model_id="model-1",
            stage_id="planning",
            tool_id="tool-1",
        )
        
        assert error.message == "Invalid value"
        assert error.provider_id == "provider-1"
        assert error.stage_id == "planning"
        assert error.metadata["exception_type"] == "ValueError"


class TestUnifiedMCPError:
    """Test UnifiedMCPError representation."""
    
    def test_to_canonical_dict_sorted_keys(self):
        """Test canonical dict has all keys in sorted order."""
        error = UnifiedMCPErrorBuilder.build(
            raw_error_code="provider_error",
            message="Provider error",
            provider_id="prov-1",
            model_id="model-1",
            stage_id="execution",
            tool_id="tool-1",
            metadata={"z": 1, "a": 2},
        )
        
        canonical = error.to_canonical_dict()
        
        # Check top-level keys are sorted
        expected_keys = [
            "error_code", "error_type", "message", "metadata",
            "model_id", "provider_id", "severity", "stage_id",
            "tool_id", "trace_hash"
        ]
        assert list(canonical.keys()) == sorted(expected_keys)
        
        # Check metadata keys are sorted
        assert list(canonical["metadata"].keys()) == ["a", "z"]
    
    def test_to_json_deterministic(self):
        """Test JSON representation is deterministic."""
        error = UnifiedMCPErrorBuilder.build(
            raw_error_code="provider_error",
            message="Provider error",
            provider_id="prov-1",
            model_id="model-1",
            stage_id="execution",
            tool_id="tool-1",
            metadata={"z": 1, "a": 2},
        )
        
        json1 = error.to_json()
        json2 = error.to_json()
        
        assert json1 == json2
        
        # Verify it's valid JSON
        parsed = json.loads(json1)
        assert isinstance(parsed, dict)
    
    def test_string_representation(self):
        """Test string representation."""
        error = UnifiedMCPErrorBuilder.build(
            raw_error_code="execution_failed",
            message="Test error",
            provider_id="prov-1",
            model_id="model-1",
            stage_id="execution",
            tool_id="tool-1",
        )
        
        str_repr = str(error)
        assert "MCPError" in str_repr
        assert "runtime.execution.invocation_failed" in str_repr
        assert "Test error" in str_repr


class TestNormalizeMCPError:
    """Test error normalization from various sources."""
    
    def test_normalize_exception(self):
        """Test normalizing Python exception."""
        exc = RuntimeError("Runtime error")
        error = normalize_mcp_error(
            exc,
            provider_id="prov-1",
            model_id="model-1",
            stage_id="routing",
            tool_id="tool-1",
        )
        
        assert isinstance(error, UnifiedMCPError)
        assert error.message == "Runtime error"
        assert error.provider_id == "prov-1"
        assert error.metadata["exception_type"] == "RuntimeError"
    
    def test_normalize_dict(self):
        """Test normalizing dict error."""
        error_dict = {
            "error_code": "connection_error",
            "message": "Connection lost",
            "severity": "error",
            "metadata": {"host": "localhost"},
        }
        error = normalize_mcp_error(
            error_dict,
            provider_id="prov-1",
            model_id="model-1",
            stage_id="planning",
            tool_id="tool-1",
        )
        
        assert isinstance(error, UnifiedMCPError)
        assert error.message == "Connection lost"
        assert error.error_code == "runtime.provider.unreachable"
    
    def test_normalize_unified_mcp_error_passthrough(self):
        """Test normalizing already-unified error returns same object."""
        error1 = UnifiedMCPErrorBuilder.build(
            raw_error_code="provider_error",
            message="Already unified",
            provider_id="prov-1",
            model_id="model-1",
            stage_id="execution",
            tool_id="tool-1",
        )
        
        error2 = normalize_mcp_error(
            error1,
            provider_id="ignored",
            model_id="ignored",
            stage_id="ignored",  # type: ignore
            tool_id="ignored",
        )
        
        assert error2 is error1
    
    def test_normalize_string_error(self):
        """Test normalizing string error message."""
        error = normalize_mcp_error(
            "String error message",
            provider_id="prov-1",
            model_id="model-1",
            stage_id="sealing",
            tool_id="tool-1",
        )
        
        assert isinstance(error, UnifiedMCPError)
        assert error.message == "String error message"
        assert error.provider_id == "prov-1"


class TestDeterminismAndConsistency:
    """Test determinism and consistency guarantees."""
    
    def test_identical_errors_produce_identical_json_100_times(self):
        """Test same error produces identical JSON across 100 iterations."""
        errors = [
            UnifiedMCPErrorBuilder.build(
                raw_error_code="timeout",
                message="Request timeout",
                provider_id="provider-x",
                model_id="model-y",
                stage_id="execution",
                tool_id="tool-z",
                metadata={"timeout_ms": 5000, "retry_count": 3},
            )
            for _ in range(100)
        ]
        
        # Collect all JSON outputs
        json_outputs = [e.to_json() for e in errors]
        
        # All should be identical
        assert len(set(json_outputs)) == 1
        first_json = json_outputs[0]
        parsed = json.loads(first_json)
        assert parsed["error_code"] == "runtime.provider.unreachable"
    
    def test_error_with_complex_metadata_deterministic(self):
        """Test error with nested metadata is deterministic."""
        metadata = {
            "nested": {
                "z_key": "value",
                "a_key": "value",
                "m_key": "value",
            },
            "list_data": [3, 1, 2],
        }
        
        json_outputs = []
        for _ in range(10):
            error = UnifiedMCPErrorBuilder.build(
                raw_error_code="execution_failed",
                message="Complex error",
                provider_id="prov-1",
                model_id="model-1",
                stage_id="accumulation",
                tool_id="tool-1",
                metadata=metadata,
            )
            json_outputs.append(error.to_json())
        
        # All JSON outputs should be identical
        assert len(set(json_outputs)) == 1
    
    def test_all_error_types_have_required_fields(self):
        """Test all created errors have required fields."""
        error = UnifiedMCPErrorBuilder.build(
            raw_error_code="any_error",
            message="Any message",
            provider_id="any-prov",
            model_id="any-model",
            stage_id="intake",
            tool_id="any-tool",
        )
        
        # Check all required fields present
        required_fields = [
            "error_code", "error_type", "message", "severity",
            "provider_id", "model_id", "stage_id", "tool_id",
            "trace_hash", "metadata"
        ]
        
        canonical = error.to_canonical_dict()
        for field in required_fields:
            assert field in canonical, f"Missing required field: {field}"
            assert canonical[field] is not None


@pytest.mark.slow
class TestMCPErrorDeterminismComprehensive:
    """Comprehensive determinism tests with large datasets."""
    
    def test_1000_unique_errors_deterministic(self):
        """Test 1000 different errors each produce consistent JSON."""
        for i in range(1000):
            error = UnifiedMCPErrorBuilder.build(
                raw_error_code="execution_failed",
                message=f"Error {i}",
                provider_id=f"prov-{i}",
                model_id=f"model-{i}",
                stage_id="execution",
                tool_id=f"tool-{i}",
            )
            
            # Generate JSON twice, should be identical
            json1 = error.to_json()
            json2 = error.to_json()
            
            assert json1 == json2, f"JSON not deterministic for error {i}"
            
            # Verify it's valid JSON
            parsed = json.loads(json1)
            assert parsed["error_code"] == "runtime.execution.invocation_failed"
    
    def test_error_with_large_metadata_deterministic(self):
        """Test error with large metadata dictionary is deterministic."""
        large_metadata = {f"key_{i}": f"value_{i}" for i in range(100)}
        
        error = UnifiedMCPErrorBuilder.build(
            raw_error_code="provider_error",
            message="Large metadata error",
            provider_id="prov-1",
            model_id="model-1",
            stage_id="routing",
            tool_id="tool-1",
            metadata=large_metadata,
        )
        
        # Generate JSON multiple times
        json_outputs = [error.to_json() for _ in range(10)]
        
        # All should be identical
        assert len(set(json_outputs)) == 1
        
        # Verify all metadata keys are in canonical dict
        parsed = json.loads(json_outputs[0])
        assert len(parsed["metadata"]) == 100
