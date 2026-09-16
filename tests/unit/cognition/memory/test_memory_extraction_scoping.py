"""
Test suite for memory_extraction_scoping.py - MESC 1.0 extraction rules

Tests: PersonaMemoryConfig, ExtractionSafetyScoping, MemoryExtractionScoper,
SafetyEscalationRetroactivityGuard, MemoryExtractionScopingValidator
"""

import pytest
from cognition.memory.memory_item_schema import (
    MemoryType, SafetyLevel, MemoryVisibility, ComplianceFlag, MemoryItem
)
from cognition.memory.memory_extraction_scoping import (
    PersonaMemoryConfig, ExtractionSafetyScoping, MemoryExtractionScoper,
    SafetyEscalationRetroactivityGuard, MemoryExtractionScopingValidator
)


class TestPersonaMemoryConfig:
    """Test PersonaMemoryConfig."""
    
    def test_default_config(self):
        """Test default PersonaMemoryConfig."""
        config = PersonaMemoryConfig()
        assert config.max_items == 1000
        assert config.retention_days == 365
        assert config.read_permission == "self"
        assert config.max_content_length == 5000
    
    def test_custom_config(self):
        """Test custom PersonaMemoryConfig."""
        config = PersonaMemoryConfig(
            max_items=500,
            allowed_types=[MemoryType.FACT],
            retention_days=180,
            read_permission="peers"
        )
        assert config.max_items == 500
        assert config.retention_days == 180
        assert config.read_permission == "peers"
    
    def test_is_type_allowed_true(self):
        """Test is_type_allowed returns True for allowed type."""
        config = PersonaMemoryConfig(allowed_types=[MemoryType.FACT, MemoryType.PREFERENCE])
        assert config.is_type_allowed(MemoryType.FACT) is True
        assert config.is_type_allowed(MemoryType.PREFERENCE) is True
    
    def test_is_type_allowed_false(self):
        """Test is_type_allowed returns False for disallowed type."""
        config = PersonaMemoryConfig(allowed_types=[MemoryType.FACT])
        assert config.is_type_allowed(MemoryType.PREFERENCE) is False


class TestExtractionSafetyScoping:
    """Test ExtractionSafetyScoping rules."""
    
    def test_get_allowed_visibilities_low(self):
        """Test allowed visibilities for LOW safety level."""
        allowed = ExtractionSafetyScoping.get_allowed_visibilities(SafetyLevel.LOW)
        assert MemoryVisibility.PUBLIC in allowed
        assert len(allowed) == 1
    
    def test_get_allowed_visibilities_medium(self):
        """Test allowed visibilities for MEDIUM safety level."""
        allowed = ExtractionSafetyScoping.get_allowed_visibilities(SafetyLevel.MEDIUM)
        assert MemoryVisibility.PUBLIC in allowed
        assert MemoryVisibility.PERSONA_PRIVATE in allowed
        assert len(allowed) == 2
    
    def test_get_allowed_visibilities_high(self):
        """Test allowed visibilities for HIGH safety level."""
        allowed = ExtractionSafetyScoping.get_allowed_visibilities(SafetyLevel.HIGH)
        assert MemoryVisibility.PUBLIC in allowed
        assert MemoryVisibility.PERSONA_PRIVATE in allowed
        assert MemoryVisibility.CRITICAL_ONLY in allowed
        assert len(allowed) == 3
    
    def test_get_allowed_visibilities_critical(self):
        """Test allowed visibilities for CRITICAL safety level."""
        allowed = ExtractionSafetyScoping.get_allowed_visibilities(SafetyLevel.CRITICAL)
        assert len(allowed) == 3
    
    def test_is_visibility_allowed_valid(self):
        """Test is_visibility_allowed for valid combinations."""
        assert ExtractionSafetyScoping.is_visibility_allowed(
            SafetyLevel.LOW, MemoryVisibility.PUBLIC
        ) is True
        assert ExtractionSafetyScoping.is_visibility_allowed(
            SafetyLevel.MEDIUM, MemoryVisibility.PERSONA_PRIVATE
        ) is True
    
    def test_is_visibility_allowed_invalid(self):
        """Test is_visibility_allowed for invalid combinations."""
        assert ExtractionSafetyScoping.is_visibility_allowed(
            SafetyLevel.LOW, MemoryVisibility.CRITICAL_ONLY
        ) is False
        assert ExtractionSafetyScoping.is_visibility_allowed(
            SafetyLevel.MEDIUM, MemoryVisibility.CRITICAL_ONLY
        ) is False
    
    def test_determine_visibility_for_level_low(self):
        """Test determine_visibility_for_level at LOW."""
        vis = ExtractionSafetyScoping.determine_visibility_for_level(SafetyLevel.LOW)
        assert vis == MemoryVisibility.PUBLIC
    
    def test_determine_visibility_for_level_medium(self):
        """Test determine_visibility_for_level at MEDIUM."""
        vis = ExtractionSafetyScoping.determine_visibility_for_level(SafetyLevel.MEDIUM)
        assert vis == MemoryVisibility.PERSONA_PRIVATE
    
    def test_determine_visibility_for_level_critical(self):
        """Test determine_visibility_for_level at CRITICAL."""
        vis = ExtractionSafetyScoping.determine_visibility_for_level(SafetyLevel.CRITICAL)
        assert vis == MemoryVisibility.CRITICAL_ONLY


