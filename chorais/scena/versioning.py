"""X.5.0.7 — Scena Versioning Model — Typed, immutable versioning and compatibility.

Provides the authoritative versioning model for scena evolution, ensuring safe
migration and compatibility across all semantic stages (validation → expansion →
canonicalisation → compilation → runtime).
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import total_ordering
from typing import Any


@total_ordering
@dataclass(frozen=True)
class ScenaVersion:
    """Semantic version metadata for scenas (X.5.0.7).
    
    Follows semantic versioning principles:
    - major.minor.patch[-prerelease][+build]
    
    Fields:
        major: Major version (breaking changes)
        minor: Minor version (features)
        patch: Patch version (fixes)
        prerelease: Prerelease identifier (alpha, beta, rc, etc.)
        build: Build metadata (dev, sha, timestamp, etc.)
    """

    major: int
    minor: int
    patch: int
    prerelease: str | None = None
    build: str | None = None

    def __post_init__(self) -> None:
        """Validate version fields."""
        for field_name in ("major", "minor", "patch"):
            value = getattr(self, field_name)
            if not isinstance(value, int) or value < 0:
                raise ValueError(
                    f"ScenaVersion.{field_name} must be a non-negative integer"
                )

    @classmethod
    def parse(cls, raw: str) -> ScenaVersion:
        """Parse semantic version string.
        
        Supports:
        - 1.0.0
        - 1.2.3-alpha
        - 2.0.0+build123
        - 1.0.0-alpha+exp.sha.5114f85
        
        Args:
            raw: Version string to parse
            
        Returns:
            ScenaVersion instance
        """
        if not raw or not isinstance(raw, str):
            raise ValueError("parse_version() requires non-empty string")

        # Split build metadata (+ separator)
        main, sep_plus, build = raw.partition("+")

        # Split prerelease (- separator)
        head, sep_minus, prerelease = main.partition("-")

        # Parse version numbers
        parts = head.split(".")
        try:
            numbers = [int(part) for part in parts]
        except ValueError:
            raise ValueError(f"Invalid version format: {raw}")

        # Pad with zeros if needed
        while len(numbers) < 3:
            numbers.append(0)

        return cls(
            major=numbers[0],
            minor=numbers[1],
            patch=numbers[2],
            prerelease=prerelease if sep_minus else None,
            build=build if sep_plus else None,
        )

    def to_dict(self) -> dict[str, Any]:
        """Convert to dictionary for serialization."""
        return {
            "major": self.major,
            "minor": self.minor,
            "patch": self.patch,
            "prerelease": self.prerelease,
            "build": self.build,
        }

    def __str__(self) -> str:
        """Format as semantic version string."""
        base = f"{self.major}.{self.minor}.{self.patch}"
        if self.prerelease:
            base = f"{base}-{self.prerelease}"
        if self.build:
            base = f"{base}+{self.build}"
        return base

    def _cmp_key(self) -> tuple[int, int, int, str, str]:
        """Return comparison key for ordering."""
        return (
            self.major,
            self.minor,
            self.patch,
            self.prerelease or "",
            self.build or "",
        )

    def __lt__(self, other: object) -> bool:
        """Compare versions."""
        if not isinstance(other, ScenaVersion):
            return NotImplemented
        return self._cmp_key() < other._cmp_key()

    def __eq__(self, other: object) -> bool:
        """Check version equality."""
        if not isinstance(other, ScenaVersion):
            return NotImplemented
        return (
            self.major == other.major
            and self.minor == other.minor
            and self.patch == other.patch
            and self.prerelease == other.prerelease
            and self.build == other.build
        )


@dataclass(frozen=True)
class VersionCompatibility:
    """Version compatibility rules (X.5.0.7).
    
    Represents compatibility between two or more scena versions.
    
    Fields:
        is_compatible: Whether versions are compatible
        reason: Human-readable reason for compatibility/incompatibility
        breaking_changes: List of breaking changes (if incompatible)
        warnings: List of compatibility warnings
    """

    is_compatible: bool
    reason: str | None = None
    breaking_changes: list[str] | None = None
    warnings: list[str] | None = None

    def to_dict(self) -> dict[str, Any]:
        """Convert to dictionary for serialization."""
        return {
            "is_compatible": self.is_compatible,
            "reason": self.reason,
            "breaking_changes": self.breaking_changes or [],
            "warnings": self.warnings or [],
        }

    @property
    def has_warnings(self) -> bool:
        """Check if there are any compatibility warnings."""
        return bool(self.warnings)

    @property
    def has_breaking_changes(self) -> bool:
        """Check if there are breaking changes."""
        return bool(self.breaking_changes)


@dataclass(frozen=True)
class VersionMigrationRule:
    """Migration rule for scena version upgrade (X.5.0.7).
    
    Represents a path to migrate from one scena version to another.
    
    Fields:
        from_version: Source version
        to_version: Target version
        description: Migration description
        migration_steps: List of migration steps to apply
    """

    from_version: ScenaVersion
    to_version: ScenaVersion
    description: str
    migration_steps: list[str] | None = None

    def __post_init__(self) -> None:
        """Validate migration rule."""
        if not self.description or not isinstance(self.description, str):
            raise ValueError("VersionMigrationRule.description must be non-empty string")

    def to_dict(self) -> dict[str, Any]:
        """Convert to dictionary for serialization."""
        return {
            "from_version": self.from_version.to_dict(),
            "to_version": self.to_version.to_dict(),
            "description": self.description,
            "migration_steps": self.migration_steps or [],
        }

    def is_applicable_to(self, version: ScenaVersion) -> bool:
        """Check if migration rule applies to a given version."""
        return self.from_version == version


@dataclass(frozen=True)
class VersionDeprecation:
    """Deprecation metadata for scena features (X.5.0.7).
    
    Represents deprecated features and their removal timeline.
    
    Fields:
        version: Version where feature is deprecated
        deprecated_features: List of deprecated feature names
        removal_version: Version where feature will be removed
        notes: Additional deprecation notes
    """

    version: ScenaVersion
    deprecated_features: list[str] | None = None
    removal_version: ScenaVersion | None = None
    notes: str | None = None

    def __post_init__(self) -> None:
        """Validate deprecation metadata."""
        if (
            self.removal_version
            and self.removal_version < self.version
        ):
            raise ValueError(
                "VersionDeprecation.removal_version must be >= version"
            )

    def to_dict(self) -> dict[str, Any]:
        """Convert to dictionary for serialization."""
        return {
            "version": self.version.to_dict(),
            "deprecated_features": self.deprecated_features or [],
            "removal_version": self.removal_version.to_dict()
            if self.removal_version
            else None,
            "notes": self.notes,
        }

    @property
    def has_removal_timeline(self) -> bool:
        """Check if removal version is specified."""
        return self.removal_version is not None


# Backward compatibility: Legacy names
@dataclass(frozen=True)
class CompatibilityRule:
    """Legacy compatibility rule (use VersionCompatibility instead)."""

    min_supported: ScenaVersion
    max_supported: ScenaVersion

    def __post_init__(self) -> None:
        if self.max_supported < self.min_supported:
            raise ValueError("CompatibilityRule max_supported must be >= min_supported")


@dataclass(frozen=True)
class MigrationMetadata:
    """Legacy migration metadata (use VersionMigrationRule instead)."""

    from_version: ScenaVersion
    to_version: ScenaVersion
    migration_id: str
    notes: str = ""
    automated: bool = False

    def __post_init__(self) -> None:
        if not self.migration_id:
            raise ValueError("MigrationMetadata.migration_id must be non-empty")


@dataclass(frozen=True)
class DeprecationMetadata:
    """Legacy deprecation metadata (use VersionDeprecation instead)."""

    deprecated_in: ScenaVersion
    sunset_in: ScenaVersion
    replacement: str | None = None
    message: str = ""

    def __post_init__(self) -> None:
        if self.sunset_in < self.deprecated_in:
            raise ValueError("DeprecationMetadata.sunset_in must be >= deprecated_in")


# Helper functions
def parse_version(raw: str) -> ScenaVersion:
    """Parse semantic version string (standalone function).
    
    Supports:
    - 1.0.0
    - 1.2.3-alpha
    - 2.0.0+build123
    - 1.0.0-alpha+exp.sha.5114f85
    
    Args:
        raw: Version string to parse
        
    Returns:
        ScenaVersion instance
    """
    return ScenaVersion.parse(raw)


def format_version(version: ScenaVersion) -> str:
    """Format version as semantic version string.
    
    Args:
        version: ScenaVersion to format
        
    Returns:
        Formatted version string
    """
    return str(version)


def compare_versions(a: ScenaVersion, b: ScenaVersion) -> int:
    """Compare two versions.
    
    Returns:
        -1 if a < b
        0 if a == b
        1 if a > b
    """
    if a < b:
        return -1
    elif a > b:
        return 1
    else:
        return 0


def is_breaking_change(from_version: ScenaVersion, to_version: ScenaVersion) -> bool:
    """Check if upgrade represents a breaking change.
    
    A breaking change occurs when the major version increments.
    
    Args:
        from_version: Original version
        to_version: Target version
        
    Returns:
        True if major version changed
    """
    return to_version.major > from_version.major


def is_compatible(from_version: ScenaVersion, to_version: ScenaVersion) -> bool:
    """Check if versions are compatible (simplified).
    
    For quick checks: compatible if same major version.
    For detailed checks, use VersionCompatibility.
    
    Args:
        from_version: Original version
        to_version: Target version
        
    Returns:
        True if major versions match
    """
    return from_version.major == to_version.major


def is_version_compatible(version: ScenaVersion, rule: CompatibilityRule) -> bool:
    """Check if version satisfies compatibility rule (legacy).
    
    Args:
        version: Version to check
        rule: Compatibility rule
        
    Returns:
        True if version is within range
    """
    return rule.min_supported <= version <= rule.max_supported


# Engine compatibility anchors used by validation pass X.5.1.5.
CURRENT_ENGINE_VERSION = ScenaVersion(1, 0, 0)
MIN_SUPPORTED_SCENA_VERSION = ScenaVersion(1, 0, 0)
MAX_SUPPORTED_SCENA_VERSION = ScenaVersion(1, 99, 99)
DEPRECATED_SCENA_BELOW_VERSION = ScenaVersion(1, 1, 0)


__all__ = [
    "ScenaVersion",
    "VersionCompatibility",
    "VersionMigrationRule",
    "VersionDeprecation",
    "CompatibilityRule",  # Legacy
    "MigrationMetadata",  # Legacy
    "DeprecationMetadata",  # Legacy
    "parse_version",
    "format_version",
    "compare_versions",
    "is_breaking_change",
    "is_compatible",
    "is_version_compatible",  # Legacy
    "CURRENT_ENGINE_VERSION",
    "MIN_SUPPORTED_SCENA_VERSION",
    "MAX_SUPPORTED_SCENA_VERSION",
    "DEPRECATED_SCENA_BELOW_VERSION",
]
