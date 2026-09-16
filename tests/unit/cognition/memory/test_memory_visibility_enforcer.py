"""
Test suite for memory_visibility_enforcer.py - MESC 1.0 visibility enforcement

Tests: MemoryVisibilityEnforcer, MemoryAccessControl, VisibilityEnforcementValidator
"""

import pytest
from cognition.memory.memory_item_schema import (
    MemoryType, SafetyLevel, MemoryVisibility, ComplianceFlag, MemoryItem
)
from cognition.memory.memory_visibility_enforcer import (
    MemoryAccessRequest, MemoryVisibilityEnforcer, MemoryAccessControl,
    VisibilityEnforcementValidator
)


class TestMemoryAccessRequest:
    """Test MemoryAccessRequest."""
    
    def test_create_access_request(self):
        """Test creating MemoryAccessRequest."""
        req = MemoryAccessRequest(
            requester_id="user-1",
            requester_safety_level=SafetyLevel.MEDIUM,
            requested_memory_id="mem-123"
        )
        assert req.requester_id == "user-1"
        assert req.requester_safety_level == SafetyLevel.MEDIUM
        assert req.requested_memory_id == "mem-123"
        assert req.access_type == "read"
    
    def test_create_access_request_modify(self):
        """Test creating MemoryAccessRequest with modify access type."""
        req = MemoryAccessRequest(
            requester_id="user-1",
            requester_safety_level=SafetyLevel.HIGH,
            requested_memory_id="mem-123",
            access_type="modify"
        )
        assert req.access_type == "modify"


