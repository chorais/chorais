"""Federation Readiness Contract (X.6.8).

Defines canonical federation metadata, invariants, trust boundaries,
precedence/conflict policies, governance semantics, and extension points
for future distributed registry federation.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Any, Mapping, Optional, Protocol

from chorais.runtime.replay_contract import canonical_hash as replay_canonical_hash
from chorais.runtime.replay_contract import canonical_json


class RegistrySourceType(str, Enum):
    LOCAL = "local"
    REMOTE = "remote"
    TENANT = "tenant"
    FEDERATED = "federated"
    EPHEMERAL = "ephemeral"


class RegistryFederationTrustLevel(str, Enum):
    UNTRUSTED = "untrusted"
    LIMITED = "limited"
    TRUSTED = "trusted"
    ANCHORED = "anchored"


class RegistryFederationConflictPolicy(str, Enum):
    FAIL_CLOSED = "fail_closed"
    LOCAL_AUTHORITY_FIRST = "local_authority_first"
    TRUST_THEN_PRECEDENCE = "trust_then_precedence"


@dataclass(frozen=True)
class RegistrySourceMetadata:
    source_id: str
    source_type: RegistrySourceType
    source_uri: str
    source_trust_level: RegistryFederationTrustLevel
    source_precedence: int
    source_provenance_chain: tuple[str, ...] = field(default_factory=tuple)
    source_security_metadata: Mapping[str, Any] = field(default_factory=dict)
    source_version_metadata: Mapping[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class RegistryFederationPrecedencePolicy:
    policy_id: str
    hierarchy: tuple[str, ...] = field(default_factory=tuple)
    override_semantics: tuple[str, ...] = field(default_factory=tuple)
    overlay_semantics: tuple[str, ...] = field(default_factory=tuple)
    provenance_aware: bool = True
    security_aware: bool = True
    compatibility_aware: bool = True


@dataclass(frozen=True)
class RegistryFederationMetadata:
    source: RegistrySourceMetadata
    federation_boundary: str
    federation_trust_anchor: tuple[str, ...] = field(default_factory=tuple)
    federation_conflict_policy: RegistryFederationConflictPolicy = (
        RegistryFederationConflictPolicy.FAIL_CLOSED
    )
    federation_precedence_policy: RegistryFederationPrecedencePolicy = field(
        default_factory=lambda: RegistryFederationPrecedencePolicy(
            policy_id="default-federation-precedence",
            hierarchy=("local", "tenant", "federated", "remote", "ephemeral"),
            override_semantics=("explicit_governance_approval",),
            overlay_semantics=("layered_no_bypass",),
        )
    )
    federation_override_policy: tuple[str, ...] = field(default_factory=tuple)
    federation_extension_points: tuple[str, ...] = field(default_factory=tuple)
    trust_boundaries: tuple[str, ...] = field(default_factory=tuple)
    trust_inheritance: tuple[str, ...] = field(default_factory=tuple)
    trust_override_semantics: tuple[str, ...] = field(default_factory=tuple)
    trust_downgrade_semantics: tuple[str, ...] = field(default_factory=tuple)
    trust_provenance: tuple[str, ...] = field(default_factory=tuple)
    governance_semantics: tuple[str, ...] = field(default_factory=tuple)
    deterministic_replay_safe: bool = True
    backward_compatible_non_federated: bool = True
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    schema_version: str = "1.0.0"

    def canonical_payload(self) -> dict[str, Any]:
        payload = asdict(self)
        payload["source"]["source_type"] = self.source.source_type.value
        payload["source"]["source_trust_level"] = self.source.source_trust_level.value
        payload["federation_conflict_policy"] = self.federation_conflict_policy.value
        payload["created_at"] = _canonical_timestamp(self.created_at)
        payload["updated_at"] = _canonical_timestamp(self.updated_at)
        return _normalize(payload)

    def canonical_serialization(self) -> str:
        return canonical_json(self.canonical_payload())

    def canonical_hash(self) -> str:
        return replay_canonical_hash(self.canonical_payload())


class RegistryFederationError(Exception):
    error_code: str = "REGISTRY_FEDERATION_ERROR"

    def __init__(self, message: str, *, details: Optional[dict[str, Any]] = None):
        self.message = message
        self.details = details or {}
        super().__init__(message)


class RegistryFederationTrustError(RegistryFederationError):
    error_code = "REGISTRY_FEDERATION_TRUST_ERROR"


class RegistryFederationPrecedenceError(RegistryFederationError):
    error_code = "REGISTRY_FEDERATION_PRECEDENCE_ERROR"


class RegistryFederationConflictError(RegistryFederationError):
    error_code = "REGISTRY_FEDERATION_CONFLICT_ERROR"


class RegistryFederationGovernanceError(RegistryFederationError):
    error_code = "REGISTRY_FEDERATION_GOVERNANCE_ERROR"


class RegistryFederationMetadataValidator(Protocol):
    def validate_federation_metadata(
        self,
        metadata: RegistryFederationMetadata,
    ) -> tuple[bool, list[str]]:
        ...


class RegistryFederationPrecedenceEvaluator(Protocol):
    def evaluate_precedence(
        self,
        metadata_items: tuple[RegistryFederationMetadata, ...],
    ) -> tuple[bool, Optional[str]]:
        ...


class RegistryFederationConflictArbitrator(Protocol):
    def arbitrate_conflict(
        self,
        left: RegistryFederationMetadata,
        right: RegistryFederationMetadata,
    ) -> tuple[bool, Optional[str]]:
        ...


class RegistryFederationGovernanceValidator(Protocol):
    def validate_governance(
        self,
        metadata: RegistryFederationMetadata,
    ) -> tuple[bool, Optional[str]]:
        ...


class RegistryFederationTrustEvaluator(Protocol):
    def evaluate_trust(
        self,
        metadata: RegistryFederationMetadata,
    ) -> tuple[bool, Optional[str]]:
        ...


def build_default_registry_federation_metadata() -> RegistryFederationMetadata:
    now = datetime(2026, 4, 13, tzinfo=timezone.utc)
    return RegistryFederationMetadata(
        source=RegistrySourceMetadata(
            source_id="source-local-default",
            source_type=RegistrySourceType.LOCAL,
            source_uri="chorais://registry/local",
            source_trust_level=RegistryFederationTrustLevel.ANCHORED,
            source_precedence=0,
            source_provenance_chain=("local:root", "local:registry"),
            source_security_metadata={"signed": True, "tamper_status": "clean"},
            source_version_metadata={"schema": "1.0.0", "compatibility": "forward"},
        ),
        federation_boundary="local-plus-federated-contract-boundary",
        federation_trust_anchor=("local-root-anchor",),
        federation_conflict_policy=RegistryFederationConflictPolicy.TRUST_THEN_PRECEDENCE,
        federation_precedence_policy=RegistryFederationPrecedencePolicy(
            policy_id="x68-federation-precedence",
            hierarchy=("local", "tenant", "federated", "remote", "ephemeral"),
            override_semantics=("explicit_governance_approval", "no_security_bypass"),
            overlay_semantics=("deterministic_layered_overlay",),
            provenance_aware=True,
            security_aware=True,
            compatibility_aware=True,
        ),
        federation_override_policy=("local-envelope-override-only",),
        federation_extension_points=(
            "distributed_registry_sync",
            "remote_trust_exchange",
            "multi_tenant_overlays",
            "remote_registry_signing",
            "remote_provenance_chains",
            "federated_precedence_resolution",
        ),
        trust_boundaries=("local-to-tenant", "tenant-to-federated", "federated-to-remote"),
        trust_inheritance=("downstream-never-upgrades-anchor",),
        trust_override_semantics=("explicit-anchor-approval",),
        trust_downgrade_semantics=("fail-closed-on-downgrade",),
        trust_provenance=("trust-anchor-chain-required",),
        governance_semantics=(
            "no_local_governance_bypass",
            "no_local_security_gate_bypass",
            "no_local_precedence_bypass",
            "admissibility_must_hold",
            "effective_ir_contract_preserved",
            "loader_discovery_contract_preserved",
        ),
        deterministic_replay_safe=True,
        backward_compatible_non_federated=True,
        created_at=now,
        updated_at=now,
    )


def validate_registry_federation_contract(
    metadata: RegistryFederationMetadata,
) -> tuple[bool, list[str]]:
    """Validate X.6.8 federation readiness contract invariants."""

    violations: list[str] = []

    if metadata.created_at > metadata.updated_at:
        violations.append("created_at must be <= updated_at")

    if not _looks_like_semver(metadata.schema_version):
        violations.append("schema_version must be semantic version")

    if metadata.source.source_precedence < 0:
        violations.append("source_precedence must be >= 0")

    if not metadata.source.source_provenance_chain:
        violations.append("source_provenance_chain must not be empty")

    if not metadata.source.source_security_metadata:
        violations.append("source_security_metadata must not be empty")

    if not metadata.source.source_version_metadata:
        violations.append("source_version_metadata must not be empty")

    if not metadata.federation_trust_anchor:
        violations.append("federation_trust_anchor must not be empty")

    required_extension_points = {
        "distributed_registry_sync",
        "remote_trust_exchange",
        "multi_tenant_overlays",
        "remote_registry_signing",
        "remote_provenance_chains",
        "federated_precedence_resolution",
    }
    missing_extension_points = required_extension_points - set(metadata.federation_extension_points)
    if missing_extension_points:
        violations.append(
            "federation_extension_points missing required entries: "
            f"{sorted(missing_extension_points)}"
        )

    required_governance_semantics = {
        "no_local_governance_bypass",
        "no_local_security_gate_bypass",
        "no_local_precedence_bypass",
    }
    missing_governance_semantics = required_governance_semantics - set(metadata.governance_semantics)
    if missing_governance_semantics:
        violations.append(
            "governance_semantics missing required entries: "
            f"{sorted(missing_governance_semantics)}"
        )

    if not metadata.federation_precedence_policy.hierarchy:
        violations.append("federation_precedence_policy.hierarchy must not be empty")

    if not metadata.federation_precedence_policy.provenance_aware:
        violations.append("federation precedence policy must be provenance aware")

    if not metadata.federation_precedence_policy.security_aware:
        violations.append("federation precedence policy must be security aware")

    if not metadata.federation_precedence_policy.compatibility_aware:
        violations.append("federation precedence policy must be compatibility aware")

    if not metadata.deterministic_replay_safe:
        violations.append("federation contract must be deterministic_replay_safe")

    if not metadata.backward_compatible_non_federated:
        violations.append("federation contract must remain backward compatible for non-federated registries")

    return (len(violations) == 0, violations)


def _canonical_timestamp(value: datetime) -> str:
    return value.astimezone(timezone.utc).isoformat().replace("+00:00", "Z")


def _normalize(value: Any) -> Any:
    if isinstance(value, Enum):
        return value.value
    if isinstance(value, Mapping):
        return {str(k): _normalize(v) for k, v in sorted(value.items(), key=lambda item: str(item[0]))}
    if isinstance(value, (list, tuple, set, frozenset)):
        return [_normalize(item) for item in value]
    return value


def _looks_like_semver(value: str) -> bool:
    parts = value.split(".")
    return len(parts) == 3 and all(part.isdigit() for part in parts)
