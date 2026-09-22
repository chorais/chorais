"""Batch I — Phase I.1: Runtime Hydration Layer.

Transforms ``ScenaEffectiveIR → RuntimeScena``.

This is the first batch where scenas become executable. The hydration layer
resolves the fully merged, inheritance-aware EffectiveIR into concrete runtime
structures (provider instances, persona context, safety guards, resource
handles, and a runtime transition graph) while preserving provenance and
determinism from the H-series.

Design reference: ``HITL-3-BATCH-I-I.1-RUNTIME-HYDRATION.md``.

Constraints honoured here:
- H-series semantics are not modified.
- No concurrency is introduced (reserved for Batch J).
- No persona grammar changes (reserved for Batch K).
- Assembly inheritance is NOT resolved (deferred to Batch J/K); assemblies are
  hydrated as-is.
- ``origins`` is used for provenance (MetadataEnvelope is deferred).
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
    ReferenceIR,
    ScenaEffectiveIR,
    StringIR,
    ValueIR,
)
from chorais.execution.hub import RuntimeRegistryHub
from chorais.runtime.errors import TypedRuntimeError

__all__ = [
    "HydrationLogEntry",
    "RuntimeProviderInstance",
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
def value_to_python(value: ValueIR) -> Any:
    """Convert a chord ``ValueIR`` into a plain python value.

    Deterministic and side-effect free. ``ReferenceIR`` and interpolation
    parts are rendered as their canonical string form (no runtime resolution
    is attempted at hydration time).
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
        return ".".join(value.path)
    if isinstance(value, InterpolatedStringIR):
        parts: list[str] = []
        for part in value.parts:
            if isinstance(part, str):
                parts.append(part)
            else:
                parts.append(str(part))
        return "".join(parts)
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


@dataclass(frozen=True, slots=True)
class RuntimePersonaContext:
    """A hydrated runtime persona context."""

    name: str
    payload: Mapping[str, Any]
    inheritance_chain: tuple[str, ...]
    ordering_index: int

    def to_canonical_dict(self) -> dict[str, Any]:
        return {
            "name": self.name,
            "inheritance_chain": list(self.inheritance_chain),
            "ordering_index": self.ordering_index,
        }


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
    ) -> RuntimeScena:
        """Hydrate a ``ScenaEffectiveIR`` into a ``RuntimeScena``.

        The pipeline order is fixed and deterministic:
        providers → persona → safety → resources → transitions.
        """
        ts = timestamp if timestamp is not None else self._timestamp
        logs: list[HydrationLogEntry] = []

        providers, provider_config = self._hydrate_providers(effective_ir, hub, ts, logs)
        persona, persona_chain = self._hydrate_persona(effective_ir, hub, ts, logs)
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
            provider_name = value_to_python(values[alias])
            if not isinstance(provider_name, str) or not provider_name:
                raise ProviderHydrationError(
                    provider=alias,
                    message=f"provider '{alias}' resolved to a non-string name",
                )
            try:
                adapter = hub.get_provider(provider_name)
            except Exception as exc:
                raise ProviderHydrationError(
                    provider=alias,
                    message=f"provider '{provider_name}' is not available at runtime",
                    underlying=exc,
                ) from exc
            providers[alias] = RuntimeProviderInstance(
                alias=alias,
                provider_name=provider_name,
                config={},
                ordering_index=index,
                adapter=adapter,
            )
            provider_config[alias] = provider_name
            logs.append(
                HydrationLogEntry(
                    timestamp=ts,
                    step="provider",
                    resolved_object=provider_name,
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
    ) -> tuple[RuntimePersonaContext | None, tuple[str, ...]]:
        persona_dep = None
        for dep in effective_ir.uses:
            if dep.dependency_type == "persona":
                persona_dep = dep
                break
        if persona_dep is None:
            return None, ()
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
        context = RuntimePersonaContext(
            name=persona_key,
            payload=dict(payload),
            inheritance_chain=chain,
            ordering_index=0,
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
