"""Envelope Deprecation Policy — Phase 8.

Implements deprecation lifecycle and policy enforcement:
- Deprecation states (INTRODUCED, DEPRECATED_WARNING, etc.)
- Deprecation warning envelopes
- Deprecation registry
- Migration paths
- Compliance enforcement

Integrates with:
- chorais/governance/drift.py
- chorais/governance/compliance_report.py
- chorais/natos/natos_envelope.py
- chorais/cli/output.py

Phase 8: Envelope Taxonomy Evolution
"""

from typing import Dict, List, Optional, Tuple, Set
from enum import Enum
from dataclasses import dataclass, field
from datetime import datetime


class DeprecationState(Enum):
    """Deprecation lifecycle state."""
    ACTIVE = "active"
    DEPRECATED_WARNING = "deprecated_warning"  # Warn but allow
    DEPRECATED_SOFT = "deprecated_soft"        # Warn and discourage
    DEPRECATED_HARD = "deprecated_hard"        # Block in strict mode
    REMOVED = "removed"                        # No longer supported


@dataclass
class DeprecationInfo:
    """Information about a deprecated envelope."""
    
    envelope_type: str
    state: DeprecationState
    deprecated_date: Optional[str] = None
    removal_date: Optional[str] = None
    migration_target: Optional[str] = None  # e.g., "output.profiling@v2"
    migration_guide: str = ""
    reason: str = ""
    breaking_changes: List[str] = field(default_factory=list)
    workaround: str = ""
    
    def is_deprecated(self) -> bool:
        """Check if envelope is deprecated."""
        return self.state != DeprecationState.ACTIVE
    
    def is_blocked(self) -> bool:
        """Check if envelope is blocked from use."""
        return self.state in [DeprecationState.DEPRECATED_HARD, DeprecationState.REMOVED]


@dataclass
class DeprecationWarningEnvelope:
    """output.deprecation_warning envelope."""
    
    envelope_kind: str = "output"
    envelope_type: str = "deprecation_warning"
    warning_id: str = ""
    timestamp: str = "2026-09-09T00:00:00Z"
    
    affected_envelope_type: str = ""
    deprecation_state: str = "deprecated_warning"
    affected_version: int = 1
    migration_target: str = ""
    
    message: str = ""
    reason: str = ""
    breaking_changes: List[str] = field(default_factory=list)
    migration_guide: str = ""
    workaround: str = ""
    
    # Dates
    deprecated_date: str = ""
    projected_removal_date: str = ""
    time_until_removal_days: int = 0
    
    # Guidance
    recommended_action: str = ""
    documentation_url: str = ""
    support_channel: str = ""


class DeprecationRegistry:
    """Registry of deprecation information."""
    
    def __init__(self):
        """Initialize registry."""
        self.deprecations: Dict[str, DeprecationInfo] = {}
        self.deprecated_fragments: Dict[str, Tuple[str, str]] = {}  # fragment_name -> (envelope_type, reason)
        self.deprecated_abyss_kinds: Dict[str, Tuple[str, str]] = {}  # object_kind -> (migration_target, reason)
    
    def register_deprecation(self, info: DeprecationInfo):
        """Register deprecation.
        
        Args:
            info: Deprecation information
        """
        self.deprecations[info.envelope_type] = info
    
    def register_fragment_deprecation(
        self,
        fragment_name: str,
        envelope_type: str,
        reason: str,
    ):
        """Register deprecated fragment.
        
        Args:
            fragment_name: Name of deprecated fragment
            envelope_type: Envelope type containing fragment
            reason: Reason for deprecation
        """
        self.deprecated_fragments[fragment_name] = (envelope_type, reason)
    
    def register_abyss_kind_deprecation(
        self,
        object_kind: str,
        migration_target: str,
        reason: str,
    ):
        """Register deprecated Abyss object kind.
        
        Args:
            object_kind: Object kind (e.g., "diagram@v1")
            migration_target: Target to migrate to (e.g., "diagram@v2")
            reason: Reason for deprecation
        """
        self.deprecated_abyss_kinds[object_kind] = (migration_target, reason)
    
    def get_deprecation_info(
        self,
        envelope_type: str,
    ) -> Optional[DeprecationInfo]:
        """Get deprecation information.
        
        Args:
            envelope_type: Envelope type name
        
        Returns:
            DeprecationInfo or None
        """
        return self.deprecations.get(envelope_type)
    
    def is_deprecated(self, envelope_type: str) -> bool:
        """Check if envelope type is deprecated.
        
        Args:
            envelope_type: Envelope type name
        
        Returns:
            True if deprecated
        """
        info = self.get_deprecation_info(envelope_type)
        return info is not None and info.is_deprecated()
    
    def is_blocked(self, envelope_type: str) -> bool:
        """Check if envelope type is blocked.
        
        Args:
            envelope_type: Envelope type name
        
        Returns:
            True if blocked
        """
        info = self.get_deprecation_info(envelope_type)
        return info is not None and info.is_blocked()
    
    def get_all_deprecated(self) -> List[str]:
        """Get all deprecated envelope types.
        
        Returns:
            List of deprecated envelope type names
        """
        return [
            et for et, info in self.deprecations.items()
            if info.is_deprecated()
        ]
    
    def get_migration_path(
        self,
        envelope_type: str,
    ) -> Optional[str]:
        """Get migration target for envelope type.
        
        Args:
            envelope_type: Envelope type name
        
        Returns:
            Migration target or None
        """
        info = self.get_deprecation_info(envelope_type)
        return info.migration_target if info else None


