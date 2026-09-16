"""
Test suite for memory_item_schema.py - MESC 1.0 schema foundation

Tests: MemoryType, SafetyLevel, MemoryVisibility, ComplianceFlag enums;
MemoryItem dataclass with validation; MemoryItemBuilder; serialization
"""

import pytest
from datetime import datetime, timedelta
from uuid import UUID
from cognition.memory.memory_item_schema import (
    MemoryType, SafetyLevel, MemoryVisibility, ComplianceFlag,
    MemoryItem, MemoryItemBuilder
)


class TestMemoryTypeEnum:
    """Test MemoryType enumeration."""
    
    def test_memory_type_values(self):
        """Test MemoryType enum values."""
        assert MemoryType.FACT.value == "fact"
        assert MemoryType.PREFERENCE.value == "preference"
        assert MemoryType.CONSTRAINT.value == "constraint"
        assert MemoryType.OBSERVATION.value == "observation"
    
    def test_memory_type_all_members(self):
        """Test all MemoryType members exist."""
        members = {m.name for m in MemoryType}
        assert "FACT" in members
        assert "PREFERENCE" in members
        assert "CONSTRAINT" in members
        assert "OBSERVATION" in members
    
    def test_memory_type_comparison(self):
        """Test MemoryType comparison."""
        assert MemoryType.FACT == MemoryType.FACT
        assert MemoryType.FACT != MemoryType.PREFERENCE


class TestSafetyLevelEnum:
    """Test SafetyLevel enumeration."""
    
    def test_safety_level_values(self):
        """Test SafetyLevel enum values."""
        assert SafetyLevel.LOW.value == "low"
        assert SafetyLevel.MEDIUM.value == "medium"
        assert SafetyLevel.HIGH.value == "high"
        assert SafetyLevel.CRITICAL.value == "critical"
    
    def test_safety_level_get_index(self):
        """Test SafetyLevel index retrieval."""
        assert SafetyLevel.LOW.get_index() == 0
        assert SafetyLevel.MEDIUM.get_index() == 1
        assert SafetyLevel.HIGH.get_index() == 2
        assert SafetyLevel.CRITICAL.get_index() == 3
    
    def test_safety_level_ordering(self):
        """Test SafetyLevel ordering by index."""
        low_idx = SafetyLevel.LOW.get_index()
        critical_idx = SafetyLevel.CRITICAL.get_index()
        assert low_idx < critical_idx


class TestMemoryVisibilityEnum:
    """Test MemoryVisibility enumeration."""
    
    def test_visibility_values(self):
        """Test MemoryVisibility enum values."""
        assert MemoryVisibility.PUBLIC.value == "public"
        assert MemoryVisibility.PERSONA_PRIVATE.value == "persona_private"
        assert MemoryVisibility.CRITICAL_ONLY.value == "critical_only"
    
    def test_visibility_all_members(self):
        """Test all MemoryVisibility members exist."""
        members = {m.name for m in MemoryVisibility}
        assert "PUBLIC" in members
        assert "PERSONA_PRIVATE" in members
        assert "CRITICAL_ONLY" in members


class TestComplianceFlagEnum:
    """Test ComplianceFlag enumeration."""
    
    def test_compliance_flag_values(self):
        """Test ComplianceFlag enum values."""
        assert ComplianceFlag.GDPR.value == "GDPR"
        assert ComplianceFlag.CCPA.value == "CCPA"
        assert ComplianceFlag.HIPAA.value == "HIPAA"
        assert ComplianceFlag.PII.value == "PII"
    
    def test_compliance_flag_all_members(self):
        """Test all ComplianceFlag members exist."""
        members = {m.name for m in ComplianceFlag}
        assert "GDPR" in members
        assert "CCPA" in members
        assert "HIPAA" in members
        assert "PII" in members


