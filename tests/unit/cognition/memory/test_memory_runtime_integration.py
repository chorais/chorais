"""
Test suite for memory_runtime_integration.py - MESC 1.0 runtime integration

Tests: MemoryGateExecutor, ExecutionEnvelopeExtension, MemoryRuntimeValidator
"""

import pytest
from cognition.memory.memory_item_schema import (
    MemoryType, SafetyLevel, MemoryVisibility, ComplianceFlag, MemoryItem
)
from cognition.memory.memory_extraction_scoping import PersonaMemoryConfig
from cognition.memory.memory_runtime_integration import (
    MemoryExtractionLogEntry, MemoryVisibilityLogEntry, ComplianceTagLogEntry,
    MemoryGateExecutor, ExecutionEnvelopeExtension, MemoryRuntimeValidator
)


class TestMemoryExtractionLogEntry:
    """Test MemoryExtractionLogEntry."""
    
    def test_create_log_entry(self):
        """Test creating MemoryExtractionLogEntry."""
        entry = MemoryExtractionLogEntry(
            memory_id="mem-1",
            persona_id="p1",
            extraction_safety_level=SafetyLevel.MEDIUM,
            visibility="persona_private",
            compliance_flags=["gdpr"],
            source_trace="trace-1",
            timestamp="2025-01-01T00:00:00",
            success=True
        )
        assert entry.memory_id == "mem-1"
        assert entry.persona_id == "p1"
        assert entry.success is True
    
    def test_create_log_entry_failed(self):
        """Test creating failed log entry."""
        entry = MemoryExtractionLogEntry(
            memory_id="",
            persona_id="p1",
            extraction_safety_level=SafetyLevel.LOW,
            visibility="",
            compliance_flags=[],
            source_trace="",
            timestamp="",
            success=False,
            reason="Type not allowed"
        )
        assert entry.success is False
        assert entry.reason == "Type not allowed"


class TestMemoryVisibilityLogEntry:
    """Test MemoryVisibilityLogEntry."""
    
    def test_create_visibility_log_entry(self):
        """Test creating MemoryVisibilityLogEntry."""
        entry = MemoryVisibilityLogEntry(
            memory_id="mem-1",
            requester_id="user-1",
            requester_safety_level=SafetyLevel.MEDIUM,
            access_granted=True,
            visibility_scope="persona_private"
        )
        assert entry.memory_id == "mem-1"
        assert entry.access_granted is True
        assert entry.visibility_scope == "persona_private"
    
    def test_create_visibility_log_entry_denied(self):
        """Test creating denied visibility log entry."""
        entry = MemoryVisibilityLogEntry(
            memory_id="mem-1",
            requester_id="user-1",
            requester_safety_level=SafetyLevel.LOW,
            access_granted=False
        )
        assert entry.access_granted is False
        assert entry.visibility_scope is None


class TestComplianceTagLogEntry:
    """Test ComplianceTagLogEntry."""
    
    def test_create_compliance_log_entry(self):
        """Test creating ComplianceTagLogEntry."""
        entry = ComplianceTagLogEntry(
            memory_id="mem-1",
            action="tag",
            compliance_flags=["gdpr", "ccpa"],
            result=True,
            details="Compliance flags added"
        )
        assert entry.memory_id == "mem-1"
        assert entry.action == "tag"
        assert entry.result is True