class TestMemoryExtractionScoper:
    """Test MemoryExtractionScoper."""
    
    def test_create_scoper(self):
        """Test creating MemoryExtractionScoper."""
        config = PersonaMemoryConfig(max_items=100)
        scoper = MemoryExtractionScoper("persona-1", config)
        assert scoper.persona_id == "persona-1"
        assert scoper.persona_config.max_items == 100
    
    def test_can_extract_memory_valid(self):
        """Test can_extract_memory returns True for valid extraction."""
        scoper = MemoryExtractionScoper("persona-1")
        can_extract, error = scoper.can_extract_memory(
            MemoryType.FACT,
            SafetyLevel.MEDIUM,
            [ComplianceFlag.GDPR]
        )
        assert can_extract is True
        assert error is None
    
    def test_can_extract_memory_limit_reached(self):
        """Test can_extract_memory returns False when limit reached."""
        config = PersonaMemoryConfig(max_items=1)
        scoper = MemoryExtractionScoper("persona-1", config)
        
        # Extract one item
        scoper.extract_memory(
            MemoryType.FACT, "content1", 0.5,
            SafetyLevel.LOW, []
        )
        
        # Try to extract second
        can_extract, error = scoper.can_extract_memory(
            MemoryType.FACT,
            SafetyLevel.LOW,
            []
        )
        assert can_extract is False
        assert "limit" in error.lower()
    
    def test_can_extract_memory_type_not_allowed(self):
        """Test can_extract_memory returns False for disallowed type."""
        config = PersonaMemoryConfig(allowed_types=[MemoryType.FACT])
        scoper = MemoryExtractionScoper("persona-1", config)
        
        can_extract, error = scoper.can_extract_memory(
            MemoryType.PREFERENCE,
            SafetyLevel.LOW,
            []
        )
        assert can_extract is False
        assert "not allowed" in error.lower()
    
    def test_extract_memory_success(self):
        """Test successful memory extraction."""
        scoper = MemoryExtractionScoper("persona-1")
        mem, error = scoper.extract_memory(
            MemoryType.FACT,
            "test content",
            0.8,
            SafetyLevel.MEDIUM,
            [ComplianceFlag.GDPR],
            source_trace="trace-1",
            session_id="session-1",
            conversation_turn=5
        )
        
        assert mem is not None
        assert error is None
        assert mem.type == MemoryType.FACT
        assert mem.content == "test content"
        assert mem.session_id == "session-1"
    
    def test_extract_memory_visibility_determined(self):
        """Test memory extraction determines visibility from safety level."""
        scoper = MemoryExtractionScoper("persona-1")
        
        # Medium safety level → PERSONA_PRIVATE visibility
        mem, _ = scoper.extract_memory(
            MemoryType.FACT, "content", 0.5,
            SafetyLevel.MEDIUM, []
        )
        assert mem.visibility == MemoryVisibility.PERSONA_PRIVATE
        
        # Low safety level → PUBLIC visibility
        mem2, _ = scoper.extract_memory(
            MemoryType.FACT, "content2", 0.5,
            SafetyLevel.LOW, []
        )
        assert mem2.visibility == MemoryVisibility.PUBLIC
    
    def test_get_extraction_count(self):
        """Test get_extraction_count."""
        scoper = MemoryExtractionScoper("persona-1")
        assert scoper.get_extraction_count() == 0
        
        scoper.extract_memory(MemoryType.FACT, "c1", 0.5, SafetyLevel.LOW, [])
        assert scoper.get_extraction_count() == 1
        
        scoper.extract_memory(MemoryType.FACT, "c2", 0.5, SafetyLevel.LOW, [])
        assert scoper.get_extraction_count() == 2
    
    def test_get_extracted_items(self):
        """Test get_extracted_items returns copy."""
        scoper = MemoryExtractionScoper("persona-1")
        scoper.extract_memory(MemoryType.FACT, "content", 0.5, SafetyLevel.LOW, [])
        
        items = scoper.get_extracted_items()
        assert len(items) == 1
        
        # Modify returned list shouldn't affect scoper
        items.clear()
        assert scoper.get_extraction_count() == 1