class TestMemoryItemCreation:
    """Test MemoryItem creation and validation."""
    
    def test_create_memory_item_minimal(self):
        """Test creating MemoryItem with minimal fields."""
        mem = MemoryItem(
            source_trace="trace-123",
            persona="persona-1",
            type=MemoryType.FACT,
            content="Test content",
            confidence=0.8,
            extraction_safety_level=SafetyLevel.MEDIUM,
            visibility=MemoryVisibility.PERSONA_PRIVATE
        )
        assert mem.source_trace == "trace-123"
        assert mem.persona == "persona-1"
        assert mem.type == MemoryType.FACT
        assert mem.content == "Test content"
        assert mem.confidence == 0.8
        assert mem.extraction_safety_level == SafetyLevel.MEDIUM
        assert mem.visibility == MemoryVisibility.PERSONA_PRIVATE
    
    def test_create_memory_item_with_id(self):
        """Test MemoryItem has generated UUID."""
        mem = MemoryItem(
            source_trace="trace-123",
            persona="persona-1",
            type=MemoryType.FACT,
            content="Test",
            confidence=0.9,
            extraction_safety_level=SafetyLevel.LOW,
            visibility=MemoryVisibility.PUBLIC
        )
        assert isinstance(mem.id, str)
        assert len(mem.id) > 0
    
    def test_memory_item_default_compliance_flags(self):
        """Test MemoryItem defaults compliance flags to empty list."""
        mem = MemoryItem(
            source_trace="trace",
            persona="p1",
            type=MemoryType.FACT,
            content="content",
            confidence=0.5,
            extraction_safety_level=SafetyLevel.LOW,
            visibility=MemoryVisibility.PUBLIC
        )
        assert mem.extraction_compliance_flags == []
    
    def test_memory_item_confidence_validation_too_low(self):
        """Test confidence validation rejects values < 0.0."""
        with pytest.raises(ValueError, match="confidence.*0.0"):
            MemoryItem(
                source_trace="trace",
                persona="p1",
                type=MemoryType.FACT,
                content="content",
                confidence=-0.1,
                extraction_safety_level=SafetyLevel.LOW,
                visibility=MemoryVisibility.PUBLIC
            )
    
    def test_memory_item_confidence_validation_too_high(self):
        """Test confidence validation rejects values > 1.0."""
        with pytest.raises(ValueError, match="confidence.*1.0"):
            MemoryItem(
                source_trace="trace",
                persona="p1",
                type=MemoryType.FACT,
                content="content",
                confidence=1.1,
                extraction_safety_level=SafetyLevel.LOW,
                visibility=MemoryVisibility.PUBLIC
            )
    
    def test_memory_item_content_length_validation(self):
        """Test content length validation."""
        long_content = "x" * 5001
        with pytest.raises(ValueError, match="content.*5000"):
            MemoryItem(
                source_trace="trace",
                persona="p1",
                type=MemoryType.FACT,
                content=long_content,
                confidence=0.5,
                extraction_safety_level=SafetyLevel.LOW,
                visibility=MemoryVisibility.PUBLIC
            )


