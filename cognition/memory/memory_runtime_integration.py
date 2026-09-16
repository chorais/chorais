"""
Memory Runtime Integration - Integrate MESC 1.0 with ELEC 1.0 and EE-1.0

Integrates memory extraction safety scoping with runtime execution layer.
"""

from typing import Optional, List, Dict
from dataclasses import dataclass, field
from .memory_item_schema import MemoryItem, SafetyLevel, ComplianceFlag
from .memory_extraction_scoping import MemoryExtractionScoper, PersonaMemoryConfig
from .memory_visibility_enforcer import MemoryVisibilityEnforcer, MemoryAccessControl
from .memory_compliance_tags import ComplianceEnforcer, ComplianceAuditTrail


@dataclass
class MemoryExtractionLogEntry:
    """Log entry for memory extraction event."""
    memory_id: str
    persona_id: str
    extraction_safety_level: SafetyLevel
    visibility: str
    compliance_flags: List[str]
    source_trace: str
    timestamp: str
    success: bool
    reason: Optional[str] = None


@dataclass
class MemoryVisibilityLogEntry:
    """Log entry for memory visibility query."""
    memory_id: str
    requester_id: str
    requester_safety_level: SafetyLevel
    access_granted: bool
    visibility_scope: Optional[str] = None
    timestamp: str = ""


@dataclass
class ComplianceTagLogEntry:
    """Log entry for compliance tagging."""
    memory_id: str
    action: str  # "tag", "verify", "enforce"
    compliance_flags: List[str]
    result: bool
    details: Optional[str] = None
    timestamp: str = ""


class MemoryGateExecutor:
    """Execute memory gate as part of ELEC 1.0."""
    
    def __init__(self):
        """Initialize memory gate executor."""
        self.extraction_log: List[MemoryExtractionLogEntry] = []
        self.visibility_log: List[MemoryVisibilityLogEntry] = []
        self.compliance_log: List[ComplianceTagLogEntry] = []
        
        self.extractors: Dict[str, MemoryExtractionScoper] = {}
        self.visibility_enforcer = MemoryVisibilityEnforcer()
        self.access_control = MemoryAccessControl()
        self.compliance_enforcer = ComplianceEnforcer()
        self.compliance_audit = ComplianceAuditTrail()
    
    def register_persona(
        self,
        persona_id: str,
        config: Optional[PersonaMemoryConfig] = None
    ) -> None:
        """Register persona with memory configuration."""
        if persona_id not in self.extractors:
            self.extractors[persona_id] = MemoryExtractionScoper(persona_id, config)
    
    def extract_memory(
        self,
        persona_id: str,
        mem_type: str,
        content: str,
        confidence: float,
        extraction_safety_level: SafetyLevel,
        compliance_flags: List[ComplianceFlag],
        source_trace: Optional[str] = None,
        session_id: Optional[str] = None,
        conversation_turn: Optional[int] = None,
    ) -> tuple[Optional[MemoryItem], Optional[str]]:
        """
        Extract memory through memory gate.
        
        Returns: (memory_item, error_message)
        """
        # Ensure persona registered
        if persona_id not in self.extractors:
            self.register_persona(persona_id)
        
        extractor = self.extractors[persona_id]
        
        # Import MemoryType here to avoid circular imports
        from .memory_item_schema import MemoryType
        
        # Convert string to enum
        try:
            mem_type_enum = MemoryType[mem_type.upper()]
        except KeyError:
            return None, f"Invalid memory type: {mem_type}"
        
        # Extract memory
        memory, error = extractor.extract_memory(
            mem_type=mem_type_enum,
            content=content,
            confidence=confidence,
            extraction_safety_level=extraction_safety_level,
            compliance_flags=compliance_flags,
            source_trace=source_trace,
            ttl_seconds=None,
            session_id=session_id,
            conversation_turn=conversation_turn,
        )
        
        # Log extraction
        log_entry = MemoryExtractionLogEntry(
            memory_id=memory.id if memory else "",
            persona_id=persona_id,
            extraction_safety_level=extraction_safety_level,
            visibility=memory.visibility.value if memory else "",
            compliance_flags=[f.value for f in compliance_flags],
            source_trace=source_trace or "",
            timestamp="",
            success=memory is not None,
            reason=error
        )
        self.extraction_log.append(log_entry)
        
        return memory, error
    
    def query_memory(
        self,
        memory_id: str,
        memory: MemoryItem,
        requester_id: str,
        requester_safety_level: SafetyLevel
    ) -> tuple[bool, Optional[str]]:
        """
        Query memory with visibility enforcement.
        
        Returns: (can_access, reason_if_denied)
        """
        # Check access
        can_access, reason = self.visibility_enforcer.can_access(
            memory, requester_safety_level, requester_id
        )
        
        # Log access attempt
        visibility_scope = None
        if can_access:
            visibility_scope = memory.get_visibility_for_level(requester_safety_level).value
        
        log_entry = MemoryVisibilityLogEntry(
            memory_id=memory_id,
            requester_id=requester_id,
            requester_safety_level=requester_safety_level,
            access_granted=can_access,
            visibility_scope=visibility_scope,
            timestamp=""
        )
        self.visibility_log.append(log_entry)
        
        return can_access, reason
    
    def export_memory(
        self,
        memory: MemoryItem,
        requester_id: str,
        requester_safety_level: SafetyLevel
    ) -> tuple[bool, Optional[str]]:
        """
        Export memory with compliance enforcement.
        
        Returns: (can_export, reason_if_denied)
        """
        # Check visibility access first
        can_access, reason = self.visibility_enforcer.can_access(
            memory, requester_safety_level, requester_id
        )
        
        if not can_access:
            return False, f"Cannot access memory: {reason}"
        
        # Check compliance allows export
        can_export, reason = self.compliance_enforcer.can_export(memory)
        
        if not can_export:
            return False, f"Compliance prevents export: {reason}"
        
        return True, None
    
    def delete_memory(
        self,
        memory: MemoryItem,
        requester_id: str,
        requester_safety_level: SafetyLevel
    ) -> tuple[bool, Optional[str]]:
        """
        Delete memory with compliance enforcement.
        
        Returns: (can_delete, reason_if_denied)
        """
        # Check access (only owner or Critical)
        can_access, reason = self.access_control.can_delete(
            memory, requester_id, requester_safety_level
        )
        
        if not can_access:
            return False, reason
        
        # Check compliance allows deletion
        can_delete, reason = self.compliance_enforcer.can_delete(memory)
        
        if not can_delete:
            return False, f"Compliance prevents deletion: {reason}"
        
        return True, None
    
    def get_extraction_log(self) -> List[MemoryExtractionLogEntry]:
        """Get memory extraction log."""
        return self.extraction_log.copy()
    
    def get_visibility_log(self) -> List[MemoryVisibilityLogEntry]:
        """Get memory visibility query log."""
        return self.visibility_log.copy()
    
    def get_compliance_log(self) -> List[ComplianceTagLogEntry]:
        """Get compliance tag log."""
        return self.compliance_log.copy()


