"""
Memory Compliance Tagging - GDPR, CCPA, HIPAA, PII tagging and enforcement

Implements MESC 1.0 compliance tagging with regulatory requirements.
"""

from typing import Optional, List, Set
from dataclasses import dataclass, field
from .memory_item_schema import MemoryItem, ComplianceFlag


@dataclass
class ComplianceRequirement:
    """Compliance requirement for a flag."""
    flag: ComplianceFlag
    retention_max_days: Optional[int]  # None = indefinite
    export_allowed: bool = True
    deletion_allowed: bool = True
    anonymization_required: bool = False
    description: str = ""


class ComplianceRequirementRegistry:
    """Registry of compliance requirements."""
    
    REQUIREMENTS = {
        ComplianceFlag.GDPR: ComplianceRequirement(
            flag=ComplianceFlag.GDPR,
            retention_max_days=365,
            export_allowed=True,
            deletion_allowed=True,
            anonymization_required=False,
            description="GDPR Right to be Forgotten - max 1 year retention"
        ),
        ComplianceFlag.CCPA: ComplianceRequirement(
            flag=ComplianceFlag.CCPA,
            retention_max_days=None,
            export_allowed=True,
            deletion_allowed=True,
            anonymization_required=True,
            description="CCPA Right to Delete - anonymization required"
        ),
        ComplianceFlag.HIPAA: ComplianceRequirement(
            flag=ComplianceFlag.HIPAA,
            retention_max_days=None,
            export_allowed=False,
            deletion_allowed=True,
            anonymization_required=False,
            description="HIPAA Protected Health Information - no export"
        ),
        ComplianceFlag.PII: ComplianceRequirement(
            flag=ComplianceFlag.PII,
            retention_max_days=365,
            export_allowed=False,
            deletion_allowed=True,
            anonymization_required=True,
            description="Personally Identifiable Information"
        ),
    }
    
    @classmethod
    def get_requirement(cls, flag: ComplianceFlag) -> Optional[ComplianceRequirement]:
        """Get compliance requirement for flag."""
        return cls.REQUIREMENTS.get(flag)
    
    @classmethod
    def get_all_requirements(cls) -> List[ComplianceRequirement]:
        """Get all compliance requirements."""
        return list(cls.REQUIREMENTS.values())


class MemoryComplianceTagger:
    """Tag memories with compliance flags."""
    
    def __init__(self):
        """Initialize compliance tagger."""
        self.registry = ComplianceRequirementRegistry()
        self.tagged_memories: List[str] = []  # memory IDs
    
    def add_compliance_flag(
        self,
        memory: MemoryItem,
        flag: ComplianceFlag
    ) -> tuple[bool, Optional[str]]:
        """
        Add compliance flag to memory.
        
        Returns: (success, error_message)
        """
        # Check flag is valid
        requirement = self.registry.get_requirement(flag)
        if requirement is None:
            return False, f"Invalid compliance flag: {flag}"
        
        # Add flag if not already present
        if flag not in memory.extraction_compliance_flags:
            memory.extraction_compliance_flags.append(flag)
        
        return True, None
    
    def has_compliance_requirement(
        self,
        memory: MemoryItem,
        requirement_name: str
    ) -> bool:
        """
        Check if memory has compliance requirement.
        
        requirement_name: "gdpr", "ccpa", "hipaa", "pii"
        """
        flag_map = {
            "gdpr": ComplianceFlag.GDPR,
            "ccpa": ComplianceFlag.CCPA,
            "hipaa": ComplianceFlag.HIPAA,
            "pii": ComplianceFlag.PII,
        }
        
        flag = flag_map.get(requirement_name.lower())
        if flag is None:
            return False
        
        return memory.has_compliance_flag(flag)
    
    def get_most_restrictive_requirement(
        self,
        memory: MemoryItem
    ) -> Optional[ComplianceRequirement]:
        """Get most restrictive compliance requirement."""
        requirements = [
            self.registry.get_requirement(flag)
            for flag in memory.extraction_compliance_flags
        ]
        
        # Filter None values
        requirements = [r for r in requirements if r is not None]
        
        if not requirements:
            return None
        
        # Most restrictive: no export, no deletion, or shortest retention
        most_restrictive = requirements[0]
        
        for req in requirements[1:]:
            # Prefer no export
            if not req.export_allowed and most_restrictive.export_allowed:
                most_restrictive = req
            
            # Prefer shorter retention
            if (req.retention_max_days is not None and 
                most_restrictive.retention_max_days is not None):
                if req.retention_max_days < most_restrictive.retention_max_days:
                    most_restrictive = req
        
        return most_restrictive


