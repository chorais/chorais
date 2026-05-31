"""Shim Boundary and Migration Contract (X.6.6).

Defines canonical shim boundaries, lifecycle, migration strategy,
removal plan/criteria/mapping/timeline, and governance constraints.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from enum import Enum
import hashlib
import json
from typing import Any, Mapping, Optional, Protocol


class RegistryShimLifecycleStage(str, Enum):
    INTRODUCTION = "introduction"
    ACTIVE_COMPATIBILITY = "active_compatibility"
    CONSTRAINED_COMPATIBILITY = "constrained_compatibility"
    SOFT_DEPRECATION = "soft_deprecation"
    HARD_DEPRECATION = "hard_deprecation"
    REMOVAL = "removal"


@dataclass(frozen=True)
class RegistryShimBoundaryRule:
    rule_id: str
    allowed_behavior: tuple[str, ...] = field(default_factory=tuple)
    prohibited_behavior: tuple[str, ...] = field(default_factory=tuple)
    category_interactions: tuple[str, ...] = field(default_factory=tuple)
    loader_discovery_interactions: tuple[str, ...] = field(default_factory=tuple)
    runtime_hub_interactions: tuple[str, ...] = field(default_factory=tuple)
    governance_interactions: tuple[str, ...] = field(default_factory=tuple)
    precedence_interactions: tuple[str, ...] = field(default_factory=tuple)
    provenance_interactions: tuple[str, ...] = field(default_factory=tuple)
    compatibility_interactions: tuple[str, ...] = field(default_factory=tuple)
    security_interactions: tuple[str, ...] = field(default_factory=tuple)


@dataclass(frozen=True)
class RegistryShimRemovalCriteria:
    all_registry_entries_migrated: bool = False
    governance_metadata_unified: bool = False
    precedence_rules_consolidated: bool = False
    provenance_metadata_attached: bool = False
    version_compatibility_metadata_present: bool = False
    security_metadata_present: bool = False
    golden_tests_updated: bool = False
    effective_ir_paths_updated: bool = False
    scena_paths_updated: bool = False

    def all_met(self) -> bool:
        return all(
            (
                self.all_registry_entries_migrated,
                self.governance_metadata_unified,
                self.precedence_rules_consolidated,
                self.provenance_metadata_attached,
                self.version_compatibility_metadata_present,
                self.security_metadata_present,
                self.golden_tests_updated,
                self.effective_ir_paths_updated,
                self.scena_paths_updated,
            )
        )


@dataclass(frozen=True)
class RegistryShimReplacementMapping:
    shim_name: str
    canonical_replacement_surface: str
    replacement_semantics: tuple[str, ...] = field(default_factory=tuple)
    migration_steps: tuple[str, ...] = field(default_factory=tuple)
    validation_steps: tuple[str, ...] = field(default_factory=tuple)


@dataclass(frozen=True)
class RegistryShimRemovalPhase:
    phase_name: str
    dependencies: tuple[str, ...] = field(default_factory=tuple)
    blockers: tuple[str, ...] = field(default_factory=tuple)
    sequencing: tuple[str, ...] = field(default_factory=tuple)
    validation_steps: tuple[str, ...] = field(default_factory=tuple)
    rollback_strategy: tuple[str, ...] = field(default_factory=tuple)
    governance_checkpoints: tuple[str, ...] = field(default_factory=tuple)


@dataclass(frozen=True)
class RegistryShimRemovalTimeline:
    x7_partial_removal: tuple[str, ...] = field(default_factory=tuple)
    x8_full_removal: tuple[str, ...] = field(default_factory=tuple)
    x9_governance_tooling_validation: tuple[str, ...] = field(default_factory=tuple)


@dataclass(frozen=True)
class RegistryShimMigrationPlan:
    plan_id: str
    shim_inventory: tuple[str, ...] = field(default_factory=tuple)
    replacement_mappings: tuple[RegistryShimReplacementMapping, ...] = field(default_factory=tuple)
    removal_phases: tuple[RegistryShimRemovalPhase, ...] = field(default_factory=tuple)
    removal_criteria: RegistryShimRemovalCriteria = field(default_factory=RegistryShimRemovalCriteria)
    removal_timeline: RegistryShimRemovalTimeline = field(default_factory=RegistryShimRemovalTimeline)
    governance_requirements: tuple[str, ...] = field(default_factory=tuple)
    schema_version: str = "1.0.0"

    def canonical_payload(self) -> dict[str, Any]:
        return _normalize(asdict(self))

    def canonical_serialization(self) -> str:
        return _canonical_json(self.canonical_payload())

    def canonical_hash(self) -> str:
        return _canonical_hash(self.canonical_payload())


@dataclass(frozen=True)
class RegistryShimMetadata:
    shim_name: str
    shim_module: str
    purpose: str
    lifecycle_stage: RegistryShimLifecycleStage
    boundary_rule: RegistryShimBoundaryRule
    migration_plan: RegistryShimMigrationPlan
    deterministic_replay_safe: bool = True
    backward_compatible_until_removal: bool = True
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def canonical_payload(self) -> dict[str, Any]:
        payload = asdict(self)
        payload["lifecycle_stage"] = self.lifecycle_stage.value
        payload["created_at"] = _canonical_timestamp(self.created_at)
        payload["updated_at"] = _canonical_timestamp(self.updated_at)
        return _normalize(payload)

    def canonical_hash(self) -> str:
        return _canonical_hash(self.canonical_payload())


class RegistryShimError(Exception):
    error_code: str = "REGISTRY_SHIM_ERROR"

    def __init__(self, message: str, *, details: Optional[dict[str, Any]] = None):
        self.message = message
        self.details = details or {}
        super().__init__(message)


class ShimBoundaryViolationError(RegistryShimError):
    error_code = "SHIM_BOUNDARY_VIOLATION"


class ShimOverrideViolationError(RegistryShimError):
    error_code = "SHIM_OVERRIDE_VIOLATION"


class ShimGovernanceViolationError(RegistryShimError):
    error_code = "SHIM_GOVERNANCE_VIOLATION"


class ShimProvenanceViolationError(RegistryShimError):
    error_code = "SHIM_PROVENANCE_VIOLATION"


class ShimVersionCompatibilityViolationError(RegistryShimError):
    error_code = "SHIM_VERSION_COMPATIBILITY_VIOLATION"


class ShimSecurityViolationError(RegistryShimError):
    error_code = "SHIM_SECURITY_VIOLATION"


class ShimPrecedenceViolationError(RegistryShimError):
    error_code = "SHIM_PRECEDENCE_VIOLATION"


class RegistryShimValidator(Protocol):
    def validate_shim(self, shim: RegistryShimMetadata) -> tuple[bool, list[str]]:
        ...


class RegistryShimLifecycleEvaluator(Protocol):
    def evaluate_lifecycle(self, shim: RegistryShimMetadata) -> tuple[bool, Optional[str]]:
        ...


class RegistryShimBoundaryEnforcer(Protocol):
    def enforce_boundary(self, shim: RegistryShimMetadata) -> tuple[bool, Optional[str]]:
        ...


class RegistryShimMigrationPlanner(Protocol):
    def plan_migration(self, shim: RegistryShimMetadata) -> RegistryShimMigrationPlan:
        ...


class RegistryShimRemovalPlanner(Protocol):
    def plan_removal(self, shim: RegistryShimMetadata) -> RegistryShimMigrationPlan:
        ...


class RegistryShimGovernanceValidator(Protocol):
    def validate_governance(self, shim: RegistryShimMetadata) -> tuple[bool, Optional[str]]:
        ...


class RegistryShimProvenanceValidator(Protocol):
    def validate_provenance(self, shim: RegistryShimMetadata) -> tuple[bool, Optional[str]]:
        ...


class RegistryShimVersionCompatibilityValidator(Protocol):
    def validate_version_compatibility(
        self,
        shim: RegistryShimMetadata,
    ) -> tuple[bool, Optional[str]]:
        ...


class RegistryShimSecurityValidator(Protocol):
    def validate_security(self, shim: RegistryShimMetadata) -> tuple[bool, Optional[str]]:
        ...


class RegistryShimPrecedenceValidator(Protocol):
    def validate_precedence(self, shim: RegistryShimMetadata) -> tuple[bool, Optional[str]]:
        ...


def validate_registry_shim_contract(shim: RegistryShimMetadata) -> tuple[bool, list[str]]:
    """Validate X.6.6 shim boundary and migration contract invariants."""

    violations: list[str] = []

    if shim.created_at > shim.updated_at:
        violations.append("created_at must be <= updated_at")

    if not shim.deterministic_replay_safe:
        violations.append("shim must be deterministic_replay_safe")

    if not shim.backward_compatible_until_removal:
        violations.append("shim must remain backward compatible until removal")

    if not shim.boundary_rule.prohibited_behavior:
        violations.append("boundary_rule must define prohibited_behavior")

    if not shim.migration_plan.removal_phases:
        violations.append("migration plan must define removal phases")

    if not shim.migration_plan.replacement_mappings:
        violations.append("migration plan must define replacement mappings")

    if not shim.migration_plan.removal_criteria.all_met() and shim.lifecycle_stage == RegistryShimLifecycleStage.REMOVAL:
        violations.append("removal stage requires all removal criteria to be met")

    if not _looks_like_semver(shim.migration_plan.schema_version):
        violations.append("migration plan schema_version must be semantic version")

    return (len(violations) == 0, violations)


def build_default_shim_replacement_mappings() -> tuple[RegistryShimReplacementMapping, ...]:
    """Provide canonical baseline mapping for known legacy shims."""

    return (
        RegistryShimReplacementMapping(
            shim_name="LegacyProviderRegistryShim",
            canonical_replacement_surface="canonical provider registry",
            replacement_semantics=(
                "replace get_backend bridging with RuntimeRegistryHub providers registry",
                "move capability derivation to canonical provider metadata",
            ),
            migration_steps=(
                "wire callers to RuntimeRegistryHub.providers",
                "remove shim facade dependencies",
            ),
            validation_steps=(
                "run provider registry golden tests",
                "verify deterministic replay parity",
            ),
        ),
        RegistryShimReplacementMapping(
            shim_name="LegacyPersonaRegistryShim",
            canonical_replacement_surface="canonical persona registry",
            replacement_semantics=(
                "replace persona payload passthrough with canonical persona registry entries",
            ),
            migration_steps=(
                "wire callers to RuntimeRegistryHub.personas",
            ),
            validation_steps=(
                "run persona registry integration tests",
            ),
        ),
        RegistryShimReplacementMapping(
            shim_name="LegacyClusterRegistryShim",
            canonical_replacement_surface="canonical cluster registry",
            replacement_semantics=(
                "replace cluster payload passthrough with canonical cluster registry entries",
            ),
            migration_steps=(
                "wire callers to RuntimeRegistryHub.clusters",
            ),
            validation_steps=(
                "run cluster registry integration tests",
            ),
        ),
        RegistryShimReplacementMapping(
            shim_name="coerce_runtime_registry_hub",
            canonical_replacement_surface="RuntimeRegistryHub construction contract",
            replacement_semantics=(
                "replace coercion heuristics with explicit hub builder and contracts",
            ),
            migration_steps=(
                "migrate call sites to RuntimeRegistryHubBuilder",
                "remove coercion fallback paths",
            ),
            validation_steps=(
                "verify no implicit shim coercion in runtime paths",
            ),
        ),
    )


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
