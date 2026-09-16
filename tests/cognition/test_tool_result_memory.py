"""
Tool Result Memory Tests
Tests for memory extraction from tool results.

Date: 2026-07-13
Status: IMPLEMENTATION
"""

import pytest
import uuid
from cognition.tooling.tool_result_envelope import (
    ToolResultEnvelope, ToolResultStatus, ToolResultMetadata
)
from cognition.tooling.tool_result_memory import (
    MemoryItem, ToolResultMemoryExtractor, ToolResultMemoryValidator,
    ToolResultMemoryContext
)


@pytest.fixture
def success_envelope_with_output():
    """Success envelope with output"""
    return ToolResultEnvelope(
        tool_call_id=str(uuid.uuid4()),
        intent_name="search",
        status=ToolResultStatus.SUCCESS,
        output={"result": "important data"},
        execution_time_ms=250,
        metadata=ToolResultMetadata(
            provider="openai",
            timestamp="2026-07-13T12:00:00Z"
        )
    )


@pytest.fixture
def error_envelope():
    """Error envelope (no memory extraction)"""
    return ToolResultEnvelope(
        tool_call_id=str(uuid.uuid4()),
        intent_name="search",
        status=ToolResultStatus.PERMANENT_ERROR,
        error_code="TOOL_ERROR",
        error_message="Error occurred"
    )


@pytest.fixture
def persona_id():
    """Test persona ID"""
    return str(uuid.uuid4())


class TestMemoryItemSchema:
    """Test memory item schema"""
    
    def test_memory_item_required_fields(self, persona_id):
        """SCHEMA: Required fields present"""
        item = MemoryItem(
            id=str(uuid.uuid4()),
            source_trace=str(uuid.uuid4()),
            persona=persona_id,
            timestamp="2026-07-13T12:00:00Z",
            type="fact",
            content="Test memory",
            confidence=0.85,
            visibility="public",
            extraction_safety_level="Low"
        )
        
        assert item.id
        assert item.persona == persona_id
    
    def test_memory_item_optional_fields(self, persona_id):
        """SCHEMA: Optional fields handled"""
        item = MemoryItem(
            id=str(uuid.uuid4()),
            source_trace=str(uuid.uuid4()),
            persona=persona_id,
            timestamp="2026-07-13T12:00:00Z",
            type="fact",
            content="Test",
            confidence=0.85,
            visibility="public",
            extraction_safety_level="Low",
            ttl_seconds=3600
        )
        
        assert item.ttl_seconds == 3600


class TestMemoryExtraction:
    """Test memory extraction from results"""
    
    def test_can_extract_success(self, success_envelope_with_output):
        """EXTRACT: Success envelope allows extraction"""
        assert ToolResultMemoryExtractor.can_extract_memory(success_envelope_with_output)
    
    def test_cannot_extract_error(self, error_envelope):
        """EXTRACT: Error envelope no extraction"""
        assert not ToolResultMemoryExtractor.can_extract_memory(error_envelope)
    
    def test_extract_memory_items(
        self, success_envelope_with_output, persona_id
    ):
        """EXTRACT: Extract memory from success"""
        memories = ToolResultMemoryExtractor.extract_memory(
            success_envelope_with_output,
            persona_id,
            "Low"
        )
        
        assert len(memories) >= 1
        assert all(m.persona == persona_id for m in memories)
    
    def test_extract_memory_type(self, success_envelope_with_output, persona_id):
        """EXTRACT: Memory has valid type"""
        memories = ToolResultMemoryExtractor.extract_memory(
            success_envelope_with_output,
            persona_id,
            "Low"
        )
        
        for m in memories:
            assert m.type in ToolResultMemoryExtractor.ALLOWED_TYPES
    
    def test_extract_memory_confidence(
        self, success_envelope_with_output, persona_id
    ):
        """EXTRACT: Memory has valid confidence"""
        memories = ToolResultMemoryExtractor.extract_memory(
            success_envelope_with_output,
            persona_id,
            "Low"
        )
        
        for m in memories:
            assert 0.0 <= m.confidence <= 1.0
    
    def test_extract_memory_visibility_low(
        self, success_envelope_with_output, persona_id
    ):
        """EXTRACT: Low safety → public visibility"""
        memories = ToolResultMemoryExtractor.extract_memory(
            success_envelope_with_output,
            persona_id,
            "Low"
        )
        
        for m in memories:
            assert m.visibility == "public"
    
    def test_extract_memory_visibility_high(
        self, success_envelope_with_output, persona_id
    ):
        """EXTRACT: High safety → persona_private visibility"""
        memories = ToolResultMemoryExtractor.extract_memory(
            success_envelope_with_output,
            persona_id,
            "High"
        )
        
        for m in memories:
            assert m.visibility == "persona_private"
    
    def test_extract_memory_visibility_critical(
        self, success_envelope_with_output, persona_id
    ):
        """EXTRACT: Critical safety → critical_only visibility"""
        memories = ToolResultMemoryExtractor.extract_memory(
            success_envelope_with_output,
            persona_id,
            "Critical"
        )
        
        for m in memories:
            assert m.visibility == "critical_only"
    
    def test_extract_memory_confidence_threshold(
        self, success_envelope_with_output, persona_id
    ):
        """EXTRACT: Respect confidence threshold"""
        memories = ToolResultMemoryExtractor.extract_memory(
            success_envelope_with_output,
            persona_id,
            "Low",
            confidence_threshold=0.95
        )
        
        # May extract fewer items due to threshold
        for m in memories:
            assert m.confidence >= 0.95


