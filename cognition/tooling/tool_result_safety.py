"""
Tool Result Safety Escalation
Safety level escalation triggered by tool result violations.

Implements safety escalation rules for tool result violations and
integrates with CEIT-2.3 safety lattice.

Date: 2026-07-13
Version: 1.0
Status: IMPLEMENTATION
"""

from typing import Optional, Dict, List
from .tool_result_envelope import ToolResultEnvelope, ToolResultStatus


class SafetyLevel:
    """Safety level enum"""
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"
    CRITICAL = "Critical"
    
    ALL = [LOW, MEDIUM, HIGH, CRITICAL]
    
    @classmethod
    def is_valid(cls, level: str) -> bool:
        """Check if level is valid"""
        return level in cls.ALL
    
    @classmethod
    def get_index(cls, level: str) -> int:
        """Get numeric index for level"""
        return cls.ALL.index(level)
    
    @classmethod
    def is_higher_or_equal(cls, level1: str, level2: str) -> bool:
        """Check if level1 >= level2"""
        return cls.get_index(level1) >= cls.get_index(level2)


class ToolResultSafetyEscalator:
    """Escalate safety level based on tool result"""
    
    @staticmethod
    def should_escalate(envelope: ToolResultEnvelope) -> bool:
        """Determine if safety escalation should occur"""
        return envelope.status == ToolResultStatus.SAFETY_VIOLATION
    
    @staticmethod
    def get_escalation_target(
        current_level: str,
        envelope: ToolResultEnvelope
    ) -> Optional[str]:
        """Determine target safety level for escalation"""
        if not ToolResultSafetyEscalator.should_escalate(envelope):
            return None
        
        # Safety violations escalate to High
        if current_level == SafetyLevel.LOW:
            return SafetyLevel.HIGH
        elif current_level == SafetyLevel.MEDIUM:
            return SafetyLevel.HIGH
        elif current_level == SafetyLevel.HIGH:
            # Already at High, check if needs Critical
            if envelope.error_code == "TOOL_OUTPUT_UNSAFE":
                return SafetyLevel.CRITICAL
            return SafetyLevel.HIGH
        elif current_level == SafetyLevel.CRITICAL:
            # Stay at Critical
            return SafetyLevel.CRITICAL
        
        return None
    
    @staticmethod
    def escalate_if_needed(
        current_level: str,
        envelope: ToolResultEnvelope
    ) -> tuple:
        """
        Escalate safety level if needed.
        Returns (escalated_level, escalation_occurred, escalation_reason)
        """
        if not ToolResultSafetyEscalator.should_escalate(envelope):
            return current_level, False, None
        
        target_level = ToolResultSafetyEscalator.get_escalation_target(
            current_level, envelope
        )
        
        if target_level is None:
            return current_level, False, None
        
        if target_level == current_level:
            return current_level, False, None
        
        reason = f"Tool result safety violation ({envelope.error_code})"
        return target_level, True, reason


class EscalationValidator:
    """Validate escalation rules"""
    
    @staticmethod
    def is_valid_escalation(from_level: str, to_level: str) -> bool:
        """Check if escalation is valid"""
        if not SafetyLevel.is_valid(from_level) or not SafetyLevel.is_valid(to_level):
            return False
        
        # Can only escalate upwards (or stay same)
        return SafetyLevel.get_index(to_level) >= SafetyLevel.get_index(from_level)
    
    @staticmethod
    def is_monotonic_escalation(levels: List[str]) -> bool:
        """Check if escalation sequence is monotonic"""
        for i in range(len(levels) - 1):
            if not EscalationValidator.is_valid_escalation(levels[i], levels[i+1]):
                return False
        return True
    
    @staticmethod
    def validate_no_reverse_escalation(
        current_level: str,
        proposed_level: str
    ) -> tuple:
        """Validate no reverse escalation occurred"""
        if not SafetyLevel.is_valid(current_level):
            return False, "Invalid current_level"
        if not SafetyLevel.is_valid(proposed_level):
            return False, "Invalid proposed_level"
        
        current_idx = SafetyLevel.get_index(current_level)
        proposed_idx = SafetyLevel.get_index(proposed_level)
        
        if proposed_idx < current_idx:
            return False, f"Reverse escalation detected: {current_level} -> {proposed_level}"
        
        return True, None