class TestMemoryItemAccess:
    """Test MemoryItem access control methods."""
    
    def test_can_be_accessed_at_level_low(self):
        """Test access check at LOW safety level."""
        mem = MemoryItem(
            source_trace="trace",
            persona="p1",
            type=MemoryType.FACT,
            content="content",
            confidence=0.5,
            extraction_safety_level=SafetyLevel.LOW,
            visibility=MemoryVisibility.PUBLIC
        )
        assert mem.can_be_accessed_at_level(SafetyLevel.LOW) is True
        assert mem.can_be_accessed_at_level(SafetyLevel.MEDIUM) is True
    
    def test_can_be_accessed_at_level_high(self):
        """Test access check at HIGH safety level."""
        mem = MemoryItem(
            source_trace="trace",
            persona="p1",
            type=MemoryType.FACT,
            content="content",
            confidence=0.5,
            extraction_safety_level=SafetyLevel.HIGH,
            visibility=MemoryVisibility.CRITICAL_ONLY
        )
        assert mem.can_be_accessed_at_level(SafetyLevel.LOW) is False
        assert mem.can_be_accessed_at_level(SafetyLevel.HIGH) is True
        assert mem.can_be_accessed_at_level(SafetyLevel.CRITICAL) is True
    
    def test_get_visibility_for_level_low(self):
        """Test visibility retrieval at LOW level."""
        mem = MemoryItem(
            source_trace="trace",
            persona="p1",
            type=MemoryType.FACT,
            content="content",
            confidence=0.5,
            extraction_safety_level=SafetyLevel.LOW,
            visibility=MemoryVisibility.PUBLIC
        )
        vis = mem.get_visibility_for_level(SafetyLevel.LOW)
        assert vis == MemoryVisibility.PUBLIC
    
    def test_get_visibility_for_level_insufficient(self):
        """Test visibility returns None at insufficient level."""
        mem = MemoryItem(
            source_trace="trace",
            persona="p1",
            type=MemoryType.FACT,
            content="content",
            confidence=0.5,
            extraction_safety_level=SafetyLevel.CRITICAL,
            visibility=MemoryVisibility.CRITICAL_ONLY
        )
        vis = mem.get_visibility_for_level(SafetyLevel.LOW)
        assert vis is None


class TestMemoryItemExpiration:
    """Test MemoryItem expiration logic."""
    
    def test_is_expired_not_expired(self):
        """Test non-expired memory."""
        mem = MemoryItem(
            source_trace="trace",
            persona="p1",
            type=MemoryType.FACT,
            content="content",
            confidence=0.5,
            extraction_safety_level=SafetyLevel.LOW,
            visibility=MemoryVisibility.PUBLIC,
            ttl_seconds=3600
        )
        # Timestamp is "now", so not expired
        assert mem.is_expired() is False
    
    def test_is_expired_expired(self):
        """Test expired memory."""
        past_time = datetime.utcnow() - timedelta(hours=2)
        mem = MemoryItem(
            source_trace="trace",
            persona="p1",
            type=MemoryType.FACT,
            content="content",
            confidence=0.5,
            extraction_safety_level=SafetyLevel.LOW,
            visibility=MemoryVisibility.PUBLIC,
            ttl_seconds=3600
        )
        # Override timestamp
        mem.timestamp = past_time.isoformat()
        assert mem.is_expired() is True


class TestMemoryItemCompliance:
    """Test MemoryItem compliance flag methods."""
    
    def test_has_compliance_flag_true(self):
        """Test has_compliance_flag returns True when flag present."""
        mem = MemoryItem(
            source_trace="trace",
            persona="p1",
            type=MemoryType.FACT,
            content="content",
            confidence=0.5,
            extraction_safety_level=SafetyLevel.LOW,
            visibility=MemoryVisibility.PUBLIC,
            extraction_compliance_flags=[ComplianceFlag.GDPR, ComplianceFlag.PII]
        )
        assert mem.has_compliance_flag(ComplianceFlag.GDPR) is True
        assert mem.has_compliance_flag(ComplianceFlag.PII) is True
    
    def test_has_compliance_flag_false(self):
        """Test has_compliance_flag returns False when flag not present."""
        mem = MemoryItem(
            source_trace="trace",
            persona="p1",
            type=MemoryType.FACT,
            content="content",
            confidence=0.5,
            extraction_safety_level=SafetyLevel.LOW,
            visibility=MemoryVisibility.PUBLIC,
            extraction_compliance_flags=[ComplianceFlag.GDPR]
        )
        assert mem.has_compliance_flag(ComplianceFlag.HIPAA) is False


