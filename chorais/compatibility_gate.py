"""X.7.3 Compatibility Gate — Version Compatibility Evaluation in Runtime.

Self-contained compatibility gate to wire X.6.2 Version Compatibility Contract
into provider/persona/memory resolution paths without import cycles.

Evaluates version compatibility in shadow mode (never throws), emitting
deterministic diagnostics for version mismatches, deprecations, and missing
version metadata.
"""

from __future__ import annotations

from dataclasses import dataclass, field, asdict
from datetime import datetime, timezone
from enum import Enum
from typing import Any, Mapping, Optional


class CompatibilityLevel(str, Enum):
    """Compatibility strictness level for version."""
    STRICT = "strict"
    MINOR_FLEXIBLE = "minor_flexible"
    PATCH_FLEXIBLE = "patch_flexible"


class DeprecationStage(str, Enum):
    """Deprecation lifecycle stages."""
    ACTIVE = "active"
    SOFT_DEPRECATION = "soft_deprecation"
    HARD_DEPRECATION = "hard_deprecation"
    REMOVED = "removed"


@dataclass(frozen=True)
class SemanticVersionTuple:
    """Lightweight semantic version (major.minor.patch)."""
    major: int
    minor: int
    patch: int
    
    @staticmethod
    def parse(version_str: str) -> SemanticVersionTuple:
        """Parse version string like '1.2.3' or '1.0'."""
        parts = version_str.strip().split('.')
        major = int(parts[0]) if len(parts) > 0 else 0
        minor = int(parts[1]) if len(parts) > 1 else 0
        patch = int(parts[2]) if len(parts) > 2 else 0
        return SemanticVersionTuple(major, minor, patch)
    
    def __str__(self) -> str:
        return f"{self.major}.{self.minor}.{self.patch}"


@dataclass(frozen=True)
class CompatibilityContext:
    """Configuration for compatibility evaluation."""
    category: str  # provider, persona, memory, cluster, expansion
    entry_name: str  # Provider, Analyst, etc.
    required_version: str  # Current version requirement
    candidate_version: str  # Version being evaluated
    compatibility_level: str = "patch_flexible"  # How flexible version matching is
    deprecated: bool = False
    deprecation_stage: str = "active"  # active, soft_deprecation, hard_deprecation, removed
    evaluated_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


@dataclass(frozen=True)
class CompatibilityDiagnostic:
    """Deterministic compatibility evaluation result."""
    code: str  # X7300-X7399
    severity: str  # info, warning, error
    category: str  # provider, persona, memory, etc.
    entry_name: str  # Provider/persona name
    message: str  # Human-readable message
    details: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class CompatibilityOverride:
    """Lightweight override contract for shadow-mode compatibility evaluation.

    Mirrors the X.6.2 RegistryCompatibilityOverride policy knobs without
    importing the authoritative contract module (avoids import cycles).
    """
    override_id: str
    approver: str
    reason: str
    allow_major_mismatch: bool = False
    allow_minor_mismatch: bool = True
    allow_patch_mismatch: bool = True


@dataclass(frozen=True)
class CompatibilityShadowResult:
    """Shadow-mode compatibility result with override attribution."""
    compatible: bool
    diagnostics: list[dict[str, Any]]
    override_applied: bool = False