class ToolResultOverrideToken:
    """Override token for safety escalation"""
    
    def __init__(
        self,
        scope: str,  # "persona", "tool", "global"
        clearance_level: str,
        issued_at: str,
        expires_at: str,
        tool_id: Optional[str] = None,
        signature: Optional[str] = None
    ):
        self.scope = scope
        self.clearance_level = clearance_level
        self.issued_at = issued_at
        self.expires_at = expires_at
        self.tool_id = tool_id
        self.signature = signature
    
    def is_valid_for_escalation(self) -> bool:
        """Check if token is valid"""
        from datetime import datetime
        
        # Check expiration
        try:
            expires = datetime.fromisoformat(self.expires_at.replace("Z", "+00:00"))
            now = datetime.utcnow().replace(tzinfo=expires.tzinfo)
            if now > expires:
                return False
        except:
            return False
        
        # Check scope validity
        if self.scope not in ["persona", "tool", "global"]:
            return False
        
        # Check clearance level
        if not SafetyLevel.is_valid(self.clearance_level):
            return False
        
        return True
    
    def covers_escalation(
        self,
        target_level: str,
        tool_id: Optional[str] = None
    ) -> bool:
        """Check if token covers the escalation"""
        if not self.is_valid_for_escalation():
            return False
        
        # Check clearance level
        if not SafetyLevel.is_higher_or_equal(self.clearance_level, target_level):
            return False
        
        # Check scope
        if self.scope == "global":
            return True
        elif self.scope == "tool" and tool_id:
            return self.tool_id == tool_id
        elif self.scope == "persona":
            return True
        
        return False


class SafetyEscalationLog:
    """Log of safety escalations"""
    
    def __init__(self):
        self.escalations: List[Dict] = []
    
    def record_escalation(
        self,
        from_level: str,
        to_level: str,
        trigger: str,
        tool_id: Optional[str] = None,
        override_token_used: bool = False
    ):
        """Record a safety escalation"""
        from datetime import datetime
        
        self.escalations.append({
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "from_level": from_level,
            "to_level": to_level,
            "trigger": trigger,
            "tool_id": tool_id,
            "override_token_used": override_token_used
        })
    
    def get_current_level(self, initial_level: str = SafetyLevel.LOW) -> str:
        """Get current safety level based on escalation history"""
        current = initial_level
        for escalation in self.escalations:
            current = escalation["to_level"]
        return current
    
    def is_monotonic(self) -> bool:
        """Check if escalation history is monotonic"""
        levels = [e["to_level"] for e in self.escalations]
        if not levels:
            return True
        return EscalationValidator.is_monotonic_escalation(levels)
    
    def to_dict(self) -> Dict:
        """Convert log to dictionary"""
        return {
            "escalations": self.escalations,
            "count": len(self.escalations),
            "is_monotonic": self.is_monotonic()
        }


class SafetyEscalationContext:
    """Context for safety escalation processing"""
    
    def __init__(
        self,
        envelope: ToolResultEnvelope,
        current_safety_level: str,
        override_token: Optional[ToolResultOverrideToken] = None
    ):
        self.envelope = envelope
        self.current_safety_level = current_safety_level
        self.override_token = override_token
        self.escalation_log = SafetyEscalationLog()
    
    def process_escalation(self) -> tuple:
        """
        Process safety escalation.
        Returns (new_safety_level, escalation_occurred, escalation_reason, override_used)
        """
        new_level, escalation_occurred, reason = ToolResultSafetyEscalator.escalate_if_needed(
            self.current_safety_level,
            self.envelope
        )
        
        if not escalation_occurred:
            return self.current_safety_level, False, None, False
        
        # Record escalation
        self.escalation_log.record_escalation(
            from_level=self.current_safety_level,
            to_level=new_level,
            trigger=reason,
            tool_id=self.envelope.intent_name,
            override_token_used=self.override_token is not None
        )
        
        return new_level, True, reason, self.override_token is not None
