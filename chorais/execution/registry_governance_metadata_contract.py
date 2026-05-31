"""Governance Metadata Unification Contract (X.6.5).

Defines canonical governance metadata model, validation/merge interfaces,
and deterministic contract invariants for registry governance surfaces.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from enum import Enum
import hashlib
import json
from typing import Any, Mapping, Optional, Protocol


class RegistryGovernanceRiskClass(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class RegistryGovernanceImpactClass(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class RegistryTrustBoundary(str, Enum):
    INTERNAL = "internal"
    EXTERNAL = "external"
    CROSS_TENANT = "cross-tenant"


@dataclass(frozen=True)
class RegistryIdentityMetadata:
    persona_identity: Optional[str] = None
    provider_identity: Optional[str] = None
    memory_identity: Optional[str] = None
    capability_identity: Optional[str] = None
    governance_identity: Optional[str] = None


@dataclass(frozen=True)
class RegistryCapabilityMetadata:
    capability_envelope: tuple[str, ...] = field(default_factory=tuple)
    capability_constraints: tuple[str, ...] = field(default_factory=tuple)
    capability_ceilings: tuple[str, ...] = field(default_factory=tuple)
    capability_compatibility: tuple[str, ...] = field(default_factory=tuple)


@dataclass(frozen=True)
class RegistryBehavioralMetadata:
    behavioral_constraints: tuple[str, ...] = field(default_factory=tuple)
    behavioral_invariants: tuple[str, ...] = field(default_factory=tuple)
    behavioral_override_semantics: tuple[str, ...] = field(default_factory=tuple)


@dataclass(frozen=True)
class RegistryLifecycleMetadata:
    creation_timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    update_timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    deprecation_metadata: Mapping[str, Any] = field(default_factory=dict)
    removal_metadata: Mapping[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class RegistryEthicsMetadata:
    ethical_constraints: tuple[str, ...] = field(default_factory=tuple)
    ethical_override_semantics: tuple[str, ...] = field(default_factory=tuple)
    ethical_provenance: Mapping[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class RegistryCompatibilityMetadata:
    compatibility_level: str = "default"
    compatibility_override: Optional[str] = None
    compatibility_evaluator_inputs: Mapping[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class RegistryForensicsMetadata:
    audit_chain: tuple[str, ...] = field(default_factory=tuple)
    forensic_markers: tuple[str, ...] = field(default_factory=tuple)
    forensic_provenance: Mapping[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class RegistryGovernanceEnvelopeMetadata:
    governance_ceilings: tuple[str, ...] = field(default_factory=tuple)
    governance_constraints: tuple[str, ...] = field(default_factory=tuple)
    governance_override_semantics: tuple[str, ...] = field(default_factory=tuple)


@dataclass(frozen=True)
class RegistryGovernanceMetadata:
    identity: RegistryIdentityMetadata
    capability: RegistryCapabilityMetadata
    behavioral: RegistryBehavioralMetadata
    lifecycle: RegistryLifecycleMetadata
    ethics: RegistryEthicsMetadata
    compatibility: RegistryCompatibilityMetadata
    forensics: RegistryForensicsMetadata
    envelope: RegistryGovernanceEnvelopeMetadata
    risk_class: RegistryGovernanceRiskClass = RegistryGovernanceRiskClass.MEDIUM
    impact_class: RegistryGovernanceImpactClass = RegistryGovernanceImpactClass.MEDIUM
    trust_boundary: RegistryTrustBoundary = RegistryTrustBoundary.INTERNAL
    provenance_aware: bool = True
    version_aware: bool = True
    security_aware: bool = True
    precedence_aware: bool = True
    schema_version: str = "1.0.0"
    extensions: Mapping[str, Any] = field(default_factory=dict)

    def canonical_payload(self) -> dict[str, Any]:
        payload = asdict(self)
        payload["lifecycle"]["creation_timestamp"] = _canonical_timestamp(
            self.lifecycle.creation_timestamp
        )
        payload["lifecycle"]["update_timestamp"] = _canonical_timestamp(
            self.lifecycle.update_timestamp
        )
        return _normalize(payload)

    def canonical_serialization(self) -> str:
        return _canonical_json(self.canonical_payload())

    def canonical_hash(self) -> str:
        return _canonical_hash(self.canonical_payload())


class RegistryGovernanceMetadataError(Exception):
    error_code: str = "REGISTRY_GOVERNANCE_METADATA_ERROR"

    def __init__(self, message: str, *, details: Optional[dict[str, Any]] = None):
        self.message = message
        self.details = details or {}
        super().__init__(message)


class MetadataSchemaViolationError(RegistryGovernanceMetadataError):
    error_code = "METADATA_SCHEMA_VIOLATION"


class MetadataMergeConflictError(RegistryGovernanceMetadataError):
    error_code = "METADATA_MERGE_CONFLICT"


class MetadataOverrideViolationError(RegistryGovernanceMetadataError):
    error_code = "METADATA_OVERRIDE_VIOLATION"


class MetadataProvenanceViolationError(RegistryGovernanceMetadataError):
    error_code = "METADATA_PROVENANCE_VIOLATION"


class MetadataVersionCompatibilityViolationError(RegistryGovernanceMetadataError):
    error_code = "METADATA_VERSION_COMPATIBILITY_VIOLATION"


class MetadataSecurityViolationError(RegistryGovernanceMetadataError):
    error_code = "METADATA_SECURITY_VIOLATION"


class MetadataPrecedenceViolationError(RegistryGovernanceMetadataError):
    error_code = "METADATA_PRECEDENCE_VIOLATION"


class GovernanceMetadataValidator(Protocol):
    def validate_metadata(
        self,
        metadata: RegistryGovernanceMetadata,
    ) -> tuple[bool, list[str]]:
        ...


class GovernanceMetadataMerger(Protocol):
    def merge_metadata(
        self,
        base: RegistryGovernanceMetadata,
        overlay: RegistryGovernanceMetadata,
    ) -> tuple[bool, Optional[str], RegistryGovernanceMetadata]:
        ...


class GovernanceMetadataOverrideValidator(Protocol):
    def validate_override(
        self,
        base: RegistryGovernanceMetadata,
        override: RegistryGovernanceMetadata,
    ) -> tuple[bool, Optional[str]]:
        ...


class GovernanceMetadataProvenanceValidator(Protocol):
    def validate_provenance_awareness(
        self,
        metadata: RegistryGovernanceMetadata,
    ) -> tuple[bool, Optional[str]]:
        ...


class GovernanceMetadataVersionCompatibilityValidator(Protocol):
    def validate_version_awareness(
        self,
        metadata: RegistryGovernanceMetadata,
    ) -> tuple[bool, Optional[str]]:
        ...


class GovernanceMetadataSecurityValidator(Protocol):
    def validate_security_awareness(
        self,
        metadata: RegistryGovernanceMetadata,
    ) -> tuple[bool, Optional[str]]:
        ...


class GovernanceMetadataPrecedenceValidator(Protocol):
    def validate_precedence_awareness(
        self,
        metadata: RegistryGovernanceMetadata,
    ) -> tuple[bool, Optional[str]]:
        ...


def validate_registry_governance_metadata_contract(
    metadata: RegistryGovernanceMetadata,
) -> tuple[bool, list[str]]:
    """Validate X.6.5 governance metadata contract invariants."""

    violations: list[str] = []

    if metadata.lifecycle.creation_timestamp > metadata.lifecycle.update_timestamp:
        violations.append("creation_timestamp must be <= update_timestamp")

    if not metadata.provenance_aware:
        violations.append("metadata must be provenance_aware")
    if not metadata.version_aware:
        violations.append("metadata must be version_aware")
    if not metadata.security_aware:
        violations.append("metadata must be security_aware")
    if not metadata.precedence_aware:
        violations.append("metadata must be precedence_aware")

    if not _looks_like_semver(metadata.schema_version):
        violations.append("schema_version must be semantic version (major.minor.patch)")

    if metadata.extensions:
        reserved = {
            "identity",
            "capability",
            "behavioral",
            "lifecycle",
            "ethics",
            "compatibility",
            "forensics",
            "envelope",
        }
        overlap = sorted(reserved.intersection(metadata.extensions.keys()))
        if overlap:
            violations.append(
                f"extensions must not shadow canonical metadata pillars: {', '.join(overlap)}"
            )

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