def evaluate_compatibility_shadow_contract(
    required_version: str,
    candidate_version: str,
    *,
    compatibility_level: str = "patch_flexible",
    deprecated: bool = False,
    deprecation_stage: str = "active",
    override: Optional[CompatibilityOverride] = None,
) -> CompatibilityShadowResult:
    """
    Evaluate version compatibility in shadow mode with override attribution.

    Implements the X.6.2 override contract: when an override permits a mismatch
    that would otherwise reject, ``override_applied`` is set True in the output.
    Never throws.

    Args:
        required_version: Current version requirement (e.g., "1.2.0")
        candidate_version: Version being evaluated (e.g., "1.3.0")
        compatibility_level: How flexible to be (patch_flexible, minor_flexible, strict)
        deprecated: Whether variant is deprecated
        deprecation_stage: Deprecation lifecycle (active, soft_deprecation, hard_deprecation, removed)
        override: Optional override permitting otherwise-rejected mismatches

    Returns:
        CompatibilityShadowResult(compatible, diagnostics, override_applied)
    """
    diagnostics: list[dict[str, Any]] = []
    override_applied = False

    try:
        required = SemanticVersionTuple.parse(required_version)
        candidate = SemanticVersionTuple.parse(candidate_version)
    except (ValueError, IndexError):
        diagnostics.append({
            "code": "X7300",
            "severity": "warning",
            "category": "version",
            "entry_name": candidate_version,
            "message": f"Malformed version: required={required_version}, candidate={candidate_version}",
        })
        return CompatibilityShadowResult(False, diagnostics, override_applied)

    # Check major version match (always required unless override allows)
    if required.major != candidate.major:
        if override is None or not override.allow_major_mismatch:
            diagnostics.append({
                "code": "X7301",
                "severity": "error",
                "category": "version",
                "entry_name": str(candidate),
                "message": f"Incompatible major version: required {required.major}, got {candidate.major}",
                "details": {"required_major": required.major, "candidate_major": candidate.major},
            })
            return CompatibilityShadowResult(False, diagnostics, override_applied)
        override_applied = True

    # Check minor version based on compatibility level
    if required.minor != candidate.minor:
        minor_allowed = compatibility_level in ("minor_flexible", "patch_flexible")
        if override is not None and override.allow_minor_mismatch:
            minor_allowed = True
            override_applied = True
        if not minor_allowed:
            diagnostics.append({
                "code": "X7302",
                "severity": "error",
                "category": "version",
                "entry_name": str(candidate),
                "message": f"Incompatible minor version (strict mode): required {required.minor}, got {candidate.minor}",
                "details": {"required_minor": required.minor, "candidate_minor": candidate.minor},
            })
            return CompatibilityShadowResult(False, diagnostics, override_applied)
        if candidate.minor < required.minor:
            diagnostics.append({
                "code": "X7302",
                "severity": "warning",
                "category": "version",
                "entry_name": str(candidate),
                "message": f"Lower minor version: required {required.minor}, got {candidate.minor}",
                "details": {"required_minor": required.minor, "candidate_minor": candidate.minor},
            })

    # Check patch version based on compatibility level
    if required.patch != candidate.patch:
        patch_allowed = compatibility_level in ("minor_flexible", "patch_flexible")
        if override is not None and override.allow_patch_mismatch:
            patch_allowed = True
            override_applied = True
        if not patch_allowed:
            diagnostics.append({
                "code": "X7303",
                "severity": "error",
                "category": "version",
                "entry_name": str(candidate),
                "message": f"Incompatible patch version (strict mode): required {required.patch}, got {candidate.patch}",
                "details": {"required_patch": required.patch, "candidate_patch": candidate.patch},
            })
            return CompatibilityShadowResult(False, diagnostics, override_applied)
        if candidate.patch < required.patch and compatibility_level == "minor_flexible":
            diagnostics.append({
                "code": "X7303",
                "severity": "warning",
                "category": "version",
                "entry_name": str(candidate),
                "message": f"Lower patch version: required {required.patch}, got {candidate.patch}",
                "details": {"required_patch": required.patch, "candidate_patch": candidate.patch},
            })

    # Check deprecation status
    if deprecation_stage == "removed":
        diagnostics.append({
            "code": "X7304",
            "severity": "error",
            "category": "deprecation",
            "entry_name": str(candidate),
            "message": f"Version {candidate} has been removed",
        })
        return CompatibilityShadowResult(False, diagnostics, override_applied)
    elif deprecation_stage == "hard_deprecation":
        if override is None:
            diagnostics.append({
                "code": "X7305",
                "severity": "error",
                "category": "deprecation",
                "entry_name": str(candidate),
                "message": f"Version {candidate} is in hard deprecation",
            })
            return CompatibilityShadowResult(False, diagnostics, override_applied)
        override_applied = True
    elif deprecation_stage == "soft_deprecation":
        diagnostics.append({
            "code": "X7306",
            "severity": "warning",
            "category": "deprecation",
            "entry_name": str(candidate),
            "message": f"Version {candidate} is in soft deprecation",
        })

    return CompatibilityShadowResult(True, diagnostics, override_applied)


def evaluate_compatibility_shadow(
    required_version: str,
    candidate_version: str,
    *,
    compatibility_level: str = "patch_flexible",
    deprecated: bool = False,
    deprecation_stage: str = "active",
) -> tuple[bool, list[dict[str, Any]]]:
    """
    Evaluate version compatibility in shadow mode (never throws).

    Backward-compatible wrapper over :func:`evaluate_compatibility_shadow_contract`.

    Args:
        required_version: Current version requirement (e.g., "1.2.0")
        candidate_version: Version being evaluated (e.g., "1.3.0")
        compatibility_level: How flexible to be (patch_flexible, minor_flexible, strict)
        deprecated: Whether variant is deprecated
        deprecation_stage: Deprecation lifecycle (active, soft_deprecation, hard_deprecation, removed)

    Returns:
        (is_compatible, list_of_diagnostics)
    """
    result = evaluate_compatibility_shadow_contract(
        required_version,
        candidate_version,
        compatibility_level=compatibility_level,
        deprecated=deprecated,
        deprecation_stage=deprecation_stage,
    )
    return (result.compatible, result.diagnostics)


