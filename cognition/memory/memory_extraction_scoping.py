"""
Memory Extraction Scoping - Safety-scoped extraction rules and Persona constraints

Implements MESC 1.0 extraction scoping with safety levels, persona constraints,
and retroactivity safeguards.
"""

from dataclasses import dataclass, field
from typing import Optional, List, Dict
from .memory_item_schema import (
    MemoryItem, MemoryType, SafetyLevel, MemoryVisibility, ComplianceFlag
)


@dataclass
class PersonaMemoryConfig:
    """Memory configuration for a persona."""
    max_items: int = 1000
    allowed_types: List[MemoryType] = field(default_factory=lambda: [
        MemoryType.FACT, MemoryType.PREFERENCE, MemoryType.CONSTRAINT, MemoryType.OBSERVATION
    ])
    retention_days: int = 365
    read_permission: str = "self"  # "self" | "peers" | "all"
    max_content_length: int = 5000
    
    def is_type_allowed(self, mem_type: MemoryType) -> bool:
        """Check if memory type is allowed for this persona."""
        return mem_type in self.allowed_types
    
    def get_max_content_length(self) -> int:
        """Get max content length for persona."""
        return self.max_content_length


@dataclass
class ExtractionSafetyScoping:
    """Rules for safety-scoped extraction."""
    
    # Mapping: extraction_safety_level → allowed visibility levels
    VISIBILITY_MAPPING = {
        SafetyLevel.LOW: [MemoryVisibility.PUBLIC],
        SafetyLevel.MEDIUM: [MemoryVisibility.PUBLIC, MemoryVisibility.PERSONA_PRIVATE],
        SafetyLevel.HIGH: [MemoryVisibility.PUBLIC, MemoryVisibility.PERSONA_PRIVATE, MemoryVisibility.CRITICAL_ONLY],
        SafetyLevel.CRITICAL: [MemoryVisibility.PUBLIC, MemoryVisibility.PERSONA_PRIVATE, MemoryVisibility.CRITICAL_ONLY],
    }
    
    @staticmethod
    def get_allowed_visibilities(safety_level: SafetyLevel) -> List[MemoryVisibility]:
        """Get allowed visibility levels for given safety level."""
        return ExtractionSafetyScoping.VISIBILITY_MAPPING.get(
            safety_level, 
            [MemoryVisibility.PUBLIC]
        )
    
    @staticmethod
    def is_visibility_allowed(safety_level: SafetyLevel, visibility: MemoryVisibility) -> bool:
        """Check if visibility is allowed for safety level."""
        allowed = ExtractionSafetyScoping.get_allowed_visibilities(safety_level)
        return visibility in allowed
    
    @staticmethod
    def determine_visibility_for_level(safety_level: SafetyLevel) -> MemoryVisibility:
        """Determine most restrictive visibility for safety level."""
        if safety_level == SafetyLevel.LOW:
            return MemoryVisibility.PUBLIC
        elif safety_level == SafetyLevel.MEDIUM:
            return MemoryVisibility.PERSONA_PRIVATE
        elif safety_level in (SafetyLevel.HIGH, SafetyLevel.CRITICAL):
            return MemoryVisibility.CRITICAL_ONLY
        else:
            return MemoryVisibility.PUBLIC


class MemoryExtractionScoper:
    """Enforce safety-scoped memory extraction rules."""
    
    def __init__(self, persona_id: str, persona_config: Optional[PersonaMemoryConfig] = None):
        """Initialize scoper for persona."""
        self.persona_id = persona_id
        self.persona_config = persona_config or PersonaMemoryConfig()
        self.extracted_items: List[MemoryItem] = []
    
    def can_extract_memory(
        self,
        mem_type: MemoryType,
        extraction_safety_level: SafetyLevel,
        compliance_flags: List[ComplianceFlag]
    ) -> tuple[bool, Optional[str]]:
        """
        Check if memory can be extracted.
        
        Returns: (can_extract, error_message)
        """
        # Check item count limit
        if len(self.extracted_items) >= self.persona_config.max_items:
            return False, f"Persona memory limit reached ({self.persona_config.max_items})"
        
        # Check type is allowed
        if not self.persona_config.is_type_allowed(mem_type):
            return False, f"Memory type {mem_type} not allowed for persona"
        
        # Check safety level allows extraction
        allowed_visibilities = ExtractionSafetyScoping.get_allowed_visibilities(extraction_safety_level)
        if not allowed_visibilities:
            return False, f"No visibility allowed for safety level {extraction_safety_level}"
        
        return True, None
    
    def extract_memory(
        self,
        mem_type: MemoryType,
        content: str,
        confidence: float,
        extraction_safety_level: SafetyLevel,
        compliance_flags: List[ComplianceFlag],
        source_trace: Optional[str] = None,
        ttl_seconds: Optional[int] = None,
        session_id: Optional[str] = None,
        conversation_turn: Optional[int] = None,
    ) -> tuple[Optional[MemoryItem], Optional[str]]:
        """
        Extract memory with safety scoping.
        
        Returns: (memory_item, error_message)
        """
        # Validate extraction eligibility
        can_extract, error_msg = self.can_extract_memory(
            mem_type, extraction_safety_level, compliance_flags
        )
        if not can_extract:
            return None, error_msg
        
        # Determine visibility from safety level
        visibility = ExtractionSafetyScoping.determine_visibility_for_level(extraction_safety_level)
        
        # Create memory item
        memory = MemoryItem(
            source_trace=source_trace or "",
            persona=self.persona_id,
            type=mem_type,
            content=content,
            confidence=confidence,
            extraction_safety_level=extraction_safety_level,
            visibility=visibility,
            extraction_compliance_flags=compliance_flags,
            ttl_seconds=ttl_seconds,
            session_id=session_id,
            conversation_turn=conversation_turn,
        )
        
        self.extracted_items.append(memory)
        return memory, None
    
    def get_extraction_count(self) -> int:
        """Get number of extracted memories."""
        return len(self.extracted_items)
    
    def get_extracted_items(self) -> List[MemoryItem]:
        """Get all extracted items."""
        return self.extracted_items.copy()