class TestMemoryGateExecutor:
    """Test MemoryGateExecutor."""
    
    def test_create_executor(self):
        """Test creating MemoryGateExecutor."""
        executor = MemoryGateExecutor()
        assert executor.extraction_log == []
        assert executor.visibility_log == []
        assert executor.compliance_log == []
    
    def test_register_persona_default(self):
        """Test register_persona with default config."""
        executor = MemoryGateExecutor()
        executor.register_persona("p1")
        
        assert "p1" in executor.extractors
    
    def test_register_persona_custom_config(self):
        """Test register_persona with custom config."""
        executor = MemoryGateExecutor()
        config = PersonaMemoryConfig(max_items=500)
        executor.register_persona("p1", config)
        
        assert executor.extractors["p1"].persona_config.max_items == 500
    
    def test_extract_memory_success(self):
        """Test extract_memory succeeds."""
        executor = MemoryGateExecutor()
        executor.register_persona("p1")
        
        mem, error = executor.extract_memory(
            persona_id="p1",
            mem_type="fact",
            content="test content",
            confidence=0.8,
            extraction_safety_level=SafetyLevel.MEDIUM,
            compliance_flags=[ComplianceFlag.GDPR],
            source_trace="trace-1",
            session_id="session-1"
        )
        
        assert mem is not None
        assert error is None
        assert mem.type == MemoryType.FACT
        assert mem.content == "test content"
    
    def test_extract_memory_logs_entry(self):
        """Test extract_memory logs to extraction log."""
        executor = MemoryGateExecutor()
        executor.register_persona("p1")
        
        mem, _ = executor.extract_memory(
            persona_id="p1",
            mem_type="fact",
            content="content",
            confidence=0.5,
            extraction_safety_level=SafetyLevel.LOW,
            compliance_flags=[],
            source_trace="trace-1"
        )
        
        log = executor.get_extraction_log()
        assert len(log) == 1
        assert log[0].success is True
    
    def test_extract_memory_invalid_type(self):
        """Test extract_memory fails for invalid type."""
        executor = MemoryGateExecutor()
        executor.register_persona("p1")
        
        mem, error = executor.extract_memory(
            persona_id="p1",
            mem_type="invalid_type",
            content="content",
            confidence=0.5,
            extraction_safety_level=SafetyLevel.LOW,
            compliance_flags=[]
        )
        
        assert mem is None
        assert error is not None
        assert "Invalid" in error
    
    def test_query_memory_allowed(self):
        """Test query_memory allows access."""
        mem = MemoryItem(
            source_trace="t", persona="p1", type=MemoryType.FACT,
            content="c", confidence=0.5,
            extraction_safety_level=SafetyLevel.LOW, visibility=MemoryVisibility.PUBLIC
        )
        executor = MemoryGateExecutor()
        
        can_access, reason = executor.query_memory(
            mem.id, mem, "user-1", SafetyLevel.LOW
        )
        
        assert can_access is True
        assert reason is None
    
    def test_query_memory_denied(self):
        """Test query_memory denies insufficient access."""
        mem = MemoryItem(
            source_trace="t", persona="p1", type=MemoryType.FACT,
            content="c", confidence=0.5,
            extraction_safety_level=SafetyLevel.HIGH, visibility=MemoryVisibility.CRITICAL_ONLY
        )
        executor = MemoryGateExecutor()
        
        can_access, reason = executor.query_memory(
            mem.id, mem, "user-1", SafetyLevel.LOW
        )
        
        assert can_access is False
        assert reason is not None
    
    def test_query_memory_logs_entry(self):
        """Test query_memory logs to visibility log."""
        mem = MemoryItem(
            source_trace="t", persona="p1", type=MemoryType.FACT,
            content="c", confidence=0.5,
            extraction_safety_level=SafetyLevel.LOW, visibility=MemoryVisibility.PUBLIC
        )
        executor = MemoryGateExecutor()
        
        executor.query_memory(mem.id, mem, "user-1", SafetyLevel.LOW)
        
        log = executor.get_visibility_log()
        assert len(log) == 1
        assert log[0].access_granted is True
    
    def test_export_memory_allowed(self):
        """Test export_memory allows exportable memory."""
        mem = MemoryItem(
            source_trace="t", persona="p1", type=MemoryType.FACT,
            content="c", confidence=0.5,
            extraction_safety_level=SafetyLevel.LOW, visibility=MemoryVisibility.PUBLIC,
            extraction_compliance_flags=[ComplianceFlag.GDPR]
        )
        executor = MemoryGateExecutor()
        
        can_export, reason = executor.export_memory(mem, "user-1", SafetyLevel.LOW)
        assert can_export is True
    
    def test_export_memory_denied_hipaa(self):
        """Test export_memory denies HIPAA memory."""
        mem = MemoryItem(
            source_trace="t", persona="p1", type=MemoryType.FACT,
            content="c", confidence=0.5,
            extraction_safety_level=SafetyLevel.LOW, visibility=MemoryVisibility.PUBLIC,
            extraction_compliance_flags=[ComplianceFlag.HIPAA]
        )
        executor = MemoryGateExecutor()
        
        can_export, reason = executor.export_memory(mem, "user-1", SafetyLevel.LOW)
        assert can_export is False
        assert "compliance" in reason.lower()
    
    def test_delete_memory_allowed_owner(self):
        """Test delete_memory allows owner."""
        mem = MemoryItem(
            source_trace="t", persona="p1", type=MemoryType.FACT,
            content="c", confidence=0.5,
            extraction_safety_level=SafetyLevel.LOW, visibility=MemoryVisibility.PUBLIC
        )
        executor = MemoryGateExecutor()
        
        can_delete, reason = executor.delete_memory(mem, "p1", SafetyLevel.LOW)
        assert can_delete is True
    
    def test_delete_memory_denied_non_owner(self):
        """Test delete_memory denies non-owner."""
        mem = MemoryItem(
            source_trace="t", persona="p1", type=MemoryType.FACT,
            content="c", confidence=0.5,
            extraction_safety_level=SafetyLevel.LOW, visibility=MemoryVisibility.PUBLIC
        )
        executor = MemoryGateExecutor()
        
        can_delete, reason = executor.delete_memory(mem, "p2", SafetyLevel.LOW)
        assert can_delete is False
    
    def test_get_logs(self):
        """Test get_*_log methods return copies."""
        executor = MemoryGateExecutor()
        executor.register_persona("p1")
        
        mem, _ = executor.extract_memory(
            "p1", "fact", "c", 0.5, SafetyLevel.LOW, []
        )
        
        extraction_log = executor.get_extraction_log()
        visibility_log = executor.get_visibility_log()
        compliance_log = executor.get_compliance_log()
        
        assert len(extraction_log) == 1
        assert isinstance(extraction_log, list)


