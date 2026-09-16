"""Envelope Versioning Enforcement — Phase 8B.

Core versioning enforcement utilities for ecosystem-wide integration.
Provides helpers that all layers use to:
- Track envelope versions
- Enforce version constraints
- Negotiate versions deterministically
- Validate version compatibility
- Migrate between versions

This module coordinates with:
- chorais.distributed.schema.envelope_versioning (version registry)
- chorais.governance.deprecation_policy (deprecation enforcement)
- All envelope layer modules
- All runtime layer modules
- All distributed mesh modules
- SDK, CLI, governance, Abyss, observability layers

Phase 8B: Ecosystem-Wide Versioning Integration & Migration
"""

from typing import Optional, Dict, List, Tuple
from dataclasses import dataclass
from enum import Enum
import json


class VersionEnforcementMode(Enum):
    """Mode for version enforcement across ecosystem."""
    RELAXED = "relaxed"        # v1 default, v2 optional
    STRICT = "strict"          # Enforce version consistency
    MIGRATION = "migration"    # Support v1 and v2 simultaneously


@dataclass
class VersionConstraint:
    """Constraint on envelope version."""
    envelope_type: str
    min_version: int = 1
    max_version: int = 2
    preferred_version: int = 1
    allow_fallback: bool = True  # Fall back to lower version if preferred unavailable
    deprecated_versions: List[int] = None
    
    def __post_init__(self):
        if self.deprecated_versions is None:
            self.deprecated_versions = []
    
    def is_valid_version(self, version: int) -> bool:
        """Check if version is valid."""
        return self.min_version <= version <= self.max_version
    
    def is_deprecated(self, version: int) -> bool:
        """Check if version is deprecated."""
        return version in self.deprecated_versions


class VersionEnforcer:
    """Enforces versioning rules across ecosystem."""
    
    def __init__(self, mode: VersionEnforcementMode = VersionEnforcementMode.RELAXED):
        """Initialize enforcer.
        
        Args:
            mode: Enforcement mode (RELAXED, STRICT, MIGRATION)
        """
        self.mode = mode
        self.constraints: Dict[str, VersionConstraint] = {}
        self._initialize_default_constraints()
    
    def _initialize_default_constraints(self):
        """Initialize default constraints for all envelope types."""
        # All envelope types support both v1 and v2
        envelope_types = [
            "output.profiling",
            "output.lineage",
            "output.cluster",
            "output.presence",
            "output.governance",
            "output.dashboard",
            "output.drift_report",
            "output.determinism_audit",
            "output.compliance_report",
            "output.governance_incident",
            "output.deprecation_warning",
            "output.design_review_log",
            "message.event",
            "message.trace",
            "runtime.execution",
            "runtime.error",
        ]
        
        for env_type in envelope_types:
            self.constraints[env_type] = VersionConstraint(
                envelope_type=env_type,
                min_version=1,
                max_version=2,
                preferred_version=1,  # v1 is still default
                allow_fallback=True,
                deprecated_versions=[],  # None deprecated yet
            )
    
    def register_constraint(self, constraint: VersionConstraint):
        """Register a version constraint.
        
        Args:
            constraint: Version constraint
        """
        self.constraints[constraint.envelope_type] = constraint
    
    def get_constraint(self, envelope_type: str) -> Optional[VersionConstraint]:
        """Get constraint for envelope type.
        
        Args:
            envelope_type: Type name
        
        Returns:
            Constraint or None
        """
        return self.constraints.get(envelope_type)
    
    def validate_version(
        self,
        envelope_type: str,
        version: int,
    ) -> Tuple[bool, str]:
        """Validate envelope version.
        
        Args:
            envelope_type: Envelope type name
            version: Version number
        
        Returns:
            (is_valid, reason)
        """
        constraint = self.get_constraint(envelope_type)
        
        if not constraint:
            return True, "No constraint (allowed)"
        
        if not constraint.is_valid_version(version):
            return False, f"Version {version} not in range [{constraint.min_version}, {constraint.max_version}]"
        
        if constraint.is_deprecated(version):
            if self.mode == VersionEnforcementMode.STRICT:
                return False, f"Version {version} is deprecated (strict mode)"
            # RELAXED and MIGRATION allow deprecated versions with warning
        
        return True, "Valid"
    
    def enforce_version(
        self,
        envelope_type: str,
        version: int,
    ) -> int:
        """Enforce version (return valid version or raise).
        
        Args:
            envelope_type: Envelope type name
            version: Requested version
        
        Returns:
            Enforced version
        
        Raises:
            ValueError if version invalid and no fallback
        """
        constraint = self.get_constraint(envelope_type)
        
        if not constraint:
            return version  # No constraints
        
        is_valid, reason = self.validate_version(envelope_type, version)
        
        if is_valid:
            return version
        
        # Try fallback
        if constraint.allow_fallback:
            # Fall back to preferred version
            return constraint.preferred_version
        
        raise ValueError(f"Version {version} invalid for {envelope_type}: {reason}")
    
    def negotiate_envelope_version(
        self,
        envelope_type: str,
        producer_version: Optional[int] = None,
        consumer_version: Optional[int] = None,
    ) -> int:
        """Negotiate version between producer and consumer.
        
        Args:
            envelope_type: Envelope type
            producer_version: Version produced
            consumer_version: Version consumer expects
        
        Returns:
            Negotiated version
        """
        constraint = self.get_constraint(envelope_type)
        
        if not constraint:
            # No constraint, use highest if specified
            if producer_version and consumer_version:
                return min(producer_version, consumer_version)
            return producer_version or consumer_version or 1
        
        # Within constraint bounds
        available = list(range(constraint.min_version, constraint.max_version + 1))
        
        # Remove deprecated versions in STRICT mode
        if self.mode == VersionEnforcementMode.STRICT:
            available = [v for v in available if v not in constraint.deprecated_versions]
        
        if not available:
            return constraint.preferred_version
        
        # If both specified, use minimum (maximum compatibility)
        if producer_version and consumer_version:
            selected = min(producer_version, consumer_version)
            if selected in available:
                return selected
        
        # Use producer or consumer
        if producer_version and producer_version in available:
            return producer_version
        
        if consumer_version and consumer_version in available:
            return consumer_version
        
        # Use preferred
        return constraint.preferred_version


