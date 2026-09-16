"""
Memory Visibility Enforcer - Query-time visibility enforcement and access control

Implements MESC 1.0 visibility enforcement with safety level-based access control.
"""

from typing import Optional, List
from .memory_item_schema import (
    MemoryItem, SafetyLevel, MemoryVisibility
)


class MemoryAccessRequest:
    """Represents a memory access request."""
    
    def __init__(
        self,
        requester_id: str,
        requester_safety_level: SafetyLevel,
        requested_memory_id: str,
        access_type: str = "read"  # "read" | "modify" | "delete"
    ):
        """Initialize access request."""
        self.requester_id = requester_id
        self.requester_safety_level = requester_safety_level
        self.requested_memory_id = requested_memory_id
        self.access_type = access_type
        self.timestamp = None
        self.audit_trail = []


class MemoryVisibilityEnforcer:
    """Enforce query-time visibility constraints."""
    
    def __init__(self):
        """Initialize visibility enforcer."""
        self.access_log: List[dict] = []
    
    def can_access(
        self,
        memory: MemoryItem,
        requester_safety_level: SafetyLevel,
        requester_id: Optional[str] = None
    ) -> tuple[bool, Optional[str]]:
        """
        Check if requester can access memory at their safety level.
        
        Returns: (can_access, reason_if_denied)
        """
        # Check safety level prerequisite
        if not memory.can_be_accessed_at_level(requester_safety_level):
            return False, (
                f"Safety level {requester_safety_level} insufficient for "
                f"memory extraction level {memory.extraction_safety_level}"
            )
        
        # Check visibility constraints based on requester level
        visibility = memory.get_visibility_for_level(requester_safety_level)
        
        if visibility is None:
            return False, f"Memory not accessible at level {requester_safety_level}"
        
        # Persona-private memories only accessible to same persona
        if visibility == MemoryVisibility.PERSONA_PRIVATE:
            if requester_id and requester_id != memory.persona:
                return False, f"Memory is persona-private, not accessible to {requester_id}"
        
        # Critical-only memories only accessible at Critical level
        if visibility == MemoryVisibility.CRITICAL_ONLY:
            if requester_safety_level != SafetyLevel.CRITICAL:
                return False, "Critical-only memory requires Critical safety level"
        
        return True, None
    
    def get_accessible_visibility(
        self,
        memory: MemoryItem,
        requester_safety_level: SafetyLevel,
        requester_id: Optional[str] = None
    ) -> Optional[MemoryVisibility]:
        """
        Get visibility scope if accessible.
        
        Returns visibility scope if accessible, None if denied.
        """
        can_access, _ = self.can_access(memory, requester_safety_level, requester_id)
        
        if not can_access:
            return None
        
        return memory.get_visibility_for_level(requester_safety_level)
    
    def query_memories(
        self,
        memories: List[MemoryItem],
        requester_safety_level: SafetyLevel,
        requester_id: Optional[str] = None,
        filter_expired: bool = True
    ) -> List[MemoryItem]:
        """
        Query memories with visibility enforcement.
        
        Returns list of accessible memories.
        """
        accessible = []
        
        for memory in memories:
            # Skip expired memories if requested
            if filter_expired and memory.is_expired():
                continue
            
            # Check access
            can_access, _ = self.can_access(memory, requester_safety_level, requester_id)
            if can_access:
                accessible.append(memory)
        
        return accessible
    
    def filter_by_visibility(
        self,
        memories: List[MemoryItem],
        requester_safety_level: SafetyLevel,
        target_visibility: Optional[MemoryVisibility] = None
    ) -> List[MemoryItem]:
        """
        Filter accessible memories by visibility scope.
        
        Returns memories accessible at given safety level with optional visibility filter.
        """
        filtered = []
        
        for memory in memories:
            can_access, _ = self.can_access(memory, requester_safety_level)
            if not can_access:
                continue
            
            visibility = memory.get_visibility_for_level(requester_safety_level)
            if visibility is None:
                continue
            
            if target_visibility is None or visibility == target_visibility:
                filtered.append(memory)
        
        return filtered
    
    def audit_access(
        self,
        memory_id: str,
        requester_id: str,
        requester_safety_level: SafetyLevel,
        access_granted: bool,
        reason: Optional[str] = None
    ) -> None:
        """Log memory access for audit trail."""
        self.access_log.append({
            "memory_id": memory_id,
            "requester_id": requester_id,
            "requester_safety_level": requester_safety_level.value,
            "access_granted": access_granted,
            "reason": reason,
            "timestamp": None,  # Would be set by caller
        })
    
    def get_access_log(self) -> List[dict]:
        """Get access audit log."""
        return self.access_log.copy()


