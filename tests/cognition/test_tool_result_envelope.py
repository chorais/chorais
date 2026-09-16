"""
Tool Result Envelope Tests
Tests for CTC-R 1.0 tool result envelope schema and validation.

Date: 2026-07-13
Status: IMPLEMENTATION
"""

import pytest
import uuid
from dataclasses import dataclass
from cognition.tooling.tool_result_envelope import (
    ToolResultEnvelope, ToolResultStatus, ToolResultMetadata,
    ToolResultErrorCatalog, ToolResultEnvelopeBuilder,
    create_success_result, create_error_result
)


@pytest.fixture
def valid_tool_call_id():
    """Valid tool call ID"""
    return str(uuid.uuid4())


@pytest.fixture
def valid_metadata():
    """Valid metadata"""
    return ToolResultMetadata(
        provider="openai",
        version="1.0",
        timestamp="2026-07-13T12:00:00Z",
        latency_ms=250
    )


class TestToolResultEnvelopeSchema:
    """Test CTC-R 1.0 envelope schema"""
    
    def test_success_envelope_valid(self, valid_tool_call_id, valid_metadata):
        """SCHEMA: Success envelope with required fields"""
        envelope = ToolResultEnvelope(
            tool_call_id=valid_tool_call_id,
            intent_name="search",
            status=ToolResultStatus.SUCCESS,
            output={"result": "test"},
            execution_time_ms=250,
            metadata=valid_metadata
        )
        assert envelope.validate_schema()
    
    def test_error_envelope_with_fields(self, valid_tool_call_id, valid_metadata):
        """SCHEMA: Error envelope requires error_code and error_message"""
        envelope = ToolResultEnvelope(
            tool_call_id=valid_tool_call_id,
            intent_name="search",
            status=ToolResultStatus.PERMANENT_ERROR,
            error_code="TOOL_NOT_FOUND",
            error_message="Tool not in registry",
            execution_time_ms=100,
            metadata=valid_metadata
        )
        assert envelope.validate_schema()
    
    def test_invalid_tool_call_id_not_uuid(self):
        """SCHEMA: tool_call_id must be UUID"""
        with pytest.raises(ValueError):
            ToolResultEnvelope(
                tool_call_id="not-a-uuid",
                intent_name="search",
                status=ToolResultStatus.SUCCESS
            )
    
    def test_invalid_status_value(self, valid_tool_call_id):
        """SCHEMA: status must be valid enum"""
        with pytest.raises(ValueError):
            ToolResultEnvelope(
                tool_call_id=valid_tool_call_id,
                intent_name="search",
                status="invalid_status"
            )
    
    def test_success_cannot_have_error_fields(self, valid_tool_call_id):
        """SCHEMA: SUCCESS status cannot have error_code/error_message"""
        with pytest.raises(ValueError):
            ToolResultEnvelope(
                tool_call_id=valid_tool_call_id,
                intent_name="search",
                status=ToolResultStatus.SUCCESS,
                error_code="TOOL_ERROR",
                error_message="Error"
            )
    
    def test_error_requires_error_fields(self, valid_tool_call_id):
        """SCHEMA: Error status requires error_code and error_message"""
        with pytest.raises(ValueError):
            ToolResultEnvelope(
                tool_call_id=valid_tool_call_id,
                intent_name="search",
                status=ToolResultStatus.PERMANENT_ERROR
            )


class TestToolResultStatus:
    """Test tool result status values"""
    
    def test_status_success(self):
        """STATUS: success enum value"""
        assert ToolResultStatus.SUCCESS.value == "success"
    
    def test_status_transient_error(self):
        """STATUS: transient_error enum value"""
        assert ToolResultStatus.TRANSIENT_ERROR.value == "transient_error"
    
    def test_status_permanent_error(self):
        """STATUS: permanent_error enum value"""
        assert ToolResultStatus.PERMANENT_ERROR.value == "permanent_error"
    
    def test_status_safety_violation(self):
        """STATUS: safety_violation enum value"""
        assert ToolResultStatus.SAFETY_VIOLATION.value == "safety_violation"


class TestToolResultMetadata:
    """Test tool result metadata"""
    
    def test_metadata_fields(self):
        """METADATA: All metadata fields present"""
        meta = ToolResultMetadata(
            provider="openai",
            version="1.0",
            timestamp="2026-07-13T12:00:00Z",
            trace_hash="abc123" * 10,
            execution_class="deterministic",
            latency_ms=250
        )
        
        assert meta.provider == "openai"
        assert meta.version == "1.0"
        assert meta.execution_class == "deterministic"
    
    def test_metadata_to_dict(self):
        """METADATA: Serialize to dict"""
        meta = ToolResultMetadata(
            provider="openai",
            version="1.0",
            latency_ms=100
        )
        
        d = meta.to_dict()
        assert d["provider"] == "openai"
        assert d["latency_ms"] == 100


class TestErrorCatalog:
    """Test error catalog and classification"""
    
    def test_transient_error_timeout(self):
        """CATALOG: TOOL_TIMEOUT is transient"""
        assert ToolResultErrorCatalog.is_transient("TOOL_TIMEOUT")
    
    def test_transient_error_rate_limit(self):
        """CATALOG: TOOL_RATE_LIMIT is transient"""
        assert ToolResultErrorCatalog.is_transient("TOOL_RATE_LIMIT")
    
    def test_permanent_error_not_found(self):
        """CATALOG: TOOL_NOT_FOUND is permanent"""
        assert ToolResultErrorCatalog.is_permanent("TOOL_NOT_FOUND")
    
    def test_safety_error_violation(self):
        """CATALOG: TOOL_SAFETY_VIOLATION is safety"""
        assert ToolResultErrorCatalog.is_safety_error("TOOL_SAFETY_VIOLATION")
    
    def test_error_description(self):
        """CATALOG: Get error description"""
        desc = ToolResultErrorCatalog.get_description("TOOL_TIMEOUT")
        assert "timed" in desc.lower()


