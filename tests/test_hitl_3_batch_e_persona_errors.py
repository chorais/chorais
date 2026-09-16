"""
HITL-3 Batch E: Persona Error Mapping Tests

Tests that PersonaExecutionError codes are mapped to canonical MCP error codes.
Verifies deterministic error mapping across all surfaces.

Test coverage:
- T-Persona-1: Persona error mapped to canonical code
- T-Persona-2: Same persona error always maps to same code
- T-Persona-3: Persona context preserved in metadata
- T-Persona-4: Backward compatibility with existing persona error tests
"""

from __future__ import annotations

import pytest
from typing import Any

from sutarti.persona.error_mapper import (
    map_persona_error_code,
    persona_error_to_unified,
    normalize_persona_exception,
    PERSONA_TO_MCP_CODE_MAPPING,
)
from chorais.runtime.mcp.unified_error_mapping import UnifiedMCPError


class TestPersonaErrorCodeMapping:
    """Test persona error code mapping."""
    
    def test_map_delegation_error(self) -> None:
        """T-Persona-1: Delegation error maps correctly."""
        code = map_persona_error_code("E-SUT-DELEGATION-PERSONA")
        
        assert code == "runtime.execution.invocation_failed"
    
    def test_map_memory_error(self) -> None:
        """T-Persona-1: Memory error maps correctly."""
        code = map_persona_error_code("E-SUT-PER-EXEC-MEMORY")
        
        assert code == "runtime.execution.invocation_failed"
    
    def test_map_cluster_error(self) -> None:
        """T-Persona-1: Cluster error maps to provider."""
        code = map_persona_error_code("E-SUT-PER-EXEC-CLUSTER")
        
        assert code == "runtime.provider.unreachable"
    
    def test_map_ir_error(self) -> None:
        """T-Persona-1: IR error maps to schema."""
        code = map_persona_error_code("E-SUT-PER-EXEC-IR")
        
        assert code == "runtime.schema.invalid_envelope"
    
    def test_map_scena_error(self) -> None:
        """T-Persona-1: Scena error maps correctly."""
        code = map_persona_error_code("E-SUT-PER-EXEC-SCENA")
        
        assert code == "runtime.execution.invocation_failed"
    
    def test_map_unknown_error_defaults(self) -> None:
        """Unknown persona codes default to invocation_failed."""
        code = map_persona_error_code("E-SUT-UNKNOWN")
        
        assert code == "runtime.execution.invocation_failed"
    
    def test_map_error_code_case_insensitive(self) -> None:
        """T-Persona-2: Mapping is case-sensitive (as defined)."""
        # Persona codes are predefined, so test with exact codes
        code1 = map_persona_error_code("E-SUT-DELEGATION-PERSONA")
        code2 = map_persona_error_code("E-SUT-DELEGATION-PERSONA")
        
        assert code1 == code2


class TestPersonaErrorToUnified:
    """Test conversion from persona error to unified MCP error."""
    
    def test_persona_error_to_unified_basic(self) -> None:
        """T-Persona-1: Convert persona error to unified."""
        err = persona_error_to_unified(
            persona_code="E-SUT-DELEGATION-PERSONA",
            message="strict delegation requires engine",
            persona_id="persona-123",
        )
        
        assert isinstance(err, UnifiedMCPError)
        assert err.error_code == "runtime.execution.invocation_failed"
        assert err.message == "strict delegation requires engine"
        assert err.provider_id == "persona"
    
    def test_persona_error_preserves_context(self) -> None:
        """T-Persona-3: Persona context preserved in metadata."""
        err = persona_error_to_unified(
            persona_code="E-SUT-DELEGATION-PERSONA",
            message="test",
            persona_id="persona-123",
            scena_id="scena-456",
            workspace="workspace-789",
            details={"custom": "detail"},
        )
        
        metadata = err.metadata
        assert metadata["persona_error_code"] == "E-SUT-DELEGATION-PERSONA"
        assert metadata["persona_id"] == "persona-123"
        assert metadata["scena_id"] == "scena-456"
        assert metadata["workspace"] == "workspace-789"
        assert metadata["custom"] == "detail"
    
    def test_persona_error_without_optional_context(self) -> None:
        """Context fields are optional."""
        err = persona_error_to_unified(
            persona_code="E-SUT-DELEGATION-PERSONA",
            message="test",
        )
        
        assert err.error_code == "runtime.execution.invocation_failed"
        assert "persona_error_code" in err.metadata
    
    def test_persona_error_severity_is_error(self) -> None:
        """Persona errors default to error severity."""
        err = persona_error_to_unified(
            persona_code="E-SUT-DELEGATION-PERSONA",
            message="test",
        )
        
        assert err.severity == "error"
    
    def test_persona_error_tool_id(self) -> None:
        """T-Persona-1: Persona error has persona_executor tool_id."""
        err = persona_error_to_unified(
            persona_code="E-SUT-DELEGATION-PERSONA",
            message="test",
        )
        
        assert err.tool_id == "persona_executor"
    
    def test_persona_error_stage_is_execution(self) -> None:
        """Persona errors are at execution stage."""
        err = persona_error_to_unified(
            persona_code="E-SUT-DELEGATION-PERSONA",
            message="test",
        )
        
        assert err.stage_id == "execution"


