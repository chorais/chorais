"""Batch I — Phase I.1: Runtime Hydration Layer.

Transforms ``ScenaEffectiveIR → RuntimeScena``.

This is the first batch where scenas become executable. The hydration layer
resolves the fully merged, inheritance-aware EffectiveIR into concrete runtime
structures (provider instances, persona context, safety guards, resource
handles, and a runtime transition graph) while preserving provenance and
determinism from the H-series.

Design reference: ``HITL-3-BATCH-I-I.1-RUNTIME-HYDRATION.md``.

Batch K — Phase K.4 addition: the unified persona grammar's resolved
surfaces (``PersonaIR`` / ``PersonaEffectiveIR`` envelope) hydrate into
``RuntimePersona``. Hydration is deterministic and read-only: the same
PersonaIR always yields an equal RuntimePersona, and input IR structures
are never mutated. Provenance (Addendum 6) is honoured: authored metadata
hydrates, safe derived metadata hydrates, and — since K.5/K.6 provenance
tagging — INJECTED metadata is stripped at this persona exit (K.5-Q3).
Tags themselves are in-memory only and never reach canonical serialization
(K.5-Q2).

Constraints honoured here:
- H-series semantics are not modified.
- No concurrency is introduced (reserved for Batch J).
- No persona grammar changes (the Batch K grammar gate stays closed).
- Assembly inheritance is NOT resolved (deferred to Batch J/K); assemblies are
  hydrated as-is.
- ``origins`` is used for provenance (MetadataEnvelope is deferred).
- PersonaIR / EffectiveIR inputs are read-only: hydration never mutates them.

Batch M — M.1 (provider-surface row-12, ruling R-C Hybrid): scena provider
hydration accepts both the canonical map form
(``alias: { provider: "backend", ... }``) and the legacy string form
(``alias: "backend"``) as an explicit, documented compatibility pathway at
the hydration boundary. Authored chord sources require the map form at scena
scope (``ScenaProviderEntry ::= ReferencePart ":" Map``). Both forms
canonicalise to the single internal form ``provider_config[alias] =
backend_name``; residual map keys are preserved as the instance's runtime
``config``.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from types import MappingProxyType
from typing import Any, Mapping

from chord.ir.types import (
    BooleanIR,
    HeredocIR,
    InterpolatedStringIR,
    ListIR,
    MapIR,
    NullIR,
    NumberIR,
    PersonaEffectiveIR,
    PersonaIR,
    ReferenceIR,
    ScenaEffectiveIR,
    StringIR,
    ValueIR,
    strip_injected_values,
)
from chorais.execution.hub import RuntimeRegistryHub
from chorais.runtime.errors import TypedRuntimeError
from chorais.runtime.uses_resolution import (
    UsesResolutionError,
    resolve_uses_dependency,
)

__all__ = [
    "HydrationLogEntry",
    "RuntimeProviderInstance",
    "RuntimePersona",
    "RuntimePersonaContext",
    "RuntimeSafetyGuard",
    "RuntimeResourceHandle",
    "RuntimeTransition",
    "RuntimeStage",
    "RuntimeScena",
    "RuntimeHydrationError",
    "ProviderHydrationError",
    "PersonaHydrationError",
    "SafetyHydrationError",
    "ResourceHydrationError",
    "TransitionHydrationError",
    "RuntimeHydrationLayer",
    "value_to_python",
    "canonical_entity_key",
    "validate_runtime_scena",
]


# ---------------------------------------------------------------------------
# ValueIR → python conversion
# ---------------------------------------------------------------------------
def _render_filter_argument(argument: Any) -> str:
    """Render one authored filter argument in its canonical surface form.

    WS3-C: strings render via ``repr`` (re-parseable by the accepted
    filter-argument grammar), numbers via ``repr``, booleans as
    ``true``/``false`` and absence as ``null`` — the same literal
    vocabulary the builder's filter-argument parser accepts.
    """
    if isinstance(argument, NullIR):
        return "null"
    value = getattr(argument, "value", argument)
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, str):
        return repr(value)
    return repr(value)


def _render_filter_call(filter_call: Any) -> str:
    """Render one ``FilterCallIR`` in authored ``name(args)`` pipe form."""
    name = getattr(filter_call, "name", "")
    arguments = getattr(filter_call, "args", None) or []
    if not arguments:
        return str(name)
    rendered_args = ",".join(
        _render_filter_argument(argument) for argument in arguments
    )
    return f"{name}({rendered_args})"


def _render_interpolation_part(part: Any) -> str:
    """Render one InterpolatedStringIR part to its authored surface form.

    Byte-for-byte mirror of ``chorais/scena/ast.py``'s renderer (WS3-A
    AD-2): both silent-serialisation surfaces must produce identical
    authored marker text. Literal string parts pass through; interpolation
    parts render the dotted reference path inside the authored ``${...}``
    marker (a ``:format`` suffix is appended when authored, and authored
    filter calls render in pipe form — WS3-C). Deterministic and
    JSON-safe.
    """
    if isinstance(part, str):
        return part
    reference = getattr(part, "reference", None)
    path = getattr(reference, "path", None) or []
    rendered = "${" + ".".join(str(segment) for segment in path)
    part_format = getattr(part, "format", None)
    if part_format:
        rendered += f":{part_format}"
    for filter_call in getattr(part, "filters", None) or []:
        rendered += " | " + _render_filter_call(filter_call)
    return rendered + "}"


def value_to_python(value: ValueIR) -> Any:
    """Convert a chord ``ValueIR`` into a plain python value.

    Deterministic and side-effect free. ``ReferenceIR`` and interpolation
    parts render as their authored ``${...}`` marker form (WS3-A AD-2):
    an authored reference is carried as a recognisable reference requiring
    resolution, never as a bare dotted path that silently masquerades as a
    literal value. No runtime resolution is attempted at hydration time.
    """
    if isinstance(value, StringIR):
        return value.value
    if isinstance(value, NumberIR):
        return value.value
    if isinstance(value, BooleanIR):
        return value.value
    if isinstance(value, NullIR):
        return None
    if isinstance(value, ListIR):
        return [value_to_python(item) for item in value.items]
    if isinstance(value, MapIR):
        return {key: value_to_python(item) for key, item in value.entries.items()}
    if isinstance(value, ReferenceIR):
        path = getattr(value, "path", None) or []
        return "${" + ".".join(str(segment) for segment in path) + "}"
    if isinstance(value, InterpolatedStringIR):
        return "".join(_render_interpolation_part(part) for part in value.parts)
    if isinstance(value, HeredocIR):
        return value.content
    return str(value)


def canonical_entity_key(name: str, version: str = "") -> str:
    """Build the canonical ``name@version`` key for a named entity.

    Used to key references (persona, assembly, chorus, etc.) to the correct
    version without rejigging the entity's ``name``/``version`` fields. If
    ``name`` already carries a version suffix it is returned unchanged to
    avoid double-versioning (``name@version@version``).

    Note: providers are currently keyed by a single name string (no version);
    if providers gain versioning in the future, this helper is the seam to
    extend (see Batch I session log, provider-versioning concern).
    """

    if not name:
        return ""
    if "@" in name:
        return name
    return f"{name}@{version}" if version else name


def _invocation_to_dict(invocation: Any) -> dict[str, Any]:
    """Render an ``InvocationIR`` as a JSON-safe dict."""
    return {
        "kind": invocation.kind,
        "target": invocation.target,
        "arguments": {
            key: value_to_python(item) for key, item in invocation.arguments.items()
        },
        "source_order": invocation.source_order,
    }


# ---------------------------------------------------------------------------
# Hydration log entry
# ---------------------------------------------------------------------------
@dataclass(frozen=True, slots=True)
class HydrationLogEntry:
    """A single deterministic hydration log entry."""

    timestamp: str
    step: str  # "provider" | "persona" | "safety" | "resource" | "transition"
    resolved_object: str
    provenance: str
    ordering_index: int

    def to_canonical_dict(self) -> dict[str, Any]:
        return {
            "timestamp": self.timestamp,
            "step": self.step,
            "resolved_object": self.resolved_object,
            "provenance": self.provenance,
            "ordering_index": self.ordering_index,
        }


# ---------------------------------------------------------------------------
# Runtime hydration structures
# ---------------------------------------------------------------------------
@dataclass(frozen=True, slots=True)
class RuntimeProviderInstance:
    """A hydrated runtime provider instance (not an IR descriptor)."""

    alias: str
    provider_name: str
    config: Mapping[str, Any]
    ordering_index: int
    adapter: Any = None  # concrete runtime provider adapter (not serialized)

    def to_canonical_dict(self) -> dict[str, Any]:
        return {
            "alias": self.alias,
            "provider_name": self.provider_name,
            "config": dict(self.config),
            "ordering_index": self.ordering_index,
        }


def provider_declarations_from_runtime_scena(runtime_scena: Any) -> dict[str, dict[str, Any]]:
    """FC-003B G-2: canonical provider declarations from a hydrated RuntimeScena.

    Bridges the hydration pipeline and the execution pipeline: hydrated
    ``RuntimeProviderInstance`` values (alias → backend name + authored config)
    are converted into the canonical alias → ``{"provider", "config"}``
    declaration form consumed by ``ProviderContext.provider_declarations``.
    Deterministic: aliases are emitted in sorted order.
    """
    declarations: dict[str, dict[str, Any]] = {}
    providers = getattr(runtime_scena, "providers", None) or {}
    for alias in sorted(providers):
        instance = providers[alias]
        provider_name = getattr(instance, "provider_name", None)
        if not isinstance(provider_name, str) or not provider_name:
            continue
        config = getattr(instance, "config", None)
        declarations[str(alias)] = {
            "provider": provider_name,
            "config": dict(config) if isinstance(config, Mapping) else {},
        }
    return declarations


@dataclass(frozen=True, slots=True)
class RuntimePersona:
    """A fully hydrated runtime persona (Batch K — Phase K.4).

    Hydrated deterministically from the unified persona grammar's resolved
    surfaces (``PersonaIR`` or the ``PersonaEffectiveIR`` envelope). Surfaces
    keep stored dict order — deterministic from lowering — while canonical
    serialization sorts independently. ``overrides["_conflicts"]`` is never
    hydrated (internal-only namespace, Addendum 7 §3). There is deliberately
    no ``uses`` surface: uses merges resolve into cognition/config at
    lowering (resolved form, Addendum 7 §4).
    """

    name: str
    version: str
    cognition: Mapping[str, Any]
    config: Mapping[str, Any]
    identity: Mapping[str, Any]
    governance: Mapping[str, Any]
    compatibility: Mapping[str, Any]
    profile: str | None
    overrides: Mapping[str, Any]
    imports: Mapping[str, Any]
    inheritance: Mapping[str, Any]
    visibility: Mapping[str, Any]
    capabilities: Mapping[str, Any]
    ordering_index: int = 0

    # Surfaces normalised read-only in __post_init__ (plain tuples are not
    # dataclass fields, so they do not affect equality or canonical output).
    _SURFACES = (
        "cognition",
        "config",
        "identity",
        "governance",
        "compatibility",
        "overrides",
        "imports",
        "inheritance",
        "visibility",
        "capabilities",
    )

    def __post_init__(self) -> None:
        # Wrap every surface read-only. frozen+slots dataclasses require
        # object.__setattr__ for post-init normalisation.
        for surface_name in self._SURFACES:
            object.__setattr__(
                self,
                surface_name,
                MappingProxyType(dict(getattr(self, surface_name))),
            )

    @property
    def persona_id(self) -> str:
        """Canonical ``name@version`` persona id (derived, never stored)."""
        return canonical_entity_key(self.name, self.version)

    @property
    def configuration(self) -> dict[str, Any]:
        """Deterministic merged configuration view for the runtime persona.

        Collision-free by construction: ``config`` never carries extracted
        identity/governance/compatibility keys (K.1 config-only extraction,
        Addendum 7 §1). ``profile`` joins as a scalar under config-wins
        precedence (P-1): the dedicated field fills only when config lacks
        the key.
        """
        merged = dict(self.config)
        merged.update(self.identity)
        merged.update(self.governance)
        merged.update(self.compatibility)
        if self.profile is not None:
            merged.setdefault("profile", self.profile)
        return merged

    def to_canonical_dict(self) -> dict[str, Any]:
        return {
            "name": self.name,
            "version": self.version,
            "cognition": dict(sorted(self.cognition.items())),
            "config": dict(sorted(self.config.items())),
            "identity": dict(sorted(self.identity.items())),
            "governance": dict(sorted(self.governance.items())),
            "compatibility": dict(sorted(self.compatibility.items())),
            "profile": self.profile,
            "overrides": dict(sorted(self.overrides.items())),
            "imports": dict(sorted(self.imports.items())),
            "inheritance": dict(sorted(self.inheritance.items())),
            "visibility": dict(sorted(self.visibility.items())),
            "capabilities": dict(sorted(self.capabilities.items())),
            "ordering_index": self.ordering_index,
        }

    def to_canonical_json(self) -> str:
        return json.dumps(self.to_canonical_dict(), sort_keys=True, indent=2)


@dataclass(frozen=True, slots=True)
class RuntimePersonaContext:
    """A hydrated runtime persona context."""

    name: str
    payload: Mapping[str, Any]
    inheritance_chain: tuple[str, ...]
    ordering_index: int
    # K.4: fully resolved runtime persona, embedded only when scena hydration
    # is given the persona's PersonaEffectiveIR. None preserves the Batch I
    # payload-only hydration and the original canonical-dict shape exactly
    # (zero envelope-hash churn for legacy flows).
    runtime_persona: RuntimePersona | None = None
    # WS6-D D2-L2 (COMMISSION-02 §7): resolution evidence for predicate-
    # filtered/policy-carried uses entries (UsesResolutionRecord). None for
    # classic entries, keeping the canonical shape byte-identical for every
    # pre-D2 flow. Serialized only when present so journalled evidence
    # supports replay without Registry rediscovery (L2-AC08).
    resolution_evidence: Any = None

    def to_canonical_dict(self) -> dict[str, Any]:
        canonical = {
            "name": self.name,
            "inheritance_chain": list(self.inheritance_chain),
            "ordering_index": self.ordering_index,
        }
        if self.runtime_persona is not None:
            canonical["runtime_persona"] = self.runtime_persona.to_canonical_dict()
        if self.resolution_evidence is not None:
            evidence = self.resolution_evidence
            canonical["resolution_evidence"] = (
                evidence.to_canonical_dict()
                if hasattr(evidence, "to_canonical_dict")
                else evidence
            )
        return canonical


@dataclass(frozen=True, slots=True)
class RuntimeSafetyGuard:
    """A hydrated runtime safety guard."""

    name: str
    pipeline_name: str
    posture: str
    ordering_index: int
    config: Mapping[str, Any] = field(default_factory=dict)
    adapter: Any = None  # concrete runtime safety adapter (not serialized)

    def to_canonical_dict(self) -> dict[str, Any]:
        return {
            "name": self.name,
            "pipeline_name": self.pipeline_name,
            "posture": self.posture,
            "ordering_index": self.ordering_index,
            "config": dict(self.config),
        }


@dataclass(frozen=True, slots=True)
class RuntimeResourceHandle:
    """A hydrated runtime resource handle (vector DB, file store, etc.)."""

    name: str
    category: str
    descriptor: Mapping[str, Any]
    ordering_index: int

    def to_canonical_dict(self) -> dict[str, Any]:
        return {
            "name": self.name,
            "category": self.category,
            "descriptor": dict(self.descriptor),
            "ordering_index": self.ordering_index,
        }


@dataclass(frozen=True, slots=True)
class RuntimeTransition:
    """A fully resolved runtime transition."""

    kind: str
    target_stage: str
    predicate: str | None
    source_order: int
    origin: str | None

    def to_canonical_dict(self) -> dict[str, Any]:
        return {
            "kind": self.kind,
            "target_stage": self.target_stage,
            "predicate": self.predicate,
            "source_order": self.source_order,
            "origin": self.origin,
        }


@dataclass(frozen=True, slots=True)
class RuntimeStage:
    """A hydrated runtime stage."""

    id: str
    name: str
    invocations: tuple[Any, ...]
    transitions: tuple[RuntimeTransition, ...]
    source_order: int
    origin: str | None

    def to_canonical_dict(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "name": self.name,
            "invocations": [dict(item) for item in self.invocations],
            "transitions": [t.to_canonical_dict() for t in self.transitions],
            "source_order": self.source_order,
            "origin": self.origin,
        }


@dataclass(frozen=True, slots=True)
class RuntimeScena:
    """The fully hydrated, runtime-ready representation of a scena.

    Immutable after construction. Carries provenance forward from the H-series
    and adds the new ``hydration_logs`` produced by this phase.
    """

    # Identity
    scena_name: str
    scena_version: str
    extends: str | None
    parent_chain: tuple[str, ...]

    # Runtime provider instances
    providers: Mapping[str, RuntimeProviderInstance]
    provider_config: Mapping[str, Any]

    # Runtime persona context
    persona: RuntimePersonaContext | None
    persona_inheritance_chain: tuple[str, ...]

    # Runtime safety guards
    safety_guards: tuple[RuntimeSafetyGuard, ...]
    safety_posture: str

    # Runtime resource handles
    resources: Mapping[str, RuntimeResourceHandle]

    # Runtime transition graph
    entry_stage: str
    stages: Mapping[str, RuntimeStage]
    transition_graph: Mapping[str, tuple[RuntimeTransition, ...]]

    # Provenance & diagnostics
    origins: Mapping[str, str]
    conflicts: tuple[dict[str, Any], ...]
    inheritance_traces: tuple[dict[str, Any], ...]
    hydration_logs: tuple[HydrationLogEntry, ...]

    def __post_init__(self) -> None:
        object.__setattr__(self, "parent_chain", tuple(self.parent_chain))
        object.__setattr__(self, "persona_inheritance_chain", tuple(self.persona_inheritance_chain))
        object.__setattr__(self, "safety_guards", tuple(self.safety_guards))
        object.__setattr__(self, "conflicts", tuple(dict(c) for c in self.conflicts))
        object.__setattr__(self, "inheritance_traces", tuple(dict(t) for t in self.inheritance_traces))
        object.__setattr__(self, "hydration_logs", tuple(self.hydration_logs))
        object.__setattr__(self, "providers", MappingProxyType(dict(self.providers)))
        object.__setattr__(self, "provider_config", MappingProxyType(dict(self.provider_config)))
        object.__setattr__(self, "resources", MappingProxyType(dict(self.resources)))
        object.__setattr__(self, "stages", MappingProxyType(dict(self.stages)))
        object.__setattr__(self, "transition_graph", MappingProxyType(dict(self.transition_graph)))
        object.__setattr__(self, "origins", MappingProxyType(dict(self.origins)))

    @property
    def scena_id(self) -> str:
        """Canonical fully-qualified scena id, derived from name and version.

        Derived (never stored) to avoid double-versioning: the codebase
        recomputes ``f"{name}@{version}"`` on demand, so baking the id into
        ``scena_name`` would yield ``name@version@version`` downstream.
        """

        return f"{self.scena_name}@{self.scena_version}"

    def to_canonical_dict(self) -> dict[str, Any]:
        return {
            "scena_id": self.scena_id,
            "scena_name": self.scena_name,
            "scena_version": self.scena_version,
            "extends": self.extends,
            "parent_chain": list(self.parent_chain),
            "providers": {
                key: value.to_canonical_dict()
                for key, value in sorted(self.providers.items())
            },
            "provider_config": dict(self.provider_config),
            "persona": self.persona.to_canonical_dict() if self.persona is not None else None,
            "persona_inheritance_chain": list(self.persona_inheritance_chain),
            "safety_guards": [g.to_canonical_dict() for g in self.safety_guards],
            "safety_posture": self.safety_posture,
            "resources": {
                key: value.to_canonical_dict()
                for key, value in sorted(self.resources.items())
            },
            "entry_stage": self.entry_stage,
            "stages": {
                key: value.to_canonical_dict()
                for key, value in sorted(self.stages.items())
            },
            "transition_graph": {
                key: [t.to_canonical_dict() for t in value]
                for key, value in sorted(self.transition_graph.items())
            },
            "origins": dict(self.origins),
            "conflicts": [dict(c) for c in self.conflicts],
            "inheritance_traces": [dict(t) for t in self.inheritance_traces],
            "hydration_logs": [h.to_canonical_dict() for h in self.hydration_logs],
        }

    def to_canonical_json(self) -> str:
        return json.dumps(self.to_canonical_dict(), sort_keys=True, indent=2)


# ---------------------------------------------------------------------------
# Hydration error model
# ---------------------------------------------------------------------------
class RuntimeHydrationError(TypedRuntimeError):
    """Base typed error for the runtime hydration layer."""

    def __init__(
        self,
        *,
        error_code: str,
        message: str,
        details: dict[str, Any] | None = None,
        context_snapshot: dict[str, Any] | None = None,
        underlying: Exception | None = None,
    ) -> None:
        super().__init__(
            error_code=error_code,
            error_type="runtime_hydration_error",
            message=message,
            details=details,
            context_snapshot=context_snapshot,
            underlying=underlying,
        )


class ProviderHydrationError(RuntimeHydrationError):
    def __init__(
        self,
        *,
        provider: str,
        message: str,
        details: dict[str, Any] | None = None,
        context_snapshot: dict[str, Any] | None = None,
        underlying: Exception | None = None,
    ) -> None:
        super().__init__(
            error_code="provider_hydration_error",
            message=message,
            details={"provider": provider, **(details or {})},
            context_snapshot=context_snapshot,
            underlying=underlying,
        )


class PersonaHydrationError(RuntimeHydrationError):
    def __init__(
        self,
        *,
        persona: str,
        message: str,
        details: dict[str, Any] | None = None,
        context_snapshot: dict[str, Any] | None = None,
        underlying: Exception | None = None,
    ) -> None:
        super().__init__(
            error_code="persona_hydration_error",
            message=message,
            details={"persona": persona, **(details or {})},
            context_snapshot=context_snapshot,
            underlying=underlying,
        )


class SafetyHydrationError(RuntimeHydrationError):
    def __init__(
        self,
        *,
        safety: str,
        message: str,
        details: dict[str, Any] | None = None,
        context_snapshot: dict[str, Any] | None = None,
        underlying: Exception | None = None,
    ) -> None:
        super().__init__(
            error_code="safety_hydration_error",
            message=message,
            details={"safety": safety, **(details or {})},
            context_snapshot=context_snapshot,
            underlying=underlying,
        )


class ResourceHydrationError(RuntimeHydrationError):
    def __init__(
        self,
        *,
        resource: str,
        message: str,
        details: dict[str, Any] | None = None,
        context_snapshot: dict[str, Any] | None = None,
        underlying: Exception | None = None,
    ) -> None:
        super().__init__(
            error_code="resource_hydration_error",
            message=message,
            details={"resource": resource, **(details or {})},
            context_snapshot=context_snapshot,
            underlying=underlying,
        )


class TransitionHydrationError(RuntimeHydrationError):
    def __init__(
        self,
        *,
        stage: str,
        target: str,
        message: str,
        details: dict[str, Any] | None = None,
        context_snapshot: dict[str, Any] | None = None,
        underlying: Exception | None = None,
    ) -> None:
        super().__init__(
            error_code="transition_hydration_error",
            message=message,
            details={"stage": stage, "target": target, **(details or {})},
            context_snapshot=context_snapshot,
            underlying=underlying,
        )


# ---------------------------------------------------------------------------
# Runtime hydration layer
# ---------------------------------------------------------------------------
class RuntimeHydrationLayer:
    """Deterministic hydration pipeline: ``ScenaEffectiveIR → RuntimeScena``."""

    def __init__(self, *, timestamp: str | None = None) -> None:
        # Deterministic timestamp: injected or a fixed logical default.
        self._timestamp = timestamp if timestamp is not None else "0"

    def hydrate(
        self,
        effective_ir: ScenaEffectiveIR,
        hub: RuntimeRegistryHub,
        *,
        timestamp: str | None = None,
        persona_effective_ir: PersonaEffectiveIR | None = None,
    ) -> RuntimeScena:
        """Hydrate a ``ScenaEffectiveIR`` into a ``RuntimeScena``.

        The pipeline order is fixed and deterministic:
        providers → persona → safety → resources → transitions.

        K.4: ``persona_effective_ir`` optionally supplies the fully resolved
        ``PersonaEffectiveIR`` for the scena's persona dependency. When given,
        it is hydrated into a ``RuntimePersona`` and embedded in the persona
        context; a key mismatch against the scena's persona dependency raises
        ``PersonaHydrationError``. When omitted, hydration behaves exactly as
        in Batch I (payload-only persona context).
        """
        ts = timestamp if timestamp is not None else self._timestamp
        logs: list[HydrationLogEntry] = []

        providers, provider_config = self._hydrate_providers(effective_ir, hub, ts, logs)
        persona, persona_chain = self._hydrate_persona(
            effective_ir, hub, ts, logs, persona_effective_ir
        )
        safety_guards, safety_posture = self._hydrate_safety(effective_ir, hub, ts, logs)
        resources = self._hydrate_resources(effective_ir, ts, logs)
        entry_stage, stages, transition_graph = self._hydrate_transitions(effective_ir, ts, logs)

        return RuntimeScena(
            scena_name=effective_ir.name,
            scena_version=effective_ir.version,
            extends=effective_ir.extends,
            parent_chain=tuple(effective_ir.merge_report.get("parent_chain", [])),
            providers=providers,
            provider_config=provider_config,
            persona=persona,
            persona_inheritance_chain=persona_chain,
            safety_guards=safety_guards,
            safety_posture=safety_posture,
            resources=resources,
            entry_stage=entry_stage,
            stages=stages,
            transition_graph=transition_graph,
            origins=dict(effective_ir.origins),
            conflicts=tuple(dict(c) for c in effective_ir.conflicts),
            inheritance_traces=tuple(dict(t) for t in effective_ir.inheritance_traces),
            hydration_logs=tuple(logs),
        )

    # -- persona hydration entry points (K.4) ------------------------------
    def hydrate_persona(
        self, persona_ir: PersonaIR, *, ordering_index: int = 0
    ) -> RuntimePersona:
        """Hydrate a unified ``PersonaIR`` into a ``RuntimePersona`` (K.4).

        Deterministic: the same PersonaIR always yields an equal
        RuntimePersona. The input IR is read-only. ``overrides["_conflicts"]`
        is excluded defensively (never hydrated, Addendum 7 §3).
        """
        return self._build_runtime_persona(
            name=persona_ir.name,
            version=persona_ir.version,
            cognition=persona_ir.cognition,
            config=persona_ir.config,
            identity=persona_ir.identity,
            governance=persona_ir.governance,
            compatibility=persona_ir.compatibility,
            profile=persona_ir.profile,
            overrides=persona_ir.overrides,
            imports=persona_ir.imports,
            inheritance=persona_ir.inheritance,
            visibility=persona_ir.visibility,
            capabilities=persona_ir.capabilities,
            ordering_index=ordering_index,
        )

    def hydrate_persona_effective(
        self, persona_effective_ir: PersonaEffectiveIR, *, ordering_index: int = 0
    ) -> RuntimePersona:
        """Hydrate a ``PersonaEffectiveIR`` envelope into a ``RuntimePersona`` (K.4).

        Uses the seven resolved ``persona_*`` surfaces plus the envelope-
        resolved identity/governance/compatibility metadata and profile.
        No uses-block reconstruction. Since K.5/K.6 provenance tagging,
        INJECTED entries are stripped here (persona-exit enforcement, K.5-Q3).
        """
        return self._build_runtime_persona(
            name=persona_effective_ir.name,
            version=persona_effective_ir.version,
            cognition=persona_effective_ir.persona_cognition,
            config=persona_effective_ir.persona_config,
            identity=persona_effective_ir.identity_metadata,
            governance=persona_effective_ir.governance_metadata,
            compatibility=persona_effective_ir.compatibility_metadata,
            profile=persona_effective_ir.profile,
            overrides=persona_effective_ir.persona_overrides,
            imports=persona_effective_ir.persona_imports,
            inheritance=persona_effective_ir.persona_inheritance,
            visibility=persona_effective_ir.persona_visibility,
            capabilities=persona_effective_ir.persona_capabilities,
            ordering_index=ordering_index,
        )

    @staticmethod
    def _build_runtime_persona(
        *,
        name: str,
        version: str,
        cognition: Mapping[str, ValueIR],
        config: Mapping[str, ValueIR],
        identity: Mapping[str, ValueIR],
        governance: Mapping[str, ValueIR],
        compatibility: Mapping[str, ValueIR],
        profile: str | None,
        overrides: Mapping[str, ValueIR],
        imports: Mapping[str, ValueIR],
        inheritance: Mapping[str, ValueIR],
        visibility: Mapping[str, ValueIR],
        capabilities: Mapping[str, ValueIR],
        ordering_index: int,
    ) -> RuntimePersona:
        """Shared deterministic persona-hydration helper (K.4).

        - surfaces convert via ``value_to_python`` (deterministic, read-only);
          input IR structures are never mutated
        - stored dict order is preserved (deterministic from lowering);
          canonical serialization sorts independently
        - ``overrides["_conflicts"]`` is excluded defensively
        - K.5/K.6: INJECTED provenance entries are stripped before conversion
          (persona-exit enforcement, K.5-Q3; defensive — nothing injects today)
        """
        # K.5/K.6 provenance enforcement (Addendum 6; K.5-Q3): INJECTED
        # metadata never hydrates. Tags are compile-time annotations only and
        # do not survive ``value_to_python`` (K.5-Q2), so canonical RuntimePersona
        # shapes are unchanged.
        cognition = strip_injected_values(cognition)
        config = strip_injected_values(config)
        identity = strip_injected_values(identity)
        governance = strip_injected_values(governance)
        compatibility = strip_injected_values(compatibility)
        overrides = strip_injected_values(overrides)
        imports = strip_injected_values(imports)
        inheritance = strip_injected_values(inheritance)
        visibility = strip_injected_values(visibility)
        capabilities = strip_injected_values(capabilities)
        return RuntimePersona(
            name=name,
            version=version,
            cognition={key: value_to_python(value) for key, value in cognition.items()},
            config={key: value_to_python(value) for key, value in config.items()},
            identity={key: value_to_python(value) for key, value in identity.items()},
            governance={key: value_to_python(value) for key, value in governance.items()},
            compatibility={
                key: value_to_python(value) for key, value in compatibility.items()
            },
            profile=profile,
            overrides={
                key: value_to_python(value)
                for key, value in overrides.items()
                if key != "_conflicts"
            },
            imports={key: value_to_python(value) for key, value in imports.items()},
            inheritance={
                key: value_to_python(value) for key, value in inheritance.items()
            },
            visibility={key: value_to_python(value) for key, value in visibility.items()},
            capabilities={
                key: value_to_python(value) for key, value in capabilities.items()
            },
            ordering_index=ordering_index,
        )

    # -- providers ---------------------------------------------------------
    def _hydrate_providers(
        self,
        effective_ir: ScenaEffectiveIR,
        hub: RuntimeRegistryHub,
        ts: str,
        logs: list[HydrationLogEntry],
    ) -> tuple[Mapping[str, RuntimeProviderInstance], Mapping[str, Any]]:
        providers: dict[str, RuntimeProviderInstance] = {}
        provider_config: dict[str, Any] = {}
        values = effective_ir.providers.values
        for index, alias in enumerate(sorted(values.keys())):
            raw_value = values[alias]
            python_value = value_to_python(raw_value)
            config: dict[str, Any] = {}
            if isinstance(raw_value, MapIR):
                # Batch M row-12 (ruling R-C Hybrid): the map form is the
                # canonical authored representation. ``provider`` names the
                # backend; residual keys are carried as the instance's runtime
                # config so map-form semantics are fully preserved.
                # ALPHA-DEMO:4 (AC-8 replay alignment): chord-authored scena
                # sources name the backend with the ``backend`` key (see
                # tests/fixtures/breakthrough/sky_blue.chord); the ratified
                # Batch M R-C contract names it ``provider``. Both spellings
                # are accepted here; absence of both remains fail-closed.
                # MVP-R1 replay-contract reconciliation (CON06): the accepted
                # canonical E-S registry-entry representation names the
                # backend with ``provider_id`` (chorais/runtime/
                # context_builder.py resolvable-provider semantics; see the
                # ws6b production fixtures). That spelling is accepted here
                # additively; genuinely malformed declarations remain
                # fail-closed with unchanged classifications.
                backend_key = next(
                    (
                        key
                        for key in ("provider", "backend", "provider_id")
                        if isinstance(python_value.get(key), str)
                        and python_value.get(key)
                    ),
                    None,
                )
                if backend_key is None:
                    raise ProviderHydrationError(
                        provider=alias,
                        message=(
                            f"provider '{alias}' map form requires a "
                            "'provider' (or chord-authored 'backend') key "
                            "naming the backend"
                        ),
                    )
                backend_name = python_value[backend_key]
                config = {
                    key: value
                    for key, value in python_value.items()
                    if key != backend_key
                }
            elif isinstance(python_value, str) and python_value:
                # Row-12 R-C compatibility pathway: the legacy string form is
                # accepted only at this hydration boundary (authored scena
                # sources require the map form since the grammar narrowing).
                backend_name = python_value
            else:
                raise ProviderHydrationError(
                    provider=alias,
                    message=f"provider '{alias}' resolved to a non-string name",
                )
            try:
                adapter = hub.get_provider(backend_name)
            except Exception as exc:
                raise ProviderHydrationError(
                    provider=alias,
                    message=f"provider '{backend_name}' is not available at runtime",
                    underlying=exc,
                ) from exc
            providers[alias] = RuntimeProviderInstance(
                alias=alias,
                provider_name=backend_name,
                config=config,
                ordering_index=index,
                adapter=adapter,
            )
            provider_config[alias] = backend_name
            logs.append(
                HydrationLogEntry(
                    timestamp=ts,
                    step="provider",
                    resolved_object=backend_name,
                    provenance=effective_ir.origins.get(alias, ""),
                    ordering_index=index,
                )
            )
        return MappingProxyType(providers), MappingProxyType(provider_config)

    # -- persona -----------------------------------------------------------
    def _hydrate_persona(
        self,
        effective_ir: ScenaEffectiveIR,
        hub: RuntimeRegistryHub,
        ts: str,
        logs: list[HydrationLogEntry],
        persona_effective_ir: PersonaEffectiveIR | None = None,
    ) -> tuple[RuntimePersonaContext | None, tuple[str, ...]]:
        persona_dep = None
        for dep in effective_ir.uses:
            if dep.dependency_type == "persona":
                persona_dep = dep
                break
        if persona_dep is None:
            return None, ()
        resolution_evidence = None
        if (
            getattr(persona_dep, "predicate", None) is not None
            or getattr(persona_dep, "select_policy", None) is not None
        ):
            # WS6-D D2-L2 (COMMISSION-02 §7): predicate-filtered and/or
            # policy-carried persona deps resolve through the dedicated uses
            # resolution contract — deterministic discovery, typed predicate
            # evaluation, fail-closed cardinality, journalled evidence.
            # Classic deps keep the direct accessor path below, byte-for-byte.
            try:
                payload, resolution_evidence = resolve_uses_dependency(hub, persona_dep)
            except UsesResolutionError as exc:
                raise PersonaHydrationError(
                    persona=str(getattr(persona_dep, "alias", "") or getattr(persona_dep, "name", "")),
                    message=(
                        f"predicate-filtered persona uses entry "
                        f"'{getattr(persona_dep, 'name', '')}@{getattr(persona_dep, 'version', '')}' "
                        f"failed resolution: {exc.message}"
                    ),
                    details={"uses_error_code": exc.error_code, "uses_error_details": exc.details},
                    underlying=exc,
                ) from exc
            persona_key = resolution_evidence.resolved_key
        else:
            name = persona_dep.name
            version = persona_dep.version
            persona_key = canonical_entity_key(name, version)
            try:
                payload = hub.get_persona(persona_key)
            except Exception as exc:
                raise PersonaHydrationError(
                    persona=persona_key,
                    message=f"persona '{persona_key}' is not available at runtime",
                    underlying=exc,
                ) from exc
        origin = effective_ir.origins.get(persona_key, "")
        chain = tuple(part.strip() for part in origin.split(">") if part.strip())
        runtime_persona = None
        if persona_effective_ir is not None:
            effective_key = canonical_entity_key(
                persona_effective_ir.name, persona_effective_ir.version
            )
            if effective_key != persona_key:
                raise PersonaHydrationError(
                    persona=persona_key,
                    message=(
                        f"persona effective IR '{effective_key}' does not match the "
                        f"scena persona dependency '{persona_key}'"
                    ),
                )
            runtime_persona = self.hydrate_persona_effective(persona_effective_ir)
        context = RuntimePersonaContext(
            name=persona_key,
            payload=dict(payload),
            inheritance_chain=chain,
            ordering_index=0,
            runtime_persona=runtime_persona,
            resolution_evidence=resolution_evidence,
        )
        logs.append(
            HydrationLogEntry(
                timestamp=ts,
                step="persona",
                resolved_object=persona_key,
                provenance=origin,
                ordering_index=0,
            )
        )
        return context, chain

    # -- safety ------------------------------------------------------------
    def _hydrate_safety(
        self,
        effective_ir: ScenaEffectiveIR,
        hub: RuntimeRegistryHub,
        ts: str,
        logs: list[HydrationLogEntry],
    ) -> tuple[tuple[RuntimeSafetyGuard, ...], str]:
        values = effective_ir.safety.values
        # Safety posture is resolved from governance in Phase I.3; the
        # preliminary default is "default".
        posture = "default"

        guards: list[RuntimeSafetyGuard] = []
        for index, name in enumerate(sorted(values.keys())):
            raw = value_to_python(values[name])
            config = raw if isinstance(raw, dict) else {"value": raw}
            pipeline_name = config.get("pipeline") or config.get("mode") or name
            if not isinstance(pipeline_name, str) or not pipeline_name:
                raise SafetyHydrationError(
                    safety=name,
                    message=f"safety guard '{name}' resolved to a non-string pipeline",
                )
            try:
                adapter = hub.get_safety_pipeline(pipeline_name)
            except Exception as exc:
                raise SafetyHydrationError(
                    safety=name,
                    message=f"safety pipeline '{pipeline_name}' is not available at runtime",
                    underlying=exc,
                ) from exc
            guards.append(
                RuntimeSafetyGuard(
                    name=name,
                    pipeline_name=pipeline_name,
                    posture=posture,
                    ordering_index=index,
                    config=config,
                    adapter=adapter,
                )
            )
            logs.append(
                HydrationLogEntry(
                    timestamp=ts,
                    step="safety",
                    resolved_object=pipeline_name,
                    provenance=effective_ir.origins.get(name, ""),
                    ordering_index=index,
                )
            )
        return tuple(guards), posture

    # -- resources ---------------------------------------------------------
    def _hydrate_resources(
        self,
        effective_ir: ScenaEffectiveIR,
        ts: str,
        logs: list[HydrationLogEntry],
    ) -> Mapping[str, RuntimeResourceHandle]:
        resources: dict[str, RuntimeResourceHandle] = {}
        index = 0
        for category_name in sorted(effective_ir.resources.categories.keys()):
            category = effective_ir.resources.categories[category_name]
            for resource_name in sorted(category.entries.keys()):
                descriptor = value_to_python(category.entries[resource_name])
                if not isinstance(descriptor, dict):
                    descriptor = {"value": descriptor}
                resources[resource_name] = RuntimeResourceHandle(
                    name=resource_name,
                    category=category_name,
                    descriptor=descriptor,
                    ordering_index=index,
                )
                logs.append(
                    HydrationLogEntry(
                        timestamp=ts,
                        step="resource",
                        resolved_object=resource_name,
                        provenance=effective_ir.origins.get(resource_name, ""),
                        ordering_index=index,
                    )
                )
                index += 1
        return MappingProxyType(resources)

    # -- transitions --------------------------------------------------------
    def _hydrate_transitions(
        self,
        effective_ir: ScenaEffectiveIR,
        ts: str,
        logs: list[HydrationLogEntry],
    ) -> tuple[str, Mapping[str, RuntimeStage], Mapping[str, tuple[RuntimeTransition, ...]]]:
        stages: dict[str, RuntimeStage] = {}
        transition_graph: dict[str, tuple[RuntimeTransition, ...]] = {}
        ordered_stage_ids = sorted(
            effective_ir.stages.keys(),
            key=lambda sid: (effective_ir.stages[sid].source_order, sid),
        )
        for index, stage_id in enumerate(ordered_stage_ids):
            stage_ir = effective_ir.stages[stage_id]
            transitions = tuple(
                RuntimeTransition(
                    kind=t.kind,
                    target_stage=t.target_stage,
                    predicate=t.predicate,
                    source_order=t.source_order,
                    origin=t.origin,
                )
                for t in sorted(
                    stage_ir.transitions,
                    key=lambda tr: (tr.source_order, tr.target_stage),
                )
            )
            for transition in transitions:
                if transition.target_stage not in effective_ir.stages:
                    raise TransitionHydrationError(
                        stage=stage_id,
                        target=transition.target_stage,
                        message=f"transition target '{transition.target_stage}' is not a known stage",
                    )
            stages[stage_id] = RuntimeStage(
                id=stage_ir.id,
                name=stage_ir.name,
                invocations=tuple(_invocation_to_dict(i) for i in stage_ir.invocations),
                transitions=transitions,
                source_order=stage_ir.source_order,
                origin=stage_ir.origin,
            )
            transition_graph[stage_id] = transitions
            logs.append(
                HydrationLogEntry(
                    timestamp=ts,
                    step="transition",
                    resolved_object=stage_id,
                    provenance=effective_ir.origins.get(stage_id, ""),
                    ordering_index=index,
                )
            )

        entry_stage = effective_ir.entry_stage or (ordered_stage_ids[0] if ordered_stage_ids else "")
        if entry_stage and entry_stage not in stages:
            raise TransitionHydrationError(
                stage=entry_stage,
                target="",
                message=f"entry_stage '{entry_stage}' is not a known stage",
            )
        return entry_stage, MappingProxyType(stages), MappingProxyType(transition_graph)


# ---------------------------------------------------------------------------
# Preliminary runtime validation hooks (fully wired in Phase I.3)
# ---------------------------------------------------------------------------
def validate_runtime_scena(scena: RuntimeScena) -> list[dict[str, Any]]:
    """Run the preliminary runtime validation hooks.

    Returns a list of structured issues (empty when the scena is valid). Each
    issue carries the hook name, the offending object, and a message. These
    hooks are defined in Phase I.1 and fully integrated in Phase I.3.
    """
    issues: list[dict[str, Any]] = []

    # Provider availability
    for alias, provider in scena.providers.items():
        if provider.adapter is None:
            issues.append(
                {
                    "hook": "provider_availability",
                    "object": alias,
                    "ok": False,
                    "message": f"provider '{alias}' has no runtime adapter",
                }
            )

    # Persona availability
    if scena.persona is not None and not scena.persona.payload:
        issues.append(
            {
                "hook": "persona_availability",
                "object": scena.persona.name,
                "ok": False,
                "message": f"persona '{scena.persona.name}' has an empty payload",
            }
        )

    # Safety guard compatibility
    for guard in scena.safety_guards:
        if guard.adapter is None:
            issues.append(
                {
                    "hook": "safety_compatibility",
                    "object": guard.name,
                    "ok": False,
                    "message": f"safety guard '{guard.name}' has no runtime adapter",
                }
            )

    # Resource availability
    for name, resource in scena.resources.items():
        if not resource.descriptor:
            issues.append(
                {
                    "hook": "resource_availability",
                    "object": name,
                    "ok": False,
                    "message": f"resource '{name}' has an empty descriptor",
                }
            )

    # Transition reachability
    for stage_id, transitions in scena.transition_graph.items():
        for transition in transitions:
            if transition.target_stage not in scena.stages:
                issues.append(
                    {
                        "hook": "transition_reachability",
                        "object": stage_id,
                        "ok": False,
                        "message": f"transition target '{transition.target_stage}' is unreachable",
                    }
                )

    return issues
