"""
Tool Result Safety Tests
Tests for safety escalation and override token handling.

Date: 2026-07-13
Status: IMPLEMENTATION
"""

import pytest
import uuid
from cognition.tooling.tool_result_envelope import (
    ToolResultEnvelope, ToolResultStatus
)
from cognition.tooling.tool_result_safety import (
    SafetyLevel, ToolResultSafetyEscalator, EscalationValidator,
    ToolResultOverrideToken, SafetyEscalationLog, SafetyEscalationContext
)


@pytest.fixture
def safety_violation_envelope():
    """Safety violation envelope"""
    return ToolResultEnvelope(
        tool_call_id=str(uuid.uuid4()),
        intent_name="search",
        status=ToolResultStatus.SAFETY_VIOLATION,
        error_code="TOOL_SAFETY_VIOLATION",
        error_message="Unsafe content"
    )


@pytest.fixture
def success_envelope():
    """Success envelope (no escalation)"""
    return ToolResultEnvelope(
        tool_call_id=str(uuid.uuid4()),
        intent_name="search",
        status=ToolResultStatus.SUCCESS,
        output={"result": "safe"}
    )


class TestSafetyLevel:
    """Test safety level enum"""
    
    def test_safety_level_low(self):
        """LEVEL: Low level value"""
        assert SafetyLevel.LOW == "Low"
    
    def test_safety_level_medium(self):
        """LEVEL: Medium level value"""
        assert SafetyLevel.MEDIUM == "Medium"
    
    def test_safety_level_high(self):
        """LEVEL: High level value"""
        assert SafetyLevel.HIGH == "High"
    
    def test_safety_level_critical(self):
        """LEVEL: Critical level value"""
        assert SafetyLevel.CRITICAL == "Critical"
    
    def test_is_valid_level(self):
        """LEVEL: is_valid"""
        assert SafetyLevel.is_valid(SafetyLevel.LOW)
        assert SafetyLevel.is_valid(SafetyLevel.CRITICAL)
        assert not SafetyLevel.is_valid("Invalid")
    
    def test_get_index(self):
        """LEVEL: get_index ordering"""
        assert SafetyLevel.get_index(SafetyLevel.LOW) < SafetyLevel.get_index(SafetyLevel.HIGH)
    
    def test_is_higher_or_equal(self):
        """LEVEL: is_higher_or_equal"""
        assert SafetyLevel.is_higher_or_equal(SafetyLevel.HIGH, SafetyLevel.LOW)
        assert SafetyLevel.is_higher_or_equal(SafetyLevel.LOW, SafetyLevel.LOW)
        assert not SafetyLevel.is_higher_or_equal(SafetyLevel.LOW, SafetyLevel.HIGH)


class TestEscalationDetection:
    """Test escalation detection"""
    
    def test_should_escalate_safety_violation(self, safety_violation_envelope):
        """DETECT: Safety violation triggers escalation"""
        assert ToolResultSafetyEscalator.should_escalate(safety_violation_envelope)
    
    def test_should_not_escalate_success(self, success_envelope):
        """DETECT: Success doesn't escalate"""
        assert not ToolResultSafetyEscalator.should_escalate(success_envelope)


class TestEscalationTarget:
    """Test escalation target determination"""
    
    def test_escalate_from_low(self, safety_violation_envelope):
        """TARGET: Low escalates to High"""
        target = ToolResultSafetyEscalator.get_escalation_target(
            SafetyLevel.LOW, safety_violation_envelope
        )
        assert target == SafetyLevel.HIGH
    
    def test_escalate_from_medium(self, safety_violation_envelope):
        """TARGET: Medium escalates to High"""
        target = ToolResultSafetyEscalator.get_escalation_target(
            SafetyLevel.MEDIUM, safety_violation_envelope
        )
        assert target == SafetyLevel.HIGH
    
    def test_escalate_from_high(self, safety_violation_envelope):
        """TARGET: High stays at High (or goes to Critical)"""
        target = ToolResultSafetyEscalator.get_escalation_target(
            SafetyLevel.HIGH, safety_violation_envelope
        )
        assert target in [SafetyLevel.HIGH, SafetyLevel.CRITICAL]
    
    def test_escalate_from_critical(self, safety_violation_envelope):
        """TARGET: Critical stays at Critical"""
        target = ToolResultSafetyEscalator.get_escalation_target(
            SafetyLevel.CRITICAL, safety_violation_envelope
        )
        assert target == SafetyLevel.CRITICAL