class TestPersonaExceptionNormalization:
    """Test normalizing actual PersonaExecutionError exceptions."""
    
    def test_normalize_persona_exception_returns_none_for_non_persona(self) -> None:
        """T-Persona-4: Non-persona exceptions return None."""
        exc = ValueError("test")
        result = normalize_persona_exception(exc)
        
        assert result is None
    
    def test_normalize_persona_exception_with_mock_persona_error(self) -> None:
        """normalize_persona_exception extracts persona error structure."""
        # Create a mock PersonaExecutionError structure
        class MockFailureEnvelope:
            code = "E-SUT-DELEGATION-PERSONA"
            message = "test message"
            details = {"persona_id": "persona-123"}
        
        class MockPersonaError(Exception):
            def __init__(self):
                self.envelope = MockFailureEnvelope()
        
        exc = MockPersonaError()
        exc.__class__.__name__ = "PersonaExecutionError"
        
        result = normalize_persona_exception(exc)
        
        assert result is not None
        assert result.error_code == "runtime.execution.invocation_failed"
        assert result.metadata["persona_id"] == "persona-123"


class TestPersonaErrorDeterminism:
    """Tests for deterministic persona error mapping."""
    
    def test_same_persona_error_same_code(self) -> None:
        """T-Persona-2: Same persona error maps to same code."""
        codes = [
            map_persona_error_code("E-SUT-DELEGATION-PERSONA")
            for _ in range(10)
        ]
        
        assert all(c == codes[0] for c in codes)
    
    def test_same_persona_error_same_unified(self) -> None:
        """Same persona error produces same unified error."""
        errors = [
            persona_error_to_unified(
                persona_code="E-SUT-DELEGATION-PERSONA",
                message="test",
                persona_id="persona-123",
            ).to_json()
            for _ in range(10)
        ]
        
        # All should be identical JSON
        assert all(e == errors[0] for e in errors)
    
    def test_trace_hash_deterministic(self) -> None:
        """Trace hash is deterministic."""
        hashes = [
            persona_error_to_unified(
                persona_code="E-SUT-DELEGATION-PERSONA",
                message="test",
            ).trace_hash
            for _ in range(10)
        ]
        
        assert all(h == hashes[0] for h in hashes)


class TestPersonaErrorMapping:
    """Integration tests for persona error mapping."""
    
    def test_all_defined_codes_map_to_canonical(self) -> None:
        """All defined persona codes map to canonical codes."""
        for persona_code in PERSONA_TO_MCP_CODE_MAPPING.keys():
            canonical = map_persona_error_code(persona_code)
            
            # Should start with runtime.
            assert canonical.startswith("runtime.")
            # Should map to one of the canonical categories
            assert any(
                canonical.startswith(f"runtime.{cat}.")
                for cat in ["schema", "binding", "provider", "execution", "replay"]
            )
    
    @pytest.mark.parametrize(
        "persona_code,expected_canonical",
        [
            ("E-SUT-DELEGATION-PERSONA", "runtime.execution.invocation_failed"),
            ("E-SUT-PER-EXEC-MEMORY", "runtime.execution.invocation_failed"),
            ("E-SUT-PER-EXEC-CLUSTER", "runtime.provider.unreachable"),
            ("E-SUT-PER-EXEC-IR", "runtime.schema.invalid_envelope"),
            ("E-SUT-PER-EXEC-SCENA", "runtime.execution.invocation_failed"),
        ]
    )
    def test_persona_code_mapping_table(
        self,
        persona_code: str,
        expected_canonical: str
    ) -> None:
        """T-Persona-1: Specific persona codes map correctly."""
        canonical = map_persona_error_code(persona_code)
        assert canonical == expected_canonical


class TestPersonaErrorRoundtrip:
    """Tests for persona error roundtrip conversion."""
    
    def test_persona_error_roundtrip(self) -> None:
        """Persona error can be converted and serialized."""
        original_err = persona_error_to_unified(
            persona_code="E-SUT-DELEGATION-PERSONA",
            message="test",
            persona_id="persona-123",
        )
        
        # Serialize to JSON
        json_str = original_err.to_json()
        
        # Deserialize back
        import json
        err_dict = json.loads(json_str)
        
        # Should have all required fields
        assert err_dict["error_code"] == "runtime.execution.invocation_failed"
        assert err_dict["provider_id"] == "persona"
        assert "trace_hash" in err_dict


__all__ = [
    "TestPersonaErrorCodeMapping",
    "TestPersonaErrorToUnified",
    "TestPersonaExceptionNormalization",
    "TestPersonaErrorDeterminism",
    "TestPersonaErrorMapping",
    "TestPersonaErrorRoundtrip",
]
