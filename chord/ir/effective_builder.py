"""Effective IR builder: validated IR -> executable semantic IR (Task 4)."""

from __future__ import annotations

import ast
import copy
from dataclasses import dataclass
import hashlib
import json
import re
from typing import Any, Protocol

from chorais.core_identity import canonical_entry_identity
from chorais.governance_metadata_family import find_legacy_governance_fields
from chord.ir.filter_registry import FilterRegistry
from chorais.runtime.deterministic_merge import DeterministicProfileMerge

from chord.ir.normalizer import GraphNormalizer
from chorais.registry_entry_boundary_adapter import (
    attach_boundary_metadata,
    BoundaryContext,
    construct_registry_entry,
    record_boundary_diagnostics,
    validate_registry_entry,
)
from chorais.execution.evaluators.contract import EvaluatorContext, EvaluatorMetadata
from chorais.execution.precedence_engine import (
    EvaluatorSignal,
    PrecedenceArbitrationEngine,
    PrecedenceResultState,
)
from chorais.execution.governance_metadata_bridge import (
    GovernanceBridgeContext,
    GovernanceMetadataError,
    attach_governance_metadata,
    project_governance_metadata,
    record_governance_diagnostics,
    validate_governance_metadata_authoritative,
)
from chorais.registry_entry_boundary_adapter import RegistryEntry
from chorais.execution.shim_lifecycle_bridge import (
    ShimLifecycleContext,
    RegistryShimForbiddenError,
    ShimLifecycleViolation,
    attach_shim_coupling_metadata,
    attach_shim_metadata,
    default_shim_metadata,
    evaluate_shim_lifecycle_authoritative,
    record_shim_diagnostics,
    validate_shim_metadata,
)
from chorais.execution.federation_metadata_bridge import (
    FederationContext,
    attach_federation_metadata,
    project_federation_metadata,
    record_federation_diagnostics,
    validate_federation_metadata,
)
from chorais.runtime.governance_provider_pipe_contract import RUNTIME_GOVERNANCE_SCHEMA_VERSION
from chord.ir.types import (
    AllowEffectiveIR,
    ArtifactPatternIR,
    AssemblyIR,
    BooleanIR,
    ChordFileIR,
    ChorusEffectiveIR,
    ChorusIR,
    ClusterEffectiveIR,
    ClusterIR,
    AssemblyEffectiveIR,
    ExpansionIR,
    GraphDirectiveIR,
    GraphIR,
    GovernanceEnvelopeIR,
    HeredocIR,
    InterpolatedStringIR,
    InterpolationIR,
    ListIR,
    IngressEntryEffectiveIR,
    IngressEffectiveIR,
    MemoryConfigEffectiveIR,
    MetadataIR,
    NameVersionRef,
    MapIR,
    NodeIR,
    NullIR,
    NumberIR,
    OverrideIR,
    FilterCallIR,
    PostureDefinitionIR,
    PersonaEffectiveIR,
    PersonaIR,
    PROVENANCE_DERIVED,
    ProfileDefinitionIR,
    ProviderConfigEffectiveIR,
    ReferenceIR,
    ResourceCategoryEffectiveIR,
    ResourcesEffectiveIR,
    RegistryOverlayEffectiveIR,
    RunChorusEffectiveIR,
    ScenaArtifactGraphEffectiveIR,
    ScenaEffectiveIR,
    ScenaIR,
    ScalarIR,
    StageGovernanceIR,
    StageIR,
    TransitionIR,
    WithBlockIR,
    InvocationIR,
    SafetyEffectiveIR,
    StringIR,
    ValueIR,
    DenyEffectiveIR,
    ConcurrencyDeterminismIR,
    is_injected,
    strip_injected_values,
    tag_derived,
    tag_derived_mapping,
)


class EffectiveIRError(Exception):
    pass


class EffectiveIRBuilderError(EffectiveIRError):
    pass


class MemberRegistryError(EffectiveIRBuilderError):
    """WS6-C (PPRST, WS6C-DES-D02): member resolution-symbol construction failed.

    Raised fail-closed when the per-stage Persistent, Predicate-Ready
    Resolution Symbol Table cannot be constructed: a duplicate stage-scoped
    reference key, a logical member-ID collision across distinct symbols, or
    a non-empty (unsupported) predicate specification. The registry is
    immutable for the duration of an execution; any ambiguity must fail at
    Effective-IR construction rather than resolve silently at runtime.
    """

    pass


class PersonaCarriageError(EffectiveIRBuilderError):
    """WS5-A: authored persona carriage could not be resolved during lowering.

    Raised when a persona-kind stage invocation row cannot be bound to exactly
    one authored persona declaration, or when the reserved carriage argument
    key collides with an authored argument. Failure is loud by design
    (PA-08/PA-21 family): carriage absence must never fall through to a
    synthetic default persona.
    """

    pass


class WithTargetError(EffectiveIRBuilderError):
    """WS-LE LE-M3 (COMMISSION §12): a ``with``-block persona target could not
    be resolved during lowering.

    Raised fail-closed when an explicit ``with`` target matches zero authored
    persona declarations (classification ``with.target.unknown``), matches
    multiple authored versions of the same persona name, or when an ``_all``
    target expands to an empty authored persona roster (classification
    ``with.target.empty``). The authored persona declarations are the SAME
    authoritative registry the accepted WS5-A persona-carriage contract
    resolves against; ambiguity must fail at Effective-IR lowering rather
    than resolve or fan out silently at runtime.
    """

    pass


# WS5-A reserved argument key carrying authored persona identity through
# lowering to the runtime dispatch boundary. Cannot collide with a resolvable
# authored reference namespace; collisions raise PersonaCarriageError.
#
# Naming (Authority direction, WS6-B session 2026-12-16): the constant is
# phase-neutral (no tranche/workstream prefix), mirroring
# AUTHORED_CLUSTER_ARGUMENT_KEY. By subsequent direct Authority direction the
# carriage marker VALUE is also phase-neutral: "__authored_persona__",
# mirroring the ratified "__authored_cluster__" runtime marker. The value is
# defined in this single place; no other code site carries the literal.
AUTHORED_PERSONA_ARGUMENT_KEY = "__authored_persona__"


# WS6-A (certified-surface commission §5.1, cluster lowering integration):
# reserved argument key carrying authored cluster identity through lowering
# to the runtime dispatch boundary, mirroring the WS5-A persona carriage
# contract. Cannot collide with a resolvable authored reference namespace;
# collisions raise ClusterCarriageError.
AUTHORED_CLUSTER_ARGUMENT_KEY = "__authored_cluster__"


# WS6-C (certified implementation commission §4.1, milestone M2): the
# Persistent, Predicate-Ready Resolution Symbol Table (PPRST) contract
# constants (WS6C-DES-D02/D17/D19/D20, ratified by the final design-acceptance
# instrument §5). The table is an immutable Effective IR resolution contract:
# resolver identity/version, exact authored-reference query, reserved
# predicate fields, single-candidate cardinality, dormant selection policy,
# and reserved recovery fields. WS6-C implements only the exact-reference
# subset; multi-candidate discovery, predicate evaluation, dynamic selection
# execution, rediscovery and rebinding remain dormant (no general CSP
# execution; no Registry modification).
MEMBER_RESOLUTION_TABLE_SCHEMA_VERSION = "ws6c-member-registry:1.0"
MEMBER_RESOLUTION_RESOLVER = {"name": "persona_registry", "version": 1}
MEMBER_RESOLUTION_TARGET = {"object_types": ["persona"]}
MEMBER_RESOLUTION_RESERVED_PREDICATES = {
    "schema_version": 1,
    "expression": None,
    "status": "reserved",
}
MEMBER_RESOLUTION_CARDINALITY = {"candidates": "one", "selected": "exactly_one"}
MEMBER_RESOLUTION_SELECTION = {"policy": "authored_exact_ref", "policy_version": 1}
MEMBER_RESOLUTION_RECOVERY = {"rediscovery_permitted": False, "recovery_policy": None}
# D05 step 3: the authored member alias rides the existing reserved
# ``__authored_persona__`` carriage map under this additive key. Zero new
# carriage structure; the runtime consumes it additively for attribution.
AUTHORED_PERSONA_ALIAS_CARRIAGE_KEY = "authored_alias"
# D05 step 4 (M3): aliased stage-member rows additionally carry their stable
# logical member ID (WS6C-DES-D03 Strategy A derivation, identical to the
# PPRST ``binding.logical_member_id``) under this additive carriage key so the
# runtime can attribute outputs and provenance to the same identity the
# Effective IR table established. Parallel-action rows carry NO member ID:
# they are not collective PPRST members (M2 Authority determination).
AUTHORED_PERSONA_MEMBER_ID_CARRIAGE_KEY = "logical_member_id"


class ClusterCarriageError(EffectiveIRBuilderError):
    """WS6-A: authored cluster carriage could not be resolved during lowering.

    Raised when a cluster-kind stage invocation row cannot be bound to exactly
    one authored cluster declaration, or when the reserved carriage argument
    key collides with an authored argument. Failure is loud by design,
    mirroring the WS5-A persona carriage family: carriage absence must never
    fall through to a synthetic default cluster.
    """

    pass


class ReferenceResolutionError(EffectiveIRBuilderError):
    pass


class OverrideResolutionError(EffectiveIRBuilderError):
    pass


class AliasResolutionError(EffectiveIRBuilderError):
    pass


class MetadataPropagationError(EffectiveIRBuilderError):
    pass


class GovernanceDiagnosticCode:
    UNKNOWN_PROFILE_REFERENCE = "governance.profile.unknown_reference"
    AMBIGUOUS_PROFILE_REFERENCE = "governance.profile.ambiguous_reference"
    UNKNOWN_POSTURE_REFERENCE = "governance.posture.unknown_reference"
    CONFLICTING_POSTURE_DECLARATION = "governance.posture.conflicting_declaration"
    REQUIRES_VIOLATION = "governance.posture.requires_violation"
    FORBIDS_VIOLATION = "governance.posture.forbids_violation"
    INVALID_POSTURE_BLOCK_NAME = "governance.posture.invalid_block_name"
    INVALID_POSTURE_BLOCK_SHAPE = "governance.posture.invalid_block_shape"
    INVALID_POSTURE_KEY_TYPE = "governance.posture.invalid_key_type"
    INVALID_POSTURE_VALUE_TYPE = "governance.posture.invalid_value_type"
    INVALID_GOVERNANCE_BLOCK_SHAPE = "governance.merge.invalid_block_shape"
    UNSUPPORTED_GOVERNANCE_BLOCK_NAME = "governance.merge.unsupported_block_name"
    # RESERVED for future use in X.5.8+: non-deterministic merge detection when multiple profiles
    # define overlapping keys with different values and no deterministic merge order can resolve.
    NON_DETERMINISTIC_MERGE = "governance.merge.non_deterministic"


@dataclass(frozen=True, slots=True)
class GovernanceDiagnostic:
    code: str
    message: str
    stage: str  # "load", "merge", "posture_validation", "effective_ir"
    entity_kind: str
    entity_name_version: str
    source_file: str | None
    source_span: str | None
    profiles: tuple[str, ...]
    posture_ref: str | None
    details: dict[str, object]

    def to_dict(self) -> dict[str, object]:
        return {
            "code": self.code,
            "message": self.message,
            "stage": self.stage,
            "entity": {
                "kind": self.entity_kind,
                "name_version": self.entity_name_version,
            },
            "source": {
                "file": self.source_file,
                "span": self.source_span,
            },
            "governance": {
                "profiles": list(self.profiles),
                "posture_ref": self.posture_ref,
            },
            "details": copy.deepcopy(self.details),
        }


class GovernanceValidationError(EffectiveIRBuilderError):
    """Structured posture/profile validation error for governance envelope resolution."""

    def __init__(self, message: str, diagnostics: list[GovernanceDiagnostic]) -> None:
        super().__init__(message)
        self.diagnostics = tuple(diagnostics)

    def diagnostics_as_dicts(self) -> tuple[dict[str, object], ...]:
        return tuple(d.to_dict() for d in self.diagnostics)


class UnknownOverrideTargetError(OverrideResolutionError):
    pass


class AmbiguousOverrideTargetError(OverrideResolutionError):
    pass


class InvalidOverrideFieldTypeError(OverrideResolutionError):
    pass


class UnknownAliasReferenceError(AliasResolutionError):
    pass


class UnknownNameVersionRefError(ReferenceResolutionError):
    pass


class UnknownReferenceResolutionError(ReferenceResolutionError):
    pass


class InvalidReferencePathError(ReferenceResolutionError):
    pass


class ReferenceToNonValueError(ReferenceResolutionError):
    pass


class ScenaArtifactDeniedError(EffectiveIRBuilderError):
    pass


class ScenaArtifactMissingError(EffectiveIRBuilderError):
    pass


class ScenaArtifactFilterConflictError(EffectiveIRBuilderError):
    pass


@dataclass(slots=True)
class ResolutionContext:
    assembly_inputs: dict[str, ValueIR]
    node_ids: set[str]
    uses: dict[str, NameVersionRef]
    alias_fields: dict[str, dict[str, ValueIR]]


class ScenaRegistry(Protocol):
    """Registry contract used for scena->chorus resolution in effective builder."""

    choruses: dict[str, object]

    def get_chorus(self, key: str) -> object | None:
        ...

    def merged_registry_entries(self) -> dict[str, ScalarIR]:
        ...


_SCENA_RESOURCE_CATEGORY_ORDER: tuple[str, ...] = (
    "compute",
    "memory",
    "gpu",
    "npu",
    "network",
    "tokens",
    "concurrency",
    "time",
)
_SCENA_RESOURCE_CATEGORY_ORDER_SET: frozenset[str] = frozenset(_SCENA_RESOURCE_CATEGORY_ORDER)
_SCENA_FILTER_KIND_ALIASES: dict[str, tuple[str, ...]] = {
    "personas": ("personas", "persona"),
    "clusters": ("clusters", "cluster"),
    "assemblies": ("assemblies", "assembly"),
    "choruses": ("choruses", "chorus"),
}


