"""Registry Provenance Contract (X.6.1).

Defines canonical provenance data models, deterministic serialization rules,
and governance-facing validation semantics for registry entries.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, field, replace
from datetime import datetime, timezone
from enum import Enum
from typing import Any, Mapping, Optional, Sequence

from chorais.runtime.replay_contract import canonical_hash as replay_canonical_hash
from chorais.runtime.replay_contract import canonical_json


class RegistryProvenanceTrustLevel(str, Enum):
    """Trust classification used by governance and admissibility checks."""

    TRUSTED = "trusted"
    AUTHORIZED = "authorized"
    GUEST = "guest"
    UNTRUSTED = "untrusted"


class RegistryProvenanceSignatureStatus(str, Enum):
    """Signature state carried by the provenance contract."""

    UNSIGNED = "unsigned"
    PRESENT_UNVERIFIED = "present_unverified"
    VERIFIED = "verified"
    INVALID = "invalid"


class RegistryProvenanceTamperStatus(str, Enum):
    """Tamper state carried by the provenance contract."""

    CLEAR = "clear"
    SUSPECTED = "suspected"
    DETECTED = "detected"


@dataclass(frozen=True)
class RegistryProvenanceSource:
    """Canonical source attribution for a registry entry."""

    source: str
    source_type: str
    source_uri: Optional[str] = None
    loader_context: Mapping[str, Any] = field(default_factory=dict)
    admission_context: Mapping[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class RegistryProvenanceChain:
    """Ordered chain used for import and transformation lineage."""

    name: str
    hops: tuple[str, ...] = field(default_factory=tuple)


class RegistryProvenanceError(Exception):
    """Base provenance contract error."""

    error_code: str = "REGISTRY_PROVENANCE_ERROR"

    def __init__(self, message: str, *, details: Optional[dict[str, Any]] = None):
        self.message = message
        self.details = details or {}
        super().__init__(message)


class MissingProvenanceError(RegistryProvenanceError):
    error_code = "MISSING_PROVENANCE"


class MalformedProvenanceError(RegistryProvenanceError):
    error_code = "MALFORMED_PROVENANCE"


class InvalidTrustLevelError(RegistryProvenanceError):
    error_code = "INVALID_TRUST_LEVEL"


class InvalidSignatureStatusError(RegistryProvenanceError):
    error_code = "INVALID_SIGNATURE_STATUS"


class TamperDetectionFailureError(RegistryProvenanceError):
    error_code = "TAMPER_DETECTION_FAILURE"


class ProvenanceMergeConflictError(RegistryProvenanceError):
    error_code = "PROVENANCE_MERGE_CONFLICT"


class ProvenanceReplayMismatchError(RegistryProvenanceError):
    error_code = "PROVENANCE_REPLAY_MISMATCH"


@dataclass(frozen=True)
class RegistryProvenance:
    """Canonical provenance model for registry entries."""

    source: str
    source_type: str
    source_uri: Optional[str] = None
    import_chain: tuple[str, ...] = field(default_factory=tuple)
    transformation_chain: tuple[str, ...] = field(default_factory=tuple)
    trust_level: RegistryProvenanceTrustLevel = RegistryProvenanceTrustLevel.AUTHORIZED
    signature_status: RegistryProvenanceSignatureStatus = (
        RegistryProvenanceSignatureStatus.UNSIGNED
    )
    tamper_status: RegistryProvenanceTamperStatus = RegistryProvenanceTamperStatus.CLEAR
    schema_version: str = "1.0.0"
    provenance_version: str = "1.0.0"
    provenance_hash: Optional[str] = None
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    loader_context: Mapping[str, Any] = field(default_factory=dict)
    admission_context: Mapping[str, Any] = field(default_factory=dict)

    def canonical_payload(self) -> dict[str, Any]:
        """Return canonical payload with deterministic field normalization."""

        payload = asdict(self)
        payload["timestamp"] = _canonical_timestamp(self.timestamp)
        # Hash is derived from canonical payload; exclude it to avoid recursion.
        payload["provenance_hash"] = None
        return _normalize(payload)

    def canonical_serialization(self) -> str:
        """Return canonical JSON string compatible with replay contract encoding."""

        return canonical_json(self.canonical_payload())

    def canonical_hash(self) -> str:
        """Return deterministic hash over canonical payload."""

        return replay_canonical_hash(self.canonical_payload())

    def with_computed_hash(self) -> RegistryProvenance:
        """Return immutable copy with computed provenance hash populated."""

        return replace(self, provenance_hash=self.canonical_hash())

    def is_replay_equivalent(self, other: RegistryProvenance) -> bool:
        """Replay equivalence requires canonical payload equality."""

        return self.canonical_payload() == other.canonical_payload()

    @classmethod
    def from_legacy(
        cls,
        *,
        source: str,
        source_type: str,
        source_uri: Optional[str] = None,
        loader_context: Optional[Mapping[str, Any]] = None,
        admission_context: Optional[Mapping[str, Any]] = None,
    ) -> RegistryProvenance:
        """Migration boundary for provenance-less legacy entries."""

        return cls(
            source=source,
            source_type=source_type,
            source_uri=source_uri,
            import_chain=("legacy_entry",),
            transformation_chain=("x6.1_contract_migration",),
            trust_level=RegistryProvenanceTrustLevel.AUTHORIZED,
            signature_status=RegistryProvenanceSignatureStatus.UNSIGNED,
            tamper_status=RegistryProvenanceTamperStatus.CLEAR,
            loader_context=dict(loader_context or {}),
            admission_context=dict(admission_context or {}),
        )


def merge_registry_provenance(
    base: RegistryProvenance,
    overlay: RegistryProvenance,
    *,
    allow_source_override: bool = False,
) -> RegistryProvenance:
    """Merge base and overlay provenance under deterministic contract rules."""

    if not allow_source_override and (
        overlay.source != base.source or overlay.source_type != base.source_type
    ):
        raise ProvenanceMergeConflictError(
            "Overlay provenance source mismatch",
            details={
                "base_source": base.source,
                "overlay_source": overlay.source,
                "base_source_type": base.source_type,
                "overlay_source_type": overlay.source_type,
            },
        )

    merged_import_chain = _merge_chain(base.import_chain, overlay.import_chain)
    merged_transformation_chain = _merge_chain(
        base.transformation_chain,
        overlay.transformation_chain,
    )

    return RegistryProvenance(
        source=overlay.source if allow_source_override else base.source,
        source_type=overlay.source_type if allow_source_override else base.source_type,
        source_uri=overlay.source_uri or base.source_uri,
        import_chain=merged_import_chain,
        transformation_chain=merged_transformation_chain,
        trust_level=overlay.trust_level,
        signature_status=overlay.signature_status,
        tamper_status=overlay.tamper_status,
        schema_version=overlay.schema_version,
        provenance_version=overlay.provenance_version,
        provenance_hash=None,
        timestamp=overlay.timestamp,
        loader_context={**dict(base.loader_context), **dict(overlay.loader_context)},
        admission_context={**dict(base.admission_context), **dict(overlay.admission_context)},
    ).with_computed_hash()


def validate_registry_provenance(
    provenance: RegistryProvenance,
) -> tuple[bool, list[str]]:
    """Validate canonical provenance invariants for X.6.1 contract."""

    violations: list[str] = []

    if not provenance.source:
        violations.append("source must be non-empty")
    if not provenance.source_type:
        violations.append("source_type must be non-empty")
    if provenance.signature_status == RegistryProvenanceSignatureStatus.INVALID:
        violations.append("signature_status cannot be invalid for accepted entries")
    if provenance.tamper_status == RegistryProvenanceTamperStatus.DETECTED:
        violations.append("tamper_status detected indicates hard-stop rejection")
    if not _looks_like_semver(provenance.schema_version):
        violations.append("schema_version must be semantic version (major.minor.patch)")
    if not _looks_like_semver(provenance.provenance_version):
        violations.append("provenance_version must be semantic version (major.minor.patch)")

    return (len(violations) == 0, violations)


def _merge_chain(base_chain: Sequence[str], overlay_chain: Sequence[str]) -> tuple[str, ...]:
    ordered: list[str] = []
    for item in [*base_chain, *overlay_chain]:
        if item and item not in ordered:
            ordered.append(item)
    return tuple(ordered)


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