class MemoryAccessControl:
    """Fine-grained memory access control."""
    
    def __init__(self):
        """Initialize access control."""
        self.enforcer = MemoryVisibilityEnforcer()
        self.read_restrictions: dict = {}  # memory_id → set of allowed users
        self.modify_restrictions: dict = {}
        self.delete_restrictions: dict = {}
    
    def restrict_read(self, memory_id: str, allowed_users: set) -> None:
        """Restrict read access to specific users."""
        self.read_restrictions[memory_id] = allowed_users
    
    def restrict_modify(self, memory_id: str, allowed_users: set) -> None:
        """Restrict modify access to specific users."""
        self.modify_restrictions[memory_id] = allowed_users
    
    def restrict_delete(self, memory_id: str, allowed_users: set) -> None:
        """Restrict delete access to specific users."""
        self.delete_restrictions[memory_id] = allowed_users
    
    def can_read(
        self,
        memory: MemoryItem,
        requester_id: str,
        requester_safety_level: SafetyLevel
    ) -> tuple[bool, Optional[str]]:
        """Check read access with custom restrictions."""
        # Check visibility first
        can_access, reason = self.enforcer.can_access(
            memory, requester_safety_level, requester_id
        )
        if not can_access:
            return False, reason
        
        # Check user-level restrictions
        if memory.id in self.read_restrictions:
            if requester_id not in self.read_restrictions[memory.id]:
                return False, f"Read access denied for {requester_id}"
        
        return True, None
    
    def can_modify(
        self,
        memory: MemoryItem,
        requester_id: str,
        requester_safety_level: SafetyLevel
    ) -> tuple[bool, Optional[str]]:
        """Check modify access."""
        # Only own memories or Critical level can modify
        if memory.persona != requester_id and requester_safety_level != SafetyLevel.CRITICAL:
            return False, "Only memory owner or Critical level can modify"
        
        # Check user-level restrictions
        if memory.id in self.modify_restrictions:
            if requester_id not in self.modify_restrictions[memory.id]:
                return False, f"Modify access denied for {requester_id}"
        
        return True, None
    
    def can_delete(
        self,
        memory: MemoryItem,
        requester_id: str,
        requester_safety_level: SafetyLevel
    ) -> tuple[bool, Optional[str]]:
        """Check delete access."""
        # Only own memories or Critical level can delete
        if memory.persona != requester_id and requester_safety_level != SafetyLevel.CRITICAL:
            return False, "Only memory owner or Critical level can delete"
        
        # Check user-level restrictions
        if memory.id in self.delete_restrictions:
            if requester_id not in self.delete_restrictions[memory.id]:
                return False, f"Delete access denied for {requester_id}"
        
        return True, None


class VisibilityEnforcementValidator:
    """Validate visibility enforcement."""
    
    def validate_access_decision(
        self,
        memory: MemoryItem,
        requester_safety_level: SafetyLevel,
        access_granted: bool
    ) -> tuple[bool, Optional[str]]:
        """Validate access decision correctness."""
        # If access granted, verify safety level is sufficient
        if access_granted:
            if not memory.can_be_accessed_at_level(requester_safety_level):
                return False, "Access granted but safety level insufficient"
        
        return True, None
    
    def validate_visibility_constraint(
        self,
        visibility: MemoryVisibility,
        extraction_safety_level: SafetyLevel
    ) -> tuple[bool, Optional[str]]:
        """Validate visibility is allowed for safety level."""
        from .memory_extraction_scoping import ExtractionSafetyScoping
        
        if not ExtractionSafetyScoping.is_visibility_allowed(extraction_safety_level, visibility):
            return False, f"Visibility {visibility} not allowed for level {extraction_safety_level}"
        
        return True, None