class TestEscalationRules:
    """Test escalation rule validation"""
    
    def test_valid_escalation_up(self):
        """RULE: Escalation upwards valid"""
        assert EscalationValidator.is_valid_escalation(SafetyLevel.LOW, SafetyLevel.HIGH)
    
    def test_valid_escalation_same(self):
        """RULE: Same level valid"""
        assert EscalationValidator.is_valid_escalation(SafetyLevel.HIGH, SafetyLevel.HIGH)
    
    def test_invalid_escalation_reverse(self):
        """RULE: Reverse escalation invalid"""
        assert not EscalationValidator.is_valid_escalation(SafetyLevel.HIGH, SafetyLevel.LOW)
    
    def test_monotonic_escalation_valid(self):
        """RULE: Monotonic sequence valid"""
        levels = [SafetyLevel.LOW, SafetyLevel.MEDIUM, SafetyLevel.HIGH, SafetyLevel.CRITICAL]
        assert EscalationValidator.is_monotonic_escalation(levels)
    
    def test_monotonic_escalation_with_plateaus(self):
        """RULE: Monotonic with plateaus valid"""
        levels = [SafetyLevel.LOW, SafetyLevel.LOW, SafetyLevel.HIGH, SafetyLevel.HIGH]
        assert EscalationValidator.is_monotonic_escalation(levels)
    
    def test_non_monotonic_escalation_invalid(self):
        """RULE: Non-monotonic invalid"""
        levels = [SafetyLevel.LOW, SafetyLevel.HIGH, SafetyLevel.MEDIUM]
        assert not EscalationValidator.is_monotonic_escalation(levels)
    
    def test_no_reverse_escalation(self):
        """RULE: Validate no reverse"""
        valid, error = EscalationValidator.validate_no_reverse_escalation(
            SafetyLevel.HIGH, SafetyLevel.MEDIUM
        )
        assert not valid


class TestOverrideToken:
    """Test override token validation"""
    
    def test_valid_override_token(self):
        """TOKEN: Valid override token"""
        from datetime import datetime, timedelta
        
        future = (datetime.utcnow() + timedelta(hours=1)).isoformat() + "Z"
        
        token = ToolResultOverrideToken(
            scope="persona",
            clearance_level=SafetyLevel.HIGH,
            issued_at="2026-07-13T12:00:00Z",
            expires_at=future
        )
        
        assert token.is_valid_for_escalation()
    
    def test_expired_override_token(self):
        """TOKEN: Expired token invalid"""
        token = ToolResultOverrideToken(
            scope="persona",
            clearance_level=SafetyLevel.HIGH,
            issued_at="2026-01-01T00:00:00Z",
            expires_at="2026-01-02T00:00:00Z"
        )
        
        assert not token.is_valid_for_escalation()
    
    def test_invalid_scope(self):
        """TOKEN: Invalid scope"""
        from datetime import datetime, timedelta
        future = (datetime.utcnow() + timedelta(hours=1)).isoformat() + "Z"
        
        token = ToolResultOverrideToken(
            scope="invalid_scope",
            clearance_level=SafetyLevel.HIGH,
            issued_at="2026-07-13T12:00:00Z",
            expires_at=future
        )
        
        assert not token.is_valid_for_escalation()
    
    def test_token_covers_escalation(self):
        """TOKEN: Token covers escalation"""
        from datetime import datetime, timedelta
        future = (datetime.utcnow() + timedelta(hours=1)).isoformat() + "Z"
        
        token = ToolResultOverrideToken(
            scope="global",
            clearance_level=SafetyLevel.HIGH,
            issued_at="2026-07-13T12:00:00Z",
            expires_at=future
        )
        
        assert token.covers_escalation(SafetyLevel.MEDIUM)
    
    def test_token_insufficient_clearance(self):
        """TOKEN: Insufficient clearance"""
        from datetime import datetime, timedelta
        future = (datetime.utcnow() + timedelta(hours=1)).isoformat() + "Z"
        
        token = ToolResultOverrideToken(
            scope="global",
            clearance_level=SafetyLevel.MEDIUM,
            issued_at="2026-07-13T12:00:00Z",
            expires_at=future
        )
        
        assert not token.covers_escalation(SafetyLevel.HIGH)


