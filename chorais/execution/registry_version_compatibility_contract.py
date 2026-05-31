"""Registry Version Compatibility Contract (X.6.2).

Defines canonical version schema, compatibility evaluation contract,
rejection semantics, and deprecation lifecycle models.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Any, Mapping, Optional

from chorais.runtime.replay_contract import canonical_hash as replay_canonical_hash
from chorais.runtime.replay_contract import canonical_json


class RegistryCompatibilityLevel(str, Enum):
    """Compatibility strictness profile for an entry."""

    STRICT = "strict"
    MINOR_FLEXIBLE = "minor_flexible"
    PATCH_FLEXIBLE = "patch_flexible"


class RegistryDeprecationStage(str, Enum):
    """Deprecation lifecycle stages."""

    ACTIVE = "active"
    SOFT_DEPRECATION = "soft_deprecation"
    HARD_DEPRECATION = "hard_deprecation"
    REMOVED = "removed"


@dataclass(frozen=True)
class RegistryVersion:
    """Canonical version object for registry entries."""

    major: int
    minor: int
    patch: int
    compatibility_level: RegistryCompatibilityLevel = (
        RegistryCompatibilityLevel.PATCH_FLEXIBLE
    )
    deprecated: bool = False
    deprecation_stage: RegistryDeprecationStage = RegistryDeprecationStage.ACTIVE
    deprecation_reason: Optional[str] = None
    deprecation_replacement: Optional[str] = None
    introduced_in: Optional[str] = None
    removed_in: Optional[str] = None
    schema_version: str = "1.0.0"

    def __str__(self) -> str:
        return f"{self.major}.{self.minor}.{self.patch}"

    def canonical_payload(self) -> dict[str, Any]:
        return asdict(self)

    def canonical_serialization(self) -> str:
        return canonical_json(self.canonical_payload())

    def canonical_hash(self) -> str:
        return replay_canonical_hash(self.canonical_payload())


@dataclass(frozen=True)
class RegistryVersionCompatibility:
    """Inputs and outputs for deterministic compatibility evaluation."""

    required_version: RegistryVersion
    candidate_version: RegistryVersion
    evaluated_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    override_used: bool = False
    override_id: Optional[str] = None


@dataclass(frozen=True)
class RegistryDeprecationMetadata:
    """Governance-first deprecation lifecycle metadata."""

    stage: RegistryDeprecationStage = RegistryDeprecationStage.ACTIVE
    deprecated_at: Optional[datetime] = None
    hard_deprecation_at: Optional[datetime] = None
    removed_at: Optional[datetime] = None
    review_required: bool = False
    review_ticket: Optional[str] = None
    governance_notes: Mapping[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class RegistryCompatibilityOverride:
    """Explicit override contract for exceptional compatibility decisions."""

    override_id: str
    approver: str
    reason: str
    expires_at: Optional[datetime] = None
    allow_major_mismatch: bool = False
    allow_minor_mismatch: bool = True
    allow_patch_mismatch: bool = True
    governance_metadata: Mapping[str, Any] = field(default_factory=dict)


class RegistryVersionError(Exception):
    """Base error for version compatibility contract violations."""

    error_code: str = "REGISTRY_VERSION_ERROR"

    def __init__(self, message: str, *, details: Optional[dict[str, Any]] = None):
        self.message = message
        self.details = details or {}
        super().__init__(message)


class IncompatibleMajorVersionError(RegistryVersionError):
    error_code = "INCOMPATIBLE_MAJOR_VERSION"


class IncompatibleMinorVersionError(RegistryVersionError):
    error_code = "INCOMPATIBLE_MINOR_VERSION"


class IncompatiblePatchVersionError(RegistryVersionError):
    error_code = "INCOMPATIBLE_PATCH_VERSION"


class MissingVersionMetadataError(RegistryVersionError):
    error_code = "MISSING_VERSION_METADATA"


class MalformedVersionMetadataError(RegistryVersionError):
    error_code = "MALFORMED_VERSION_METADATA"


class VersionDowngradeViolationError(RegistryVersionError):
    error_code = "VERSION_DOWNGRADE_VIOLATION"


class VersionUpgradeViolationError(RegistryVersionError):
    error_code = "VERSION_UPGRADE_VIOLATION"


class DeprecationViolationError(RegistryVersionError):
    error_code = "DEPRECATION_VIOLATION"


class RemovalViolationError(RegistryVersionError):
    error_code = "REMOVAL_VIOLATION"


class CompatibilityOverrideViolationError(RegistryVersionError):
    error_code = "COMPATIBILITY_OVERRIDE_VIOLATION"


@dataclass(frozen=True)
class CompatibilityEvaluationResult:
    """Deterministic output of compatibility contract evaluation."""

    compatible: bool
    rejection_reason: Optional[str] = None
    warnings: tuple[str, ...] = field(default_factory=tuple)
    override_applied: bool = False


def evaluate_version_compatibility_contract(
    *,
    required: RegistryVersion,
    candidate: RegistryVersion,
    deprecation: Optional[RegistryDeprecationMetadata] = None,
    override: Optional[RegistryCompatibilityOverride] = None,
) -> CompatibilityEvaluationResult:
    """Evaluate version compatibility deterministically using contract rules."""

    warnings: list[str] = []
    override_applied = False

    if required.major != candidate.major:
        if override is None or not override.allow_major_mismatch:
            return CompatibilityEvaluationResult(
                compatible=False,
                rejection_reason="incompatible_major_version",
            )
        override_applied = True

    if required.minor != candidate.minor:
        minor_allowed = (
            candidate.compatibility_level in {
                RegistryCompatibilityLevel.MINOR_FLEXIBLE,
                RegistryCompatibilityLevel.PATCH_FLEXIBLE,
            }
        )
        if override is not None and override.allow_minor_mismatch:
            minor_allowed = True
            override_applied = True
        if not minor_allowed:
            return CompatibilityEvaluationResult(
                compatible=False,
                rejection_reason="incompatible_minor_version",
            )

    if required.patch != candidate.patch:
        patch_allowed = candidate.compatibility_level in {
            RegistryCompatibilityLevel.PATCH_FLEXIBLE,
            RegistryCompatibilityLevel.MINOR_FLEXIBLE,
        }
        if override is not None and override.allow_patch_mismatch:
            patch_allowed = True
            override_applied = True
        if not patch_allowed:
            return CompatibilityEvaluationResult(
                compatible=False,
                rejection_reason="incompatible_patch_version",
            )

    resolved_deprecation = deprecation or _default_deprecation(candidate)

    if resolved_deprecation.stage == RegistryDeprecationStage.REMOVED:
        return CompatibilityEvaluationResult(
            compatible=False,
            rejection_reason="removal_violation",
            override_applied=override_applied,
        )

    if resolved_deprecation.stage == RegistryDeprecationStage.HARD_DEPRECATION:
        if override is None:
            return CompatibilityEvaluationResult(
                compatible=False,
                rejection_reason="deprecation_violation",
                override_applied=override_applied,
            )
        override_applied = True

    if resolved_deprecation.stage == RegistryDeprecationStage.SOFT_DEPRECATION:
        warnings.append("soft_deprecation")

    return CompatibilityEvaluationResult(
        compatible=True,
        warnings=tuple(warnings),
        override_applied=override_applied,
    )


def validate_registry_version_contract(version: RegistryVersion) -> tuple[bool, list[str]]:
    """Validate contract-level invariants for registry version payloads."""

    violations: list[str] = []

    if version.major < 0 or version.minor < 0 or version.patch < 0:
        violations.append("major/minor/patch must be non-negative integers")

    if not _looks_like_semver(version.schema_version):
        violations.append("schema_version must follow major.minor.patch")

    if version.deprecation_stage == RegistryDeprecationStage.REMOVED and not version.removed_in:
        violations.append("removed_in must be set when deprecation_stage is removed")

    if version.deprecated and version.deprecation_stage == RegistryDeprecationStage.ACTIVE:
        violations.append("deprecated=True cannot have active deprecation_stage")

    return (len(violations) == 0, violations)


def evaluate_protected_core_version_contract(
    *,
    required: RegistryVersion,
    candidate: RegistryVersion,
) -> CompatibilityEvaluationResult:
    """Strict version compatibility for protected-core artifacts.

    Protected core entries are immutable across major/minor/patch at runtime
    resolution time and cannot be overridden by compatibility overrides.
    """

    if (required.major, required.minor, required.patch) != (
        candidate.major,
        candidate.minor,
        candidate.patch,
    ):
        return CompatibilityEvaluationResult(
            compatible=False,
            rejection_reason="protected_core_version_mismatch",
            override_applied=False,
        )
    return CompatibilityEvaluationResult(compatible=True, override_applied=False)


def evaluate_deprecation_lifecycle(
    *,
    metadata: RegistryDeprecationMetadata,
    now: Optional[datetime] = None,
) -> RegistryDeprecationStage:
    """Return current deprecation stage from lifecycle metadata."""

    clock = now or datetime.now(timezone.utc)

    if metadata.removed_at is not None and clock >= metadata.removed_at:
        return RegistryDeprecationStage.REMOVED
    if metadata.hard_deprecation_at is not None and clock >= metadata.hard_deprecation_at:
        return RegistryDeprecationStage.HARD_DEPRECATION
    if metadata.deprecated_at is not None and clock >= metadata.deprecated_at:
        return RegistryDeprecationStage.SOFT_DEPRECATION
    return RegistryDeprecationStage.ACTIVE


def _default_deprecation(version: RegistryVersion) -> RegistryDeprecationMetadata:
    stage = version.deprecation_stage
    return RegistryDeprecationMetadata(
        stage=stage,
        review_required=stage in {
            RegistryDeprecationStage.HARD_DEPRECATION,
            RegistryDeprecationStage.REMOVED,
        },
    )


def _looks_like_semver(value: str) -> bool:
    parts = value.split(".")
    if len(parts) != 3:
        return False
    return all(part.isdigit() for part in parts)