class TestEnvelopeBuilder:
    """Test envelope builder pattern"""
    
    def test_builder_success_envelope(self):
        """BUILDER: Build success envelope"""
        tool_id = str(uuid.uuid4())
        envelope = (ToolResultEnvelopeBuilder(tool_id, "search")
            .with_status(ToolResultStatus.SUCCESS)
            .with_output({"data": "result"})
            .with_execution_time(250)
            .build())
        
        assert envelope.status == ToolResultStatus.SUCCESS
        assert envelope.output == {"data": "result"}
    
    def test_builder_error_envelope(self):
        """BUILDER: Build error envelope"""
        tool_id = str(uuid.uuid4())
        envelope = (ToolResultEnvelopeBuilder(tool_id, "search")
            .with_status(ToolResultStatus.PERMANENT_ERROR)
            .with_error("TOOL_NOT_FOUND", "Tool not found")
            .build())
        
        assert envelope.status == ToolResultStatus.PERMANENT_ERROR
        assert envelope.error_code == "TOOL_NOT_FOUND"


class TestHelperFunctions:
    """Test helper functions"""
    
    def test_create_success_result(self):
        """HELPER: create_success_result"""
        tool_id = str(uuid.uuid4())
        envelope = create_success_result(
            tool_id, "search", {"result": "data"}, 250, "openai"
        )
        
        assert envelope.status == ToolResultStatus.SUCCESS
        assert envelope.output == {"result": "data"}
    
    def test_create_error_result_transient(self):
        """HELPER: create_error_result with transient error"""
        tool_id = str(uuid.uuid4())
        envelope = create_error_result(
            tool_id, "search", "TOOL_TIMEOUT", "Timed out", 5000, "openai"
        )
        
        assert envelope.status == ToolResultStatus.TRANSIENT_ERROR
        assert envelope.is_retryable
    
    def test_create_error_result_safety(self):
        """HELPER: create_error_result with safety violation"""
        tool_id = str(uuid.uuid4())
        envelope = create_error_result(
            tool_id, "search", "TOOL_SAFETY_VIOLATION", "Unsafe", 100, "openai"
        )
        
        assert envelope.status == ToolResultStatus.SAFETY_VIOLATION
        assert envelope.should_escalate_safety


class TestEnvelopeDerivedFields:
    """Test derived fields in envelope"""
    
    def test_transient_error_retryable(self):
        """DERIVED: Transient error marked as retryable"""
        tool_id = str(uuid.uuid4())
        envelope = ToolResultEnvelope(
            tool_call_id=tool_id,
            intent_name="search",
            status=ToolResultStatus.TRANSIENT_ERROR,
            error_code="TOOL_TIMEOUT",
            error_message="Timeout"
        )
        
        assert envelope.is_retryable
    
    def test_safety_violation_escalate(self):
        """DERIVED: Safety violation marked for escalation"""
        tool_id = str(uuid.uuid4())
        envelope = ToolResultEnvelope(
            tool_call_id=tool_id,
            intent_name="search",
            status=ToolResultStatus.SAFETY_VIOLATION,
            error_code="TOOL_SAFETY_VIOLATION",
            error_message="Unsafe content"
        )
        
        assert envelope.should_escalate_safety
    
    def test_memory_extractable_all_statuses(self):
        """DERIVED: Memory extractable from all statuses"""
        tool_id = str(uuid.uuid4())
        
        for status in [ToolResultStatus.SUCCESS, ToolResultStatus.PERMANENT_ERROR]:
            if status == ToolResultStatus.SUCCESS:
                envelope = ToolResultEnvelope(
                    tool_call_id=tool_id,
                    intent_name="search",
                    status=status,
                    output="data"
                )
            else:
                envelope = ToolResultEnvelope(
                    tool_call_id=tool_id,
                    intent_name="search",
                    status=status,
                    error_code="CODE",
                    error_message="msg"
                )
            
            assert envelope.memory_extractable


class TestEnvelopeSerization:
    """Test envelope serialization"""
    
    def test_to_dict_success(self):
        """SERIALIZE: to_dict for success"""
        tool_id = str(uuid.uuid4())
        envelope = ToolResultEnvelope(
            tool_call_id=tool_id,
            intent_name="search",
            status=ToolResultStatus.SUCCESS,
            output={"result": "data"},
            execution_time_ms=250
        )
        
        d = envelope.to_dict()
        assert d["tool_call_id"] == tool_id
        assert d["status"] == "success"
        assert d["output"] == {"result": "data"}
    
    def test_to_json(self):
        """SERIALIZE: to_json"""
        tool_id = str(uuid.uuid4())
        envelope = ToolResultEnvelope(
            tool_call_id=tool_id,
            intent_name="search",
            status=ToolResultStatus.SUCCESS,
            output={"data": "test"}
        )
        
        j = envelope.to_json()
        assert isinstance(j, str)
        assert tool_id in j
        assert "search" in j


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