def validate_version_metadata_shadow(
    version: str,
    entry_name: str,
) -> list[dict[str, Any]]:
    """
    Validate version metadata in shadow mode (never throws).
    
    Args:
        version: Version string
        entry_name: Entry name
        
    Returns:
        List of diagnostic dicts (sorted deterministically)
    """
    diagnostics: list[dict[str, Any]] = []
    
    if not version:
        diagnostics.append({
            "code": "X7310",
            "severity": "warning",
            "category": "metadata",
            "entry_name": entry_name,
            "message": "Missing version metadata",
        })
        return diagnostics
    
    try:
        parsed = SemanticVersionTuple.parse(version)
        if parsed.major < 0 or parsed.minor < 0 or parsed.patch < 0:
            diagnostics.append({
                "code": "X7311",
                "severity": "warning",
                "category": "metadata",
                "entry_name": entry_name,
                "message": f"Invalid version {version}: negative version component",
            })
    except (ValueError, IndexError):
        diagnostics.append({
            "code": "X7312",
            "severity": "warning",
            "category": "metadata",
            "entry_name": entry_name,
            "message": f"Malformed version string: {version}",
        })
    
    # Sort diagnostically
    diagnostics.sort(
        key=lambda d: (d["code"], d["entry_name"], d["message"])
    )
    
    return diagnostics


def record_compatibility_diagnostics(
    target: dict[str, Any] | object,
    diagnostics: list[dict[str, Any]],
) -> None:
    """
    Record compatibility diagnostics on target, sorted deterministically.
    
    Args:
        target: Object or dict to attach diagnostics to
        diagnostics: List of diagnostic dicts
    """
    if not diagnostics:
        return
    
    # Sort deterministically
    sorted_diags = sorted(
        diagnostics,
        key=lambda d: (d.get("code", ""), d.get("category", ""), d.get("entry_name", ""), d.get("message", ""))
    )
    
    if isinstance(target, dict):
        if "compatibility_diagnostics" not in target:
            target["compatibility_diagnostics"] = []
        target["compatibility_diagnostics"].extend(sorted_diags)
    else:
        if not hasattr(target, "compatibility_diagnostics"):
            target.compatibility_diagnostics = []
        target.compatibility_diagnostics.extend(sorted_diags)


def extract_version_from_entry(
    entry: dict[str, Any] | object,
) -> Optional[str]:
    """
    Extract version string from registry entry.
    
    Args:
        entry: RegistryEntry dict or object
        
    Returns:
        Version string (e.g., "1.2.3") or None
    """
    if isinstance(entry, dict):
        return entry.get("version")
    else:
        return getattr(entry, "version", None)


def evaluate_compatibility_for_resolution(
    entry_name: str,
    entry_version: Optional[str],
    resolution_context: str,  # "provider", "persona", "memory", etc
    required_version: Optional[str] = None,
) -> list[dict[str, Any]]:
    """
    Evaluate compatibility during runtime resolution (shadow mode).
    
    Args:
        entry_name: Name of entry being resolved
        entry_version: Version of entry
        resolution_context: Type of resolution (provider, persona, memory)
        required_version: Required version if known
        
    Returns:
        List of diagnostic dicts
    """
    diagnostics: list[dict[str, Any]] = []
    
    # Check for missing version metadata
    if not entry_version:
        diagnostics.append({
            "code": "X7310",
            "severity": "warning",
            "category": resolution_context,
            "entry_name": entry_name,
            "message": f"Missing version metadata for {resolution_context} '{entry_name}'",
        })
        return diagnostics
    
    # Validate version format
    version_diags = validate_version_metadata_shadow(entry_version, entry_name)
    if version_diags:
        diagnostics.extend(version_diags)
    
    # If required version is specified, evaluate compatibility
    if required_version and entry_version != required_version:
        compatible, compat_diags = evaluate_compatibility_shadow(
            required_version,
            entry_version,
            compatibility_level="patch_flexible",
        )
        diagnostics.extend(compat_diags)
    
    # Sort deterministically
    diagnostics.sort(
        key=lambda d: (d.get("code", ""), d.get("category", ""), d.get("entry_name", ""), d.get("message", ""))
    )
    
    return diagnostics