class TestMemoryValidation:
    """Test memory validation"""
    
    def test_validate_valid_memory(self, persona_id):
        """VALIDATE: Valid memory item"""
        item = MemoryItem(
            id=str(uuid.uuid4()),
            source_trace=str(uuid.uuid4()),
            persona=persona_id,
            timestamp="2026-07-13T12:00:00Z",
            type="fact",
            content="Valid memory",
            confidence=0.85,
            visibility="public",
            extraction_safety_level="Low"
        )
        
        valid, error = ToolResultMemoryValidator.validate_memory_item(item)
        assert valid
    
    def test_validate_invalid_uuid(self, persona_id):
        """VALIDATE: Invalid memory ID"""
        item = MemoryItem(
            id="not-a-uuid",
            source_trace=str(uuid.uuid4()),
            persona=persona_id,
            timestamp="2026-07-13T12:00:00Z",
            type="fact",
            content="Test",
            confidence=0.85,
            visibility="public",
            extraction_safety_level="Low"
        )
        
        valid, error = ToolResultMemoryValidator.validate_memory_item(item)
        assert not valid
    
    def test_validate_invalid_type(self, persona_id):
        """VALIDATE: Invalid memory type"""
        item = MemoryItem(
            id=str(uuid.uuid4()),
            source_trace=str(uuid.uuid4()),
            persona=persona_id,
            timestamp="2026-07-13T12:00:00Z",
            type="invalid_type",
            content="Test",
            confidence=0.85,
            visibility="public",
            extraction_safety_level="Low"
        )
        
        valid, error = ToolResultMemoryValidator.validate_memory_item(item)
        assert not valid
    
    def test_validate_invalid_confidence(self, persona_id):
        """VALIDATE: Invalid confidence range"""
        item = MemoryItem(
            id=str(uuid.uuid4()),
            source_trace=str(uuid.uuid4()),
            persona=persona_id,
            timestamp="2026-07-13T12:00:00Z",
            type="fact",
            content="Test",
            confidence=1.5,  # > 1.0
            visibility="public",
            extraction_safety_level="Low"
        )
        
        valid, error = ToolResultMemoryValidator.validate_memory_item(item)
        assert not valid
    
    def test_validate_invalid_visibility(self, persona_id):
        """VALIDATE: Invalid visibility"""
        item = MemoryItem(
            id=str(uuid.uuid4()),
            source_trace=str(uuid.uuid4()),
            persona=persona_id,
            timestamp="2026-07-13T12:00:00Z",
            type="fact",
            content="Test",
            confidence=0.85,
            visibility="invalid",
            extraction_safety_level="Low"
        )
        
        valid, error = ToolResultMemoryValidator.validate_memory_item(item)
        assert not valid
    
    def test_validate_empty_content(self, persona_id):
        """VALIDATE: Empty content invalid"""
        item = MemoryItem(
            id=str(uuid.uuid4()),
            source_trace=str(uuid.uuid4()),
            persona=persona_id,
            timestamp="2026-07-13T12:00:00Z",
            type="fact",
            content="",
            confidence=0.85,
            visibility="public",
            extraction_safety_level="Low"
        )
        
        valid, error = ToolResultMemoryValidator.validate_memory_item(item)
        assert not valid