class TestSafetyEscalationRetroactivityGuard:
    """Test SafetyEscalationRetroactivityGuard."""
    
    def test_is_field_immutable_extraction_safety_level(self):
        """Test extraction_safety_level is immutable."""
        guard = SafetyEscalationRetroactivityGuard()
        assert guard.is_field_immutable("extraction_safety_level") is True
    
    def test_is_field_immutable_visibility(self):
        """Test visibility is immutable."""
        guard = SafetyEscalationRetroactivityGuard()
        assert guard.is_field_immutable("visibility") is True
    
    def test_is_field_immutable_other(self):
        """Test other fields are not immutable."""
        guard = SafetyEscalationRetroactivityGuard()
        assert guard.is_field_immutable("content") is False
    
    def test_record_extraction(self):
        """Test recording extraction."""
        guard = SafetyEscalationRetroactivityGuard()
        guard.record_extraction(
            "mem-1",
            SafetyLevel.MEDIUM,
            MemoryVisibility.PERSONA_PRIVATE,
            "2025-01-01T00:00:00"
        )
        
        assert len(guard.extraction_records) == 1
        assert guard.extraction_records[0]["memory_id"] == "mem-1"
    
    def test_validate_no_modification_unchanged(self):
        """Test validate_no_modification passes when unchanged."""
        guard = SafetyEscalationRetroactivityGuard()
        guard.record_extraction(
            "mem-1",
            SafetyLevel.MEDIUM,
            MemoryVisibility.PERSONA_PRIVATE,
            "2025-01-01T00:00:00"
        )
        
        is_valid, error = guard.validate_no_modification(
            "mem-1",
            SafetyLevel.MEDIUM,
            MemoryVisibility.PERSONA_PRIVATE
        )
        assert is_valid is True
        assert error is None
    
    def test_validate_no_modification_safety_level_changed(self):
        """Test validate_no_modification fails when safety level changed."""
        guard = SafetyEscalationRetroactivityGuard()
        guard.record_extraction(
            "mem-1",
            SafetyLevel.LOW,
            MemoryVisibility.PUBLIC,
            "2025-01-01T00:00:00"
        )
        
        is_valid, error = guard.validate_no_modification(
            "mem-1",
            SafetyLevel.MEDIUM,  # Changed!
            MemoryVisibility.PUBLIC
        )
        assert is_valid is False
        assert "extraction_safety_level modified" in error
    
    def test_validate_no_modification_visibility_changed(self):
        """Test validate_no_modification fails when visibility changed."""
        guard = SafetyEscalationRetroactivityGuard()
        guard.record_extraction(
            "mem-1",
            SafetyLevel.MEDIUM,
            MemoryVisibility.PERSONA_PRIVATE,
            "2025-01-01T00:00:00"
        )
        
        is_valid, error = guard.validate_no_modification(
            "mem-1",
            SafetyLevel.MEDIUM,
            MemoryVisibility.CRITICAL_ONLY  # Changed!
        )
        assert is_valid is False
        assert "visibility modified" in error


