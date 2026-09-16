"""Envelope Versioning System — Phase 8.

Implements deterministic versioning for envelope types, fragments, and Abyss objects:
- Versioned envelope types (e.g., output.profiling@v1, output.profiling@v2)
- Version negotiation and resolution
- Fragment versioning
- Abyss object kind versioning
- Deterministic version selection

Integrates with:
- chorais/natos/natos_envelope.py
- chorais/natos/envelope_converters.py
- chorais/sdk/envelopes.py
- chorais/distributed/schema/versioning.py

Phase 8: Envelope Taxonomy Evolution
"""

from typing import Dict, List, Tuple, Optional, Set
from enum import Enum
from dataclasses import dataclass, field
import re


class VersionStatus(Enum):
    """Status of a version."""
    INTRODUCED = "introduced"
    CURRENT = "current"
    DEPRECATED_WARNING = "deprecated_warning"
    DEPRECATED_SOFT = "deprecated_soft"
    DEPRECATED_HARD = "deprecated_hard"
    REMOVED = "removed"


@dataclass
class EnvelopeVersion:
    """Version metadata for an envelope type."""
    
    envelope_type: str  # e.g., "output.profiling"
    version: int  # e.g., 1, 2, 3
    status: VersionStatus = VersionStatus.INTRODUCED
    introduced_date: str = ""
    deprecated_date: Optional[str] = None
    removed_date: Optional[str] = None
    fragment_versions: Dict[str, int] = field(default_factory=dict)
    abyss_object_versions: Dict[str, int] = field(default_factory=dict)
    breaking_changes: List[str] = field(default_factory=list)
    migration_path: Optional[str] = None  # e.g., "output.profiling@v1 -> output.profiling@v2"
    
    def full_name(self) -> str:
        """Get full versioned name."""
        return f"{self.envelope_type}@v{self.version}"
    
    def is_deprecated(self) -> bool:
        """Check if version is deprecated."""
        return self.status in [
            VersionStatus.DEPRECATED_WARNING,
            VersionStatus.DEPRECATED_SOFT,
            VersionStatus.DEPRECATED_HARD,
        ]
    
    def is_available(self) -> bool:
        """Check if version is available for use."""
        return self.status in [
            VersionStatus.INTRODUCED,
            VersionStatus.CURRENT,
            VersionStatus.DEPRECATED_WARNING,
            VersionStatus.DEPRECATED_SOFT,
        ]


@dataclass
class VersionRegistry:
    """Registry of all envelope versions."""
    
    versions: Dict[str, List[EnvelopeVersion]] = field(default_factory=dict)
    default_versions: Dict[str, int] = field(default_factory=dict)
    
    def register_version(self, version_meta: EnvelopeVersion):
        """Register an envelope version.
        
        Args:
            version_meta: Version metadata
        """
        if version_meta.envelope_type not in self.versions:
            self.versions[version_meta.envelope_type] = []
        
        self.versions[version_meta.envelope_type].append(version_meta)
        
        # Update default version if this is current/highest
        current_default = self.default_versions.get(version_meta.envelope_type, 0)
        if version_meta.version > current_default and version_meta.status == VersionStatus.CURRENT:
            self.default_versions[version_meta.envelope_type] = version_meta.version
    
    def get_version(
        self,
        envelope_type: str,
        version: int,
    ) -> Optional[EnvelopeVersion]:
        """Get specific version metadata.
        
        Args:
            envelope_type: Envelope type name
            version: Version number
        
        Returns:
            EnvelopeVersion or None
        """
        versions = self.versions.get(envelope_type, [])
        for v in versions:
            if v.version == version:
                return v
        return None
    
    def get_available_versions(
        self,
        envelope_type: str,
    ) -> List[int]:
        """Get list of available versions for envelope type.
        
        Args:
            envelope_type: Envelope type name
        
        Returns:
            List of available version numbers
        """
        versions = self.versions.get(envelope_type, [])
        return sorted([v.version for v in versions if v.is_available()])
    
    def get_default_version(
        self,
        envelope_type: str,
    ) -> int:
        """Get default version for envelope type.
        
        Args:
            envelope_type: Envelope type name
        
        Returns:
            Default version number (highest current version)
        """
        return self.default_versions.get(envelope_type, 1)
    
    def parse_versioned_name(
        self,
        full_name: str,
    ) -> Tuple[str, int]:
        """Parse versioned envelope name.
        
        Args:
            full_name: Full name (e.g., "output.profiling@v2")
        
        Returns:
            (envelope_type, version)
        
        Raises:
            ValueError if format is invalid
        """
        match = re.match(r'^(.+)@v(\d+)$', full_name)
        if not match:
            raise ValueError(f"Invalid versioned name: {full_name}")
        
        return match.group(1), int(match.group(2))
    
    def resolve_version(
        self,
        envelope_type: str,
        requested_version: Optional[int] = None,
    ) -> int:
        """Resolve version deterministically.
        
        Deterministic version negotiation:
        1. If requested version is available, use it
        2. Otherwise use default version
        3. Always pick highest available version if default not available
        
        Args:
            envelope_type: Envelope type name
            requested_version: Requested version (None = use default)
        
        Returns:
            Selected version number
        
        Raises:
            ValueError if envelope type not found
        """
        available = self.get_available_versions(envelope_type)
        
        if not available:
            raise ValueError(f"No available versions for {envelope_type}")
        
        # If requested version specified
        if requested_version is not None:
            if requested_version in available:
                return requested_version
            # Fall back to default
        
        # Use default
        default = self.get_default_version(envelope_type)
        if default in available:
            return default
        
        # Fall back to highest available
        return max(available)