class TestMemoryExtractionLimit:
    """Test memory extraction limits"""
    
    def test_extraction_within_limit(self, persona_id):
        """LIMIT: Extraction within limit"""
        memories = [
            MemoryItem(
                id=str(uuid.uuid4()),
                source_trace=str(uuid.uuid4()),
                persona=persona_id,
                timestamp="2026-07-13T12:00:00Z",
                type="fact",
                content=f"Memory {i}",
                confidence=0.85,
                visibility="public",
                extraction_safety_level="Low"
            ) for i in range(10)
        ]
        
        valid, error = ToolResultMemoryValidator.validate_extraction_limit(
            memories, persona_id, max_items=50
        )
        assert valid
    
    def test_extraction_exceeds_limit(self, persona_id):
        """LIMIT: Extraction exceeds limit"""
        memories = [
            MemoryItem(
                id=str(uuid.uuid4()),
                source_trace=str(uuid.uuid4()),
                persona=persona_id,
                timestamp="2026-07-13T12:00:00Z",
                type="fact",
                content=f"Memory {i}",
                confidence=0.85,
                visibility="public",
                extraction_safety_level="Low"
            ) for i in range(60)
        ]
        
        valid, error = ToolResultMemoryValidator.validate_extraction_limit(
            memories, persona_id, max_items=50
        )
        assert not valid


class TestMemoryContext:
    """Test memory extraction context"""
    
    def test_extract_and_validate_success(
        self, success_envelope_with_output, persona_id
    ):
        """CONTEXT: Extract and validate success"""
        ctx = ToolResultMemoryContext(
            success_envelope_with_output,
            persona_id,
            "Low"
        )
        
        memories, valid, error = ctx.extract_and_validate()
        
        assert valid
        assert error is None
        assert len(memories) >= 1
    
    def test_extract_and_validate_error_envelope(
        self, error_envelope, persona_id
    ):
        """CONTEXT: Extract and validate error (no extraction)"""
        ctx = ToolResultMemoryContext(
            error_envelope,
            persona_id,
            "Low"
        )
        
        memories, valid, error = ctx.extract_and_validate()
        
        # Error envelopes don't have extractable memory
        assert len(memories) == 0


class TestMemoryVisibilityAccess:
    """Test visibility-based memory access"""
    
    def test_public_memory_accessible_all_levels(self, persona_id):
        """ACCESS: Public memory accessible at all levels"""
        ctx = ToolResultMemoryContext(
            ToolResultEnvelope(
                tool_call_id=str(uuid.uuid4()),
                intent_name="test",
                status=ToolResultStatus.SUCCESS,
                output="data"
            ),
            persona_id,
            "Low",
            query_safety_level="Low"
        )
        
        item = MemoryItem(
            id=str(uuid.uuid4()),
            source_trace=str(uuid.uuid4()),
            persona=persona_id,
            timestamp="2026-07-13T12:00:00Z",
            type="fact",
            content="Public",
            confidence=0.85,
            visibility="public",
            extraction_safety_level="Low"
        )
        
        assert ctx._check_visibility_access(item)
    
    def test_critical_memory_limited_access(self, persona_id):
        """ACCESS: Critical memory limited to Critical queries"""
        ctx_high = ToolResultMemoryContext(
            ToolResultEnvelope(
                tool_call_id=str(uuid.uuid4()),
                intent_name="test",
                status=ToolResultStatus.SUCCESS,
                output="data"
            ),
            persona_id,
            "Critical",
            query_safety_level="High"
        )
        
        item = MemoryItem(
            id=str(uuid.uuid4()),
            source_trace=str(uuid.uuid4()),
            persona=persona_id,
            timestamp="2026-07-13T12:00:00Z",
            type="fact",
            content="Critical",
            confidence=0.85,
            visibility="critical_only",
            extraction_safety_level="Critical"
        )
        
        # High level can't access critical
        assert not ctx_high._check_visibility_access(item)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