# Global singleton
_version_enforcer = VersionEnforcer(VersionEnforcementMode.RELAXED)


def get_version_enforcer() -> VersionEnforcer:
    """Get global version enforcer."""
    return _version_enforcer


def validate_envelope_version(
    envelope_type: str,
    version: int,
) -> Tuple[bool, str]:
    """Validate envelope version (convenience function)."""
    return get_version_enforcer().validate_version(envelope_type, version)


def enforce_envelope_version(
    envelope_type: str,
    version: int,
) -> int:
    """Enforce envelope version (convenience function)."""
    return get_version_enforcer().enforce_version(envelope_type, version)


def negotiate_envelope_version(
    envelope_type: str,
    producer_version: Optional[int] = None,
    consumer_version: Optional[int] = None,
) -> int:
    """Negotiate envelope version (convenience function)."""
    return get_version_enforcer().negotiate_envelope_version(
        envelope_type, producer_version, consumer_version
    )


class VersionedEnvelopeHelper:
    """Helper utilities for versioned envelopes."""
    
    @staticmethod
    def add_version_to_dict(
        envelope_dict: Dict,
        version: int,
        envelope_type: str = "",
    ) -> Dict:
        """Add version information to envelope dict.
        
        Args:
            envelope_dict: Envelope as dict
            version: Version number
            envelope_type: Optional envelope type for validation
        
        Returns:
            Updated dict with version info
        """
        # Enforce version if type provided
        if envelope_type:
            version = enforce_envelope_version(envelope_type, version)
        
        result = envelope_dict.copy() if isinstance(envelope_dict, dict) else {}
        result["envelope_version"] = version
        return result
    
    @staticmethod
    def get_version_from_dict(envelope_dict: Dict) -> int:
        """Get version from envelope dict.
        
        Args:
            envelope_dict: Envelope dict
        
        Returns:
            Version number (default 1)
        """
        return envelope_dict.get("envelope_version", 1)
    
    @staticmethod
    def validate_envelope_dict(
        envelope_dict: Dict,
        envelope_type: str = "",
    ) -> Tuple[bool, str]:
        """Validate envelope dict for versioning.
        
        Args:
            envelope_dict: Envelope dict
            envelope_type: Optional type for validation
        
        Returns:
            (is_valid, reason)
        """
        version = VersionedEnvelopeHelper.get_version_from_dict(envelope_dict)
        
        if envelope_type:
            return validate_envelope_version(envelope_type, version)
        
        return True, "Valid (no type constraint)"
    
    @staticmethod
    def migrate_envelope_dict(
        envelope_dict: Dict,
        from_version: int,
        to_version: int,
    ) -> Dict:
        """Migrate envelope dict between versions.
        
        Args:
            envelope_dict: Envelope dict
            from_version: Source version
            to_version: Target version
        
        Returns:
            Migrated envelope dict
        """
        result = envelope_dict.copy() if isinstance(envelope_dict, dict) else {}
        
        # Basic migration: just update version and add v2 fields if needed
        result["envelope_version"] = to_version
        
        if to_version == 2 and from_version == 1:
            # Add v2 fields (examples - actual fields depend on envelope type)
            if "payload" not in result:
                result["payload"] = {}
            
            # Mark migration
            result["migrated_from_v1"] = True
            result["migration_timestamp"] = None  # Will be set by actual migrator
        
        return result