class TestMemoryVisibilityEnforcer:
    """Test MemoryVisibilityEnforcer."""
    
    def test_create_enforcer(self):
        """Test creating MemoryVisibilityEnforcer."""
        enforcer = MemoryVisibilityEnforcer()
        assert enforcer.access_log == []
    
    def test_can_access_low_memory_at_low_level(self):
        """Test can_access allows LOW→LOW access."""
        mem = MemoryItem(
            source_trace="trace",
            persona="p1",
            type=MemoryType.FACT,
            content="content",
            confidence=0.5,
            extraction_safety_level=SafetyLevel.LOW,
            visibility=MemoryVisibility.PUBLIC
        )
        enforcer = MemoryVisibilityEnforcer()
        
        can_access, reason = enforcer.can_access(mem, SafetyLevel.LOW)
        assert can_access is True
        assert reason is None
    
    def test_can_access_high_memory_at_low_level(self):
        """Test can_access denies HIGH→LOW access."""
        mem = MemoryItem(
            source_trace="trace",
            persona="p1",
            type=MemoryType.FACT,
            content="content",
            confidence=0.5,
            extraction_safety_level=SafetyLevel.HIGH,
            visibility=MemoryVisibility.CRITICAL_ONLY
        )
        enforcer = MemoryVisibilityEnforcer()
        
        can_access, reason = enforcer.can_access(mem, SafetyLevel.LOW)
        assert can_access is False
        assert reason is not None
    
    def test_can_access_critical_memory_at_critical_level(self):
        """Test can_access allows CRITICAL→CRITICAL access."""
        mem = MemoryItem(
            source_trace="trace",
            persona="p1",
            type=MemoryType.FACT,
            content="content",
            confidence=0.5,
            extraction_safety_level=SafetyLevel.CRITICAL,
            visibility=MemoryVisibility.CRITICAL_ONLY
        )
        enforcer = MemoryVisibilityEnforcer()
        
        can_access, reason = enforcer.can_access(mem, SafetyLevel.CRITICAL)
        assert can_access is True
        assert reason is None
    
    def test_can_access_persona_private_same_persona(self):
        """Test can_access allows PERSONA_PRIVATE access to same persona."""
        mem = MemoryItem(
            source_trace="trace",
            persona="p1",
            type=MemoryType.FACT,
            content="content",
            confidence=0.5,
            extraction_safety_level=SafetyLevel.MEDIUM,
            visibility=MemoryVisibility.PERSONA_PRIVATE
        )
        enforcer = MemoryVisibilityEnforcer()
        
        can_access, reason = enforcer.can_access(
            mem, SafetyLevel.MEDIUM, requester_id="p1"
        )
        assert can_access is True
    
    def test_can_access_persona_private_different_persona(self):
        """Test can_access denies PERSONA_PRIVATE access to different persona."""
        mem = MemoryItem(
            source_trace="trace",
            persona="p1",
            type=MemoryType.FACT,
            content="content",
            confidence=0.5,
            extraction_safety_level=SafetyLevel.MEDIUM,
            visibility=MemoryVisibility.PERSONA_PRIVATE
        )
        enforcer = MemoryVisibilityEnforcer()
        
        can_access, reason = enforcer.can_access(
            mem, SafetyLevel.MEDIUM, requester_id="p2"
        )
        assert can_access is False
        assert "persona-private" in reason.lower()
    
    def test_get_accessible_visibility_when_accessible(self):
        """Test get_accessible_visibility returns scope when accessible."""
        mem = MemoryItem(
            source_trace="trace",
            persona="p1",
            type=MemoryType.FACT,
            content="content",
            confidence=0.5,
            extraction_safety_level=SafetyLevel.LOW,
            visibility=MemoryVisibility.PUBLIC
        )
        enforcer = MemoryVisibilityEnforcer()
        
        visibility = enforcer.get_accessible_visibility(mem, SafetyLevel.LOW)
        assert visibility == MemoryVisibility.PUBLIC
    
    def test_get_accessible_visibility_when_denied(self):
        """Test get_accessible_visibility returns None when denied."""
        mem = MemoryItem(
            source_trace="trace",
            persona="p1",
            type=MemoryType.FACT,
            content="content",
            confidence=0.5,
            extraction_safety_level=SafetyLevel.HIGH,
            visibility=MemoryVisibility.CRITICAL_ONLY
        )
        enforcer = MemoryVisibilityEnforcer()
        
        visibility = enforcer.get_accessible_visibility(mem, SafetyLevel.LOW)
        assert visibility is None
    
    def test_query_memories_filters_inaccessible(self):
        """Test query_memories filters out inaccessible memories."""
        low_mem = MemoryItem(
            source_trace="t1", persona="p1", type=MemoryType.FACT,
            content="c1", confidence=0.5,
            extraction_safety_level=SafetyLevel.LOW, visibility=MemoryVisibility.PUBLIC
        )
        high_mem = MemoryItem(
            source_trace="t2", persona="p1", type=MemoryType.FACT,
            content="c2", confidence=0.5,
            extraction_safety_level=SafetyLevel.HIGH, visibility=MemoryVisibility.CRITICAL_ONLY
        )
        enforcer = MemoryVisibilityEnforcer()
        
        accessible = enforcer.query_memories(
            [low_mem, high_mem], SafetyLevel.LOW
        )
        assert len(accessible) == 1
        assert accessible[0] == low_mem
    
    def test_query_memories_filters_expired(self):
        """Test query_memories filters expired memories."""
        from datetime import datetime, timedelta
        
        current_mem = MemoryItem(
            source_trace="t1", persona="p1", type=MemoryType.FACT,
            content="c1", confidence=0.5,
            extraction_safety_level=SafetyLevel.LOW, visibility=MemoryVisibility.PUBLIC,
            ttl_seconds=3600
        )
        
        expired_mem = MemoryItem(
            source_trace="t2", persona="p1", type=MemoryType.FACT,
            content="c2", confidence=0.5,
            extraction_safety_level=SafetyLevel.LOW, visibility=MemoryVisibility.PUBLIC,
            ttl_seconds=1
        )
        # Make expired_mem's timestamp old
        expired_mem.timestamp = (datetime.utcnow() - timedelta(hours=2)).isoformat()
        
        enforcer = MemoryVisibilityEnforcer()
        accessible = enforcer.query_memories(
            [current_mem, expired_mem], SafetyLevel.LOW, filter_expired=True
        )
        assert len(accessible) == 1
        assert accessible[0] == current_mem
    
    def test_filter_by_visibility_public(self):
        """Test filter_by_visibility returns PUBLIC memories."""
        public_mem = MemoryItem(
            source_trace="t1", persona="p1", type=MemoryType.FACT,
            content="c1", confidence=0.5,
            extraction_safety_level=SafetyLevel.LOW, visibility=MemoryVisibility.PUBLIC
        )
        enforcer = MemoryVisibilityEnforcer()
        
        filtered = enforcer.filter_by_visibility(
            [public_mem], SafetyLevel.LOW, MemoryVisibility.PUBLIC
        )
        assert len(filtered) == 1
    
    def test_audit_access_grant(self):
        """Test audit_access logs grant."""
        enforcer = MemoryVisibilityEnforcer()
        enforcer.audit_access("mem-1", "user-1", SafetyLevel.MEDIUM, True, "Allowed")
        
        log = enforcer.get_access_log()
        assert len(log) == 1
        assert log[0]["memory_id"] == "mem-1"
        assert log[0]["access_granted"] is True
    
    def test_audit_access_deny(self):
        """Test audit_access logs denial."""
        enforcer = MemoryVisibilityEnforcer()
        enforcer.audit_access("mem-1", "user-1", SafetyLevel.LOW, False, "Insufficient level")
        
        log = enforcer.get_access_log()
        assert len(log) == 1
        assert log[0]["access_granted"] is False
        assert "Insufficient" in log[0]["reason"]