class ExecutionEnvelopeExtension:
    """
    Extensions to EE-1.0 (Execution Envelope) for MESC 1.0.
    
    Adds:
    - memory_extraction_log: List of extraction events
    - memory_visibility_log: List of visibility queries
    - compliance_tag_log: List of compliance tagging
    """
    
    @staticmethod
    def create_memory_extraction_section(
        gate_executor: MemoryGateExecutor
    ) -> Dict:
        """Create memory extraction section for EE-1.0."""
        return {
            "memory_extraction_events": len(gate_executor.extraction_log),
            "extraction_log": [
                {
                    "memory_id": entry.memory_id,
                    "persona_id": entry.persona_id,
                    "extraction_safety_level": entry.extraction_safety_level.value,
                    "visibility": entry.visibility,
                    "compliance_flags": entry.compliance_flags,
                    "success": entry.success,
                    "reason": entry.reason,
                }
                for entry in gate_executor.extraction_log
            ]
        }
    
    @staticmethod
    def create_memory_visibility_section(
        gate_executor: MemoryGateExecutor
    ) -> Dict:
        """Create memory visibility section for EE-1.0."""
        return {
            "memory_visibility_events": len(gate_executor.visibility_log),
            "visibility_log": [
                {
                    "memory_id": entry.memory_id,
                    "requester_id": entry.requester_id,
                    "requester_safety_level": entry.requester_safety_level.value,
                    "access_granted": entry.access_granted,
                    "visibility_scope": entry.visibility_scope,
                }
                for entry in gate_executor.visibility_log
            ]
        }
    
    @staticmethod
    def create_compliance_section(
        gate_executor: MemoryGateExecutor
    ) -> Dict:
        """Create compliance section for EE-1.0."""
        return {
            "compliance_tag_events": len(gate_executor.compliance_log),
            "compliance_tag_log": [
                {
                    "memory_id": entry.memory_id,
                    "action": entry.action,
                    "compliance_flags": entry.compliance_flags,
                    "result": entry.result,
                    "details": entry.details,
                }
                for entry in gate_executor.compliance_log
            ]
        }


class MemoryRuntimeValidator:
    """Validate memory runtime integration."""
    
    def validate_extraction_log_entry(
        self,
        entry: MemoryExtractionLogEntry
    ) -> tuple[bool, Optional[str]]:
        """Validate extraction log entry."""
        if not entry.memory_id:
            return False, "memory_id is required"
        
        if not entry.persona_id:
            return False, "persona_id is required"
        
        return True, None
    
    def validate_visibility_log_entry(
        self,
        entry: MemoryVisibilityLogEntry
    ) -> tuple[bool, Optional[str]]:
        """Validate visibility log entry."""
        if not entry.memory_id:
            return False, "memory_id is required"
        
        if not entry.requester_id:
            return False, "requester_id is required"
        
        if entry.access_granted and entry.visibility_scope is None:
            return False, "visibility_scope required when access_granted=True"
        
        if not entry.access_granted and entry.visibility_scope is not None:
            return False, "visibility_scope should be None when access_granted=False"
        
        return True, None
    
    def validate_compliance_log_entry(
        self,
        entry: ComplianceTagLogEntry
    ) -> tuple[bool, Optional[str]]:
        """Validate compliance log entry."""
        if not entry.memory_id:
            return False, "memory_id is required"
        
        if not entry.action:
            return False, "action is required"
        
        valid_actions = ["tag", "verify", "enforce"]
        if entry.action not in valid_actions:
            return False, f"action must be one of {valid_actions}"
        
        return True, None
