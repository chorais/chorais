"""
Memory Item Schema (MESC 1.0) - Extended schema with safety scoping and compliance

Defines the extended memory item schema with safety levels, visibility constraints,
and compliance tagging for deterministic memory extraction.
"""

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Optional, List, Set
from uuid import UUID, uuid4
import json


class MemoryType(str, Enum):
    """Type of memory item."""
    FACT = "fact"
    PREFERENCE = "preference"
    CONSTRAINT = "constraint"
    OBSERVATION = "observation"


class SafetyLevel(str, Enum):
    """Safety classification at extraction time."""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"
    
    def get_index(self) -> int:
        """Get numeric ordering (0=lowest, 3=highest)."""
        levels = {
            SafetyLevel.LOW: 0,
            SafetyLevel.MEDIUM: 1,
            SafetyLevel.HIGH: 2,
            SafetyLevel.CRITICAL: 3,
        }
        return levels.get(self, -1)
    
    def is_higher_or_equal(self, other: "SafetyLevel") -> bool:
        """Check if this level is higher or equal."""
        return self.get_index() >= other.get_index()


class MemoryVisibility(str, Enum):
    """Memory item visibility scope."""
    PUBLIC = "public"
    PERSONA_PRIVATE = "persona_private"
    CRITICAL_ONLY = "critical_only"


class ComplianceFlag(str, Enum):
    """Compliance tagging options."""
    GDPR = "GDPR"
    CCPA = "CCPA"
    HIPAA = "HIPAA"
    PII = "PII"


@dataclass
class MemoryItem:
    """Extended memory item with safety scoping and compliance."""
    
    id: str = field(default_factory=lambda: str(uuid4()))
    source_trace: str = ""  # Trace hash from CIC
    persona: str = ""  # Persona ID
    timestamp: str = field(default_factory=lambda: datetime.now().isoformat() + "Z")
    type: MemoryType = MemoryType.FACT
    content: str = ""
    confidence: float = 0.85
    
    # Safety scoping (fixed at extraction time)
    extraction_safety_level: SafetyLevel = SafetyLevel.LOW
    visibility: MemoryVisibility = MemoryVisibility.PUBLIC
    
    # Compliance tagging
    extraction_compliance_flags: List[ComplianceFlag] = field(default_factory=list)
    
    # Optional fields
    ttl_seconds: Optional[int] = None
    session_id: Optional[str] = None
    conversation_turn: Optional[int] = None
    tool_call_id: Optional[str] = None
    
    def __post_init__(self):
        """Validate memory item after initialization."""
        self._validate_confidence()
        self._validate_content_length()
        self._validate_extraction_safety_level()
        self._validate_visibility_consistency()
    
    def _validate_confidence(self):
        """Validate confidence is in [0.0, 1.0]."""
        if not (0.0 <= self.confidence <= 1.0):
            raise ValueError(f"confidence must be in [0.0, 1.0], got {self.confidence}")
    
    def _validate_content_length(self):
        """Validate content is not empty and not excessively long."""
        if not self.content:
            raise ValueError("content cannot be empty")
        if len(self.content) > 5000:
            raise ValueError(f"content exceeds maximum length (5000 chars), got {len(self.content)}")
    
    def _validate_extraction_safety_level(self):
        """Validate extraction safety level is set."""
        if self.extraction_safety_level is None:
            raise ValueError("extraction_safety_level must be set")
    
    def _validate_visibility_consistency(self):
        """Validate visibility is consistent with extraction safety level."""
        if not isinstance(self.visibility, MemoryVisibility):
            raise ValueError(f"visibility must be MemoryVisibility, got {type(self.visibility)}")
    
    def can_be_accessed_at_level(self, query_safety_level: SafetyLevel) -> bool:
        """
        Check if memory can be accessed at given safety level.
        
        Query safety must be >= extraction safety to access.
        """
        return query_safety_level.is_higher_or_equal(self.extraction_safety_level)
    
    def get_visibility_for_level(self, query_safety_level: SafetyLevel) -> Optional[MemoryVisibility]:
        """
        Get visibility scope if accessible at given safety level.
        
        Returns visibility if accessible, None if denied.
        """
        if not self.can_be_accessed_at_level(query_safety_level):
            return None
        
        return self.visibility
    
    def is_expired(self) -> bool:
        """Check if memory item has expired based on TTL."""
        if self.ttl_seconds is None:
            return False

        extraction_time = datetime.fromisoformat(self.timestamp.replace("Z", "+00:00"))
        current_time = datetime.now(extraction_time.tzinfo)
        age_seconds = (current_time - extraction_time).total_seconds()
        
        return age_seconds > self.ttl_seconds
    
    def has_compliance_flag(self, flag: ComplianceFlag) -> bool:
        """Check if memory has compliance flag."""
        return flag in self.extraction_compliance_flags
    
    def to_dict(self) -> dict:
        """Serialize memory item to dictionary."""
        return {
            "id": self.id,
            "source_trace": self.source_trace,
            "persona": self.persona,
            "timestamp": self.timestamp,
            "type": self.type.value,
            "content": self.content,
            "confidence": self.confidence,
            "extraction_safety_level": self.extraction_safety_level.value,
            "visibility": self.visibility.value,
            "extraction_compliance_flags": [f.value for f in self.extraction_compliance_flags],
            "ttl_seconds": self.ttl_seconds,
            "session_id": self.session_id,
            "conversation_turn": self.conversation_turn,
            "tool_call_id": self.tool_call_id,
        }
    
    def to_json(self) -> str:
        """Serialize memory item to JSON."""
        return json.dumps(self.to_dict(), sort_keys=True)