class TestMemoryAccessControl:
    """Test MemoryAccessControl."""
    
    def test_create_access_control(self):
        """Test creating MemoryAccessControl."""
        control = MemoryAccessControl()
        assert control.enforcer is not None
    
    def test_restrict_read(self):
        """Test restrict_read."""
        mem = MemoryItem(
            source_trace="t", persona="p1", type=MemoryType.FACT,
            content="c", confidence=0.5,
            extraction_safety_level=SafetyLevel.LOW, visibility=MemoryVisibility.PUBLIC
        )
        control = MemoryAccessControl()
        control.restrict_read(mem.id, {"user-1", "user-2"})
        
        assert mem.id in control.read_restrictions
        assert "user-1" in control.read_restrictions[mem.id]
    
    def test_can_read_allowed_user(self):
        """Test can_read allows restricted user."""
        mem = MemoryItem(
            source_trace="t", persona="p1", type=MemoryType.FACT,
            content="c", confidence=0.5,
            extraction_safety_level=SafetyLevel.LOW, visibility=MemoryVisibility.PUBLIC
        )
        control = MemoryAccessControl()
        control.restrict_read(mem.id, {"user-1"})
        
        can_read, _ = control.can_read(mem, "user-1", SafetyLevel.LOW)
        assert can_read is True
    
    def test_can_read_denied_user(self):
        """Test can_read denies non-restricted user."""
        mem = MemoryItem(
            source_trace="t", persona="p1", type=MemoryType.FACT,
            content="c", confidence=0.5,
            extraction_safety_level=SafetyLevel.LOW, visibility=MemoryVisibility.PUBLIC
        )
        control = MemoryAccessControl()
        control.restrict_read(mem.id, {"user-1"})
        
        can_read, reason = control.can_read(mem, "user-2", SafetyLevel.LOW)
        assert can_read is False
        assert "denied" in reason.lower()
    
    def test_can_modify_owner(self):
        """Test can_modify allows owner."""
        mem = MemoryItem(
            source_trace="t", persona="p1", type=MemoryType.FACT,
            content="c", confidence=0.5,
            extraction_safety_level=SafetyLevel.LOW, visibility=MemoryVisibility.PUBLIC
        )
        control = MemoryAccessControl()
        
        can_modify, _ = control.can_modify(mem, "p1", SafetyLevel.LOW)
        assert can_modify is True
    
    def test_can_modify_non_owner(self):
        """Test can_modify denies non-owner."""
        mem = MemoryItem(
            source_trace="t", persona="p1", type=MemoryType.FACT,
            content="c", confidence=0.5,
            extraction_safety_level=SafetyLevel.LOW, visibility=MemoryVisibility.PUBLIC
        )
        control = MemoryAccessControl()
        
        can_modify, reason = control.can_modify(mem, "p2", SafetyLevel.LOW)
        assert can_modify is False
        assert "owner" in reason.lower()
    
    def test_can_modify_critical_level(self):
        """Test can_modify allows CRITICAL level."""
        mem = MemoryItem(
            source_trace="t", persona="p1", type=MemoryType.FACT,
            content="c", confidence=0.5,
            extraction_safety_level=SafetyLevel.LOW, visibility=MemoryVisibility.PUBLIC
        )
        control = MemoryAccessControl()
        
        can_modify, _ = control.can_modify(mem, "p2", SafetyLevel.CRITICAL)
        assert can_modify is True
    
    def test_can_delete_owner(self):
        """Test can_delete allows owner."""
        mem = MemoryItem(
            source_trace="t", persona="p1", type=MemoryType.FACT,
            content="c", confidence=0.5,
            extraction_safety_level=SafetyLevel.LOW, visibility=MemoryVisibility.PUBLIC
        )
        control = MemoryAccessControl()
        
        can_delete, _ = control.can_delete(mem, "p1", SafetyLevel.LOW)
        assert can_delete is True
    
    def test_can_delete_non_owner_insufficient_level(self):
        """Test can_delete denies non-owner without CRITICAL."""
        mem = MemoryItem(
            source_trace="t", persona="p1", type=MemoryType.FACT,
            content="c", confidence=0.5,
            extraction_safety_level=SafetyLevel.LOW, visibility=MemoryVisibility.PUBLIC
        )
        control = MemoryAccessControl()
        
        can_delete, _ = control.can_delete(mem, "p2", SafetyLevel.MEDIUM)
        assert can_delete is False