class TestExecutionEnvelopeExtension:
    """Test ExecutionEnvelopeExtension."""
    
    def test_create_memory_extraction_section(self):
        """Test create_memory_extraction_section."""
        executor = MemoryGateExecutor()
        executor.register_persona("p1")
        executor.extract_memory(
            "p1", "fact", "c", 0.5, SafetyLevel.LOW, []
        )
        
        section = ExecutionEnvelopeExtension.create_memory_extraction_section(executor)
        assert "memory_extraction_events" in section
        assert section["memory_extraction_events"] == 1
        assert "extraction_log" in section
    
    def test_create_memory_visibility_section(self):
        """Test create_memory_visibility_section."""
        executor = MemoryGateExecutor()
        mem = MemoryItem(
            source_trace="t", persona="p1", type=MemoryType.FACT,
            content="c", confidence=0.5,
            extraction_safety_level=SafetyLevel.LOW, visibility=MemoryVisibility.PUBLIC
        )
        executor.query_memory(mem.id, mem, "user-1", SafetyLevel.LOW)
        
        section = ExecutionEnvelopeExtension.create_memory_visibility_section(executor)
        assert "memory_visibility_events" in section
        assert section["memory_visibility_events"] == 1
        assert "visibility_log" in section
    
    def test_create_compliance_section(self):
        """Test create_compliance_section."""
        executor = MemoryGateExecutor()
        
        section = ExecutionEnvelopeExtension.create_compliance_section(executor)
        assert "compliance_tag_events" in section
        assert section["compliance_tag_events"] == 0