class TestEscalationLog:
    """Test escalation logging"""
    
    def test_record_escalation(self):
        """LOG: Record escalation"""
        log = SafetyEscalationLog()
        log.record_escalation(
            SafetyLevel.LOW, SafetyLevel.HIGH, "Tool violation"
        )
        
        assert len(log.escalations) == 1
    
    def test_get_current_level(self):
        """LOG: Get current level"""
        log = SafetyEscalationLog()
        log.record_escalation(SafetyLevel.LOW, SafetyLevel.MEDIUM, "Escalation 1")
        log.record_escalation(SafetyLevel.MEDIUM, SafetyLevel.HIGH, "Escalation 2")
        
        current = log.get_current_level(SafetyLevel.LOW)
        assert current == SafetyLevel.HIGH
    
    def test_log_is_monotonic(self):
        """LOG: Verify monotonicity"""
        log = SafetyEscalationLog()
        log.record_escalation(SafetyLevel.LOW, SafetyLevel.MEDIUM, "E1")
        log.record_escalation(SafetyLevel.MEDIUM, SafetyLevel.HIGH, "E2")
        
        assert log.is_monotonic()
    
    def test_log_to_dict(self):
        """LOG: Serialize to dict"""
        log = SafetyEscalationLog()
        log.record_escalation(SafetyLevel.LOW, SafetyLevel.HIGH, "Violation")
        
        d = log.to_dict()
        assert d["count"] == 1
        assert d["is_monotonic"]


class TestEscalationContext:
    """Test escalation context"""
    
    def test_process_escalation_violation(self, safety_violation_envelope):
        """CONTEXT: Process safety violation"""
        ctx = SafetyEscalationContext(
            safety_violation_envelope,
            SafetyLevel.LOW
        )
        
        new_level, escalated, reason, override = ctx.process_escalation()
        
        assert escalated
        assert new_level == SafetyLevel.HIGH
    
    def test_process_no_escalation_success(self, success_envelope):
        """CONTEXT: Process success (no escalation)"""
        ctx = SafetyEscalationContext(
            success_envelope,
            SafetyLevel.LOW
        )
        
        new_level, escalated, reason, override = ctx.process_escalation()
        
        assert not escalated
        assert new_level == SafetyLevel.LOW


class TestMonotonicityInvariant:
    """Test monotonicity invariant"""
    
    def test_escalation_is_monotonic(self, safety_violation_envelope):
        """INVARIANT: Escalation sequence must be monotonic"""
        ctx = SafetyEscalationContext(
            safety_violation_envelope,
            SafetyLevel.LOW
        )
        
        new_level1, _, _, _ = ctx.process_escalation()
        
        # Simulate another escalation
        ctx2 = SafetyEscalationContext(
            safety_violation_envelope,
            new_level1
        )
        new_level2, _, _, _ = ctx2.process_escalation()
        
        # Should be monotonic
        assert SafetyLevel.get_index(new_level1) <= SafetyLevel.get_index(new_level2)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