class TestMemoryExtractionScopingValidator:
    """Test MemoryExtractionScopingValidator."""
    
    def test_validate_scoping_valid(self):
        """Test validate_scoping passes for valid memory."""
        mem = MemoryItem(
            source_trace="trace",
            persona="p1",
            type=MemoryType.FACT,
            content="content",
            confidence=0.5,
            extraction_safety_level=SafetyLevel.LOW,
            visibility=MemoryVisibility.PUBLIC
        )
        config = PersonaMemoryConfig()
        validator = MemoryExtractionScopingValidator()
        
        is_valid, error = validator.validate_scoping(mem, config)
        assert is_valid is True
        assert error is None
    
    def test_validate_scoping_type_not_allowed(self):
        """Test validate_scoping fails for disallowed type."""
        mem = MemoryItem(
            source_trace="trace",
            persona="p1",
            type=MemoryType.PREFERENCE,
            content="content",
            confidence=0.5,
            extraction_safety_level=SafetyLevel.LOW,
            visibility=MemoryVisibility.PUBLIC
        )
        config = PersonaMemoryConfig(allowed_types=[MemoryType.FACT])
        validator = MemoryExtractionScopingValidator()
        
        is_valid, error = validator.validate_scoping(mem, config)
        assert is_valid is False
    
    def test_validate_scoping_visibility_not_allowed(self):
        """Test validate_scoping fails for invalid visibility/safety combo."""
        mem = MemoryItem(
            source_trace="trace",
            persona="p1",
            type=MemoryType.FACT,
            content="content",
            confidence=0.5,
            extraction_safety_level=SafetyLevel.LOW,
            visibility=MemoryVisibility.CRITICAL_ONLY  # Invalid for LOW!
        )
        config = PersonaMemoryConfig()
        validator = MemoryExtractionScopingValidator()
        
        is_valid, error = validator.validate_scoping(mem, config)
        assert is_valid is False
    
    def test_validate_scoping_content_too_long(self):
        """Test validate_scoping fails for too-long content."""
        with pytest.raises(ValueError):
            mem = MemoryItem(
                source_trace="trace",
                persona="p1",
                type=MemoryType.FACT,
                content="x" * 5001,
                confidence=0.5,
                extraction_safety_level=SafetyLevel.LOW,
                visibility=MemoryVisibility.PUBLIC
            )
    
    def test_validate_safety_level_consistency_valid(self):
        """Test validate_safety_level_consistency for valid combo."""
        validator = MemoryExtractionScopingValidator()
        is_valid, error = validator.validate_safety_level_consistency(
            SafetyLevel.MEDIUM,
            MemoryVisibility.PERSONA_PRIVATE
        )
        assert is_valid is True
    
    def test_validate_safety_level_consistency_invalid(self):
        """Test validate_safety_level_consistency for invalid combo."""
        validator = MemoryExtractionScopingValidator()
        is_valid, error = validator.validate_safety_level_consistency(
            SafetyLevel.LOW,
            MemoryVisibility.CRITICAL_ONLY
        )
        assert is_valid is False


@pytest.mark.slow
class TestMemoryExtractionScopingIntegration:
    """Integration tests for memory extraction scoping."""
    
    def test_extraction_workflow_with_safety_escalation(self):
        """Test extraction followed by retroactivity guard."""
        scoper = MemoryExtractionScoper("persona-1")
        guard = SafetyEscalationRetroactivityGuard()
        
        # Extract memory at MEDIUM level
        mem, _ = scoper.extract_memory(
            MemoryType.FACT, "sensitive content", 0.9,
            SafetyLevel.MEDIUM, [ComplianceFlag.GDPR]
        )
        
        # Record extraction with guard
        guard.record_extraction(
            mem.id,
            mem.extraction_safety_level,
            mem.visibility,
            mem.timestamp
        )
        
        # Validate retroactivity (should pass)
        is_valid, error = guard.validate_no_modification(
            mem.id,
            mem.extraction_safety_level,
            mem.visibility
        )
        assert is_valid is True
        
        # Try to modify (should fail)
        is_valid, error = guard.validate_no_modification(
            mem.id,
            SafetyLevel.CRITICAL,  # Escalation attempt!
            mem.visibility
        )
        assert is_valid is False