class VersionNegotiator:
    """Negotiates versions between producers and consumers."""
    
    def __init__(self, registry: VersionRegistry):
        """Initialize negotiator.
        
        Args:
            registry: Version registry
        """
        self.registry = registry
    
    def negotiate_version(
        self,
        envelope_type: str,
        producer_version: Optional[int] = None,
        consumer_version: Optional[int] = None,
    ) -> int:
        """Negotiate version between producer and consumer.
        
        Negotiation rules (deterministic):
        1. If both specify versions, use minimum (compatibility)
        2. If producer specifies, use producer version
        3. If consumer specifies, use consumer version
        4. Use default version
        
        Args:
            envelope_type: Envelope type name
            producer_version: Version produced
            consumer_version: Version consumer expects
        
        Returns:
            Negotiated version
        
        Raises:
            ValueError if negotiation fails
        """
        available = self.registry.get_available_versions(envelope_type)
        
        if not available:
            raise ValueError(f"No available versions for {envelope_type}")
        
        # If both specified, use minimum (backward compatibility)
        if producer_version is not None and consumer_version is not None:
            selected = min(producer_version, consumer_version)
            if selected in available:
                return selected
            # Fall back to highest available <= selected
            candidates = [v for v in available if v <= selected]
            if candidates:
                return max(candidates)
        
        # If producer specified
        if producer_version is not None:
            if producer_version in available:
                return producer_version
        
        # If consumer specified
        if consumer_version is not None:
            if consumer_version in available:
                return consumer_version
        
        # Use default
        return self.registry.get_default_version(envelope_type)


# Global singleton
_version_registry = VersionRegistry()
_version_negotiator = VersionNegotiator(_version_registry)


def get_version_registry() -> VersionRegistry:
    """Get global version registry."""
    return _version_registry


def get_version_negotiator() -> VersionNegotiator:
    """Get global version negotiator."""
    return _version_negotiator


def register_envelope_version(
    envelope_type: str,
    version: int,
    status: VersionStatus = VersionStatus.INTRODUCED,
    introduced_date: str = "",
) -> EnvelopeVersion:
    """Register an envelope version (convenience function)."""
    meta = EnvelopeVersion(
        envelope_type=envelope_type,
        version=version,
        status=status,
        introduced_date=introduced_date,
    )
    get_version_registry().register_version(meta)
    return meta


def parse_versioned_envelope_name(full_name: str) -> Tuple[str, int]:
    """Parse versioned envelope name (convenience function)."""
    return get_version_registry().parse_versioned_name(full_name)


def resolve_envelope_version(
    envelope_type: str,
    requested_version: Optional[int] = None,
) -> int:
    """Resolve envelope version (convenience function)."""
    return get_version_registry().resolve_version(envelope_type, requested_version)


def negotiate_envelope_version(
    envelope_type: str,
    producer_version: Optional[int] = None,
    consumer_version: Optional[int] = None,
) -> int:
    """Negotiate envelope version (convenience function)."""
    return get_version_negotiator().negotiate_version(
        envelope_type, producer_version, consumer_version
    )


# Initialize common envelope versions
def initialize_envelope_versions():
    """Initialize common envelope versions."""
    registry = get_version_registry()
    
    # Output envelope versions
    for envelope_type in [
        "output.profiling",
        "output.lineage",
        "output.cluster",
        "output.presence",
        "output.governance",
        "output.dashboard",
        "output.drift_report",
        "output.determinism_audit",
        "output.compliance_report",
    ]:
        registry.register_version(EnvelopeVersion(
            envelope_type=envelope_type,
            version=1,
            status=VersionStatus.CURRENT,
            introduced_date="2026-01-01",
        ))
    
    # Message envelope versions
    for envelope_type in [
        "message.event",
        "message.trace",
    ]:
        registry.register_version(EnvelopeVersion(
            envelope_type=envelope_type,
            version=1,
            status=VersionStatus.CURRENT,
            introduced_date="2026-01-01",
        ))
    
    # Runtime envelope versions
    for envelope_type in [
        "runtime.execution",
        "runtime.error",
    ]:
        registry.register_version(EnvelopeVersion(
            envelope_type=envelope_type,
            version=1,
            status=VersionStatus.CURRENT,
            introduced_date="2026-01-01",
        ))


# Initialize on import
initialize_envelope_versions()