class SafetyEscalationRetroactivityGuard:
    """
    Guard against retroactive changes to memory safety scope.
    
    Ensures that extraction_safety_level and visibility remain fixed
    at extraction time, even if safety levels escalate during execution.
    """
    
    def __init__(self):
        """Initialize retroactivity guard."""
        self.immutable_fields = {"extraction_safety_level", "visibility"}
        self.extraction_records: List[Dict] = []
    
    def record_extraction(
        self,
        memory_id: str,
        extraction_safety_level: SafetyLevel,
        visibility: MemoryVisibility,
        timestamp: str
    ) -> None:
        """Record memory extraction with immutable safety/visibility."""
        self.extraction_records.append({
            "memory_id": memory_id,
            "extraction_safety_level": extraction_safety_level,
            "visibility": visibility,
            "timestamp": timestamp,
        })
    
    def is_field_immutable(self, field_name: str) -> bool:
        """Check if field is immutable after extraction."""
        return field_name in self.immutable_fields
    
    def validate_no_modification(
        self,
        memory_id: str,
        extraction_safety_level: SafetyLevel,
        visibility: MemoryVisibility
    ) -> tuple[bool, Optional[str]]:
        """
        Validate that extraction safety/visibility haven't changed.
        
        Returns: (is_valid, error_message)
        """
        record = next(
            (r for r in self.extraction_records if r["memory_id"] == memory_id),
            None
        )
        
        if not record:
            return True, None  # No record to validate against
        
        if record["extraction_safety_level"] != extraction_safety_level:
            return False, (
                f"extraction_safety_level modified: "
                f"{record['extraction_safety_level']} → {extraction_safety_level}"
            )
        
        if record["visibility"] != visibility:
            return False, (
                f"visibility modified: {record['visibility']} → {visibility}"
            )
        
        return True, None


class MemoryExtractionScopingValidator:
    """Validate memory extraction scoping."""
    
    def validate_scoping(
        self,
        memory: MemoryItem,
        persona_config: PersonaMemoryConfig
    ) -> tuple[bool, Optional[str]]:
        """
        Validate memory extraction scoping.
        
        Returns: (is_valid, error_message)
        """
        # Check type is allowed
        if not persona_config.is_type_allowed(memory.type):
            return False, f"Memory type {memory.type} not allowed"
        
        # Check visibility is allowed for safety level
        if not ExtractionSafetyScoping.is_visibility_allowed(
            memory.extraction_safety_level,
            memory.visibility
        ):
            return False, (
                f"Visibility {memory.visibility} not allowed for "
                f"safety level {memory.extraction_safety_level}"
            )
        
        # Check content length
        if len(memory.content) > persona_config.get_max_content_length():
            return False, f"Content exceeds max length ({persona_config.get_max_content_length()})"
        
        return True, None
    
    def validate_safety_level_consistency(
        self,
        extraction_safety_level: SafetyLevel,
        visibility: MemoryVisibility
    ) -> tuple[bool, Optional[str]]:
        """Validate safety level and visibility consistency."""
        if not ExtractionSafetyScoping.is_visibility_allowed(extraction_safety_level, visibility):
            return False, (
                f"Visibility {visibility} not allowed for safety level {extraction_safety_level}"
            )
        
        return True, None