class TestMemoryRuntimeValidator:
    """Test MemoryRuntimeValidator."""
    
    def test_validate_extraction_log_entry_valid(self):
        """Test validate_extraction_log_entry for valid entry."""
        entry = MemoryExtractionLogEntry(
            memory_id="mem-1",
            persona_id="p1",
            extraction_safety_level=SafetyLevel.LOW,
            visibility="public",
            compliance_flags=[],
            source_trace="t",
            timestamp="2025-01-01T00:00:00",
            success=True
        )
        validator = MemoryRuntimeValidator()
        
        is_valid, error = validator.validate_extraction_log_entry(entry)
        assert is_valid is True
        assert error is None
    
    def test_validate_extraction_log_entry_missing_id(self):
        """Test validate_extraction_log_entry fails for missing memory_id."""
        entry = MemoryExtractionLogEntry(
            memory_id="",
            persona_id="p1",
            extraction_safety_level=SafetyLevel.LOW,
            visibility="",
            compliance_flags=[],
            source_trace="",
            timestamp="",
            success=False
        )
        validator = MemoryRuntimeValidator()
        
        is_valid, error = validator.validate_extraction_log_entry(entry)
        assert is_valid is False
    
    def test_validate_visibility_log_entry_valid_grant(self):
        """Test validate_visibility_log_entry for valid grant."""
        entry = MemoryVisibilityLogEntry(
            memory_id="mem-1",
            requester_id="user-1",
            requester_safety_level=SafetyLevel.MEDIUM,
            access_granted=True,
            visibility_scope="public"
        )
        validator = MemoryRuntimeValidator()
        
        is_valid, error = validator.validate_visibility_log_entry(entry)
        assert is_valid is True
    
    def test_validate_visibility_log_entry_granted_no_scope(self):
        """Test validate_visibility_log_entry fails for grant without scope."""
        entry = MemoryVisibilityLogEntry(
            memory_id="mem-1",
            requester_id="user-1",
            requester_safety_level=SafetyLevel.MEDIUM,
            access_granted=True,
            visibility_scope=None
        )
        validator = MemoryRuntimeValidator()
        
        is_valid, error = validator.validate_visibility_log_entry(entry)
        assert is_valid is False
    
    def test_validate_visibility_log_entry_denied_with_scope(self):
        """Test validate_visibility_log_entry fails for denial with scope."""
        entry = MemoryVisibilityLogEntry(
            memory_id="mem-1",
            requester_id="user-1",
            requester_safety_level=SafetyLevel.LOW,
            access_granted=False,
            visibility_scope="critical_only"
        )
        validator = MemoryRuntimeValidator()
        
        is_valid, error = validator.validate_visibility_log_entry(entry)
        assert is_valid is False
    
    def test_validate_compliance_log_entry_valid(self):
        """Test validate_compliance_log_entry for valid entry."""
        entry = ComplianceTagLogEntry(
            memory_id="mem-1",
            action="tag",
            compliance_flags=["gdpr"],
            result=True
        )
        validator = MemoryRuntimeValidator()
        
        is_valid, error = validator.validate_compliance_log_entry(entry)
        assert is_valid is True
    
    def test_validate_compliance_log_entry_invalid_action(self):
        """Test validate_compliance_log_entry fails for invalid action."""
        entry = ComplianceTagLogEntry(
            memory_id="mem-1",
            action="invalid_action",
            compliance_flags=[],
            result=False
        )
        validator = MemoryRuntimeValidator()
        
        is_valid, error = validator.validate_compliance_log_entry(entry)
        assert is_valid is False
        assert "must be one of" in error.lower()


@pytest.mark.slow
class TestMemoryRuntimeIntegration:
    """Integration tests for memory runtime."""
    
    def test_complete_extraction_workflow(self):
        """Test complete memory extraction workflow."""
        executor = MemoryGateExecutor()
        validator = MemoryRuntimeValidator()
        
        # Register persona
        config = PersonaMemoryConfig(max_items=100)
        executor.register_persona("agent-1", config)
        
        # Extract memory
        mem, error = executor.extract_memory(
            persona_id="agent-1",
            mem_type="preference",
            content="User prefers detailed explanations",
            confidence=0.95,
            extraction_safety_level=SafetyLevel.MEDIUM,
            compliance_flags=[ComplianceFlag.GDPR],
            source_trace="conversation-trace",
            session_id="session-1",
            conversation_turn=5
        )
        
        assert mem is not None
        assert error is None
        
        # Check logs
        extraction_log = executor.get_extraction_log()
        assert len(extraction_log) == 1
        
        # Validate log entry
        is_valid, _ = validator.validate_extraction_log_entry(extraction_log[0])
        assert is_valid is True
    
    def test_complete_access_workflow(self):
        """Test complete memory access workflow."""
        executor = MemoryGateExecutor()
        validator = MemoryRuntimeValidator()
        
        # Create memory
        mem = MemoryItem(
            source_trace="trace", persona="agent-1", type=MemoryType.PREFERENCE,
            content="Prefers JSON output", confidence=0.9,
            extraction_safety_level=SafetyLevel.MEDIUM, visibility=MemoryVisibility.PERSONA_PRIVATE
        )
        
        # Query by same persona
        can_access, _ = executor.query_memory(mem.id, mem, "agent-1", SafetyLevel.MEDIUM)
        assert can_access is True
        
        # Query by different persona
        can_access, _ = executor.query_memory(mem.id, mem, "agent-2", SafetyLevel.MEDIUM)
        assert can_access is False
        
        # Check logs
        visibility_log = executor.get_visibility_log()
        assert len(visibility_log) == 2
        
        # Validate log entries
        for entry in visibility_log:
            is_valid, _ = validator.validate_visibility_log_entry(entry)
            assert is_valid is True