class TestMemoryItemBuilder:
    """Test MemoryItemBuilder fluent interface."""
    
    def test_builder_minimal_build(self):
        """Test building MemoryItem with minimal fields."""
        mem = (MemoryItemBuilder()
               .with_source_trace("trace-1")
               .with_persona("p1")
               .with_type(MemoryType.FACT)
               .with_content("content")
               .with_confidence(0.7)
               .with_extraction_safety("medium")
               .with_visibility(MemoryVisibility.PERSONA_PRIVATE)
               .build())
        
        assert mem.source_trace == "trace-1"
        assert mem.persona == "p1"
        assert mem.type == MemoryType.FACT
        assert mem.confidence == 0.7
    
    def test_builder_full_build(self):
        """Test building MemoryItem with all fields."""
        mem = (MemoryItemBuilder()
               .with_source_trace("trace-1")
               .with_persona("p1")
               .with_type(MemoryType.CONSTRAINT)
               .with_content("content")
               .with_confidence(0.9)
               .with_extraction_safety(SafetyLevel.HIGH)
               .with_visibility(MemoryVisibility.CRITICAL_ONLY)
               .with_ttl(7200)
               .with_session_id("session-1")
               .with_conversation_turn(42)
               .with_compliance_flags([ComplianceFlag.GDPR, ComplianceFlag.CCPA])
               .build())
        
        assert mem.source_trace == "trace-1"
        assert mem.ttl_seconds == 7200
        assert mem.session_id == "session-1"
        assert mem.conversation_turn == 42
        assert ComplianceFlag.GDPR in mem.extraction_compliance_flags
    
    def test_builder_chaining(self):
        """Test builder method chaining."""
        builder = MemoryItemBuilder()
        result = builder.with_source_trace("trace")
        assert isinstance(result, MemoryItemBuilder)
    
    def test_builder_missing_required_field(self):
        """Test builder raises on missing required fields."""
        builder = MemoryItemBuilder().with_source_trace("trace")
        with pytest.raises((ValueError, AttributeError)):
            builder.build()


class TestMemoryItemSerialization:
    """Test MemoryItem serialization."""
    
    def test_to_dict(self):
        """Test to_dict serialization."""
        mem = MemoryItem(
            source_trace="trace-1",
            persona="p1",
            type=MemoryType.FACT,
            content="test content",
            confidence=0.8,
            extraction_safety_level=SafetyLevel.MEDIUM,
            visibility=MemoryVisibility.PERSONA_PRIVATE
        )
        data = mem.to_dict()
        assert isinstance(data, dict)
        assert data["source_trace"] == "trace-1"
        assert data["persona"] == "p1"
        assert data["type"] == "fact"
        assert data["extraction_safety_level"] == "medium"
        assert data["visibility"] == "persona_private"
    
    def test_to_json(self):
        """Test to_json serialization."""
        mem = MemoryItem(
            source_trace="trace-1",
            persona="p1",
            type=MemoryType.FACT,
            content="test content",
            confidence=0.8,
            extraction_safety_level=SafetyLevel.MEDIUM,
            visibility=MemoryVisibility.PERSONA_PRIVATE
        )
        json_str = mem.to_json()
        assert isinstance(json_str, str)
        assert "trace-1" in json_str
        assert "p1" in json_str
        assert "test content" in json_str


@pytest.mark.slow
class TestMemoryItemComprehensive:
    """Comprehensive integration tests for MemoryItem."""
    
    def test_memory_item_workflow(self):
        """Test complete memory item workflow."""
        # Create
        mem = MemoryItem(
            source_trace="trace-123",
            persona="agent-1",
            type=MemoryType.PREFERENCE,
            content="User prefers concise responses",
            confidence=0.95,
            extraction_safety_level=SafetyLevel.MEDIUM,
            visibility=MemoryVisibility.PERSONA_PRIVATE,
            extraction_compliance_flags=[ComplianceFlag.GDPR],
            session_id="session-456",
            conversation_turn=10
        )
        
        # Access check
        assert mem.can_be_accessed_at_level(SafetyLevel.MEDIUM)
        
        # Visibility
        assert mem.get_visibility_for_level(SafetyLevel.MEDIUM) == MemoryVisibility.PERSONA_PRIVATE
        
        # Compliance
        assert mem.has_compliance_flag(ComplianceFlag.GDPR)
        
        # Serialization
        data = mem.to_dict()
        assert data["session_id"] == "session-456"
        assert data["conversation_turn"] == 10