class DeprecationEnforcer:
    """Enforces deprecation policies."""
    
    def __init__(self, registry: DeprecationRegistry):
        """Initialize enforcer.
        
        Args:
            registry: Deprecation registry
        """
        self.registry = registry
        self.warnings: List[DeprecationWarningEnvelope] = []
    
    def check_envelope_deprecation(
        self,
        envelope_type: str,
        strict_mode: bool = False,
    ) -> Optional[DeprecationWarningEnvelope]:
        """Check if envelope type is deprecated.
        
        Args:
            envelope_type: Envelope type name
            strict_mode: If True, block deprecated_hard envelopes
        
        Returns:
            DeprecationWarningEnvelope if deprecated, None otherwise
        
        Raises:
            RuntimeError if envelope is blocked and strict_mode=True
        """
        info = self.registry.get_deprecation_info(envelope_type)
        
        if not info or not info.is_deprecated():
            return None
        
        # In strict mode, block hard-deprecated envelopes
        if strict_mode and info.state == DeprecationState.DEPRECATED_HARD:
            raise RuntimeError(
                f"Envelope {envelope_type} is deprecated (hard) and cannot be used in strict mode. "
                f"Migrate to: {info.migration_target}"
            )
        
        # Generate warning envelope
        warning = DeprecationWarningEnvelope(
            affected_envelope_type=envelope_type,
            deprecation_state=info.state.value,
            migration_target=info.migration_target or "",
            message=f"{envelope_type} is deprecated",
            reason=info.reason,
            breaking_changes=info.breaking_changes,
            migration_guide=info.migration_guide,
            workaround=info.workaround,
            deprecated_date=info.deprecated_date or "2026-01-01",
            projected_removal_date=info.removal_date or "2026-12-31",
            recommended_action=f"Migrate to {info.migration_target}" if info.migration_target else "Contact support",
        )
        
        self.warnings.append(warning)
        return warning
    
    def check_fragment_deprecation(
        self,
        fragment_name: str,
    ) -> Optional[Tuple[str, str]]:
        """Check if fragment is deprecated.
        
        Args:
            fragment_name: Fragment name
        
        Returns:
            (envelope_type, reason) if deprecated, None otherwise
        """
        return self.registry.deprecated_fragments.get(fragment_name)
    
    def check_abyss_kind_deprecation(
        self,
        object_kind: str,
    ) -> Optional[Tuple[str, str]]:
        """Check if Abyss object kind is deprecated.
        
        Args:
            object_kind: Object kind (e.g., "diagram@v1")
        
        Returns:
            (migration_target, reason) if deprecated, None otherwise
        """
        return self.registry.deprecated_abyss_kinds.get(object_kind)
    
    def get_migration_guide(
        self,
        from_envelope: str,
        to_envelope: str,
    ) -> str:
        """Get migration guide.
        
        Args:
            from_envelope: Source envelope type
            to_envelope: Target envelope type
        
        Returns:
            Migration guide text
        """
        from_info = self.registry.get_deprecation_info(from_envelope)
        if from_info:
            return from_info.migration_guide
        return f"Migrate from {from_envelope} to {to_envelope}"
    
    def get_all_warnings(self) -> List[DeprecationWarningEnvelope]:
        """Get all generated warnings.
        
        Returns:
            List of warning envelopes
        """
        return self.warnings
    
    def clear_warnings(self):
        """Clear warning cache."""
        self.warnings = []


# Global singleton
_deprecation_registry = DeprecationRegistry()
_deprecation_enforcer = DeprecationEnforcer(_deprecation_registry)


def get_deprecation_registry() -> DeprecationRegistry:
    """Get global deprecation registry."""
    return _deprecation_registry


def get_deprecation_enforcer() -> DeprecationEnforcer:
    """Get global deprecation enforcer."""
    return _deprecation_enforcer


def register_deprecated_envelope(
    envelope_type: str,
    state: DeprecationState,
    migration_target: Optional[str] = None,
    reason: str = "",
    deprecated_date: Optional[str] = None,
    removal_date: Optional[str] = None,
) -> DeprecationInfo:
    """Register deprecated envelope (convenience function)."""
    info = DeprecationInfo(
        envelope_type=envelope_type,
        state=state,
        migration_target=migration_target,
        reason=reason,
        deprecated_date=deprecated_date,
        removal_date=removal_date,
    )
    get_deprecation_registry().register_deprecation(info)
    return info


def check_deprecation(
    envelope_type: str,
    strict_mode: bool = False,
) -> Optional[DeprecationWarningEnvelope]:
    """Check deprecation (convenience function)."""
    return get_deprecation_enforcer().check_envelope_deprecation(
        envelope_type, strict_mode
    )


def is_envelope_deprecated(envelope_type: str) -> bool:
    """Check if envelope is deprecated (convenience function)."""
    return get_deprecation_registry().is_deprecated(envelope_type)


def is_envelope_blocked(envelope_type: str) -> bool:
    """Check if envelope is blocked (convenience function)."""
    return get_deprecation_registry().is_blocked(envelope_type)