class EffectiveIRBuilder:
    """Top-level transformer from validated IR to Effective IR objects.

    Notes for Task 4.1:
    - Assumes input IR is already validated (Task 3).
    - Produces new Effective IR objects.
    - Does not mutate the source IR.
    - Supports optional stdlib_registry for fallback profile resolution.
    """

    def __init__(self, file_ir: ChordFileIR, stdlib_registry: Any | None = None):
        self.file_ir = file_ir
        self.stdlib_registry = stdlib_registry
        self._filter_registry = FilterRegistry()
        self.boundary_diagnostics: list[dict[str, Any]] = []
        self.compatibility_diagnostics: list[dict[str, Any]] = []
        self.precedence_diagnostics: list[dict[str, Any]] = []
        self.precedence_metadata: dict[str, dict[str, Any]] = {}
        self.governance_diagnostics: list[dict[str, Any]] = []
        self.governance_metadata: dict[str, dict[str, Any]] = {}
        self.shim_diagnostics: list[dict[str, Any]] = []
        self.federation_metadata: dict[str, dict[str, Any]] = {}
        self.federation_diagnostics: list[dict[str, Any]] = []

    _GOVERNANCE_BLOCKS: tuple[str, ...] = (
        "identity",
        "governance",
        "behavioral",
        "lifecycle",
        "forensics",
        "ethics",
        "compatibility",
        "metadata",
    )
    _DEFAULT_PROFILE_REF = "chorais@1.0"

    # Comprehensive registry attribute mapping for all object types
    # Maps logical object type names to their registry attribute names
    _REGISTRY_CATEGORIES = {
        # Governance objects
        "profile": "profiles",
        "posture": "postures",
        # Persona/Cluster objects
        "persona": "personas",
        "cluster": "clusters",
        # Expansion/Composition objects
        "expansion": "expansions",
        # Runtime registry objects (from RuntimeRegistryHub)
        "provider": "providers",
        "memory": "memory",
        "safety": "safety",
        "ingress": "ingress",
        "governor": "governors",
        "pipe": "pipes",
        "pipe_chain": "pipe_chains",
        "workspace": "workspace",
        "scena": "scenas",
    }

    @staticmethod
    def _trace(lines: list[str] | None, message: str) -> None:
        if lines is not None:
            lines.append(message)

    def _resolve_from_registry(
        self,
        *,
        object_type: str,
        object_ref: str,
        file_registry_dict: dict[str, Any] | None = None,
    ) -> Any | None:
        """Resolve any object type from file IR or stdlib/runtime registry.

        This generic method supports resolution of any object stored in the
        registry (profiles, postures, personas, clusters, expansions, pipes,
        filters, providers, memory backends, safety pipelines, etc.) by checking
        the file IR first, then falling back to the stdlib registry.

        The method is designed to work with:
        1. StdlibRegistry (chord.stdlib.loader) - for personas, clusters, profiles, postures
        2. RuntimeRegistryHub (chorais.execution.hub) - for runtime objects like providers, pipes, etc.
        3. Any registry-like object that exposes attribute-based access to typed collections

        Args:
            object_type: The type of object to resolve (e.g., "profile", "posture", "pipe", "provider")
            object_ref: The reference key for the object (e.g., "chorais@1.0", "openai", "redis")
            file_registry_dict: Optional dict to check first (from file_ir)

        Returns:
            The resolved object IR, or None if not found.
        """
        # Try file registry first (highest priority)
        if file_registry_dict is not None and object_ref in file_registry_dict:
            return file_registry_dict[object_ref]

        # Try stdlib registry as fallback
        if self.stdlib_registry is not None:
            registry_attr = self._REGISTRY_CATEGORIES.get(object_type)
            if registry_attr:
                try:
                    # Attempt direct attribute access (works for StdlibRegistry)
                    registry_dict = getattr(self.stdlib_registry, registry_attr, None)
                    if isinstance(registry_dict, dict) and object_ref in registry_dict:
                        return registry_dict[object_ref]

                    # Fallback: try get_registry() method (works for RuntimeRegistryHub)
                    if hasattr(self.stdlib_registry, "get_registry"):
                        try:
                            reg = self.stdlib_registry.get_registry(registry_attr)
                            if reg is not None and hasattr(reg, "get"):
                                return reg.get(object_ref)
                        except (AttributeError, KeyError, TypeError):
                            pass
                except (AttributeError, TypeError):
                    pass

        return None

    @staticmethod
    def _entity_kind_from_ref(entity_ref: str) -> str:
        name = entity_ref.split("@", 1)[0].lower()
        if name in {"persona", "cluster", "assembly", "chorus", "scena"}:
            return name
        # Call sites pass Name@Version only; kind is provided separately when available.
        return "unknown"

    def _governance_diagnostic(
        self,
        *,
        code: str,
        message: str,
        stage: str,
        entity_kind: str,
        entity_ref: str,
        profiles: list[str],
        posture_ref: str | None,
        details: dict[str, object] | None = None,
        source_file: str | None = None,
        source_span: str | None = None,
    ) -> GovernanceDiagnostic:
        return GovernanceDiagnostic(
            code=code,
            message=message,
            stage=stage,
            entity_kind=entity_kind,
            entity_name_version=entity_ref,
            source_file=source_file or "<unknown>",
            source_span=source_span or "<unknown>",
            profiles=tuple(profiles),
            posture_ref=posture_ref,
            details=copy.deepcopy(details or {}),
        )

    def _raise_governance_error(
        self,
        *,
        message: str,
        diagnostics: list[GovernanceDiagnostic],
    ) -> None:
        raise GovernanceValidationError(message, diagnostics)

    def _empty_governance_blocks(self) -> dict[str, dict[str, ValueIR]]:
        return {name: {} for name in self._GOVERNANCE_BLOCKS}

    def _clone_governance_blocks(
        self,
        blocks: dict[str, dict[str, ValueIR]],
    ) -> dict[str, dict[str, ValueIR]]:
        return {
            name: copy.deepcopy(blocks.get(name, {}))
            for name in self._GOVERNANCE_BLOCKS
        }

    def _map_entries_or_empty(self, value: ValueIR | None) -> dict[str, ValueIR]:
        if isinstance(value, MapIR):
            return copy.deepcopy(value.entries)
        return {}

    def _tagged_map_entries(self, value: ValueIR | None) -> dict[str, ValueIR]:
        """MapIR entries as deep-copied DERIVED-tagged values (K.5 provenance).

        Profile-sourced metadata is DERIVED: composition over authored profile
        surfaces (Addendum 6 §2; K.4-R1 / K.5-Q1).
        """
        if isinstance(value, MapIR):
            return tag_derived_mapping(value.entries)
        return {}

    def _merge_flat_map_values(
        self,
        base: dict[str, ValueIR],
        override: dict[str, ValueIR],
    ) -> dict[str, ValueIR]:
        """Merge flat map values with deterministic key ordering."""
        merged = copy.deepcopy(base)
        for key, value in override.items():
            merged[key] = copy.deepcopy(value)
        # Return with sorted keys for determinism
        return {k: merged[k] for k in sorted(merged.keys())}

    def _extract_profile_blocks(
        self,
        profile_ir: ProfileDefinitionIR,
    ) -> dict[str, dict[str, ValueIR]]:
        blocks = self._empty_governance_blocks()
        # K.5 provenance: profile-sourced values are DERIVED (Addendum 6 §2).
        blocks["identity"] = tag_derived_mapping(profile_ir.identity)
        blocks["governance"] = tag_derived_mapping(profile_ir.governance)
        blocks["compatibility"] = tag_derived_mapping(profile_ir.compatibility)
        blocks["behavioral"] = self._tagged_map_entries(profile_ir.metadata.get("behavioral"))
        blocks["lifecycle"] = self._tagged_map_entries(profile_ir.metadata.get("lifecycle"))
        blocks["forensics"] = self._tagged_map_entries(profile_ir.metadata.get("forensics"))
        blocks["ethics"] = self._tagged_map_entries(profile_ir.metadata.get("ethics"))
        blocks["metadata"] = self._tagged_map_entries(profile_ir.metadata.get("metadata"))
        return blocks

    def _merge_profile_blocks(
        self,
        profile_irs: list[ProfileDefinitionIR],
    ) -> dict[str, dict[str, ValueIR]]:
        """Merge profile blocks with deterministic ordering."""
        merged = self._empty_governance_blocks()
        
        for profile_ir in profile_irs:
            profile_blocks = self._extract_profile_blocks(profile_ir)
            for block_name in self._GOVERNANCE_BLOCKS:
                # Use deterministic merge with sorted keys
                merged[block_name] = self._merge_flat_map_values(
                    merged[block_name],
                    profile_blocks[block_name],
                )
        return merged

    def _resolve_profiles(
        self,
        *,
        entity_kind: str,
        entity_ref: str,
        profile_refs: list[str],
    ) -> list[ProfileDefinitionIR]:
        profiles: list[ProfileDefinitionIR] = []
        diagnostics: list[GovernanceDiagnostic] = []
        for profile_ref in profile_refs:
            # Use generic registry resolution pattern
            profile_ir = self._resolve_from_registry(
                object_type="profile",
                object_ref=profile_ref,
                file_registry_dict=self.file_ir.profiles,
            )
            if profile_ir is None:
                diagnostics.append(
                    self._governance_diagnostic(
                        code=GovernanceDiagnosticCode.UNKNOWN_PROFILE_REFERENCE,
                        message=(
                            f"Unknown profile '{profile_ref}' referenced by "
                            f"{entity_kind} '{entity_ref}'."
                        ),
                        stage="load",
                        entity_kind=entity_kind,
                        entity_ref=entity_ref,
                        profiles=profile_refs,
                        posture_ref=None,
                        details={"profile_ref": profile_ref},
                    )
                )
                continue
            profiles.append(profile_ir)
        if diagnostics:
            self._raise_governance_error(
                message=f"Profile resolution failed for {entity_kind} '{entity_ref}'.",
                diagnostics=diagnostics,
            )
        return profiles

    def _resolve_profile_posture_ref(
        self,
        *,
        entity_kind: str,
        entity_ref: str,
        profile_refs: list[str],
        profiles: list[ProfileDefinitionIR],
    ) -> str | None:
        posture_refs = [
            profile.posture
            for profile in profiles
            if isinstance(profile.posture, str) and profile.posture
        ]
        if not posture_refs:
            return None
        unique = sorted(set(posture_refs))
        if len(unique) == 1:
            return unique[0]
        diagnostics = [
            self._governance_diagnostic(
                code=GovernanceDiagnosticCode.CONFLICTING_POSTURE_DECLARATION,
                message=(
                    f"Conflicting posture declarations for {entity_kind} '{entity_ref}': "
                    f"'{unique[0]}' vs '{unique[1]}'."
                ),
                stage="merge",
                entity_kind=entity_kind,
                entity_ref=entity_ref,
                profiles=profile_refs,
                posture_ref=None,
                details={
                    "profile_refs": [f"{p.name}@{p.version}" for p in profiles],
                    "posture_refs": unique,
                },
            )
        ]
        self._raise_governance_error(
            message=f"Posture resolution failed for {entity_kind} '{entity_ref}'.",
            diagnostics=diagnostics,
        )

    def _resolve_posture_definition(
        self,
        *,
        entity_kind: str,
        entity_ref: str,
        profiles: list[str],
        posture_ref: str | None,
    ) -> PostureDefinitionIR | None:
        if posture_ref is None:
            return None
        # Use generic registry resolution pattern
        posture_ir = self._resolve_from_registry(
            object_type="posture",
            object_ref=posture_ref,
            file_registry_dict=self.file_ir.postures,
        )
        if posture_ir is None:
            self._raise_governance_error(
                message=f"Posture resolution failed for {entity_kind} '{entity_ref}'.",
                diagnostics=[
                    self._governance_diagnostic(
                        code=GovernanceDiagnosticCode.UNKNOWN_POSTURE_REFERENCE,
                        message=(
                            f"Unknown posture '{posture_ref}' referenced by "
                            f"{entity_kind} '{entity_ref}'."
                        ),
                        stage="load",
                        entity_kind=entity_kind,
                        entity_ref=entity_ref,
                        profiles=profiles,
                        posture_ref=posture_ref,
                        details={"posture_ref": posture_ref},
                    )
                ],
            )
        return posture_ir

    def _validate_governance_block_entries(
        self,
        *,
        entity_kind: str,
        entity_ref: str,
        profiles: list[str],
        posture_ref: str | None,
        field_name: str,
        block_name: str,
        entries: dict[object, object],
    ) -> list[GovernanceDiagnostic]:
        diagnostics: list[GovernanceDiagnostic] = []
        for key, value in entries.items():
            if not isinstance(key, str):
                diagnostics.append(
                    self._governance_diagnostic(
                        code=GovernanceDiagnosticCode.INVALID_POSTURE_KEY_TYPE,
                        message=(
                            f"Posture '{posture_ref}' contains non-string key in {field_name}.{block_name} "
                            f"for {entity_kind} '{entity_ref}'."
                        ),
                        stage="posture_validation",
                        entity_kind=entity_kind,
                        entity_ref=entity_ref,
                        profiles=profiles,
                        posture_ref=posture_ref,
                        details={
                            "field": field_name,
                            "block": block_name,
                            "key": repr(key),
                            "expected_type": "string",
                            "actual_type": type(key).__name__,
                        },
                    )
                )
            if not isinstance(value, ValueIR):
                diagnostics.append(
                    self._governance_diagnostic(
                        code=GovernanceDiagnosticCode.INVALID_POSTURE_VALUE_TYPE,
                        message=(
                            f"Posture '{posture_ref}' contains invalid value type in "
                            f"{field_name}.{block_name}.{key!s} for {entity_kind} '{entity_ref}'."
                        ),
                        stage="posture_validation",
                        entity_kind=entity_kind,
                        entity_ref=entity_ref,
                        profiles=profiles,
                        posture_ref=posture_ref,
                        details={
                            "field": field_name,
                            "block": block_name,
                            "key": str(key),
                            "expected_type": "ValueIR",
                            "actual_type": type(value).__name__,
                        },
                    )
                )
        return diagnostics

    def _normalize_inline_governance_blocks(
        self,
        *,
        entity_kind: str,
        entity_ref: str,
        profile_refs: list[str],
        inline_blocks: dict[str, dict[str, ValueIR]],
    ) -> dict[str, dict[str, ValueIR]]:
        normalized = self._empty_governance_blocks()
        diagnostics: list[GovernanceDiagnostic] = []

        for block_name, block_value in inline_blocks.items():
            if block_name not in normalized:
                diagnostics.append(
                    self._governance_diagnostic(
                        code=GovernanceDiagnosticCode.UNSUPPORTED_GOVERNANCE_BLOCK_NAME,
                        message=(
                            f"Unsupported governance block '{block_name}' in {entity_kind} '{entity_ref}'."
                        ),
                        stage="merge",
                        entity_kind=entity_kind,
                        entity_ref=entity_ref,
                        profiles=profile_refs,
                        posture_ref=None,
                        details={"block": block_name},
                    )
                )
                continue

            if not isinstance(block_value, dict):
                diagnostics.append(
                    self._governance_diagnostic(
                        code=GovernanceDiagnosticCode.INVALID_GOVERNANCE_BLOCK_SHAPE,
                        message=(
                            f"Governance block '{block_name}' for {entity_kind} '{entity_ref}' "
                            f"must be a map."
                        ),
                        stage="merge",
                        entity_kind=entity_kind,
                        entity_ref=entity_ref,
                        profiles=profile_refs,
                        posture_ref=None,
                        details={
                            "block": block_name,
                            "expected_type": "map",
                            "actual_type": type(block_value).__name__,
                        },
                    )
                )
                continue

            normalized[block_name] = copy.deepcopy(block_value)

        if diagnostics:
            self._raise_governance_error(
                message=f"Governance merge preparation failed for {entity_kind} '{entity_ref}'.",
                diagnostics=diagnostics,
            )

        return normalized

    def _normalize_posture_constraint_blocks(
        self,
        *,
        entity_kind: str,
        entity_ref: str,
        profiles: list[str],
        posture_ref: str,
        field_name: str,
        field_value: dict[str, ValueIR],
    ) -> dict[str, dict[str, ValueIR]]:
        normalized = self._empty_governance_blocks()
        diagnostics: list[GovernanceDiagnostic] = []

        for block_name, block_value in field_value.items():
            if block_name not in normalized:
                diagnostics.append(
                    self._governance_diagnostic(
                        code=GovernanceDiagnosticCode.INVALID_POSTURE_BLOCK_NAME,
                        message=(
                            f"Posture '{posture_ref}' contains unsupported block '{block_name}' "
                            f"in {field_name} for {entity_kind} '{entity_ref}'."
                        ),
                        stage="posture_validation",
                        entity_kind=entity_kind,
                        entity_ref=entity_ref,
                        profiles=profiles,
                        posture_ref=posture_ref,
                        details={"field": field_name, "block": block_name},
                    )
                )
                continue
            if not isinstance(block_value, MapIR):
                diagnostics.append(
                    self._governance_diagnostic(
                        code=GovernanceDiagnosticCode.INVALID_POSTURE_BLOCK_SHAPE,
                        message=(
                            f"Posture '{posture_ref}' block '{block_name}' in {field_name} must be a map "
                            f"for {entity_kind} '{entity_ref}'."
                        ),
                        stage="posture_validation",
                        entity_kind=entity_kind,
                        entity_ref=entity_ref,
                        profiles=profiles,
                        posture_ref=posture_ref,
                        details={
                            "field": field_name,
                            "block": block_name,
                            "expected_type": "map",
                            "actual_type": type(block_value).__name__,
                        },
                    )
                )
                continue
            normalized[block_name] = copy.deepcopy(block_value.entries)
            diagnostics.extend(
                self._validate_governance_block_entries(
                    entity_kind=entity_kind,
                    entity_ref=entity_ref,
                    profiles=profiles,
                    posture_ref=posture_ref,
                    field_name=field_name,
                    block_name=block_name,
                    entries=normalized[block_name],
                )
            )

        if diagnostics:
            self._raise_governance_error(
                message=(
                    f"Invalid posture {field_name} block(s) for {entity_kind} '{entity_ref}'."
                ),
                diagnostics=diagnostics,
            )
        return normalized

    def _apply_posture_defaults(
        self,
        merged_blocks: dict[str, dict[str, ValueIR]],
        defaults: dict[str, dict[str, ValueIR]],
        *,
        posture_trace: list[str] | None = None,
    ) -> dict[str, dict[str, ValueIR]]:
        result = self._clone_governance_blocks(merged_blocks)
        for block_name in self._GOVERNANCE_BLOCKS:
            block = result[block_name]
            for key, value in defaults[block_name].items():
                if key not in block:
                    # K.5 provenance: posture defaults are DERIVED — profile/
                    # posture resolution over authored surfaces (K.5-Q1),
                    # never INJECTED (no org/tenant/env/gating path today).
                    block[key] = tag_derived(value)
                    self._trace(
                        posture_trace,
                        f"applied default {block_name}.{key} = {value!r}",
                    )
        return result

    def _validate_posture_requires(
        self,
        *,
        entity_kind: str,
        entity_ref: str,
        profiles: list[str],
        posture_ref: str,
        merged_blocks: dict[str, dict[str, ValueIR]],
        requires: dict[str, dict[str, ValueIR]],
        posture_trace: list[str] | None = None,
    ) -> None:
        diagnostics: list[GovernanceDiagnostic] = []
        for block_name in self._GOVERNANCE_BLOCKS:
            merged_block = merged_blocks.get(block_name, {})
            for key, required_value in requires[block_name].items():
                actual_value = merged_block.get(key)
                if actual_value is None or actual_value != required_value:
                    diagnostics.append(
                        self._governance_diagnostic(
                            code=GovernanceDiagnosticCode.REQUIRES_VIOLATION,
                            message=(
                                f"Posture '{posture_ref}' requires {block_name}.{key} = {required_value!r} "
                                f"on {entity_kind} '{entity_ref}', but found {actual_value!r}."
                            ),
                            stage="posture_validation",
                            entity_kind=entity_kind,
                            entity_ref=entity_ref,
                            profiles=profiles,
                            posture_ref=posture_ref,
                            details={
                                "block": block_name,
                                "key": key,
                                "expected": repr(required_value),
                                "actual": repr(actual_value),
                            },
                        )
                    )
                    self._trace(
                        posture_trace,
                        f"requires failed {block_name}.{key}: expected {required_value!r}, actual {actual_value!r}",
                    )
                else:
                    self._trace(
                        posture_trace,
                        f"requires passed {block_name}.{key}: {actual_value!r}",
                    )
        if diagnostics:
            self._raise_governance_error(
                message=(
                    f"Posture requires validation failed for {entity_kind} '{entity_ref}'."
                ),
                diagnostics=diagnostics,
            )

    def _validate_posture_forbids(
        self,
        *,
        entity_kind: str,
        entity_ref: str,
        profiles: list[str],
        posture_ref: str,
        merged_blocks: dict[str, dict[str, ValueIR]],
        forbids: dict[str, dict[str, ValueIR]],
        posture_trace: list[str] | None = None,
    ) -> None:
        diagnostics: list[GovernanceDiagnostic] = []
        for block_name in self._GOVERNANCE_BLOCKS:
            merged_block = merged_blocks.get(block_name, {})
            for key, forbidden_value in forbids[block_name].items():
                actual_value = merged_block.get(key)
                if actual_value is not None and actual_value == forbidden_value:
                    diagnostics.append(
                        self._governance_diagnostic(
                            code=GovernanceDiagnosticCode.FORBIDS_VIOLATION,
                            message=(
                                f"Posture '{posture_ref}' forbids {block_name}.{key} = {forbidden_value!r} "
                                f"on {entity_kind} '{entity_ref}'."
                            ),
                            stage="posture_validation",
                            entity_kind=entity_kind,
                            entity_ref=entity_ref,
                            profiles=profiles,
                            posture_ref=posture_ref,
                            details={
                                "block": block_name,
                                "key": key,
                                "forbidden": repr(forbidden_value),
                                "actual": repr(actual_value),
                            },
                        )
                    )
                    self._trace(
                        posture_trace,
                        f"forbids failed {block_name}.{key}: forbidden {forbidden_value!r}, actual {actual_value!r}",
                    )
                else:
                    self._trace(
                        posture_trace,
                        f"forbids passed {block_name}.{key}",
                    )
        if diagnostics:
            self._raise_governance_error(
                message=(
                    f"Posture forbids validation failed for {entity_kind} '{entity_ref}'."
                ),
                diagnostics=diagnostics,
            )

    def _validate_posture_compatibility(
        self,
        *,
        entity_kind: str,
        entity_ref: str,
        profiles: list[str],
        posture_ref: str,
        merged_compatibility: dict[str, ValueIR],
        required_compatibility: dict[str, ValueIR],
    ) -> None:
        diagnostics: list[GovernanceDiagnostic] = []
        for key, expected in required_compatibility.items():
            actual = merged_compatibility.get(key)
            if actual is None or actual != expected:
                diagnostics.append(
                    self._governance_diagnostic(
                        code="governance.posture.compatibility_violation",
                        message=(
                            f"Posture '{posture_ref}' requires compatibility.{key} = {expected!r} "
                            f"on {entity_kind} '{entity_ref}', but found {actual!r}."
                        ),
                        stage="posture_validation",
                        entity_kind=entity_kind,
                        entity_ref=entity_ref,
                        profiles=profiles,
                        posture_ref=posture_ref,
                        details={
                            "block": "compatibility",
                            "key": key,
                            "expected": repr(expected),
                            "actual": repr(actual),
                        },
                    )
                )
        if diagnostics:
            self._raise_governance_error(
                message=(
                    f"Posture compatibility validation failed for {entity_kind} '{entity_ref}'."
                ),
                diagnostics=diagnostics,
            )

    def _resolve_governance_envelope(
        self,
        *,
        entity_kind: str,
        entity_ref: str,
        profile_refs: list[str],
        inline_blocks: dict[str, dict[str, ValueIR]],
        merge_trace: list[str] | None = None,
        posture_trace: list[str] | None = None,
    ) -> GovernanceEnvelopeIR:
        self._trace(merge_trace, f"[1] Starting merge for {entity_kind} {entity_ref}")
        effective_profile_refs = list(profile_refs)
        if not effective_profile_refs:
            effective_profile_refs = [self._DEFAULT_PROFILE_REF]
            self._trace(merge_trace, f"[2] Injected default profile {self._DEFAULT_PROFILE_REF}")

        normalized_inline_blocks = self._normalize_inline_governance_blocks(
            entity_kind=entity_kind,
            entity_ref=entity_ref,
            profile_refs=effective_profile_refs,
            inline_blocks=inline_blocks,
        )
        self._trace(merge_trace, "[3] Normalized inline governance blocks")

        resolved_profiles = self._resolve_profiles(
            entity_kind=entity_kind,
            entity_ref=entity_ref,
            profile_refs=effective_profile_refs,
        )
        for profile_ref in effective_profile_refs:
            self._trace(merge_trace, f"[4] Applying profile {profile_ref}")
        merged = self._merge_profile_blocks(resolved_profiles)

        for block_name in self._GOVERNANCE_BLOCKS:
            merged[block_name] = self._merge_flat_map_values(
                merged[block_name],
                normalized_inline_blocks.get(block_name, {}),
            )
        self._trace(merge_trace, "[5] Applied inline governance overrides")

        posture_ref = self._resolve_profile_posture_ref(
            entity_kind=entity_kind,
            entity_ref=entity_ref,
            profile_refs=effective_profile_refs,
            profiles=resolved_profiles,
        )
        posture_ir = self._resolve_posture_definition(
            entity_kind=entity_kind,
            entity_ref=entity_ref,
            profiles=effective_profile_refs,
            posture_ref=posture_ref,
        )

        if posture_ir is not None and posture_ref is not None:
            self._trace(merge_trace, f"[6] Applying posture defaults from {posture_ref}")
            self._trace(posture_trace, f"posture {posture_ref} validation start")
            defaults = self._normalize_posture_constraint_blocks(
                entity_kind=entity_kind,
                entity_ref=entity_ref,
                profiles=effective_profile_refs,
                posture_ref=posture_ref,
                field_name="defaults",
                field_value=posture_ir.defaults,
            )
            requires = self._normalize_posture_constraint_blocks(
                entity_kind=entity_kind,
                entity_ref=entity_ref,
                profiles=effective_profile_refs,
                posture_ref=posture_ref,
                field_name="requires",
                field_value=posture_ir.requires,
            )
            forbids = self._normalize_posture_constraint_blocks(
                entity_kind=entity_kind,
                entity_ref=entity_ref,
                profiles=effective_profile_refs,
                posture_ref=posture_ref,
                field_name="forbids",
                field_value=posture_ir.forbids,
            )

            merged = self._apply_posture_defaults(
                merged,
                defaults,
                posture_trace=posture_trace,
            )
            self._trace(merge_trace, "[7] Validating posture requires")
            self._validate_posture_requires(
                entity_kind=entity_kind,
                entity_ref=entity_ref,
                profiles=effective_profile_refs,
                posture_ref=posture_ref,
                merged_blocks=merged,
                requires=requires,
                posture_trace=posture_trace,
            )
            self._trace(merge_trace, "[8] Validating posture forbids")
            self._validate_posture_forbids(
                entity_kind=entity_kind,
                entity_ref=entity_ref,
                profiles=effective_profile_refs,
                posture_ref=posture_ref,
                merged_blocks=merged,
                forbids=forbids,
                posture_trace=posture_trace,
            )
            self._validate_posture_compatibility(
                entity_kind=entity_kind,
                entity_ref=entity_ref,
                profiles=effective_profile_refs,
                posture_ref=posture_ref,
                merged_compatibility=merged["compatibility"],
                required_compatibility=posture_ir.compatibility,
            )
            self._trace(posture_trace, f"posture {posture_ref} validation complete")
        else:
            self._trace(merge_trace, "[6] No posture resolved; skipping posture validation")

        self._trace(merge_trace, "[9] Final envelope constructed")
        return GovernanceEnvelopeIR(
            posture_ref=posture_ref,
            profiles=list(effective_profile_refs),
            identity=copy.deepcopy(merged["identity"]),
            governance=copy.deepcopy(merged["governance"]),
            behavioral=copy.deepcopy(merged["behavioral"]),
            lifecycle=copy.deepcopy(merged["lifecycle"]),
            forensics=copy.deepcopy(merged["forensics"]),
            ethics=copy.deepcopy(merged["ethics"]),
            compatibility=copy.deepcopy(merged["compatibility"]),
            metadata=copy.deepcopy(merged["metadata"]),
        )

    def _governance_inputs_for_entity(
        self,
        entity_ir: PersonaIR | ClusterIR | AssemblyIR | ChorusIR | ScenaIR,
    ) -> tuple[str, str, list[str], dict[str, dict[str, ValueIR]]]:
        if isinstance(entity_ir, PersonaIR):
            kind = "persona"
        elif isinstance(entity_ir, ClusterIR):
            kind = "cluster"
        elif isinstance(entity_ir, AssemblyIR):
            kind = "assembly"
        elif isinstance(entity_ir, ChorusIR):
            kind = "chorus"
        elif isinstance(entity_ir, ScenaIR):
            kind = "scena"
        else:
            raise EffectiveIRBuilderError(
                f"Unsupported governance trace entity type: {type(entity_ir).__name__}"
            )

        inline_blocks = self._empty_governance_blocks()
        inline_blocks["identity"] = copy.deepcopy(entity_ir.identity)
        inline_blocks["governance"] = copy.deepcopy(entity_ir.governance)
        inline_blocks["compatibility"] = copy.deepcopy(entity_ir.compatibility)
        metadata_values = (
            copy.deepcopy(entity_ir.metadata.values)
            if hasattr(entity_ir, "metadata") and isinstance(getattr(entity_ir, "metadata"), MetadataIR)
            else copy.deepcopy(getattr(entity_ir, "metadata", {}))
            if isinstance(getattr(entity_ir, "metadata", {}), dict)
            else {}
        )
        if isinstance(metadata_values, dict):
            # G3-C1 compatibility surface normalisation: effective IR inputs
            # must not include legacy governance field families.
            legacy_fields = find_legacy_governance_fields(metadata_values)
            if legacy_fields:
                raise EffectiveIRBuilderError(
                    f"Legacy governance fields are not allowed in {kind} metadata: {', '.join(legacy_fields)}"
                )
        inline_blocks["behavioral"] = self._extract_behavioral_metadata(metadata_values)
        inline_blocks["lifecycle"] = self._extract_lifecycle_metadata(metadata_values)
        inline_blocks["forensics"] = self._extract_forensics_metadata(metadata_values)
        inline_blocks["ethics"] = self._extract_ethical_metadata(metadata_values)
        inline_blocks["metadata"] = self._extract_metadata_from_fields(metadata_values)
        entity_ref = f"{entity_ir.name}@{entity_ir.version}"
        return kind, entity_ref, self._explicit_profile_refs(entity_ir), inline_blocks

    def _is_governed_entity(
        self,
        *,
        profile_refs: list[str],
        inline_blocks: dict[str, dict[str, ValueIR]],
    ) -> bool:
        # G3-R1 runtime context compatibility: entities are treated as governed
        # only when explicit governance schema/profile signals are present.
        if profile_refs:
            return True
        for block_name in ("governance", "metadata"):
            block = inline_blocks.get(block_name, {})
            schema_value = block.get("governance_schema_version")
            if isinstance(schema_value, StringIR) and str(schema_value.value or "").strip():
                return True
            if isinstance(schema_value, str) and schema_value.strip():
                return True
        return False

    def _explicit_profile_refs(
        self,
        entity_ir: PersonaIR | ClusterIR | AssemblyIR | ChorusIR | ScenaIR,
    ) -> list[str]:
        """Normalize explicit profile refs and apply canonical default fallback.

        This accepts already-declared `profile_refs` and explicitly declared
        singular `profile` values. When none are provided, `chorais@1.0`
        is injected as the canonical default governance profile.
        """

        refs: list[str] = []
        for raw_ref in list(getattr(entity_ir, "profile_refs", ())):
            if isinstance(raw_ref, str):
                candidate = raw_ref.strip()
                if candidate and candidate not in refs:
                    refs.append(candidate)

        singular_ref = getattr(entity_ir, "profile", None)
        if isinstance(singular_ref, str):
            candidate = singular_ref.strip()
            if candidate and candidate not in refs:
                refs.append(candidate)

        if not refs:
            refs.append(self._DEFAULT_PROFILE_REF)

        return refs

    def trace_governance_merge(
        self,
        entity_ir: PersonaIR | ClusterIR | AssemblyIR | ChorusIR | ScenaIR,
    ) -> list[str]:
        kind, entity_ref, profile_refs, inline_blocks = self._governance_inputs_for_entity(entity_ir)
        merge_trace: list[str] = []
        posture_trace: list[str] = []
        try:
            self._resolve_governance_envelope(
                entity_kind=kind,
                entity_ref=entity_ref,
                profile_refs=profile_refs,
                inline_blocks=inline_blocks,
                merge_trace=merge_trace,
                posture_trace=posture_trace,
            )
        except GovernanceValidationError as exc:
            for diagnostic in exc.diagnostics_as_dicts():
                merge_trace.append(f"error {diagnostic['code']}: {diagnostic['message']}")
        return merge_trace

    def trace_posture_validation(
        self,
        entity_ir: PersonaIR | ClusterIR | AssemblyIR | ChorusIR | ScenaIR,
    ) -> list[str]:
        kind, entity_ref, profile_refs, inline_blocks = self._governance_inputs_for_entity(entity_ir)
        merge_trace: list[str] = []
        posture_trace: list[str] = []
        try:
            self._resolve_governance_envelope(
                entity_kind=kind,
                entity_ref=entity_ref,
                profile_refs=profile_refs,
                inline_blocks=inline_blocks,
                merge_trace=merge_trace,
                posture_trace=posture_trace,
            )
        except GovernanceValidationError as exc:
            for diagnostic in exc.diagnostics_as_dicts():
                posture_trace.append(f"error {diagnostic['code']}: {diagnostic['message']}")
        return posture_trace
    def get_expansions(self) -> dict[str, ExpansionIR]:
        """Return a deep-copied expansion map for deterministic downstream merge stages."""
        return copy.deepcopy(self.file_ir.expansions)

    def _is_known_persona_ref(self, ref: NameVersionRef) -> bool:
        return any(
            p.name == ref.name and p.version == ref.version
            for p in self.file_ir.personas.values()
        )

    def _is_known_cluster_ref(self, ref: NameVersionRef) -> bool:
        return any(
            c.name == ref.name and c.version == ref.version
            for c in self.file_ir.clusters.values()
        )

    def _is_known_name_version_ref(self, ref: NameVersionRef) -> bool:
        return self._is_known_persona_ref(ref) or self._is_known_cluster_ref(ref)

    def _merge_value(self, base: ValueIR, override: ValueIR) -> ValueIR:
        """Recursively merge ValueIR values; override wins for non-map values.

        R-G (M.2.1): the product is a deterministic composition of authored
        sources, tagged ``derived`` per the Addendum 6 provenance model
        ("computed deterministically during ... merge").
        """
        if isinstance(base, MapIR) and isinstance(override, MapIR):
            merged_entries = copy.deepcopy(base.entries)
            for key, value in override.entries.items():
                if key in merged_entries:
                    merged_entries[key] = self._merge_value(merged_entries[key], value)
                else:
                    merged_entries[key] = copy.deepcopy(value)
            product = MapIR(entries=merged_entries)
            product.provenance = PROVENANCE_DERIVED
            return product

        product = copy.deepcopy(override)
        product.provenance = PROVENANCE_DERIVED
        return product

    def merge_cognition_and_config(
        self,
        cognition: dict[str, ValueIR] | None,
        config: dict[str, ValueIR] | None,
    ) -> dict[str, ValueIR]:
        """Merge cognition/config into a unified field map.

        Rules:
        - Missing cognition/config is allowed.
        - Config overrides cognition on collisions.
        - MapIR payloads are merged recursively to preserve nested fields.
        - R-G (M.2.1): entries written by the merge are tagged ``derived``
          (collision products via ``_merge_value``; config-only insertions
          via ``tag_derived``). Untouched cognition originals keep their
          source provenance.
        """
        merged: dict[str, ValueIR] = copy.deepcopy(cognition or {})
        for key, config_value in (config or {}).items():
            if key in merged:
                merged[key] = self._merge_value(merged[key], config_value)
            else:
                merged[key] = tag_derived(config_value)
        return merged

    def resolve_uses(self, assembly_ir: AssemblyIR) -> dict[str, NameVersionRef]:
        """Resolve assembly uses aliases to concrete NameVersionRef targets."""
        resolved: dict[str, NameVersionRef] = {}
        for use in assembly_ir.uses:
            ref = NameVersionRef(name=use.name, version=use.version)
            if use.kind == "persona":
                if not self._is_known_persona_ref(ref):
                    raise UnknownNameVersionRefError(
                        f"Unknown persona reference '{ref.name}@{ref.version}' for alias '{use.alias}'"
                    )
            elif use.kind == "cluster":
                if not self._is_known_cluster_ref(ref):
                    raise UnknownNameVersionRefError(
                        f"Unknown cluster reference '{ref.name}@{ref.version}' for alias '{use.alias}'"
                    )
            else:
                raise UnknownNameVersionRefError(
                    f"Unsupported use kind '{use.kind}' for alias '{use.alias}'"
                )

            if use.alias in resolved:
                raise AliasResolutionError(
                    f"Duplicate alias encountered during use resolution: '{use.alias}'"
                )
            resolved[use.alias] = ref

        return resolved

    def resolve_node_using(
        self,
        node_ir: NodeIR,
        uses: dict[str, NameVersionRef],
    ) -> NameVersionRef:
        """Resolve NodeIR.using to canonical NameVersionRef.

        Rules:
        - alias/raw string -> resolve via uses
        - NameVersionRef -> validate existence
        - unknown target -> raise
        """
        if isinstance(node_ir.using, str):
            if node_ir.using not in uses:
                raise UnknownAliasReferenceError(
                    f"Unknown alias '{node_ir.using}' in node '{node_ir.id}' using reference"
                )
            return copy.deepcopy(uses[node_ir.using])

        if isinstance(node_ir.using, NameVersionRef):
            if not self._is_known_name_version_ref(node_ir.using):
                raise UnknownNameVersionRefError(
                    f"Unknown NameVersionRef '{node_ir.using.name}@{node_ir.using.version}' in node '{node_ir.id}'"
                )
            return copy.deepcopy(node_ir.using)

        raise UnknownAliasReferenceError(
            f"Unsupported node using type in node '{node_ir.id}': {type(node_ir.using).__name__}"
        )

    def _resolve_assembly_nodes(
        self,
        assembly_ir: AssemblyIR,
        resolved_uses: dict[str, NameVersionRef],
    ) -> dict[str, NodeIR]:
        resolved_nodes: dict[str, NodeIR] = {}
        for node_id, node in assembly_ir.nodes.items():
            resolved_node = copy.deepcopy(node)
            resolved_node.using = self.resolve_node_using(node, resolved_uses)
            resolved_nodes[node_id] = resolved_node
        return resolved_nodes

    def _extract_block_defaults(
        self,
        fields: dict[str, ValueIR] | None,
        block_name: str,
    ) -> dict[str, ValueIR]:
        if not isinstance(fields, dict):
            return {}
        candidate = fields.get(block_name)
        if isinstance(candidate, MapIR):
            return copy.deepcopy(candidate.entries)
        return {}

    def _merge_block_maps(
        self,
        base: dict[str, ValueIR],
        override: dict[str, ValueIR],
    ) -> dict[str, ValueIR]:
        merged = copy.deepcopy(base)
        for key, value in override.items():
            if key in merged:
                merged[key] = self._merge_value(merged[key], value)
            else:
                merged[key] = copy.deepcopy(value)
        return merged

    def _extract_metadata_from_fields(
        self,
        fields: dict[str, ValueIR] | None,
    ) -> dict[str, ValueIR]:
        if not isinstance(fields, dict):
            return {}
        metadata = fields.get("metadata")
        if isinstance(metadata, MapIR):
            return copy.deepcopy(metadata.entries)
        return {}

    def _extract_string_list(self, value: ValueIR | None) -> list[str]:
        if not isinstance(value, ListIR):
            return []
        result: list[str] = []
        for item in value.items:
            if isinstance(item, StringIR):
                result.append(item.value)
        return result

    def _apply_metadata_propagation_rules(
        self,
        metadata: dict[str, ValueIR],
        fields: dict[str, ValueIR] | None,
    ) -> dict[str, ValueIR]:
        if not isinstance(fields, dict):
            return copy.deepcopy(metadata)

        rule = fields.get("metadata_propagation")
        if not isinstance(rule, MapIR):
            return copy.deepcopy(metadata)

        enabled = rule.entries.get("enabled")
        if isinstance(enabled, BooleanIR) and enabled.value is False:
            return {}

        included = self._extract_string_list(
            rule.entries.get("include") or rule.entries.get("fields")
        )
        excluded = set(self._extract_string_list(rule.entries.get("exclude")))

        overlap = set(included) & excluded
        if overlap:
            keys = ", ".join(sorted(overlap))
            raise MetadataPropagationError(
                "metadata_propagation include/exclude conflict for keys: "
                f"{keys}"
            )

        result = copy.deepcopy(metadata)
        if included:
            result = {k: v for k, v in result.items() if k in set(included)}
        if excluded:
            result = {k: v for k, v in result.items() if k not in excluded}
        return result

    def _extract_node_metadata(self, node_ir: NodeIR) -> dict[str, ValueIR]:
        metadata = node_ir.generic_blocks.get("metadata")
        if isinstance(metadata, dict):
            return copy.deepcopy(metadata)
        return {}

    def _propagate_metadata_for_node(
        self,
        node_ir: NodeIR,
        assembly_metadata: dict[str, ValueIR],
        persona_fields: dict[str, ValueIR] | None,
        cluster_fields: dict[str, ValueIR] | None,
    ) -> dict[str, ValueIR]:
        persona_meta = self._apply_metadata_propagation_rules(
            self._extract_metadata_from_fields(persona_fields),
            persona_fields,
        )
        cluster_meta = self._apply_metadata_propagation_rules(
            self._extract_metadata_from_fields(cluster_fields),
            cluster_fields,
        )
        node_meta = self._extract_node_metadata(node_ir)

        merged = self._merge_block_maps(persona_meta, cluster_meta)
        merged = self._merge_block_maps(merged, assembly_metadata)
        merged = self._merge_block_maps(merged, node_meta)
        return merged

    def propagate_metadata(
        self,
        assembly_ir: AssemblyIR,
        persona_fields: dict[str, ValueIR] | None,
        cluster_fields: dict[str, ValueIR] | None,
    ) -> dict[str, dict[str, ValueIR]]:
        """Propagate metadata to nodes and aggregate node metadata to graph scope."""
        node_metadata: dict[str, dict[str, ValueIR]] = {}
        graph_metadata: dict[str, ValueIR] = {}

        for node_key, node in assembly_ir.nodes.items():
            propagated = self._propagate_metadata_for_node(
                node,
                assembly_ir.metadata,
                persona_fields,
                cluster_fields,
            )
            node_metadata[node_key] = propagated
            graph_metadata = self._merge_block_maps(graph_metadata, propagated)

        return {
            "nodes": node_metadata,
            "graph": graph_metadata,
        }

    def merge_node_fields(
        self,
        node_ir: NodeIR,
        persona_fields: dict[str, ValueIR] | None,
        cluster_fields: dict[str, ValueIR] | None,
    ) -> NodeIR:
        """Merge node-level fields with inherited defaults.

        Precedence:
        - persona defaults
        - cluster defaults
        - node-level values (highest)
        """
        merged = copy.deepcopy(node_ir)
        block_names = ["args", "routing", "providers", "models", "execution", "memory"]

        for block_name in block_names:
            persona_defaults = self._extract_block_defaults(persona_fields, block_name)
            cluster_defaults = self._extract_block_defaults(cluster_fields, block_name)
            inherited = self._merge_block_maps(persona_defaults, cluster_defaults)
            node_values = getattr(merged, block_name)
            setattr(merged, block_name, self._merge_block_maps(inherited, node_values))

        # Generic blocks are preserved as authored.
        merged.generic_blocks = copy.deepcopy(node_ir.generic_blocks)
        return merged

    def _resolve_path_in_value(self, current: ValueIR, remainder: list[str]) -> ValueIR:
        value = current
        for segment in remainder:
            if isinstance(value, MapIR):
                if segment not in value.entries:
                    raise UnknownReferenceResolutionError(
                        f"Unknown reference segment '{segment}'"
                    )
                value = value.entries[segment]
            else:
                raise ReferenceToNonValueError(
                    f"Cannot traverse segment '{segment}' from non-map value"
                )
        return value

    def _resolve_reference(self, reference_ir: ReferenceIR, context: ResolutionContext) -> ReferenceIR:
        path = reference_ir.path
        if not isinstance(path, list) or not path or any(not isinstance(p, str) for p in path):
            raise InvalidReferencePathError("ReferenceIR.path must be a non-empty list[str]")

        head = path[0]

        if head == "inputs":
            if len(path) < 2:
                raise ReferenceToNonValueError("Reference 'inputs' must include an input key")
            input_key = path[1]
            if input_key not in context.assembly_inputs:
                raise UnknownReferenceResolutionError(
                    f"Unknown assembly input reference: inputs.{input_key}"
                )
            self._resolve_path_in_value(context.assembly_inputs[input_key], path[2:])
            return ReferenceIR(path=copy.deepcopy(path))

        if head in context.node_ids:
            if len(path) < 2:
                raise ReferenceToNonValueError(
                    f"Node reference '{head}' must include an output field"
                )
            # Node output shape validation is deferred to Task 5.
            return ReferenceIR(path=copy.deepcopy(path))

        if head in context.uses:
            if len(path) < 2:
                raise ReferenceToNonValueError(
                    f"Alias reference '{head}' must include a field path"
                )
            alias_fields = context.alias_fields.get(head)
            if alias_fields is None:
                raise UnknownReferenceResolutionError(
                    f"No resolved field map found for alias '{head}'"
                )
            first_field = path[1]
            if first_field not in alias_fields:
                raise UnknownReferenceResolutionError(
                    f"Unknown field '{first_field}' on alias '{head}'"
                )
            self._resolve_path_in_value(alias_fields[first_field], path[2:])
            target = context.uses[head]
            canonical_head = f"{target.name}@{target.version}"
            return ReferenceIR(path=[canonical_head, *path[1:]])

        raise UnknownReferenceResolutionError(f"Unknown reference root: {head}")

    def resolve_value(self, value_ir: ValueIR, context: ResolutionContext) -> ValueIR:
        if isinstance(value_ir, ReferenceIR):
            return self._resolve_reference(value_ir, context)

        if isinstance(value_ir, ListIR):
            return ListIR(items=[self.resolve_value(item, context) for item in value_ir.items])

        if isinstance(value_ir, MapIR):
            return MapIR(
                entries={
                    key: self.resolve_value(value, context)
                    for key, value in value_ir.entries.items()
                }
            )

        if isinstance(value_ir, InterpolatedStringIR):
            resolved_parts: list[str | InterpolationIR] = []
            for part in value_ir.parts:
                if isinstance(part, str):
                    resolved_parts.append(part)
                else:
                    resolved_parts.append(self._resolve_interpolation_part(part, context))

            if all(isinstance(part, str) for part in resolved_parts):
                return StringIR(value="".join(part for part in resolved_parts if isinstance(part, str)))

            return InterpolatedStringIR(parts=resolved_parts)

        if isinstance(value_ir, HeredocIR):
            if value_ir.raw or value_ir.interpolations is None:
                return copy.deepcopy(value_ir)
            resolved_interpolations = [
                self._resolve_reference(ref, context) for ref in value_ir.interpolations
            ]
            return HeredocIR(
                tag=value_ir.tag,
                raw=value_ir.raw,
                terminator=value_ir.terminator,
                content=value_ir.content,
                interpolations=resolved_interpolations,
            )

        return copy.deepcopy(value_ir)

    def _resolve_interpolation_part(
        self,
        interpolation: InterpolationIR,
        context: ResolutionContext,
    ) -> str | InterpolationIR:
        base_expr, filter_calls, fallback_format = self._extract_interpolation_expression(
            interpolation
        )
        base_value, resolved_ref = self._resolve_interpolation_base(base_expr, context)

        if not filter_calls:
            if resolved_ref is None:
                if base_value is None:
                    raise ReferenceResolutionError(
                        f"Unable to resolve interpolation base expression: {base_expr}"
                    )
                return self._primitive_to_text(base_value)
            return InterpolationIR(
                reference=resolved_ref,
                format=fallback_format,
                filters=copy.deepcopy(interpolation.filters),
            )

        if base_value is None:
            if resolved_ref is None:
                raise ReferenceResolutionError(
                    f"Unable to resolve interpolation base expression: {base_expr}"
                )
            return InterpolationIR(
                reference=resolved_ref,
                format=fallback_format,
                filters=copy.deepcopy(interpolation.filters),
            )

        # Statically resolvable values never reach runtime, so resolution-scoped
        # filters must be handled here. default is a no-op on present values;
        # exists always answers "true" for a present value.
        if any(filter_name == "exists" for filter_name, _ in filter_calls):
            return self._primitive_to_text("true")

        filtered = self._apply_filter_chain(
            base_value,
            [fc for fc in filter_calls if fc[0] != "default"],
        )
        return self._primitive_to_text(filtered)

    def _extract_interpolation_expression(
        self,
        interpolation: InterpolationIR,
    ) -> tuple[str, list[tuple[str, tuple[object, ...]]], str | None]:
        reference_expr = ".".join(interpolation.reference.path).strip()

        if interpolation.filters:
            filters = [self._filter_call_from_ir(filter_call) for filter_call in interpolation.filters]
            return reference_expr, filters, None

        if "|" in reference_expr:
            segments = self._split_top_level(reference_expr, "|")
            base_expr = segments[0].strip()
            filters = [self._parse_filter_call(segment.strip()) for segment in segments[1:]]
            return base_expr, filters, self._serialize_filter_chain(filters)

        if interpolation.format is None:
            return reference_expr, [], None

        filter_specs = self._split_top_level(interpolation.format, "|")
        filters = [self._parse_filter_call(spec.strip()) for spec in filter_specs if spec.strip()]
        return reference_expr, filters, interpolation.format

    def _filter_call_from_ir(self, filter_call: FilterCallIR) -> tuple[str, tuple[object, ...]]:
        args = tuple(self._value_ir_to_primitive(arg) for arg in filter_call.args)
        return filter_call.name, args

    def _resolve_interpolation_base(
        self,
        base_expr: str,
        context: ResolutionContext,
    ) -> tuple[object | None, ReferenceIR | None]:
        literal_value = self._parse_scalar_literal(base_expr)
        if literal_value is not None:
            return literal_value, None

        reference = self._parse_reference_expression(base_expr)
        resolved_ref = self._resolve_reference(reference, context)
        static_value = self._try_resolve_static_reference_value(resolved_ref, context)
        return static_value, resolved_ref

    def _parse_reference_expression(self, expression: str) -> ReferenceIR:
        parts = [segment.strip() for segment in expression.split(".") if segment.strip()]
        if not parts:
            raise InvalidReferencePathError("Reference path cannot be empty")
        return ReferenceIR(path=parts)

    def _parse_filter_call(self, filter_spec: str) -> tuple[str, tuple[object, ...]]:
        match = re.match(r"^([A-Za-z_][A-Za-z0-9_]*)\s*(?:\((.*)\))?$", filter_spec)
        if match is None:
            raise ReferenceResolutionError(f"Invalid filter expression: {filter_spec}")

        filter_name = match.group(1)
        raw_args = match.group(2)
        if raw_args is None or not raw_args.strip():
            return filter_name, ()

        args = tuple(self._parse_argument(arg.strip()) for arg in self._split_top_level(raw_args, ","))
        return filter_name, args

    def _split_top_level(self, text: str, delimiter: str) -> list[str]:
        chunks: list[str] = []
        current: list[str] = []
        depth = 0
        quote: str | None = None
        escape_next = False

        for char in text:
            if escape_next:
                current.append(char)
                escape_next = False
                continue

            if quote is not None:
                if char == "\\":
                    current.append(char)
                    escape_next = True
                    continue
                if char == quote:
                    quote = None
                current.append(char)
                continue

            if char in ('"', "'"):
                quote = char
                current.append(char)
                continue

            if char == "(":
                depth += 1
                current.append(char)
                continue

            if char == ")":
                depth = max(0, depth - 1)
                current.append(char)
                continue

            if char == delimiter and depth == 0:
                chunks.append("".join(current))
                current = []
                continue

            current.append(char)

        chunks.append("".join(current))
        return chunks

    def _parse_argument(self, text: str) -> object:
        parsed_literal = self._parse_scalar_literal(text)
        if parsed_literal is not None:
            return parsed_literal

        lowered = text.lower()
        if lowered == "true":
            return True
        if lowered == "false":
            return False
        if lowered == "null":
            return None

        try:
            if "." in text:
                return float(text)
            return int(text)
        except ValueError:
            return text

    def _parse_scalar_literal(self, text: str) -> object | None:
        stripped = text.strip()
        if len(stripped) >= 2 and stripped[0] == stripped[-1] and stripped[0] in ('"', "'"):
            try:
                value = ast.literal_eval(stripped)
            except (ValueError, SyntaxError) as exc:
                raise ReferenceResolutionError(
                    f"Invalid string literal in interpolation: {text}"
                ) from exc
            if not isinstance(value, str):
                raise ReferenceResolutionError(
                    f"Unsupported non-string literal in interpolation: {text}"
                )
            return value
        return None

    def _apply_filter_chain(
        self,
        value: object,
        filters: list[tuple[str, tuple[object, ...]]],
    ) -> object:
        current = value
        for filter_name, filter_args in filters:
            current = self._filter_registry.execute(filter_name, current, *filter_args)
        return current

    def _serialize_filter_chain(self, filters: list[tuple[str, tuple[object, ...]]]) -> str | None:
        if not filters:
            return None
        serialized: list[str] = []
        for filter_name, args in filters:
            if not args:
                serialized.append(filter_name)
                continue
            serialized_args = ",".join(repr(arg) for arg in args)
            serialized.append(f"{filter_name}({serialized_args})")
        return "|".join(serialized)

    def _value_ir_to_primitive(self, value: ValueIR) -> object:
        if isinstance(value, StringIR):
            return value.value
        if isinstance(value, NumberIR):
            return value.value
        if isinstance(value, BooleanIR):
            return value.value
        if isinstance(value, NullIR):
            return None
        if isinstance(value, ReferenceIR):
            return ".".join(value.path)
        if isinstance(value, ListIR):
            return [self._value_ir_to_primitive(item) for item in value.items]
        if isinstance(value, MapIR):
            return {key: self._value_ir_to_primitive(item) for key, item in value.entries.items()}
        raise ReferenceResolutionError(f"Unsupported filter argument type: {type(value).__name__}")

    # Backward-compatible aliases for legacy callers.
    def _apply_pipe_chain(self, value: object, pipes: list[tuple[str, tuple[object, ...]]]) -> object:
        return self._apply_filter_chain(value, pipes)

    def _serialize_pipe_chain(self, pipes: list[tuple[str, tuple[object, ...]]]) -> str | None:
        return self._serialize_filter_chain(pipes)

    def _parse_pipe_call(self, pipe_spec: str) -> tuple[str, tuple[object, ...]]:
        return self._parse_filter_call(pipe_spec)

    def _pipe_call_from_ir(self, pipe_call: FilterCallIR) -> tuple[str, tuple[object, ...]]:
        return self._filter_call_from_ir(pipe_call)

    def _try_resolve_static_reference_value(
        self,
        reference: ReferenceIR,
        context: ResolutionContext,
    ) -> object | None:
        path = reference.path
        if len(path) < 2 or path[0] != "inputs":
            return None

        root_value = context.assembly_inputs.get(path[1])
        if root_value is None:
            return None

        current: ValueIR = root_value
        for segment in path[2:]:
            if isinstance(current, MapIR):
                next_value = current.entries.get(segment)
                if next_value is None:
                    return None
                current = next_value
                continue

            if isinstance(current, ListIR):
                try:
                    idx = int(segment)
                except ValueError:
                    return None
                if idx < 0 or idx >= len(current.items):
                    return None
                current = current.items[idx]
                continue

            return None

        return self._value_ir_to_primitive(current)

    def _value_ir_to_primitive(self, value_ir: ValueIR) -> object:
        if isinstance(value_ir, StringIR):
            return value_ir.value
        if isinstance(value_ir, NumberIR):
            return value_ir.value
        if isinstance(value_ir, BooleanIR):
            return value_ir.value
        if isinstance(value_ir, NullIR):
            return None
        if isinstance(value_ir, ListIR):
            return [self._value_ir_to_primitive(item) for item in value_ir.items]
        if isinstance(value_ir, MapIR):
            return {
                key: self._value_ir_to_primitive(item)
                for key, item in value_ir.entries.items()
            }

        raise ReferenceResolutionError(
            f"Cannot convert ValueIR type '{type(value_ir).__name__}' to primitive"
        )

    def _primitive_to_text(self, value: object) -> str:
        if isinstance(value, str):
            return value
        return str(value)

    def _resolve_value_map(
        self,
        mapping: dict[str, ValueIR],
        context: ResolutionContext,
    ) -> dict[str, ValueIR]:
        return {k: self.resolve_value(v, context) for k, v in mapping.items()}

    def _resolve_graph_references(
        self,
        graph: GraphIR,
        context: ResolutionContext,
    ) -> GraphIR:
        resolved_graph = copy.deepcopy(graph)

        for idx, directive in enumerate(resolved_graph.directives):
            if not isinstance(directive, GraphDirectiveIR):
                continue

            if directive.reference is not None:
                resolved_ref = self._resolve_reference(directive.reference, context)
                resolved_graph.directives[idx] = GraphDirectiveIR(
                    name=directive.name,
                    reference=resolved_ref,
                    params=self._resolve_value_map(directive.params, context),
                )
            else:
                resolved_graph.directives[idx] = GraphDirectiveIR(
                    name=directive.name,
                    reference=None,
                    params=self._resolve_value_map(directive.params, context),
                )

        return resolved_graph

    def _build_resolution_context(
        self,
        assembly_ir: AssemblyIR,
        resolved_uses: dict[str, NameVersionRef],
        resolved_nodes: dict[str, NodeIR],
    ) -> ResolutionContext:
        alias_fields: dict[str, dict[str, ValueIR]] = {}
        for alias, target_ref in resolved_uses.items():
            persona = next(
                (
                    p
                    for p in self.file_ir.personas.values()
                    if p.name == target_ref.name and p.version == target_ref.version
                ),
                None,
            )
            if persona is not None:
                alias_fields[alias] = self.build_effective_persona(persona).fields
                continue

            cluster = next(
                (
                    c
                    for c in self.file_ir.clusters.values()
                    if c.name == target_ref.name and c.version == target_ref.version
                ),
                None,
            )
            if cluster is not None:
                alias_fields[alias] = self.build_effective_cluster(cluster).fields

        node_ids = {
            node.id
            for node in resolved_nodes.values()
            if isinstance(node, NodeIR) and isinstance(node.id, str)
        }
        return ResolutionContext(
            assembly_inputs=copy.deepcopy(assembly_ir.inputs),
            node_ids=node_ids,
            uses=copy.deepcopy(resolved_uses),
            alias_fields=copy.deepcopy(alias_fields),
        )

    def apply_overrides(
        self,
        base_fields: dict[str, ValueIR],
        overrides: list[OverrideIR],
    ) -> dict[str, ValueIR]:
        """Apply overrides in declaration order; later fields replace earlier fields."""
        merged = copy.deepcopy(base_fields)
        for override in overrides:
            for key, value in override.fields.items():
                if not isinstance(value, ValueIR):
                    raise InvalidOverrideFieldTypeError(
                        f"Override field '{key}' must be ValueIR (got {type(value).__name__})"
                    )
                merged[key] = copy.deepcopy(value)
        return merged

    def _match_kind_name_version(
        self,
        *,
        kind: str,
        name: str,
        version: str | None,
    ) -> bool:
        if kind == "persona":
            targets = self.file_ir.personas.values()
        elif kind == "cluster":
            targets = self.file_ir.clusters.values()
        else:
            return False

        for target in targets:
            if target.name != name:
                continue
            if version is not None and target.version != version:
                continue
            return True
        return False

    def _resolve_overrides_for_target(
        self,
        *,
        target_kind: str,
        target_name: str,
        target_version: str,
        overrides: list[OverrideIR],
    ) -> list[OverrideIR]:
        matched: list[OverrideIR] = []

        for override in overrides:
            if override.target_kind in {"persona", "cluster"}:
                if override.target_kind != target_kind:
                    continue
                if override.target_name != target_name:
                    continue
                if (
                    override.target_version is not None
                    and override.target_version != target_version
                ):
                    continue
                matched.append(override)
                continue

            if override.target_kind is None:
                persona_match = self._match_kind_name_version(
                    kind="persona",
                    name=override.target_name,
                    version=override.target_version,
                )
                cluster_match = self._match_kind_name_version(
                    kind="cluster",
                    name=override.target_name,
                    version=override.target_version,
                )

                if not persona_match and not cluster_match:
                    name_ver = (
                        f"{override.target_name}@{override.target_version}"
                        if override.target_version is not None
                        else override.target_name
                    )
                    raise UnknownOverrideTargetError(
                        f"Override target '{name_ver}' does not match any persona or cluster"
                    )

                if persona_match and cluster_match:
                    name_ver = (
                        f"{override.target_name}@{override.target_version}"
                        if override.target_version is not None
                        else override.target_name
                    )
                    raise AmbiguousOverrideTargetError(
                        f"Override target '{name_ver}' is ambiguous between persona and cluster"
                    )

                if target_kind == "persona" and persona_match:
                    if override.target_name == target_name and (
                        override.target_version is None
                        or override.target_version == target_version
                    ):
                        matched.append(override)
                elif target_kind == "cluster" and cluster_match:
                    if override.target_name == target_name and (
                        override.target_version is None
                        or override.target_version == target_version
                    ):
                        matched.append(override)

        return matched

    def resolve_persona_overrides(
        self,
        persona_ir: PersonaIR,
        overrides: list[OverrideIR],
    ) -> list[OverrideIR]:
        return self._resolve_overrides_for_target(
            target_kind="persona",
            target_name=persona_ir.name,
            target_version=persona_ir.version,
            overrides=overrides,
        )

    def resolve_cluster_overrides(
        self,
        cluster_ir: ClusterIR,
        overrides: list[OverrideIR],
    ) -> list[OverrideIR]:
        return self._resolve_overrides_for_target(
            target_kind="cluster",
            target_name=cluster_ir.name,
            target_version=cluster_ir.version,
            overrides=overrides,
        )

    def _strip_envelope_injected(
        self, envelope: GovernanceEnvelopeIR
    ) -> GovernanceEnvelopeIR:
        """Persona-boundary provenance enforcement (K.5/K.6, K.5-Q3).

        Drops INJECTED entries from every envelope block. Applied ONLY at the
        persona exit (``build_effective_persona``); assembly/cluster/scena
        envelopes receive tags but are deliberately not stripped (ECOS-scoped).
        """
        return GovernanceEnvelopeIR(
            posture_ref=envelope.posture_ref,
            profiles=list(envelope.profiles),
            identity=strip_injected_values(copy.deepcopy(envelope.identity)),
            governance=strip_injected_values(copy.deepcopy(envelope.governance)),
            behavioral=strip_injected_values(copy.deepcopy(envelope.behavioral)),
            lifecycle=strip_injected_values(copy.deepcopy(envelope.lifecycle)),
            forensics=strip_injected_values(copy.deepcopy(envelope.forensics)),
            ethics=strip_injected_values(copy.deepcopy(envelope.ethics)),
            compatibility=strip_injected_values(copy.deepcopy(envelope.compatibility)),
            metadata=strip_injected_values(copy.deepcopy(envelope.metadata)),
        )

    def build_effective_persona(self, persona_ir: PersonaIR) -> PersonaEffectiveIR:
        base_fields = self.merge_cognition_and_config(
            persona_ir.cognition,
            persona_ir.config,
        )
        assembly_overrides = [
            override
            for assembly in self.file_ir.assemblies.values()
            for override in assembly.overrides
        ]
        relevant_overrides = self.resolve_persona_overrides(persona_ir, assembly_overrides)
        fields = self.apply_overrides(base_fields, relevant_overrides)
        inline_blocks = self._empty_governance_blocks()
        inline_blocks["identity"] = copy.deepcopy(persona_ir.identity)
        inline_blocks["governance"] = copy.deepcopy(persona_ir.governance)
        inline_blocks["compatibility"] = copy.deepcopy(persona_ir.compatibility)
        inline_blocks["behavioral"] = self._extract_behavioral_metadata(fields)
        inline_blocks["lifecycle"] = self._extract_lifecycle_metadata(fields)
        inline_blocks["forensics"] = self._extract_forensics_metadata(fields)
        inline_blocks["ethics"] = self._extract_ethical_metadata(fields)
        inline_blocks["metadata"] = self._extract_metadata_from_fields(fields)
        profile_refs = self._explicit_profile_refs(persona_ir)
        governed = self._is_governed_entity(profile_refs=profile_refs, inline_blocks=inline_blocks)
        self._capture_boundary_diagnostics(
            boundary="effective_ir_persona",
            category="persona",
            entry_id=f"{persona_ir.name}@{persona_ir.version}",
            version=persona_ir.version,
            payload={"name": persona_ir.name, "version": persona_ir.version},
            governed=governed,
        )
        governance_envelope = self._resolve_governance_envelope(
            entity_kind="persona",
            entity_ref=f"{persona_ir.name}@{persona_ir.version}",
            profile_refs=profile_refs,
            inline_blocks=inline_blocks,
        )
        if governed:
            self._bridge_governance_metadata(
                category="persona",
                entry_name=f"{persona_ir.name}@{persona_ir.version}",
                source_type="effective_ir",
                layer="workspace_overlay",
                governance_envelope=governance_envelope,
            )
        # K.5/K.6 provenance enforcement (Addendum 6; K.5-Q3): the persona
        # boundary strips INJECTED metadata from the stored envelope and the
        # persona_* mirrors. Derived metadata (profile/posture resolution,
        # uses merge) is preserved; injected metadata must never surface.
        governance_envelope = self._strip_envelope_injected(governance_envelope)
        return PersonaEffectiveIR(
            name=persona_ir.name,
            version=persona_ir.version,
            fields=fields,
            profile=persona_ir.profile,
            identity_metadata=copy.deepcopy(governance_envelope.identity),
            governance_metadata=copy.deepcopy(governance_envelope.governance),
            behavioral_metadata=copy.deepcopy(governance_envelope.behavioral),
            lifecycle_metadata=copy.deepcopy(governance_envelope.lifecycle),
            forensics_metadata=copy.deepcopy(governance_envelope.forensics),
            ethical_metadata=copy.deepcopy(governance_envelope.ethics),
            compatibility_metadata=copy.deepcopy(governance_envelope.compatibility),
            # K.2 persona envelope fields: resolved PersonaIR surfaces,
            # deep-copied for isolation. overrides exclude the internal
            # "_conflicts" namespace (never raised, never hydrated). K.5:
            # INJECTED entries are stripped at this persona boundary.
            persona_cognition=strip_injected_values(copy.deepcopy(persona_ir.cognition)),
            persona_config=strip_injected_values(copy.deepcopy(persona_ir.config)),
            persona_overrides={
                key: copy.deepcopy(value)
                for key, value in persona_ir.overrides.items()
                if key != "_conflicts" and not is_injected(value)
            },
            persona_imports=strip_injected_values(copy.deepcopy(persona_ir.imports)),
            persona_inheritance=strip_injected_values(copy.deepcopy(persona_ir.inheritance)),
            persona_visibility=strip_injected_values(copy.deepcopy(persona_ir.visibility)),
            persona_capabilities=strip_injected_values(copy.deepcopy(persona_ir.capabilities)),
            governance_envelope=governance_envelope,
        )

    def build_effective_cluster(self, cluster_ir: ClusterIR) -> ClusterEffectiveIR:
        base_fields = self.merge_cognition_and_config(
            cluster_ir.cognition,
            cluster_ir.config,
        )
        assembly_overrides = [
            override
            for assembly in self.file_ir.assemblies.values()
            for override in assembly.overrides
        ]
        relevant_overrides = self.resolve_cluster_overrides(cluster_ir, assembly_overrides)
        fields = self.apply_overrides(base_fields, relevant_overrides)
        inline_blocks = self._empty_governance_blocks()
        inline_blocks["identity"] = copy.deepcopy(cluster_ir.identity)
        inline_blocks["governance"] = copy.deepcopy(cluster_ir.governance)
        inline_blocks["compatibility"] = copy.deepcopy(cluster_ir.compatibility)
        inline_blocks["behavioral"] = self._extract_behavioral_metadata(fields)
        inline_blocks["lifecycle"] = self._extract_lifecycle_metadata(fields)
        inline_blocks["forensics"] = self._extract_forensics_metadata(fields)
        inline_blocks["ethics"] = self._extract_ethical_metadata(fields)
        inline_blocks["metadata"] = self._extract_metadata_from_fields(fields)
        profile_refs = self._explicit_profile_refs(cluster_ir)
        governed = self._is_governed_entity(profile_refs=profile_refs, inline_blocks=inline_blocks)
        self._capture_boundary_diagnostics(
            boundary="effective_ir_cluster",
            category="cluster",
            entry_id=f"{cluster_ir.name}@{cluster_ir.version}",
            version=cluster_ir.version,
            payload={"name": cluster_ir.name, "version": cluster_ir.version},
            governed=governed,
        )
        governance_envelope = self._resolve_governance_envelope(
            entity_kind="cluster",
            entity_ref=f"{cluster_ir.name}@{cluster_ir.version}",
            profile_refs=profile_refs,
            inline_blocks=inline_blocks,
        )
        if governed:
            self._bridge_governance_metadata(
                category="cluster",
                entry_name=f"{cluster_ir.name}@{cluster_ir.version}",
                source_type="effective_ir",
                layer="workspace_overlay",
                governance_envelope=governance_envelope,
            )
        return ClusterEffectiveIR(
            name=cluster_ir.name,
            version=cluster_ir.version,
            fields=fields,
            profile=cluster_ir.profile,
            identity_metadata=copy.deepcopy(governance_envelope.identity),
            governance_metadata=copy.deepcopy(governance_envelope.governance),
            behavioral_metadata=copy.deepcopy(governance_envelope.behavioral),
            lifecycle_metadata=copy.deepcopy(governance_envelope.lifecycle),
            forensics_metadata=copy.deepcopy(governance_envelope.forensics),
            ethical_metadata=copy.deepcopy(governance_envelope.ethics),
            compatibility_metadata=copy.deepcopy(governance_envelope.compatibility),
            governance_envelope=governance_envelope,
        )

    def build_effective_assembly(self, assembly_ir: AssemblyIR) -> AssemblyEffectiveIR:
        uses = self.resolve_uses(assembly_ir)
        resolved_nodes = self._resolve_assembly_nodes(assembly_ir, uses)
        graph_metadata: dict[str, ValueIR] = {}

        for node_key, node in list(resolved_nodes.items()):
            persona_fields: dict[str, ValueIR] | None = None
            cluster_fields: dict[str, ValueIR] | None = None

            if isinstance(node.using, NameVersionRef):
                persona = next(
                    (
                        p
                        for p in self.file_ir.personas.values()
                        if p.name == node.using.name and p.version == node.using.version
                    ),
                    None,
                )
                if persona is not None:
                    persona_fields = self.build_effective_persona(persona).fields

                cluster = next(
                    (
                        c
                        for c in self.file_ir.clusters.values()
                        if c.name == node.using.name and c.version == node.using.version
                    ),
                    None,
                )
                if cluster is not None:
                    cluster_fields = self.build_effective_cluster(cluster).fields

            merged_node = self.merge_node_fields(node, persona_fields, cluster_fields)
            propagated = self._propagate_metadata_for_node(
                merged_node,
                assembly_ir.metadata,
                persona_fields,
                cluster_fields,
            )
            if propagated:
                merged_node.generic_blocks["metadata"] = propagated
                graph_metadata = self._merge_block_maps(graph_metadata, propagated)
            resolved_nodes[node_key] = merged_node

        context = self._build_resolution_context(assembly_ir, uses, resolved_nodes)

        for node in resolved_nodes.values():
            node.args = self._resolve_value_map(node.args, context)
            node.routing = self._resolve_value_map(node.routing, context)
            node.providers = self._resolve_value_map(node.providers, context)
            node.models = self._resolve_value_map(node.models, context)
            node.execution = self._resolve_value_map(node.execution, context)
            node.memory = self._resolve_value_map(node.memory, context)
            node.generic_blocks = {
                k: self._resolve_value_map(v, context)
                for k, v in node.generic_blocks.items()
            }

        resolved_inputs = self._resolve_value_map(assembly_ir.inputs, context)
        resolved_outputs = self._resolve_value_map(assembly_ir.outputs, context)
        resolved_memory = self._resolve_value_map(assembly_ir.memory, context)
        metadata_with_graph = copy.deepcopy(assembly_ir.metadata)
        if graph_metadata:
            metadata_with_graph["graph_metadata"] = MapIR(entries=graph_metadata)
        resolved_metadata = self._resolve_value_map(metadata_with_graph, context)
        resolved_graph = self._resolve_graph_references(assembly_ir.graph, context)
        inline_blocks = self._empty_governance_blocks()
        inline_blocks["identity"] = copy.deepcopy(assembly_ir.identity)
        inline_blocks["governance"] = copy.deepcopy(assembly_ir.governance)
        inline_blocks["compatibility"] = copy.deepcopy(assembly_ir.compatibility)
        inline_blocks["behavioral"] = self._extract_behavioral_metadata(assembly_ir.metadata)
        inline_blocks["lifecycle"] = self._extract_lifecycle_metadata(assembly_ir.metadata)
        inline_blocks["forensics"] = self._extract_forensics_metadata(assembly_ir.metadata)
        inline_blocks["ethics"] = self._extract_ethical_metadata(assembly_ir.metadata)
        inline_blocks["metadata"] = copy.deepcopy(assembly_ir.metadata)
        profile_refs = self._explicit_profile_refs(assembly_ir)
        governed = self._is_governed_entity(profile_refs=profile_refs, inline_blocks=inline_blocks)
        governance_envelope = self._resolve_governance_envelope(
            entity_kind="assembly",
            entity_ref=f"{assembly_ir.name}@{assembly_ir.version}",
            profile_refs=profile_refs,
            inline_blocks=inline_blocks,
        )

        effective = AssemblyEffectiveIR(
            name=assembly_ir.name,
            version=assembly_ir.version,
            extends=assembly_ir.extends,
            description=assembly_ir.description,
            metadata=resolved_metadata,
            inputs=resolved_inputs,
            outputs=resolved_outputs,
            uses=uses,
            nodes=resolved_nodes,
            graph=resolved_graph,
            memory=resolved_memory,
            hooks=copy.deepcopy(assembly_ir.hooks),
            signals=copy.deepcopy(assembly_ir.signals),
            profile=assembly_ir.profile,
            overrides_applied=True,
            governance_envelope=governance_envelope,
            origins=copy.deepcopy(getattr(assembly_ir, "origins", {})),
            merge_report=copy.deepcopy(getattr(assembly_ir, "merge_report", {"parent_chain": [], "fragment_order": [], "override_map": {}})),
            conflicts=copy.deepcopy(getattr(assembly_ir, "conflicts", [])),
            inheritance_traces=copy.deepcopy(getattr(assembly_ir, "inheritance_traces", [])),
        )

        # Normalize graph into execution-ready form. Connectivity strictness is
        # intentionally disabled at builder integration stage to preserve
        # compatibility with sparse assembly fixtures.
        effective.graph = GraphNormalizer(effective).normalize(strict_connectivity=False)
        return effective

    def build_chorus_effective_ir(self, chorus_ir: ChorusIR) -> ChorusEffectiveIR:
        """
        Convert a validated ChorusIR into ChorusEffectiveIR.

        Resolves each assembly reference to a concrete AssemblyEffectiveIR by
        looking it up in file_ir.assemblies and calling build_effective_assembly.
        Config blocks (routing, providers, memory, safety, execution) are carried
        through as-is; their ValueIR values were already resolved during IR build.

        Note (R-D.1, Batch M): the bootstrap path (``build_scena_effective_ir``)
        validates chorus semantics via ``_validate_chorus_semantics`` and does
        not consume this builder's result; this method remains the full-build
        surface (exercised by tests).
        """
        effective_assemblies: dict[str, AssemblyEffectiveIR] = {}

        for alias, ref in chorus_ir.assemblies.items():
            assembly_ir = self._resolve_chorus_assembly_ref(chorus_ir, alias, ref)
            effective_assemblies[alias] = self.build_effective_assembly(assembly_ir)

        inline_blocks, metadata_values = self._chorus_governance_inputs(chorus_ir)
        profile_refs = self._explicit_profile_refs(chorus_ir)
        governed = self._is_governed_entity(profile_refs=profile_refs, inline_blocks=inline_blocks)
        governance_envelope = self._resolve_governance_envelope(
            entity_kind="chorus",
            entity_ref=f"{chorus_ir.name}@{chorus_ir.version}",
            profile_refs=profile_refs,
            inline_blocks=inline_blocks,
        )
        if governed:
            self._bridge_governance_metadata(
                category="governor",
                entry_name=f"{chorus_ir.name}@{chorus_ir.version}",
                source_type="effective_ir",
                layer="workspace_overlay",
                governance_envelope=governance_envelope,
            )

        return ChorusEffectiveIR(
            name=chorus_ir.name,
            version=chorus_ir.version,
            assemblies=effective_assemblies,
            routing=copy.deepcopy(chorus_ir.routing.values) if chorus_ir.routing is not None else {},
            providers=copy.deepcopy(chorus_ir.providers.values) if chorus_ir.providers is not None else {},
            memory=copy.deepcopy(chorus_ir.memory.values) if chorus_ir.memory is not None else {},
            safety=copy.deepcopy(chorus_ir.safety.values) if chorus_ir.safety is not None else {},
            execution=copy.deepcopy(chorus_ir.execution.values) if chorus_ir.execution is not None else {},
            uses=copy.deepcopy(chorus_ir.uses),
            metadata=metadata_values,
            identity_metadata=copy.deepcopy(governance_envelope.identity),
            governance_metadata=copy.deepcopy(governance_envelope.governance),
            behavioral_metadata=copy.deepcopy(governance_envelope.behavioral),
            lifecycle_metadata=copy.deepcopy(governance_envelope.lifecycle),
            forensics_metadata=copy.deepcopy(governance_envelope.forensics),
            ethical_metadata=copy.deepcopy(governance_envelope.ethics),
            compatibility_metadata=copy.deepcopy(governance_envelope.compatibility),
            governance_envelope=governance_envelope,
        )

    def _resolve_chorus_assembly_ref(
        self,
        chorus_ir: ChorusIR,
        alias: str,
        ref: NameVersionRef,
    ) -> AssemblyIR:
        """Resolve a chorus→assembly reference, or raise with the canonical message.

        Shared by ``build_chorus_effective_ir`` and the validation-only path
        (``_validate_chorus_semantics``) so the raise semantics cannot drift
        between the two surfaces (M-R3).
        """
        assembly_key = f"{ref.name}@{ref.version}"
        assembly_ir = self.file_ir.assemblies.get(assembly_key)
        if assembly_ir is None:
            raise EffectiveIRBuilderError(
                f"Chorus '{chorus_ir.name}@{chorus_ir.version}' references assembly "
                f"'{ref.name}@{ref.version}' (alias '{alias}') which is not present "
                f"in the file's assembly declarations."
            )
        return assembly_ir

    def _chorus_governance_inputs(
        self,
        chorus_ir: ChorusIR,
    ) -> tuple[dict[str, dict[str, ValueIR]], dict[str, ValueIR]]:
        """Build the chorus governance inline blocks and raw metadata values.

        Shared by ``build_chorus_effective_ir`` and the validation-only path.
        Uses the chorus's raw metadata values (deep-copied) — not merged member
        fields — matching the historical chorus builder semantics.
        """
        metadata_values = copy.deepcopy(chorus_ir.metadata.values) if chorus_ir.metadata is not None else {}
        inline_blocks = self._empty_governance_blocks()
        inline_blocks["identity"] = copy.deepcopy(chorus_ir.identity)
        inline_blocks["governance"] = copy.deepcopy(chorus_ir.governance)
        inline_blocks["compatibility"] = copy.deepcopy(chorus_ir.compatibility)
        inline_blocks["behavioral"] = self._extract_behavioral_metadata(metadata_values)
        inline_blocks["lifecycle"] = self._extract_lifecycle_metadata(metadata_values)
        inline_blocks["forensics"] = self._extract_forensics_metadata(metadata_values)
        inline_blocks["ethics"] = self._extract_ethical_metadata(metadata_values)
        inline_blocks["metadata"] = self._extract_metadata_from_fields(metadata_values)
        return inline_blocks, metadata_values

    def _validate_chorus_semantics(self, chorus_ir: ChorusIR) -> None:
        """Validation-only execution of chorus semantics (R-D.1 Amendment 2).

        Replaces the formerly-discarded ``build_chorus_effective_ir`` call on
        the bootstrap path (Q-M2.1-1 Option C as refined by Q-M2.1-2 Option A).
        Preserves every exception-producing check that call carried — chorus
        assembly references, uses/node resolution, member persona/cluster
        governance propagation, metadata propagation, value resolution, and
        GraphNormalizer validation (edge/route node existence, event-route
        names, cycles, node readiness) — without constructing or returning the
        ``ChorusEffectiveIR`` aggregate and without creating
        ``governor:<chorus>`` bridge metadata.

        The per-assembly ``AssemblyEffectiveIR`` construction inside
        ``build_effective_assembly`` is the validation carrier for member
        graph correctness (no alternate production backstop exists) and is
        intentionally retained until a cheaper validation surface exists.
        """
        for alias, ref in chorus_ir.assemblies.items():
            assembly_ir = self._resolve_chorus_assembly_ref(chorus_ir, alias, ref)
            # Result discarded: the build's raise behaviour is the validation.
            self.build_effective_assembly(assembly_ir)

        inline_blocks, _ = self._chorus_governance_inputs(chorus_ir)
        self._resolve_governance_envelope(
            entity_kind="chorus",
            entity_ref=f"{chorus_ir.name}@{chorus_ir.version}",
            profile_refs=self._explicit_profile_refs(chorus_ir),
            inline_blocks=inline_blocks,
        )

    def _extract_identity_metadata(self, values: dict[str, ValueIR]) -> dict[str, ValueIR]:
        identity_raw = values.get("identity")
        if isinstance(identity_raw, MapIR):
            return copy.deepcopy(identity_raw.entries)
        return {}

    def _extract_governance_metadata(self, values: dict[str, ValueIR]) -> dict[str, ValueIR]:
        governance_raw = values.get("governance")
        if isinstance(governance_raw, MapIR):
            return copy.deepcopy(governance_raw.entries)
        return {}

    def _extract_behavioral_metadata(self, values: dict[str, ValueIR]) -> dict[str, ValueIR]:
        behavioral_raw = values.get("behavioral")
        if isinstance(behavioral_raw, MapIR):
            return copy.deepcopy(behavioral_raw.entries)
        return {}

    def _extract_lifecycle_metadata(self, values: dict[str, ValueIR]) -> dict[str, ValueIR]:
        lifecycle_raw = values.get("lifecycle")
        if isinstance(lifecycle_raw, MapIR):
            return copy.deepcopy(lifecycle_raw.entries)
        return {}

    def _extract_forensics_metadata(self, values: dict[str, ValueIR]) -> dict[str, ValueIR]:
        forensics_raw = values.get("forensics")
        if isinstance(forensics_raw, MapIR):
            return copy.deepcopy(forensics_raw.entries)
        return {}

    def _extract_ethical_metadata(self, values: dict[str, ValueIR]) -> dict[str, ValueIR]:
        ethical_raw = values.get("ethics")
        if isinstance(ethical_raw, MapIR):
            return copy.deepcopy(ethical_raw.entries)
        return {}

    def _extract_compatibility_metadata(self, values: dict[str, ValueIR]) -> dict[str, ValueIR]:
        compat_raw = values.get("compatibility")
        if isinstance(compat_raw, MapIR):
            return copy.deepcopy(compat_raw.entries)
        return {}

    def _to_scalar(self, value: ValueIR) -> ScalarIR:
        if isinstance(value, (StringIR, NumberIR, BooleanIR, NullIR)):
            return copy.deepcopy(value)
        raise EffectiveIRBuilderError(
            f"Expected scalar ValueIR, got {type(value).__name__}"
        )

    def _copy_artifact_patterns(
        self,
        patterns: dict[str, ArtifactPatternIR | list[ArtifactPatternIR]],
    ) -> dict[str, ArtifactPatternIR | list[ArtifactPatternIR]]:
        copied: dict[str, ArtifactPatternIR | list[ArtifactPatternIR]] = {}
        for kind in sorted(patterns):
            value = patterns[kind]
            if isinstance(value, ArtifactPatternIR):
                copied[kind] = copy.deepcopy(value)
                continue
            copied[kind] = [copy.deepcopy(item) for item in value]
        return copied

    def _ordered_resource_category_keys(self, categories: dict[str, object]) -> list[str]:
        ordered = [name for name in _SCENA_RESOURCE_CATEGORY_ORDER if name in categories]
        custom = sorted(name for name in categories if name not in _SCENA_RESOURCE_CATEGORY_ORDER_SET)
        return [*ordered, *custom]

    def _resolve_scena_chorus(self, scena_ir: ScenaIR, registry: ScenaRegistry) -> None:
        run_name = scena_ir.run.name
        run_version = scena_ir.run.version
        if not run_name or not run_version:
            return

        key = f"{run_name}@{run_version}"
        get_chorus = getattr(registry, "get_chorus", None)
        if callable(get_chorus):
            if get_chorus(key) is not None:
                return

        choruses = getattr(registry, "choruses", None)
        if isinstance(choruses, dict) and key in choruses:
            return

        raise EffectiveIRBuilderError(
            f"Scena '{scena_ir.name}@{scena_ir.version}' references chorus "
            f"'{run_name}@{run_version}' that is not present in registry."
        )

    def _normalize_artifact_pattern(self, value: str) -> str:
        return value.strip()

    def _artifact_pattern_matches(self, wildcard: str, candidate: str) -> bool:
        wildcard_norm = self._normalize_artifact_pattern(wildcard)
        candidate_norm = self._normalize_artifact_pattern(candidate)

        if "@" in wildcard_norm:
            w_name, w_version = wildcard_norm.rsplit("@", 1)
            if "@" not in candidate_norm:
                return False
            c_name, c_version = candidate_norm.rsplit("@", 1)
            name_regex = "^" + re.escape(w_name).replace(r"\*", ".*") + "$"
            if not re.match(name_regex, c_name):
                return False

            if w_version.startswith("^"):
                base = w_version[1:]
                c_parts = c_version.split(".")
                b_parts = base.split(".")
                return bool(c_parts and b_parts and c_parts[0] == b_parts[0])

            if w_version.startswith("~"):
                base = w_version[1:]
                c_parts = c_version.split(".")
                b_parts = base.split(".")
                if len(c_parts) < 2 or len(b_parts) < 2:
                    return False
                return c_parts[0] == b_parts[0] and c_parts[1] == b_parts[1]

            version_regex = "^" + re.escape(w_version).replace(r"\*", ".*") + "$"
            return bool(re.match(version_regex, c_version))

        regex = "^" + re.escape(wildcard_norm).replace(r"\*", ".*") + "$"
        return bool(re.match(regex, candidate_norm))

    def _flatten_patterns(
        self,
        patterns: dict[str, ArtifactPatternIR | list[ArtifactPatternIR]],
    ) -> dict[str, list[str]]:
        flattened: dict[str, list[str]] = {}
        for kind, value in patterns.items():
            normalized_kind = kind.strip().lower()
            if isinstance(value, ArtifactPatternIR):
                flattened.setdefault(normalized_kind, []).append(value.pattern)
                continue
            flattened.setdefault(normalized_kind, []).extend(item.pattern for item in value)
        return flattened

    def _kind_patterns(
        self,
        flat_patterns: dict[str, list[str]],
        canonical_kind: str,
    ) -> list[str]:
        patterns: list[str] = []
        for alias in _SCENA_FILTER_KIND_ALIASES[canonical_kind]:
            patterns.extend(flat_patterns.get(alias, []))
        return patterns

    def _filter_candidates(
        self,
        *,
        kind: str,
        candidates: list[str],
        allow_flat: dict[str, list[str]],
        deny_flat: dict[str, list[str]],
    ) -> tuple[list[str], set[str]]:
        allow_patterns = self._kind_patterns(allow_flat, kind)
        deny_patterns = self._kind_patterns(deny_flat, kind)

        allowed: list[str] = []
        denied: set[str] = set()

        for candidate in sorted(candidates):
            explicit_allow_match = any(
                self._artifact_pattern_matches(pattern, candidate)
                for pattern in allow_patterns
            )
            allow_match = (not allow_patterns) or explicit_allow_match
            deny_match = any(
                self._artifact_pattern_matches(pattern, candidate)
                for pattern in deny_patterns
            )

            if explicit_allow_match and deny_match:
                raise ScenaArtifactFilterConflictError(
                    f"Scena artifact filter conflict for {kind[:-1]} '{candidate}': "
                    "candidate matches both allow and deny patterns"
                )

            if deny_match or not allow_match:
                denied.add(candidate)
                continue

            allowed.append(candidate)

        return allowed, denied

    def _required_dependencies_allowed(
        self,
        scena_ir: ScenaIR,
        *,
        denied_personas: set[str],
        denied_clusters: set[str],
        allowed_personas: set[str],
        allowed_clusters: set[str],
    ) -> None:
        for dep in scena_ir.uses:
            required = f"{dep.name}@{dep.version}"
            if dep.dependency_type == "persona":
                if required not in self.file_ir.personas:
                    # Scena dependencies may be supplied by registry overlays outside file scope.
                    continue
                if required in denied_personas or required not in allowed_personas:
                    raise ScenaArtifactDeniedError(
                        f"Scena requires denied persona '{required}'"
                    )
            elif dep.dependency_type == "cluster":
                if required not in self.file_ir.clusters:
                    # Scena dependencies may be supplied by registry overlays outside file scope.
                    continue
                if required in denied_clusters or required not in allowed_clusters:
                    raise ScenaArtifactDeniedError(
                        f"Scena requires denied cluster '{required}'"
                    )

    def _required_run_artifacts_allowed(
        self,
        scena_ir: ScenaIR,
        *,
        denied_choruses: set[str],
        denied_assemblies: set[str],
        allowed_choruses: set[str],
        allowed_assemblies: set[str],
    ) -> None:
        run_key = f"{scena_ir.run.name}@{scena_ir.run.version}"
        if run_key not in self.file_ir.choruses:
            raise ScenaArtifactMissingError(
                f"Scena run target chorus '{run_key}' is missing from artifact graph"
            )
        if run_key in denied_choruses or run_key not in allowed_choruses:
            raise ScenaArtifactDeniedError(
                f"Scena run target chorus '{run_key}' is denied by artifact filters"
            )

        run_chorus = self.file_ir.choruses[run_key]
        for ref in run_chorus.assemblies.values():
            assembly_key = f"{ref.name}@{ref.version}"
            if assembly_key not in self.file_ir.assemblies:
                raise ScenaArtifactMissingError(
                    f"Scena run target chorus '{run_key}' requires missing assembly '{assembly_key}'"
                )
            if assembly_key in denied_assemblies or assembly_key not in allowed_assemblies:
                raise ScenaArtifactDeniedError(
                    f"Scena run target chorus '{run_key}' requires denied assembly '{assembly_key}'"
                )

    def _apply_scena_artifact_filters(self, scena_ir: ScenaIR) -> ScenaArtifactGraphEffectiveIR:
        allow_flat = self._flatten_patterns(scena_ir.allow.patterns)
        deny_flat = self._flatten_patterns(scena_ir.deny.patterns)

        personas, denied_personas = self._filter_candidates(
            kind="personas",
            candidates=list(self.file_ir.personas.keys()),
            allow_flat=allow_flat,
            deny_flat=deny_flat,
        )
        clusters, denied_clusters = self._filter_candidates(
            kind="clusters",
            candidates=list(self.file_ir.clusters.keys()),
            allow_flat=allow_flat,
            deny_flat=deny_flat,
        )
        assemblies, denied_assemblies = self._filter_candidates(
            kind="assemblies",
            candidates=list(self.file_ir.assemblies.keys()),
            allow_flat=allow_flat,
            deny_flat=deny_flat,
        )
        choruses, denied_choruses = self._filter_candidates(
            kind="choruses",
            candidates=list(self.file_ir.choruses.keys()),
            allow_flat=allow_flat,
            deny_flat=deny_flat,
        )

        self._required_dependencies_allowed(
            scena_ir,
            denied_personas=denied_personas,
            denied_clusters=denied_clusters,
            allowed_personas=set(personas),
            allowed_clusters=set(clusters),
        )
        self._required_run_artifacts_allowed(
            scena_ir,
            denied_choruses=denied_choruses,
            denied_assemblies=denied_assemblies,
            allowed_choruses=set(choruses),
            allowed_assemblies=set(assemblies),
        )

        return ScenaArtifactGraphEffectiveIR(
            personas=personas,
            clusters=clusters,
            assemblies=assemblies,
            choruses=choruses,
        )

    def _merged_registry_entries(
        self,
        scena_ir: ScenaIR,
        registry: ScenaRegistry,
    ) -> dict[str, ScalarIR]:
        base_entries: dict[str, ScalarIR] = {}
        procedural_layers: dict[str, str] = {}
        candidate_entries: dict[str, list[dict[str, Any]]] = {}
        merged_entries_method = getattr(registry, "merged_registry_entries", None)
        if callable(merged_entries_method):
            candidate = merged_entries_method()
            if isinstance(candidate, dict):
                for key, value in candidate.items():
                    if not isinstance(key, str):
                        continue
                    if isinstance(value, RegistryEntry):
                        value = value.adapter_config.get("adapter")
                    if not isinstance(value, (StringIR, NumberIR, BooleanIR, NullIR)):
                        raise EffectiveIRBuilderError(
                            f"Registry overlay entry '{key}' is not scalar: {type(value).__name__}"
                        )
                    base_entries[key] = copy.deepcopy(value)
                    procedural_layers[key] = "workspace"
                    candidate_entries.setdefault(key, []).append(
                        {
                            "entry_name": key,
                            "layer": "workspace",
                            "source_type": "workspace",
                            "provenance_source": "workspace",
                            "security_trust_level": "authorized",
                            "compatibility_status": "compatible",
                        }
                    )

        for key in sorted(scena_ir.registry.entries):
            base_entries[key] = self._to_scalar(scena_ir.registry.entries[key])
            procedural_layers[key] = "scena"
            self.precedence_metadata[f"governor:{key}"] = {
                "layer": "scena",
                "source_type": "scena",
                "overlay_depth": 1,
                "override_flags": {"scena_overlay": True},
                "precedence_policy": "authoritative",
            }
            candidate_entries.setdefault(key, []).append(
                {
                    "entry_name": key,
                    "layer": "scena",
                    "source_type": "scena",
                    "provenance_source": "scena",
                    "security_trust_level": "authorized",
                    "compatibility_status": "compatible",
                }
            )
            # SF-10 (AD-REAL-CHO-02-IDENTITY-EXCEPTIONS-01 §6, RECLASSIFIED):
            # these version literals feed boundary diagnostics only — they are
            # diagnostic context, not canonical registry identity (Operational
            # Metadata).
            self._capture_boundary_diagnostics(
                boundary="effective_ir_scena_registry_merge",
                category="governor",
                entry_id=key,
                version="1.0.0",
                payload={"name": key, "version": "1.0.0"},
                governed=False,
            )

        # Authoritative precedence check: block on conflict
        engine = PrecedenceArbitrationEngine()
        for key, candidates in candidate_entries.items():
            signals: list[EvaluatorSignal] = []
            for entry in candidates:
                signals.append(
                    EvaluatorSignal(
                        evaluator_name="precedence",
                        diagnostics=(),
                        provider_id=entry.get("entry_name"),
                        persona_id="governor",
                        node_id="effective_ir_scena_registry_merge",
                        transformed_subject=entry,
                    )
                )
            metadata = EvaluatorMetadata(
                provenance_metadata={"source_type": "scena"},
                metadata_extensions={
                    "precedence_contract": self.precedence_metadata.get(
                        f"governor:{key}",
                        {
                            "layer": "scena",
                            "source_type": "scena",
                            "overlay_depth": 1,
                            "override_flags": {"scena_overlay": True},
                            "precedence_policy": "authoritative",
                        },
                    )
                },
            )
            context = EvaluatorContext(
                workspace_id=f"effective_ir:{key}",
                posture="authoritative",
                security_level="enforced",
            )
            result = engine.arbitrate(signals=signals, metadata=metadata, context=context)
            if result.terminal_state != PrecedenceResultState.DOMINANT:
                raise RuntimeError(
                    "Precedence conflict for governor:"
                    f"{key} in effective_ir_scena_registry_merge: {result.terminal_state}. "
                    f"Diagnostics: {result.diagnostic_details}"
                )
        return {
            key: base_entries[key]
            for key in sorted(base_entries)
        }

    def _capture_boundary_diagnostics(
        self,
        *,
        boundary: str,
        category: str,
        entry_id: str,
        version: str,
        payload: dict[str, Any],
        governed: bool = True,
    ) -> None:
        governance_metadata = None
        if governed:
            governance_metadata = self.governance_metadata.get(
                f"{category}:{entry_id}",
                project_governance_metadata(
                    {"governance": {}, "compatibility": {}},
                    GovernanceBridgeContext(
                        category=category,
                        entry_name=entry_id,
                        source_type="scena",
                        layer="scena_overlay",
                    ),
                ).canonical_payload(),
            )
        context = BoundaryContext(
            boundary=boundary,
            category=category,
            namespace="scena",
            entry_id=entry_id,
            version=version,
            source="effective_builder",
            metadata={
                "precedence_contract": self.precedence_metadata.get(
                    f"{category}:{entry_id}",
                    {
                        "layer": "scena",
                        "source_type": "scena",
                        "overlay_depth": 0,
                        "override_flags": {},
                        "precedence_policy": "authoritative",
                    },
                ),
                **({"governance_contract": governance_metadata} if governance_metadata is not None else {}),
            },
        )
        entry = attach_boundary_metadata(construct_registry_entry(payload, context), context)
        attach_shim_metadata(
            entry,
            default_shim_metadata(
                shim_source="effective_builder",
                lifecycle_stage="active",
                shim_reason="effective_ir_boundary_contract",
                shim_path="ir.effective_builder.EffectiveIRBuilder._capture_boundary_diagnostics",
                deprecation_level="info",
                override_flags={"effective_ir": True},
            ),
        )
        attach_shim_coupling_metadata(entry)
        federation_context = FederationContext(
            category=category,
            entry_name=entry_id,
            source_id=f"effective_ir:{category}:{entry_id}",
            source_type="shim" if ("shim" in entry_id.lower() or "legacy" in entry_id.lower()) else "scena",
            source_uri=f"effective_ir://{boundary}/{entry_id}",
            boundary=boundary,
            governance_schema_version=(
                RUNTIME_GOVERNANCE_SCHEMA_VERSION if governed else None
            ),
        )
        federation_metadata = project_federation_metadata(federation_context)
        self.federation_metadata[f"{category}:{entry_id}"] = federation_metadata
        attach_federation_metadata(entry, federation_metadata)
        if governed:
            # X.8.8.3: Authoritative governance validation (blocks on missing metadata)
            try:
                gov_diags = validate_governance_metadata_authoritative(entry, diagnostic_mode=False)
            except GovernanceMetadataError as exc:
                gov_diags = [
                    {
                        "code": exc.code,
                        "severity": "error",
                        "category": category,
                        "entry_name": entry_id,
                        "message": str(exc),
                        "details": exc.details,
                    }
                ]
            record_governance_diagnostics(self, gov_diags)
        diagnostics = validate_registry_entry(entry)
        record_boundary_diagnostics(self, diagnostics)
        shim_context = ShimLifecycleContext(
            category=category,
            entry_name=entry_id,
            boundary=boundary,
            source_type="shim" if ("shim" in entry_id.lower() or "legacy" in entry_id.lower()) else "scena",
            lifecycle_stage="active",
        )
        try:
            shim_diags = evaluate_shim_lifecycle_authoritative(entry, shim_context)
        except (RegistryShimForbiddenError, ShimLifecycleViolation) as exc:
            shim_diags = [getattr(exc, "diagnostic", {"code": "X8710", "severity": "error", "message": str(exc)})]
        shim_diags.extend(validate_shim_metadata(entry, shim_context))
        if (
            ("shim" in entry_id.lower() or "legacy" in entry_id.lower())
            and not any(str(diag.get("code")) == "X8709" for diag in shim_diags if isinstance(diag, dict))
        ):
            shim_diags.append(
                {
                    "code": "X8709",
                    "severity": "warning",
                    "category": category,
                    "entry_name": entry_id,
                    "message": "Shim-originated entry is missing canonical shim metadata",
                    "details": {},
                }
            )
        record_shim_diagnostics(self, shim_diags)
        federation_diags = validate_federation_metadata(entry, federation_context)
        record_federation_diagnostics(self, federation_diags)

    def _bridge_governance_metadata(
        self,
        *,
        category: str,
        entry_name: str,
        source_type: str,
        layer: str,
        governance_envelope: GovernanceEnvelopeIR,
    ) -> None:
        governance_map: dict[str, Any] = {
            "identity": copy.deepcopy(governance_envelope.identity),
            "governance": copy.deepcopy(governance_envelope.governance),
            "behavioral": copy.deepcopy(governance_envelope.behavioral),
            "lifecycle": copy.deepcopy(governance_envelope.lifecycle),
            "forensics": copy.deepcopy(governance_envelope.forensics),
            "ethics": copy.deepcopy(governance_envelope.ethics),
            "compatibility": copy.deepcopy(governance_envelope.compatibility),
            "metadata": copy.deepcopy(governance_envelope.metadata),
        }
        metadata = project_governance_metadata(
            governance_map,
            GovernanceBridgeContext(
                category=category,
                entry_name=entry_name,
                source_type=source_type,
                layer=layer,
                precedence_layer=self.precedence_metadata.get(f"{category}:{entry_name}", {}).get("layer"),
            ),
        )
        self.governance_metadata[f"{category}:{entry_name}"] = metadata.canonical_payload()
        # G3-C2 compatibility surface cleanup: retain canonical governance metadata
        # only; remove legacy envelope compatibility projections.
        target: dict[str, Any] = {"category": category, "entry_name": entry_name}
        attach_governance_metadata(target, metadata)
        gov_diags = validate_governance_metadata_authoritative(target, diagnostic_mode=False)
        record_governance_diagnostics(self, gov_diags)

    def build_scena_effective_ir(
        self,
        scena_ir: ScenaIR,
        registry: ScenaRegistry,
    ) -> ScenaEffectiveIR:
        self._resolve_scena_chorus(scena_ir, registry)
        run_key = f"{scena_ir.run.name}@{scena_ir.run.version}"
        run_chorus_ir = self.file_ir.choruses.get(run_key)
        if run_chorus_ir is not None:
            self._validate_chorus_semantics(run_chorus_ir)
        artifact_graph = self._apply_scena_artifact_filters(scena_ir)

        resources: dict[str, ResourceCategoryEffectiveIR] = {}
        for name in self._ordered_resource_category_keys(scena_ir.resources.categories):
            category = scena_ir.resources.categories[name]
            resources[name] = ResourceCategoryEffectiveIR(
                name=category.name,
                entries={
                    key: self._to_scalar(category.entries[key])
                    for key in sorted(category.entries)
                },
            )

        ingress_entries: dict[str, IngressEntryEffectiveIR] = {}
        for name in sorted(scena_ir.ingress.entries):
            entry = scena_ir.ingress.entries[name]
            ingress_entries[name] = IngressEntryEffectiveIR(
                name=entry.name,
                fields={
                    key: self._to_scalar(entry.fields[key])
                    for key in sorted(entry.fields)
                },
            )

        metadata_values = (
            copy.deepcopy(scena_ir.metadata.values)
            if isinstance(scena_ir.metadata, MetadataIR)
            else {}
        )
        inline_blocks = self._empty_governance_blocks()
        inline_blocks["identity"] = copy.deepcopy(scena_ir.identity)
        inline_blocks["governance"] = copy.deepcopy(scena_ir.governance)
        inline_blocks["compatibility"] = copy.deepcopy(scena_ir.compatibility)
        inline_blocks["behavioral"] = self._extract_behavioral_metadata(metadata_values)
        inline_blocks["lifecycle"] = self._extract_lifecycle_metadata(metadata_values)
        inline_blocks["forensics"] = self._extract_forensics_metadata(metadata_values)
        inline_blocks["ethics"] = self._extract_ethical_metadata(metadata_values)
        inline_blocks["metadata"] = self._extract_metadata_from_fields(metadata_values)
        profile_refs = self._explicit_profile_refs(scena_ir)
        governed = self._is_governed_entity(profile_refs=profile_refs, inline_blocks=inline_blocks)
        governance_envelope = self._resolve_governance_envelope(
            entity_kind="scena",
            entity_ref=f"{scena_ir.name}@{scena_ir.version}",
            profile_refs=profile_refs,
            inline_blocks=inline_blocks,
        )
        if governed:
            self._bridge_governance_metadata(
                category="governor",
                entry_name=f"{scena_ir.name}@{scena_ir.version}",
                source_type="scena",
                layer="scena_overlay",
                governance_envelope=governance_envelope,
            )
        stages = self._copy_scena_stages(
            scena_ir.stages,
            programme_scope=f"{scena_ir.name}@{scena_ir.version}",
        )

        return ScenaEffectiveIR(
            name=scena_ir.name,
            version=scena_ir.version,
            extends=scena_ir.extends,
            resources=ResourcesEffectiveIR(categories=resources),
            providers=ProviderConfigEffectiveIR(values=copy.deepcopy(scena_ir.providers.values)),
            memory=MemoryConfigEffectiveIR(values=copy.deepcopy(scena_ir.memory.values)),
            safety=SafetyEffectiveIR(values=copy.deepcopy(scena_ir.safety.values)),
            ingress=IngressEffectiveIR(entries=ingress_entries),
            allow=AllowEffectiveIR(patterns=self._copy_artifact_patterns(scena_ir.allow.patterns)),
            deny=DenyEffectiveIR(patterns=self._copy_artifact_patterns(scena_ir.deny.patterns)),
            registry=RegistryOverlayEffectiveIR(entries=self._merged_registry_entries(scena_ir, registry)),
            run=RunChorusEffectiveIR(
                name=scena_ir.run.name,
                version=scena_ir.run.version,
            ),
            stages=stages,
            entry_stage=scena_ir.entry_stage,
            uses=copy.deepcopy(scena_ir.uses),
            artifact_graph=artifact_graph,
            metadata=metadata_values,
            governance_envelope=governance_envelope,
            origins=copy.deepcopy(getattr(scena_ir, "origins", {})),
            merge_report=copy.deepcopy(getattr(scena_ir, "merge_report", {"parent_chain": [], "fragment_order": [], "override_map": {}})),
            conflicts=copy.deepcopy(getattr(scena_ir, "conflicts", [])),
            inheritance_traces=copy.deepcopy(getattr(scena_ir, "inheritance_traces", [])),
            stage_order=list(getattr(scena_ir, "stage_order", [])),
            concurrency_determinism=copy.deepcopy(getattr(scena_ir, "concurrency_determinism", ConcurrencyDeterminismIR())),
            replay_metadata=copy.deepcopy(getattr(scena_ir, "replay_metadata", {})),
        )

    @staticmethod
    def _member_resolution_logical_id(
        programme_scope: str,
        stage_identity: str,
        authored_symbol: str,
    ) -> str:
        """WS6-C (Strategy A, WS6C-DES-D03): deterministic logical member ID.

        ``member:`` + SHA-256 over the canonical-JSON (sorted keys, compact
        separators, non-ASCII preserved — the ``accepted_output_journal``
        digest convention) of exactly three derivation inputs: programme
        scope, stage identity and authored symbol. The derivation deliberately
        excludes member ordering, the selected registry object, persona
        version, provider identity, physical executor and network location.
        An alias rename, stage rename or programme-scope change establishes a
        NEW logical member identity by design; replay uses recorded identity,
        never recomputation as a correctness gate.
        """
        payload = {
            "authored_symbol": authored_symbol,
            "programme_scope": programme_scope,
            "stage_identity": stage_identity,
        }
        canonical = json.dumps(
            payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False
        )
        return "member:" + hashlib.sha256(canonical.encode("utf-8")).hexdigest()

    def _member_resolution_canonical_persona(self, inv: InvocationIR) -> dict[str, str]:
        """WS6-C: canonical persona identity for a carriage-attached persona row.

        Reads the validated ``__authored_persona__`` carriage map (name +
        version, verbatim from the unique matching authored ``PersonaIR``)
        rather than re-running the match, so the PPRST and the runtime
        dispatch share one resolution and zero/multiple-match loudness is
        already enforced by the carriage contract.
        """
        carriage = inv.arguments.get(AUTHORED_PERSONA_ARGUMENT_KEY)
        if not isinstance(carriage, MapIR):
            raise MemberRegistryError(
                f"Persona member row '{inv.target}' lacks validated persona "
                "carriage; the PPRST cannot establish canonical identity "
                "(fail-closed; no silent canonical fallback)"
            )
        name_entry = carriage.entries.get("name")
        version_entry = carriage.entries.get("version")
        if not isinstance(name_entry, StringIR) or not isinstance(version_entry, StringIR):
            raise MemberRegistryError(
                f"Persona member row '{inv.target}' has malformed persona "
                "carriage identity fields"
            )
        return {"name": name_entry.value, "version": version_entry.value}

    def _build_member_resolution_table(
        self,
        invocations: list[InvocationIR],
        stage_identity: str,
        programme_scope: str,
    ) -> dict[str, Any]:
        """WS6-C (PPRST, WS6C-DES-D02/D17): build the per-stage symbol table.

        The immutable Effective IR resolution contract. Symbols are keyed by
        the authoritative WS-3 member reference key: the authored alias for
        aliased rows (``identity_origin: 'authored_alias'``) or the existing
        runtime member key (``target`` when unique within the stage,
        ``target#index`` when the target repeats — the stage_executor
        participant-key rule, behaviour untouched) for legacy unaliased rows
        (``identity_origin: 'positional_legacy'``). Exactly one candidate
        (the authored exact reference) per symbol; no general CSP execution;
        no Registry modification; no silent canonical fallback. Fail-closed
        on duplicate stage-scoped reference keys, logical-ID collisions and
        unsupported non-empty predicates.
        """
        persona_rows = [inv for inv in invocations if inv.kind == "persona"]
        target_counts: dict[str, int] = {}
        for inv in persona_rows:
            target_counts[inv.target] = target_counts.get(inv.target, 0) + 1

        symbols: dict[str, dict[str, Any]] = {}
        logical_id_by_key: dict[str, str] = {}
        for index, inv in enumerate(persona_rows):
            canonical_persona = self._member_resolution_canonical_persona(inv)
            if inv.alias:
                reference_key = inv.alias
                identity_origin = "authored_alias"
            else:
                reference_key = (
                    inv.target
                    if target_counts[inv.target] == 1
                    else f"{inv.target}#{index}"
                )
                identity_origin = "positional_legacy"
            authored_symbol = reference_key
            canonical_ref = (
                f"{canonical_persona['name']}@{canonical_persona['version']}"
            )
            selected_registry_object_id = canonical_entry_identity(
                category="persona",
                name=canonical_persona["name"],
                version=canonical_persona["version"],
            )
            logical_member_id = self._member_resolution_logical_id(
                programme_scope, stage_identity, authored_symbol
            )
            predicates = copy.deepcopy(MEMBER_RESOLUTION_RESERVED_PREDICATES)
            if (
                predicates.get("expression") is not None
                or predicates.get("status") != "reserved"
            ):
                raise MemberRegistryError(
                    f"Unsupported member-resolution predicate specification "
                    f"on symbol '{reference_key}' in stage '{stage_identity}'; "
                    "predicate evaluation is out of WS6-C scope and a "
                    "non-empty predicate must fail explicitly, never be "
                    "silently ignored"
                )
            if reference_key in symbols:
                raise MemberRegistryError(
                    f"Duplicate member reference key '{reference_key}' in "
                    f"stage '{stage_identity}'; one stage-scoped reference "
                    "must resolve to exactly one member instance"
                )
            prior_key = logical_id_by_key.get(logical_member_id)
            if prior_key is not None and prior_key != reference_key:
                raise MemberRegistryError(
                    f"Logical member-ID collision in stage '{stage_identity}': "
                    f"symbols '{prior_key}' and '{reference_key}' derive the "
                    "same logical identity; distinct member instances must "
                    "not collapse into one identity"
                )
            logical_id_by_key[logical_member_id] = reference_key
            symbols[reference_key] = {
                "symbol": {
                    "name": authored_symbol,
                    "scope": stage_identity,
                    "kind": "member",
                },
                "resolution_contract": {
                    "resolver": copy.deepcopy(MEMBER_RESOLUTION_RESOLVER),
                    "target": copy.deepcopy(MEMBER_RESOLUTION_TARGET),
                    "query": {"canonical_ref": canonical_ref},
                    "predicates": predicates,
                    "cardinality": copy.deepcopy(MEMBER_RESOLUTION_CARDINALITY),
                    "selection": copy.deepcopy(MEMBER_RESOLUTION_SELECTION),
                },
                "candidates": [
                    {"registry_object_id": selected_registry_object_id}
                ],
                "binding": {
                    "logical_member_id": logical_member_id,
                    "selected_registry_object_id": selected_registry_object_id,
                    "execution_binding_id": None,
                },
                "identity_origin": identity_origin,
                "reference_key": reference_key,
                "source_order": inv.source_order,
                "canonical_persona": {
                    "name": canonical_persona["name"],
                    "version": canonical_persona["version"],
                },
                "stage_identity": stage_identity,
                "recovery": copy.deepcopy(MEMBER_RESOLUTION_RECOVERY),
            }

        return {
            "schema_version": MEMBER_RESOLUTION_TABLE_SCHEMA_VERSION,
            "symbols": symbols,
        }

    def _resolve_with_block_persona_rosters(
        self,
        stage: StageIR,
    ) -> list[WithBlockIR]:
        """WS-LE LE-M3 (COMMISSION §12): resolve ``with``-block persona rosters.

        Each stage ``with``-block's persona target is resolved against the
        programme's authored persona declarations — the SAME authoritative
        registry the accepted WS5-A persona-carriage contract resolves
        name-only persona rows against — and the deterministic roster is
        attached to ``WithBlockIR.persona_roster`` for carriage through scena
        materialisation to the runtime fan-out pre-pass. Deep-copied like
        every other StageIR payload so the resolution result can never alias
        the construction-time structures.

        Fail-closed rules (no silent result loss, no nondeterministic
        winners): an explicit target matching zero authored personas raises
        ``WithTargetError`` (classification ``with.target.unknown``); an
        explicit target matching multiple authored versions of the same name
        fails loudly listing the matches; an ``_all`` target expanding to an
        empty authored roster raises ``WithTargetError`` (classification
        ``with.target.empty``).
        """
        if not stage.with_blocks:
            return []
        resolved: list[WithBlockIR] = []
        for block in stage.with_blocks:
            roster = self._resolve_persona_roster(block, stage_name=stage.name)
            resolved.append(
                WithBlockIR(
                    target=block.target,
                    invocations=copy.deepcopy(block.invocations),
                    source_order=block.source_order,
                    persona_roster=roster,
                )
            )
        return resolved

    def _resolve_persona_roster(
        self,
        block: WithBlockIR,
        *,
        stage_name: str,
    ) -> list[dict[str, str]]:
        """Resolve one ``with``-block target to its deterministic persona roster."""
        if block.target == "_all":
            roster = [
                {"name": persona.name, "version": persona.version}
                for persona in sorted(
                    self.file_ir.personas.values(),
                    key=lambda persona: (persona.name, persona.version),
                )
            ]
            if not roster:
                raise WithTargetError(
                    f"with-block in stage '{stage_name}' targets '_all' but the "
                    "programme authors no persona declarations (classification "
                    "with.target.empty; fail-closed, no silent fan-out)"
                )
            return roster

        matches = [
            persona
            for persona in self.file_ir.personas.values()
            if persona.name == block.target
        ]
        if not matches:
            raise WithTargetError(
                f"with-block in stage '{stage_name}' targets persona "
                f"'{block.target}' which does not match any authored persona "
                "declaration (classification with.target.unknown; fail-closed, "
                "no silent fan-out)"
            )
        if len(matches) > 1:
            versions = ", ".join(
                sorted(f"{persona.name}@{persona.version}" for persona in matches)
            )
            raise WithTargetError(
                f"with-block in stage '{stage_name}' targets persona "
                f"'{block.target}' which matches multiple authored persona "
                f"declarations ({versions}); with-block targets must resolve "
                "to exactly one persona (fail-closed)"
            )
        persona = matches[0]
        return [{"name": persona.name, "version": persona.version}]

    def _copy_scena_stages(
        self,
        stages: dict[str, StageIR],
        programme_scope: str = "",
    ) -> dict[str, StageIR]:
        ordered_stage_items = sorted(
            stages.items(),
            key=lambda item: (item[1].source_order, item[1].name),
        )

        copied: dict[str, StageIR] = {}
        for stage_id, stage in ordered_stage_items:
            # WS6-C (M3, alias carriage): aliased persona member rows carry
            # their deterministic logical member ID into runtime via the
            # authored-persona carriage. Parallel-action rows never carry a
            # member ID — they are not PPRST members (M2 Authority
            # determination) — so their call site passes no member ID.
            logical_member_ids = {
                inv.alias: self._member_resolution_logical_id(
                    programme_scope, stage.name, inv.alias
                )
                for inv in stage.invocations
                if inv.kind == "persona" and inv.alias
            }
            invocations = sorted(
                [
                    InvocationIR(
                        kind=inv.kind,
                        target=inv.target,
                        dsl_name=inv.dsl_name,
                        alias=inv.alias,
                        arguments=(
                            self._ws5a_persona_carriage_arguments(
                                inv, logical_member_ids.get(inv.alias)
                            )
                            if inv.kind == "persona"
                            else self._ws6a_cluster_carriage_arguments(inv)
                            if inv.kind == "cluster"
                            else {
                                key: copy.deepcopy(inv.arguments[key])
                                for key in sorted(inv.arguments)
                            }
                        ),
                        source_order=inv.source_order,
                    )
                    for inv in stage.invocations
                ],
                key=lambda item: (item.source_order, item.kind, item.target),
            )

            transitions = sorted(
                [
                    TransitionIR(
                        kind=transition.kind,
                        target_stage=transition.target_stage,
                        predicate=transition.predicate,
                        source_order=transition.source_order,
                        origin=getattr(transition, "origin", None),
                    )
                    for transition in stage.transitions
                ],
                key=lambda item: (item.source_order, item.target_stage),
            )

            governance = None
            if stage.governance is not None:
                governance = StageGovernanceIR(
                    metadata={
                        key: copy.deepcopy(stage.governance.metadata[key])
                        for key in sorted(stage.governance.metadata)
                    }
                )

            # WS5-B (certified-surface disposition §3.2, surface 1):
            # persona-kind parallel_actions rows now receive the same
            # authored persona carriage as stage invocation rows, so Level-I
            # parallel persona participants reach the runtime dispatch
            # boundary with their authored identity and cognition carriage
            # intact. The PA-21 deliberate exclusion is lifted for persona
            # rows only; unsupported parallel kinds remain carriage-free and
            # continue to fail loudly at the runtime boundary. Carriage
            # loudness is unchanged: zero/multiple authored-persona matches
            # and reserved-key collisions raise PersonaCarriageError at
            # lowering, exactly as for stage invocation rows.
            parallel_actions = sorted(
                [
                    InvocationIR(
                        kind=inv.kind,
                        target=inv.target,
                        dsl_name=inv.dsl_name,
                        alias=inv.alias,
                        arguments=(
                            self._ws5a_persona_carriage_arguments(inv)
                            if inv.kind == "persona"
                            else {
                                key: copy.deepcopy(inv.arguments[key])
                                for key in sorted(inv.arguments)
                            }
                        ),
                        source_order=inv.source_order,
                        seq=inv.seq,
                        logical_tick=inv.logical_tick,
                    )
                    for inv in stage.parallel_actions
                ],
                key=lambda item: (item.source_order, item.kind, item.target),
            )

            # WS6-C (PPRST, WS6C-DES-D02/D17): the per-stage member resolution
            # symbol table is constructed from the carriage-attached persona
            # member rows and attached to the copied stage. Immutable for the
            # execution duration; deep-copied defensively so the table can
            # never alias the construction-time structures.
            member_resolution_table = self._build_member_resolution_table(
                invocations,
                stage_identity=stage.name,
                programme_scope=programme_scope,
            )

            # WS6-C (M3 cross-check, fail-closed): every aliased persona
            # member row's carriage logical member ID must match the PPRST
            # binding exactly. The carriage is the runtime's only identity
            # channel (the ExecutablePlan carries no StageIR), so a mismatch
            # here would silently decouple runtime attribution from the
            # resolution contract — never resolve, fail loudly instead.
            for inv in invocations:
                if inv.kind != "persona" or not inv.alias:
                    continue
                symbol = member_resolution_table["symbols"].get(inv.alias)
                if symbol is None:
                    raise MemberRegistryError(
                        f"Aliased persona member row '{inv.alias}' in stage "
                        f"'{stage.name}' has no PPRST symbol; the resolution "
                        "table must cover every aliased executable member "
                        "(fail-closed)"
                    )
                carriage = inv.arguments.get(AUTHORED_PERSONA_ARGUMENT_KEY)
                if not isinstance(carriage, MapIR):
                    raise MemberRegistryError(
                        f"Aliased persona member row '{inv.alias}' in stage "
                        f"'{stage.name}' lacks validated persona carriage; "
                        "logical member identity cannot be carried to "
                        "runtime (fail-closed)"
                    )
                member_id_entry = carriage.entries.get(
                    AUTHORED_PERSONA_MEMBER_ID_CARRIAGE_KEY
                )
                if not isinstance(member_id_entry, StringIR) or (
                    member_id_entry.value != symbol["binding"]["logical_member_id"]
                ):
                    raise MemberRegistryError(
                        f"Aliased persona member row '{inv.alias}' in stage "
                        f"'{stage.name}' carries a logical member ID that "
                        "does not match its PPRST binding; runtime identity "
                        "and resolution identity must agree (fail-closed)"
                    )

            copied[stage_id] = StageIR(
                id=stage.id,
                name=stage.name,
                invocations=invocations,
                transitions=transitions,
                governance=governance,
                source_order=stage.source_order,
                origin=getattr(stage, "origin", None),
                implicit_next=stage.implicit_next,
                original_transitions_count=stage.original_transitions_count,
                implicit_when_true=stage.implicit_when_true,
                implicit_error_fallback=stage.implicit_error_fallback,
                implicit_self_loop=stage.implicit_self_loop,
                parallel_mode=stage.parallel_mode,
                parallel_actions=parallel_actions,
                wait_for=list(stage.wait_for),
                aggregate_mode=stage.aggregate_mode,
                # WS-LE LE-M3 (COMMISSION §12): with-block persona rosters are
                # resolved against the authored persona declarations at
                # lowering and deep-copied with the rest of the stage payload
                # so runtime fan-out is deterministic and fail-closed.
                with_blocks=self._resolve_with_block_persona_rosters(stage),
                timeout_ms=stage.timeout_ms,
                timeout_mode=stage.timeout_mode,
                seq=stage.seq,
                canonical_order=stage.canonical_order,
                logical_tick=stage.logical_tick,
                parallel_strategy=stage.parallel_strategy,
                deterministic=stage.deterministic,
                barrier_stages=list(stage.barrier_stages),
                dependency_edges=copy.deepcopy(stage.dependency_edges),
                replay_metadata=copy.deepcopy(stage.replay_metadata),
                stage_type=stage.stage_type,
                member_resolution_table=copy.deepcopy(member_resolution_table),
                # WS6-D D2-L3 (COMMISSION-02 §8): immutable lexical binding
                # carriage. Deep-copied like every other StageIR payload; the
                # (source_order, name) ordering established at lowering is
                # preserved so binding evaluation is deterministic.
                binding_decls=copy.deepcopy(getattr(stage, "binding_decls", None) or []),
                # WS6-D D2-L4 (COMMISSION-02 §§9-11): conditional execution
                # carriage. Deep-copied like every other StageIR payload;
                # statement order (source_order) established at lowering is
                # preserved so branch evaluation and branch-row emission are
                # deterministic.
                if_statements=copy.deepcopy(getattr(stage, "if_statements", None) or []),
                # WS-LE LE-M3 (COMMISSION §11): bounded ``for each`` iteration
                # carriage. Deep-copied like every other StageIR payload;
                # statement order (source_order) established at lowering is
                # preserved so per-iteration binding and row emission are
                # deterministic.
                foreach_blocks=copy.deepcopy(
                    getattr(stage, "foreach_blocks", None) or []
                ),
            )

        return copied

    def _ws5a_persona_carriage_arguments(
        self,
        inv: InvocationIR,
        logical_member_id: str | None = None,
    ) -> dict[str, ValueIR]:
        """WS5-A: copy invocation arguments, attaching authored persona carriage.

        Certified-surface provision (disposition §3.3, ``effective_builder.py``
        authored persona carriage): persona-kind stage invocation rows carry
        their authored persona identity (name + version, verbatim from the
        unique matching authored ``PersonaIR``) into the effective IR as a
        reserved ``__authored_persona__`` map entry. Stage invocation rows
        are name-only; exactly one authored persona must match. Zero or
        multiple matches, and reserved-key collisions, fail loudly at lowering.

        Phase P2 (WS5-A2/PA-03, supplementary commission §5): the carriage map
        additionally carries the authored ``PersonaIR.cognition`` and
        ``PersonaIR.config`` maps verbatim (deep-copied ``ValueIR`` trees), so
        authored cognition configuration — including the accepted
        ``io_schema`` response-schema channel — reaches the runtime dispatch
        boundary instead of being dropped at lowering. The runtime bridge
        consumes only accepted top-level keys (provider/model/temperature are
        not authorable), so carriage is behaviour-neutral for execution.

        WS5-B (certified-surface disposition §3.2, surface 1): persona-kind
        ``stage.parallel_actions`` rows receive the identical carriage so
        Level-I parallel persona participants execute through the accepted
        WS5-A persona pathway with authored identity and cognition intact.
        Non-persona parallel rows remain carriage-free and unsupported
        parallel kinds must continue to fail explicitly at the runtime
        boundary (PA-21 loudness retained for non-persona kinds).
        """
        arguments: dict[str, ValueIR] = {
            key: copy.deepcopy(inv.arguments[key])
            for key in sorted(inv.arguments)
        }
        if inv.kind != "persona":
            return arguments

        if AUTHORED_PERSONA_ARGUMENT_KEY in arguments:
            raise PersonaCarriageError(
                f"Reserved persona carriage key '{AUTHORED_PERSONA_ARGUMENT_KEY}' "
                f"collides with an authored argument on persona invocation "
                f"target '{inv.target}'"
            )

        matches = [
            persona
            for persona in self.file_ir.personas.values()
            if persona.name == inv.target
        ]
        if not matches:
            raise PersonaCarriageError(
                f"Persona invocation target '{inv.target}' does not match any "
                f"authored persona declaration"
            )
        if len(matches) > 1:
            versions = ", ".join(
                sorted(f"{persona.name}@{persona.version}" for persona in matches)
            )
            raise PersonaCarriageError(
                f"Persona invocation target '{inv.target}' matches multiple "
                f"authored persona declarations ({versions}); stage invocation "
                f"rows are name-only and must resolve to exactly one persona"
            )

        persona = matches[0]
        carriage_entries = {
            "name": StringIR(value=persona.name),
            "version": StringIR(value=persona.version),
            "cognition": MapIR(
                entries=copy.deepcopy(persona.cognition),
                provenance="derived",
            ),
            "config": MapIR(
                entries=copy.deepcopy(persona.config),
                provenance="derived",
            ),
        }
        # WS6-C (D05 step 3): an authored stage-member alias rides the
        # existing reserved carriage map under ``authored_alias`` — additive
        # attribution carriage, zero new carriage structure. Parallel-action
        # persona rows (WS5-B) receive the same attribution when aliased;
        # they are not collective members and carry no PPRST symbol.
        if inv.alias:
            carriage_entries[AUTHORED_PERSONA_ALIAS_CARRIAGE_KEY] = StringIR(
                value=inv.alias
            )
            # WS6-C (D05 step 4, M3): aliased stage-member rows additionally
            # carry their stable logical member ID under the additive carriage
            # key, so the runtime attributes outputs/provenance to exactly the
            # identity the PPRST binding established. The ID is injected only
            # when the caller supplies one: stage invocation rows do (derived
            # from the same programme scope / stage identity the PPRST uses);
            # parallel-action rows never do — they are not collective PPRST
            # members and carry no member ID (M2 Authority determination).
            if logical_member_id is not None:
                carriage_entries[AUTHORED_PERSONA_MEMBER_ID_CARRIAGE_KEY] = StringIR(
                    value=logical_member_id
                )
        arguments[AUTHORED_PERSONA_ARGUMENT_KEY] = MapIR(
            entries=carriage_entries,
            provenance="derived",
        )
        return {key: arguments[key] for key in sorted(arguments)}

    def _ws6a_cluster_carriage_arguments(self, inv: InvocationIR) -> dict[str, ValueIR]:
        """WS6-A: copy invocation arguments, attaching authored cluster carriage.

        Certified-surface provision (WS6-A commission §5.1, cluster lowering
        integration; Option B): cluster-kind stage invocation rows carry their
        authored cluster identity (name + version, verbatim from the unique
        matching authored ``ClusterIR``) into the effective IR as the reserved
        ``__authored_cluster__`` map entry. Stage invocation rows are
        name-only; exactly one authored cluster must match. Zero or multiple
        matches, and reserved-key collisions, fail loudly at lowering
        (``ClusterCarriageError``), mirroring the accepted WS5-A persona
        carriage contract.

        The carriage map additionally carries the authored ``ClusterIR
        ``ClusterIR.cognition`` and ``ClusterIR.config`` maps verbatim (deep-copied
        ``ValueIR`` trees), so authored cluster configuration reaches the
        runtime dispatch boundary. The runtime bridge consumes only accepted
        top-level keys, so carriage is behaviour-neutral for non-cluster
        rows, which retain the prior plain-deepcopy handling unchanged.
        """
        arguments: dict[str, ValueIR] = {
            key: copy.deepcopy(inv.arguments[key])
            for key in sorted(inv.arguments)
        }
        if inv.kind != "cluster":
            return arguments

        if AUTHORED_CLUSTER_ARGUMENT_KEY in arguments:
            raise ClusterCarriageError(
                f"Reserved cluster carriage key '{AUTHORED_CLUSTER_ARGUMENT_KEY}' "
                f"collides with an authored argument on cluster invocation "
                f"target '{inv.target}'"
            )

        matches = [
            cluster
            for cluster in self.file_ir.clusters.values()
            if cluster.name == inv.target
        ]
        if not matches:
            raise ClusterCarriageError(
                f"Cluster invocation target '{inv.target}' does not match any "
                f"authored cluster declaration"
            )
        if len(matches) > 1:
            versions = ", ".join(
                sorted(f"{cluster.name}@{cluster.version}" for cluster in matches)
            )
            raise ClusterCarriageError(
                f"Cluster invocation target '{inv.target}' matches multiple "
                f"authored cluster declarations ({versions}); stage invocation "
                f"rows are name-only and must resolve to exactly one cluster"
            )

        cluster = matches[0]
        arguments[AUTHORED_CLUSTER_ARGUMENT_KEY] = MapIR(
            entries={
                "name": StringIR(value=cluster.name),
                "version": StringIR(value=cluster.version),
                "cognition": MapIR(
                    entries=copy.deepcopy(cluster.cognition),
                    provenance="derived",
                ),
                "config": MapIR(
                    entries=copy.deepcopy(cluster.config),
                    provenance="derived",
                ),
            },
            provenance="derived",
        )
        return {key: arguments[key] for key in sorted(arguments)}


__all__ = [
    "AmbiguousOverrideTargetError",
    "AliasResolutionError",
    "ChorusEffectiveIR",
    "ClusterCarriageError",
    "EffectiveIRBuilder",
    "EffectiveIRBuilderError",
    "EffectiveIRError",
    "GovernanceValidationError",
    "InvalidOverrideFieldTypeError",
    "InvalidReferencePathError",
    "MetadataPropagationError",
    "OverrideResolutionError",
    "PersonaCarriageError",
    "ReferenceResolutionError",
    "ReferenceToNonValueError",
    "ResolutionContext",
    "ScenaArtifactDeniedError",
    "ScenaArtifactFilterConflictError",
    "ScenaArtifactMissingError",
    "ScenaEffectiveIR",
    "UnknownAliasReferenceError",
    "UnknownReferenceResolutionError",
    "UnknownNameVersionRefError",
    "UnknownOverrideTargetError",
    "WithTargetError",
    "AUTHORED_CLUSTER_ARGUMENT_KEY",
]
