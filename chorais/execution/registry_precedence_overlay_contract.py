"""Precedence and Overlay Consolidation Contract (X.6.4).

Defines canonical precedence hierarchy, overlay/override data models,
error semantics, and interface contracts for deterministic resolution.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from enum import Enum
import hashlib
import json
from typing import Any, Mapping, Optional, Protocol


class RegistryPrecedenceLayer(str, Enum):
    """Canonical precedence hierarchy (highest to lowest)."""

    RUNTIME_HUB = "runtime_registry_hub"
    WORKSPACE_OVERLAY = "workspace_overlay"
    SCENA_OVERLAY = "scena_overlay"
    PLUGIN_OVERRIDE = "plugin_override"
    LOADER_ADMISSION = "loader_admission_source"
    STDLIB_DEFAULT = "stdlib_default"


class RegistryOverlayKind(str, Enum):
    """Canonical overlay categories."""

    WORKSPACE = "workspace"
    SCENA = "scena"
    GOVERNANCE_METADATA = "governance_metadata"
    COMPATIBILITY = "compatibility"
    PROVENANCE = "provenance"
    SECURITY = "security"


class RegistryOverrideKind(str, Enum):
    """Canonical override categories."""

    EXPLICIT = "explicit"
    IMPLICIT = "implicit"


@dataclass(frozen=True)
class RegistryPrecedenceRule:
    """Canonical precedence rule contract."""

    rule_id: str
    layer_order: tuple[RegistryPrecedenceLayer, ...] = field(
        default_factory=lambda: (
            RegistryPrecedenceLayer.RUNTIME_HUB,
            RegistryPrecedenceLayer.WORKSPACE_OVERLAY,
            RegistryPrecedenceLayer.SCENA_OVERLAY,
            RegistryPrecedenceLayer.PLUGIN_OVERRIDE,
            RegistryPrecedenceLayer.LOADER_ADMISSION,
            RegistryPrecedenceLayer.STDLIB_DEFAULT,
        )
    )
    deterministic: bool = True
    immutable_after_resolution: bool = True
    schema_version: str = "1.0.0"

    def canonical_payload(self) -> dict[str, Any]:
        payload = asdict(self)
        payload["layer_order"] = [layer.value for layer in self.layer_order]
        return payload

    def canonical_serialization(self) -> str:
        return _canonical_json(self.canonical_payload())

    def canonical_hash(self) -> str:
        return _canonical_hash(self.canonical_payload())


def build_precedence_metadata(
    *,
    layer: str,
    source_type: str,
    overlay_depth: int,
    override_flags: Mapping[str, Any] | None = None,
) -> dict[str, Any]:
    """Build the canonical authoritative precedence metadata surface."""

    normalized_layer = layer if layer.endswith("_overlay") or layer.endswith("_hub") else f"{layer}_overlay"
    return {
        "layer": normalized_layer,
        "source_type": source_type,
        "overlay_depth": overlay_depth,
        "override_flags": dict(override_flags or {}),
        "precedence_policy": "authoritative",
        "federation_precedence": None,
    }


@dataclass(frozen=True)
class RegistryOverlay:
    """Canonical overlay contract object."""

    overlay_id: str
    overlay_kind: RegistryOverlayKind
    target_entry_id: str
    source_layer: RegistryPrecedenceLayer
    payload: Mapping[str, Any] = field(default_factory=dict)
    provenance_context: Mapping[str, Any] = field(default_factory=dict)
    security_context: Mapping[str, Any] = field(default_factory=dict)
    version_context: Mapping[str, Any] = field(default_factory=dict)
    governance_context: Mapping[str, Any] = field(default_factory=dict)
    applied_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def canonical_payload(self) -> dict[str, Any]:
        payload = asdict(self)
        payload["overlay_kind"] = self.overlay_kind.value
        payload["source_layer"] = self.source_layer.value
        payload["applied_at"] = _canonical_timestamp(self.applied_at)
        return _normalize(payload)

    def canonical_hash(self) -> str:
        return _canonical_hash(self.canonical_payload())


@dataclass(frozen=True)
class RegistryOverride:
    """Canonical override contract object."""

    override_id: str
    override_kind: RegistryOverrideKind
    target_entry_id: str
    source_layer: RegistryPrecedenceLayer
    reason: str
    approver: Optional[str] = None
    security_validated: bool = False
    compatibility_validated: bool = False
    provenance_attributed: bool = False
    governance_validated: bool = False
    metadata: Mapping[str, Any] = field(default_factory=dict)

    def canonical_payload(self) -> dict[str, Any]:
        payload = asdict(self)
        payload["override_kind"] = self.override_kind.value
        payload["source_layer"] = self.source_layer.value
        return _normalize(payload)

    def canonical_hash(self) -> str:
        return _canonical_hash(self.canonical_payload())


class RegistryPrecedenceError(Exception):
    """Base precedence contract error."""

    error_code: str = "REGISTRY_PRECEDENCE_ERROR"

    def __init__(self, message: str, *, details: Optional[dict[str, Any]] = None):
        self.message = message
        self.details = details or {}
        super().__init__(message)


class PrecedenceConflictError(RegistryPrecedenceError):
    error_code = "PRECEDENCE_CONFLICT"


class PrecedenceViolationError(RegistryPrecedenceError):
    error_code = "PRECEDENCE_VIOLATION"


class RegistryOverlayError(Exception):
    """Base overlay contract error."""

    error_code: str = "REGISTRY_OVERLAY_ERROR"

    def __init__(self, message: str, *, details: Optional[dict[str, Any]] = None):
        self.message = message
        self.details = details or {}
        super().__init__(message)


class OverlayConflictError(RegistryOverlayError):
    error_code = "OVERLAY_CONFLICT"


class OverlayViolationError(RegistryOverlayError):
    error_code = "OVERLAY_VIOLATION"


class RegistryOverrideError(Exception):
    """Base override contract error."""

    error_code: str = "REGISTRY_OVERRIDE_ERROR"

    def __init__(self, message: str, *, details: Optional[dict[str, Any]] = None):
        self.message = message
        self.details = details or {}
        super().__init__(message)


class OverrideConflictError(RegistryOverrideError):
    error_code = "OVERRIDE_CONFLICT"


class GovernanceOverrideViolationError(RegistryOverrideError):
    error_code = "GOVERNANCE_OVERRIDE_VIOLATION"


class ProvenanceOverrideViolationError(RegistryOverrideError):
    error_code = "PROVENANCE_OVERRIDE_VIOLATION"


class SecurityOverrideViolationError(RegistryOverrideError):
    error_code = "SECURITY_OVERRIDE_VIOLATION"


class CompatibilityOverrideViolationError(RegistryOverrideError):
    error_code = "COMPATIBILITY_OVERRIDE_VIOLATION"


class PrecedenceEvaluator(Protocol):
    def evaluate_precedence(
        self,
        *,
        rule: RegistryPrecedenceRule,
        candidates: tuple[Mapping[str, Any], ...],
    ) -> tuple[bool, Optional[str], Optional[Mapping[str, Any]]]:
        ...


class OverlayApplicator(Protocol):
    def apply_overlay(
        self,
        *,
        base: Mapping[str, Any],
        overlay: RegistryOverlay,
    ) -> tuple[bool, Optional[str], Mapping[str, Any]]:
        ...


class OverrideValidator(Protocol):
    def validate_override(
        self,
        *,
        override: RegistryOverride,
    ) -> tuple[bool, Optional[str]]:
        ...


class ConflictDetector(Protocol):
    def detect_conflict(
        self,
        *,
        overlays: tuple[RegistryOverlay, ...],
        overrides: tuple[RegistryOverride, ...],
    ) -> tuple[bool, Optional[str]]:
        ...


class GovernanceAwarePrecedenceEvaluator(Protocol):
    def evaluate_with_governance(
        self,
        *,
        rule: RegistryPrecedenceRule,
        candidate: Mapping[str, Any],
    ) -> tuple[bool, Optional[str]]:
        ...


class ProvenanceAwarePrecedenceEvaluator(Protocol):
    def evaluate_with_provenance(
        self,
        *,
        rule: RegistryPrecedenceRule,
        candidate: Mapping[str, Any],
    ) -> tuple[bool, Optional[str]]:
        ...


class VersionAwarePrecedenceEvaluator(Protocol):
    def evaluate_with_version(
        self,
        *,
        rule: RegistryPrecedenceRule,
        candidate: Mapping[str, Any],
    ) -> tuple[bool, Optional[str]]:
        ...


class SecurityAwarePrecedenceEvaluator(Protocol):
    def evaluate_with_security(
        self,
        *,
        rule: RegistryPrecedenceRule,
        candidate: Mapping[str, Any],
    ) -> tuple[bool, Optional[str]]:
        ...


def validate_precedence_contract(
    *,
    rule: RegistryPrecedenceRule,
    overlays: tuple[RegistryOverlay, ...],
    overrides: tuple[RegistryOverride, ...],
) -> tuple[bool, list[str]]:
    """Validate X.6.4 contract-level precedence and overlay invariants."""

    violations: list[str] = []

    expected_order = (
        RegistryPrecedenceLayer.RUNTIME_HUB,
        RegistryPrecedenceLayer.WORKSPACE_OVERLAY,
        RegistryPrecedenceLayer.SCENA_OVERLAY,
        RegistryPrecedenceLayer.PLUGIN_OVERRIDE,
        RegistryPrecedenceLayer.LOADER_ADMISSION,
        RegistryPrecedenceLayer.STDLIB_DEFAULT,
    )
    if rule.layer_order != expected_order:
        violations.append("layer_order must match canonical X.6.4 precedence hierarchy")

    if not rule.deterministic:
        violations.append("deterministic must be true")

    if not rule.immutable_after_resolution:
        violations.append("immutable_after_resolution must be true")

    if not _looks_like_semver(rule.schema_version):
        violations.append("schema_version must be semantic version (major.minor.patch)")

    overlay_targets = [overlay.target_entry_id for overlay in overlays]
    if len(overlay_targets) != len(set(overlay_targets)):
        violations.append("overlay conflicts detected: duplicate target_entry_id")

    for override in overrides:
        if override.override_kind == RegistryOverrideKind.EXPLICIT and not override.approver:
            violations.append("explicit overrides require approver")
        if not override.security_validated:
            violations.append("override must be security_validated before acceptance")
        if not override.compatibility_validated:
            violations.append("override must be compatibility_validated before acceptance")
        if not override.provenance_attributed:
            violations.append("override must be provenance_attributed before acceptance")
        if not override.governance_validated:
            violations.append("override must be governance_validated before acceptance")

    return (len(violations) == 0, violations)


def _looks_like_semver(value: str) -> bool:
    parts = value.split(".")
    if len(parts) != 3:
        return False
    return all(part.isdigit() for part in parts)


def _canonical_timestamp(value: datetime) -> str:
    utc_value = value.astimezone(timezone.utc)
    return utc_value.replace(microsecond=0).isoformat().replace("+00:00", "Z")


def _normalize(value: Any) -> Any:
    if isinstance(value, datetime):
        return _canonical_timestamp(value)
    if isinstance(value, dict):
        return {key: _normalize(value[key]) for key in sorted(value)}
    if isinstance(value, list):
        return [_normalize(item) for item in value]
    if isinstance(value, tuple):
        return [_normalize(item) for item in value]
    if isinstance(value, Enum):
        return value.value
    return value


def _canonical_json(payload: object) -> str:
    normalized = _normalize(payload)
    return json.dumps(normalized, sort_keys=True, separators=(",", ":"))


def _canonical_hash(payload: object) -> str:
    return hashlib.sha256(_canonical_json(payload).encode("utf-8")).hexdigest()