class MemoryItemBuilder:
    """Builder pattern for constructing MemoryItems."""
    
    def __init__(self):
        """Initialize builder with defaults."""
        self.id = str(uuid4())
        self.source_trace = ""
        self.persona = ""
        self.timestamp = datetime.now().isoformat() + "Z"
        self.type = MemoryType.FACT
        self.content = ""
        self.confidence = 0.85
        self.extraction_safety_level = SafetyLevel.LOW
        self.visibility = MemoryVisibility.PUBLIC
        self.extraction_compliance_flags: List[ComplianceFlag] = []
        self.ttl_seconds: Optional[int] = None
        self.session_id: Optional[str] = None
        self.conversation_turn: Optional[int] = None
        self.tool_call_id: Optional[str] = None
    
    def with_id(self, id: str) -> "MemoryItemBuilder":
        """Set memory ID."""
        self.id = id
        return self
    
    def with_source_trace(self, trace: str) -> "MemoryItemBuilder":
        """Set source trace hash."""
        self.source_trace = trace
        return self
    
    def with_persona(self, persona: str) -> "MemoryItemBuilder":
        """Set persona ID."""
        self.persona = persona
        return self
    
    def with_type(self, mem_type: MemoryType) -> "MemoryItemBuilder":
        """Set memory type."""
        self.type = mem_type
        return self
    
    def with_content(self, content: str) -> "MemoryItemBuilder":
        """Set memory content."""
        self.content = content
        return self
    
    def with_confidence(self, confidence: float) -> "MemoryItemBuilder":
        """Set confidence score."""
        self.confidence = confidence
        return self
    
    def with_extraction_safety(self, level: SafetyLevel) -> "MemoryItemBuilder":
        """Set extraction safety level."""
        self.extraction_safety_level = level
        return self
    
    def with_visibility(self, visibility: MemoryVisibility) -> "MemoryItemBuilder":
        """Set visibility scope."""
        self.visibility = visibility
        return self
    
    def with_compliance_flags(self, flags: List[ComplianceFlag]) -> "MemoryItemBuilder":
        """Set compliance flags."""
        self.extraction_compliance_flags = flags
        return self
    
    def with_ttl(self, ttl_seconds: int) -> "MemoryItemBuilder":
        """Set TTL in seconds."""
        self.ttl_seconds = ttl_seconds
        return self
    
    def with_session_id(self, session_id: str) -> "MemoryItemBuilder":
        """Set session ID."""
        self.session_id = session_id
        return self
    
    def with_conversation_turn(self, turn: int) -> "MemoryItemBuilder":
        """Set conversation turn number."""
        self.conversation_turn = turn
        return self
    
    def build(self) -> MemoryItem:
        """Build the memory item."""
        return MemoryItem(
            id=self.id,
            source_trace=self.source_trace,
            persona=self.persona,
            timestamp=self.timestamp,
            type=self.type,
            content=self.content,
            confidence=self.confidence,
            extraction_safety_level=self.extraction_safety_level,
            visibility=self.visibility,
            extraction_compliance_flags=self.extraction_compliance_flags,
            ttl_seconds=self.ttl_seconds,
            session_id=self.session_id,
            conversation_turn=self.conversation_turn,
            tool_call_id=self.tool_call_id,
        )