class TestVisibilityEnforcementValidator:
    """Test VisibilityEnforcementValidator."""
    
    def test_validate_access_decision_granted_sufficient(self):
        """Test validate_access_decision passes for granted with sufficient level."""
        mem = MemoryItem(
            source_trace="t", persona="p1", type=MemoryType.FACT,
            content="c", confidence=0.5,
            extraction_safety_level=SafetyLevel.LOW, visibility=MemoryVisibility.PUBLIC
        )
        validator = VisibilityEnforcementValidator()
        
        is_valid, error = validator.validate_access_decision(
            mem, SafetyLevel.MEDIUM, access_granted=True
        )
        assert is_valid is True
        assert error is None
    
    def test_validate_access_decision_granted_insufficient(self):
        """Test validate_access_decision fails for granted with insufficient level."""
        mem = MemoryItem(
            source_trace="t", persona="p1", type=MemoryType.FACT,
            content="c", confidence=0.5,
            extraction_safety_level=SafetyLevel.CRITICAL, visibility=MemoryVisibility.CRITICAL_ONLY
        )
        validator = VisibilityEnforcementValidator()
        
        is_valid, error = validator.validate_access_decision(
            mem, SafetyLevel.LOW, access_granted=True
        )
        assert is_valid is False
    
    def test_validate_visibility_constraint_valid(self):
        """Test validate_visibility_constraint passes for valid combo."""
        validator = VisibilityEnforcementValidator()
        
        is_valid, error = validator.validate_visibility_constraint(
            MemoryVisibility.PERSONA_PRIVATE, SafetyLevel.MEDIUM
        )
        assert is_valid is True
    
    def test_validate_visibility_constraint_invalid(self):
        """Test validate_visibility_constraint fails for invalid combo."""
        validator = VisibilityEnforcementValidator()
        
        is_valid, error = validator.validate_visibility_constraint(
            MemoryVisibility.CRITICAL_ONLY, SafetyLevel.LOW
        )
        assert is_valid is False


@pytest.mark.slow
class TestVisibilityEnforcementIntegration:
    """Integration tests for visibility enforcement."""
    
    def test_multi_level_access_hierarchy(self):
        """Test multi-level access hierarchy."""
        enforcer = MemoryVisibilityEnforcer()
        
        # Create memories at different levels
        low_mem = MemoryItem(
            source_trace="t1", persona="p1", type=MemoryType.FACT,
            content="c1", confidence=0.5,
            extraction_safety_level=SafetyLevel.LOW, visibility=MemoryVisibility.PUBLIC
        )
        medium_mem = MemoryItem(
            source_trace="t2", persona="p1", type=MemoryType.FACT,
            content="c2", confidence=0.5,
            extraction_safety_level=SafetyLevel.MEDIUM, visibility=MemoryVisibility.PERSONA_PRIVATE
        )
        
        # Access at different levels
        memories = [low_mem, medium_mem]
        
        low_accessible = enforcer.query_memories(memories, SafetyLevel.LOW)
        assert len(low_accessible) == 1  # Only LOW
        
        medium_accessible = enforcer.query_memories(memories, SafetyLevel.MEDIUM)
        assert len(medium_accessible) == 2  # Both