class ComplianceEnforcer:
    """Enforce compliance requirements."""
    
    def __init__(self):
        """Initialize compliance enforcer."""
        self.registry = ComplianceRequirementRegistry()
    
    def can_export(self, memory: MemoryItem) -> tuple[bool, Optional[str]]:
        """Check if memory can be exported."""
        for flag in memory.extraction_compliance_flags:
            req = self.registry.get_requirement(flag)
            if req and not req.export_allowed:
                return False, f"{flag} memory cannot be exported"
        
        return True, None
    
    def can_delete(self, memory: MemoryItem) -> tuple[bool, Optional[str]]:
        """Check if memory can be deleted."""
        for flag in memory.extraction_compliance_flags:
            req = self.registry.get_requirement(flag)
            if req and not req.deletion_allowed:
                return False, f"{flag} memory cannot be deleted"
        
        return True, None
    
    def requires_anonymization(self, memory: MemoryItem) -> bool:
        """Check if memory requires anonymization."""
        for flag in memory.extraction_compliance_flags:
            req = self.registry.get_requirement(flag)
            if req and req.anonymization_required:
                return True
        
        return False
    
    def check_retention_compliance(self, memory: MemoryItem) -> tuple[bool, Optional[str]]:
        """Check if memory complies with retention policies."""
        from datetime import datetime, timedelta
        
        # Get most restrictive retention requirement
        max_retention_days = None
        
        for flag in memory.extraction_compliance_flags:
            req = self.registry.get_requirement(flag)
            if req and req.retention_max_days is not None:
                if max_retention_days is None:
                    max_retention_days = req.retention_max_days
                else:
                    max_retention_days = min(max_retention_days, req.retention_max_days)
        
        if max_retention_days is None:
            return True, None  # No retention limit
        
        # Check age
        extraction_time = datetime.fromisoformat(memory.timestamp.replace("Z", "+00:00"))
        current_time = datetime.now(extraction_time.tzinfo)
        age_days = (current_time - extraction_time).days
        
        if age_days > max_retention_days:
            return False, f"Memory exceeds retention limit ({age_days}d > {max_retention_days}d)"
        
        return True, None


class ComplianceAuditTrail:
    """Maintain compliance audit trail."""
    
    def __init__(self):
        """Initialize audit trail."""
        self.events: List[dict] = []
    
    def record_compliance_action(
        self,
        memory_id: str,
        action: str,  # "tag", "export", "delete", "anonymize"
        flags: List[ComplianceFlag],
        result: bool,
        details: Optional[str] = None
    ) -> None:
        """Record compliance-related action."""
        self.events.append({
            "memory_id": memory_id,
            "action": action,
            "flags": [f.value for f in flags],
            "result": result,
            "details": details,
            "timestamp": None,  # Set by caller
        })
    
    def record_export_request(
        self,
        memory_id: str,
        requester_id: str,
        allowed: bool
    ) -> None:
        """Record export request."""
        self.events.append({
            "event": "export_request",
            "memory_id": memory_id,
            "requester_id": requester_id,
            "allowed": allowed,
        })
    
    def record_deletion_request(
        self,
        memory_id: str,
        requester_id: str,
        allowed: bool,
        reason: Optional[str] = None
    ) -> None:
        """Record deletion request."""
        self.events.append({
            "event": "deletion_request",
            "memory_id": memory_id,
            "requester_id": requester_id,
            "allowed": allowed,
            "reason": reason,
        })
    
    def get_audit_trail(self) -> List[dict]:
        """Get complete audit trail."""
        return self.events.copy()


class ComplianceValidator:
    """Validate compliance tagging and enforcement."""
    
    def validate_compliance_flags(
        self,
        flags: List[ComplianceFlag]
    ) -> tuple[bool, Optional[str]]:
        """Validate compliance flags are valid."""
        registry = ComplianceRequirementRegistry()
        
        for flag in flags:
            if registry.get_requirement(flag) is None:
                return False, f"Invalid compliance flag: {flag}"
        
        return True, None
    
    def validate_compliance_consistency(
        self,
        memory: MemoryItem
    ) -> tuple[bool, Optional[str]]:
        """Validate memory compliance tagging is consistent."""
        # Check all flags are valid
        valid, error = self.validate_compliance_flags(memory.extraction_compliance_flags)
        if not valid:
            return False, error
        
        # Check HIPAA memories are not exported
        if memory.has_compliance_flag(ComplianceFlag.HIPAA):
            enforcer = ComplianceEnforcer()
            can_export, _ = enforcer.can_export(memory)
            if can_export:
                return False, "HIPAA memories must not be exportable"
        
        return True, None
