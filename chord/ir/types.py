from __future__ import annotations

import copy
from dataclasses import dataclass, field
from typing import Literal, Any, Mapping


def _value_ir_to_pretty(value: ValueIR) -> str:
    if isinstance(value, StringIR):
        return f'"{value.value}"'
    if isinstance(value, NumberIR):
        return str(value.value)
    if isinstance(value, BooleanIR):
        return "true" if value.value else "false"
    if isinstance(value, NullIR):
        return "null"
    if isinstance(value, ReferenceIR):
        return ".".join(value.path)
    if isinstance(value, ListIR):
        items = ", ".join(_value_ir_to_pretty(item) for item in value.items)
        return f"[{items}]"
    if isinstance(value, MapIR):
        parts = ", ".join(
            f"{key}: {_value_ir_to_pretty(value.entries[key])}"
            for key in sorted(value.entries)
        )
        return "{" + parts + "}"
    if isinstance(value, InterpolatedStringIR):
        rendered: list[str] = []
        for part in value.parts:
            if isinstance(part, str):
                rendered.append(part)
            else:
                rendered.append("${" + ".".join(part.reference.path) + "}")
        return '"' + "".join(rendered) + '"'
    if isinstance(value, HeredocIR):
        return f"<<{value.terminator} ... {value.terminator}"
    return repr(value)


def _pretty_block(name: str, values: dict[str, ValueIR]) -> list[str]:
    lines = [f"{name}:"]
    if not values:
        lines.append("  {}")
        return lines
    for key in sorted(values):
        lines.append(f"  {key}: {_value_ir_to_pretty(values[key])}")
    return lines


# ---------------------------------------------------------------------------
# Provenance model (Batch K K.5/K.6 — Addendum 6, Persona Metadata Provenance
# Model). Every ValueIR carries a compile-time, in-memory provenance tag:
#
#   authored  — explicitly written by the persona author (the default)
#   derived   — computed deterministically during lowering/composition
#               (uses merge, profile/posture resolution, conflict records,
#               inheritance/capability propagation, bundle synthesis)
#   injected  — system-side overlays (registry/org policy/security posture/
#               environment bindings/capability gating); never raised, never
#               enveloped at a persona exit, never hydrated
#
# K.5-Q2: the tag is excluded from equality (compare=False) and repr
# (repr=False), so Batch I shapes, equality semantics and canonical
# serialization are untouched — provenance is an internal governance signal
# only. K.5-Q3: enforcement (strip) is applied solely at the three persona
# exits; assembly/cluster/scena envelopes receive tags but are ECOS-scoped.
# ---------------------------------------------------------------------------
PROVENANCE_AUTHORED = "authored"
PROVENANCE_DERIVED = "derived"
PROVENANCE_INJECTED = "injected"


@dataclass(slots=True)
class ValueIR:
    # R-G (M.2.1): provenance is a closed three-value set — the ratified
    # Persona Metadata Provenance Model tags below. Literal typing pins the
    # boundary; the constants remain the authoritative values.
    provenance: Literal["authored", "derived", "injected"] = field(
        default=PROVENANCE_AUTHORED, kw_only=True, compare=False, repr=False
    )


class ScalarIR(ValueIR):
    pass


@dataclass(slots=True)
class StringIR(ScalarIR):
    value: str


@dataclass(slots=True)
class NumberIR(ScalarIR):
    value: float | int


@dataclass(slots=True)
class BooleanIR(ScalarIR):
    value: bool


@dataclass(slots=True)
class NullIR(ScalarIR):
    pass


@dataclass(slots=True)
class ListIR(ValueIR):
    items: list[ValueIR]


@dataclass(slots=True)
class MapIR(ValueIR):
    entries: dict[str, ValueIR]


@dataclass(slots=True)
class ReferenceIR(ValueIR):
    path: list[str]


# WS6-D D2 (COMMISSION-02 §5, LANG-D06/LANG-D11): additive expression and
# lexical-scope IR foundations. Carriage status by milestone:
#   D2-L2 — uses predicate and select-policy carriage accepted (dict-shaped
#           operand payloads on DependencyIR, evaluated by
#           chorais/runtime/uses_resolution.py).
#   D2-L3 — immutable lexical binding carriage accepted (BindingDeclIR on
#           StageIR, evaluated by chorais/runtime/expression_evaluator.py
#           through the single WS-3 resolver chain).
#   D2-L4 — conditional execution carriage accepted (ConditionalIR/BranchIR
#           on StageIR.if_statements, evaluated by the stage-executor
#           conditional pre-pass through the same single WS-3 resolver chain;
#           COMMISSION-02 §§9–11). A successful parse still never implies
#           execution authorisation outside the accepted D2-L4 contract
#           (COMMISSION-02 §6.3).

# Closed operator vocabulary (LANG-D06): comparison + Boolean operators only.
# General arithmetic is excluded from the authorised D2 subset (COMMISSION-02
# §6.2); no operator outside this set may appear in an ExpressionIR.
EXPRESSION_OPS = frozenset({"and", "or", "not", "==", "!=", "<", "<=", ">", ">="})


@dataclass(slots=True)
class ExpressionIR(ValueIR):
    """Typed bounded expression (LANG-D06). Operands are ValueIR instances;
    evaluation reuses the single WS-3 resolver (no second resolver).
    """

    op: str
    operands: list[ValueIR]


# Closed lexical-scope kinds (LANG-D04/LANG-D11 scope model). Handler and
# iteration scopes are reserved names: their constructs (`on error`,
# `for each`) remain outside D2 implementation authority.
LEXICAL_SCOPE_KINDS = frozenset(
    {"programme", "scena", "stage", "branch", "iteration", "handler"}
)


@dataclass(slots=True)
class LexicalScopeIR:
    """One lexical scope in the immutable binding chain (LANG-D11).

    ``bindings`` is immutable-once-constructed: nested scopes shadow by
    chaining ``parent_scope_id`` (read-only shadowing), never by mutating a
    parent entry. Lexical variables remain strictly disjoint from PPRST
    Registry symbols; resolution flows through the single WS-3 resolver
    (``stage_locals`` channel) — no second binding resolver.
    """

    scope_id: str
    scope_kind: str  # one of LEXICAL_SCOPE_KINDS
    parent_scope_id: str | None
    bindings: dict[str, ValueIR]


def value_ir_to_primitive(value: ValueIR) -> object:
    """Reduce a ``ValueIR`` tree to plain Python primitives.

    Ownership: canonical ValueIR → primitive codec (Batch M R-G re-home from
    the private ``chord.pipeline_v2.lowering`` helper; consumers include the
    pipeline_v2 lowering and the Cognition Engine adapter).

    Cognition-engine boundary contract (ratified Batch M R-G): the
    Cognition Engine receives Chord semantics across this codec as
    ``Mapping[str, Any]`` primitive payloads only — it never receives
    ``ValueIR`` instances or other IR objects. This mapping type is the
    ratified boundary surface; changes to it require governance review.

    Deterministic: map keys are emitted in sorted order; reference paths are
    dotted-joined; unknown ValueIR kinds fall back to ``repr``.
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
        return [value_ir_to_primitive(item) for item in value.items]
    if isinstance(value, MapIR):
        return {k: value_ir_to_primitive(value.entries[k]) for k in sorted(value.entries)}
    if isinstance(value, ReferenceIR):
        return ".".join(value.path)
    return repr(value)


@dataclass(slots=True)
class FilterCallIR:
    """Represents one interpolation filter invocation (name + argument expressions)."""

    name: str
    args: list[ValueIR] = field(default_factory=list)


@dataclass(slots=True, init=False)
class InterpolationIR:
    """
    Represents a single interpolation within an InterpolatedStringIR.
    Extracted from ${reference:format} or {{reference}} syntax.
    """

    reference: ReferenceIR
    format: str | None = None
    filters: list[FilterCallIR] = field(default_factory=list)

    def __init__(
        self,
        *,
        reference: ReferenceIR,
        format: str | None = None,
        filters: list[FilterCallIR] | None = None,
        pipes: list[FilterCallIR] | None = None,
    ) -> None:
        selected = filters if filters is not None else pipes
        self.reference = reference
        self.format = format
        self.filters = list(selected or [])

    @property
    def pipes(self) -> list[FilterCallIR]:
        return self.filters

    @pipes.setter
    def pipes(self, value: list[FilterCallIR]) -> None:
        self.filters = list(value)


@dataclass(slots=True)
class InterpolatedStringIR(ValueIR):
    parts: list[str | InterpolationIR]


@dataclass(slots=True)
class HeredocIR(ValueIR):
    tag: str | None
    raw: bool
    terminator: str
    content: str
    interpolations: list[ReferenceIR] | None


# ---------------------------------------------------------------------------
# Provenance helpers (Batch K K.5/K.6 — Addendum 6; enforcement surfaces are
# the three persona exits per K.5-Q3).
# ---------------------------------------------------------------------------
def is_injected(value: ValueIR) -> bool:
    """Return True when ``value`` carries the ``injected`` provenance tag."""
    return getattr(value, "provenance", PROVENANCE_AUTHORED) == PROVENANCE_INJECTED


def tag_derived(value: ValueIR) -> ValueIR:
    """Deep-copy ``value`` and tag the copy as ``derived`` (Addendum 6).

    Used at lowering merge points (uses merge, profile/posture resolution)
    so derived metadata never aliases the source's authored ValueIR graph.
    """
    copied = copy.deepcopy(value)
    copied.provenance = PROVENANCE_DERIVED
    return copied


def tag_derived_mapping(mapping: Mapping[str, ValueIR]) -> dict[str, ValueIR]:
    """Deep-copy + tag every entry of ``mapping`` as ``derived``."""
    return {key: tag_derived(value) for key, value in mapping.items()}


def strip_injected_values(mapping: Mapping[str, ValueIR]) -> dict[str, ValueIR]:
    """Entry-level filter that drops top-level entries tagged ``injected``.

    Applied only at the persona exits (``build_effective_persona``,
    ``raise_persona_to_chord`` and ``RuntimeHydrationLayer``). Assembly,
    cluster and scena envelopes receive tags but are NOT stripped here
    (their unification/enforcement is ECOS-scoped, K.5-Q3).
    """
    return {key: value for key, value in mapping.items() if not is_injected(value)}


@dataclass(slots=True)
class NameVersionRef:
    """
    A reference to a persona, cluster, or assembly by name and version.
    Matches the EBNF rule: NameWithVersion ::= Name "@" Version
    """

    name: str
    version: str

    @staticmethod
    def from_string(s: str) -> NameVersionRef:
        name, version = s.split("@", 1)
        return NameVersionRef(name=name, version=version)


@dataclass(slots=True)
class UseIR:
    kind: Literal["persona", "cluster", "assembly"]
    name: str
    version: str
    alias: str


@dataclass(slots=True)
class EdgeIR:
    source: str
    target: str


@dataclass(slots=True)
class GraphDirectiveIR:
    name: str
    reference: ReferenceIR | None
    params: dict[str, ValueIR]


@dataclass(slots=True)
class EventRouteIR:
    event: str
    target: str
    source: str = "any"


@dataclass(slots=True)
class ErrorRouteIR:
    source: str
    target: str


@dataclass(slots=True)
class HookIR:
    name: str
    body: dict[str, ValueIR]


@dataclass(slots=True)
class SignalIR:
    name: str
    description: str


@dataclass(slots=True)
class NodeIR:
    id: str
    using: str | NameVersionRef
    args: dict[str, ValueIR]
    routing: dict[str, ValueIR]
    providers: dict[str, ValueIR]
    models: dict[str, ValueIR]
    execution: dict[str, ValueIR]
    memory: dict[str, ValueIR]
    generic_blocks: dict[str, dict[str, ValueIR]]
    hooks: dict[str, HookIR]
    signals: dict[str, SignalIR]


@dataclass(slots=True)
class GraphIR:
    nodes: dict[str, NodeIR]
    edges: list[EdgeIR]
    directives: list[GraphDirectiveIR]
    event_routes: list[EventRouteIR]
    error_routes: list[ErrorRouteIR]


@dataclass(slots=True)
class OverrideIR:
    target_kind: Literal["persona", "cluster"] | None
    target_name: str
    target_version: str | None
    fields: dict[str, ValueIR]


@dataclass(slots=True)
class ExpansionDependencyIR:
    category: str
    name: str
    version: str
    alias: str | None = None


@dataclass(slots=True)
class ExpansionIR:
    name: str
    version: str
    category: str
    fields: dict[str, ValueIR]
    uses: list[ExpansionDependencyIR]
    profile: str | None = None


@dataclass(slots=True)
class ProfileDefinitionIR:
    name: str
    version: str
    posture: str | None = None
    identity: dict[str, ValueIR] = field(default_factory=dict)
    governance: dict[str, ValueIR] = field(default_factory=dict)
    compatibility: dict[str, ValueIR] = field(default_factory=dict)
    metadata: dict[str, ValueIR] = field(default_factory=dict)

    def pretty(self) -> str:
        lines = [f"Profile: {self.name}@{self.version}"]
        lines.append(f"Posture: {self.posture if self.posture is not None else '<none>'}")
        lines.append("")
        lines.extend(_pretty_block("identity", self.identity))
        lines.append("")
        lines.extend(_pretty_block("governance", self.governance))
        lines.append("")
        lines.extend(_pretty_block("compatibility", self.compatibility))
        lines.append("")
        lines.extend(_pretty_block("metadata", self.metadata))
        return "\n".join(lines)


@dataclass(slots=True)
class PostureDefinitionIR:
    name: str
    version: str
    requires: dict[str, ValueIR] = field(default_factory=dict)
    forbids: dict[str, ValueIR] = field(default_factory=dict)
    defaults: dict[str, ValueIR] = field(default_factory=dict)
    compatibility: dict[str, ValueIR] = field(default_factory=dict)
    metadata: dict[str, ValueIR] = field(default_factory=dict)

    def pretty(self) -> str:
        lines = [f"Posture: {self.name}@{self.version}", ""]
        lines.extend(_pretty_block("requires", self.requires))
        lines.append("")
        lines.extend(_pretty_block("forbids", self.forbids))
        lines.append("")
        lines.extend(_pretty_block("defaults", self.defaults))
        lines.append("")
        lines.extend(_pretty_block("compatibility", self.compatibility))
        lines.append("")
        lines.extend(_pretty_block("metadata", self.metadata))
        return "\n".join(lines)


@dataclass(slots=True)
class GovernanceEnvelopeIR:
    posture_ref: str | None = None
    profiles: list[str] = field(default_factory=list)
    identity: dict[str, ValueIR] = field(default_factory=dict)
    governance: dict[str, ValueIR] = field(default_factory=dict)
    behavioral: dict[str, ValueIR] = field(default_factory=dict)
    lifecycle: dict[str, ValueIR] = field(default_factory=dict)
    forensics: dict[str, ValueIR] = field(default_factory=dict)
    ethics: dict[str, ValueIR] = field(default_factory=dict)
    compatibility: dict[str, ValueIR] = field(default_factory=dict)
    metadata: dict[str, ValueIR] = field(default_factory=dict)

    def pretty(self, *, entity_label: str | None = None) -> str:
        lines: list[str] = []
        if entity_label:
            lines.append(entity_label)
        profiles = ", ".join(self.profiles)
        lines.append(f"Profiles: [{profiles}]")
        lines.append(f"Posture: {self.posture_ref if self.posture_ref is not None else '<none>'}")
        lines.append("")
        lines.extend(_pretty_block("identity", self.identity))
        lines.append("")
        lines.extend(_pretty_block("governance", self.governance))
        lines.append("")
        lines.extend(_pretty_block("behavioral", self.behavioral))
        lines.append("")
        lines.extend(_pretty_block("lifecycle", self.lifecycle))
        lines.append("")
        lines.extend(_pretty_block("forensics", self.forensics))
        lines.append("")
        lines.extend(_pretty_block("ethics", self.ethics))
        lines.append("")
        lines.extend(_pretty_block("compatibility", self.compatibility))
        lines.append("")
        lines.extend(_pretty_block("metadata", self.metadata))
        return "\n".join(lines)


@dataclass(slots=True)
class AssemblyIR:
    name: str
    version: str
    description: str | None
    inputs: dict[str, ValueIR]
    outputs: dict[str, ValueIR]
    uses: list[UseIR]
    graph: GraphIR
    nodes: dict[str, NodeIR]
    overrides: list[OverrideIR]
    hooks: dict[str, HookIR]
    signals: dict[str, SignalIR]
    memory: dict[str, ValueIR]
    metadata: dict[str, ValueIR]
    profile: str | None = None
    profile_refs: list[str] = field(default_factory=list)
    identity: dict[str, ValueIR] = field(default_factory=dict)
    governance: dict[str, ValueIR] = field(default_factory=dict)
    compatibility: dict[str, ValueIR] = field(default_factory=dict)
    extends: str | None = None
    origins: dict[str, str] = field(default_factory=dict)
    
    # H.3.3: Deterministic merge reporting, traces and conflicts
    merge_report: dict[str, Any] = field(default_factory=lambda: {"parent_chain": [], "fragment_order": [], "override_map": {}})
    conflicts: list[dict[str, Any]] = field(default_factory=list)
    inheritance_traces: list[dict[str, Any]] = field(default_factory=list)


@dataclass(slots=True)
class PersonaIR:
    # K.2 schema contract (Batch K): the seven canonical persona surfaces are
    # cognition, config, overrides, imports, inheritance, visibility and
    # capabilities. identity/governance/compatibility/profile are K.1
    # dedicated fields: they are authored/raised under config { } (Addendum 7
    # §1) and the config dict itself MUST NOT carry extracted keys.
    # overrides["_conflicts"] is an internal-only namespace and is never
    # raised. There is deliberately no `uses` field: uses-merges resolve into
    # cognition/config at lowering (resolved form, Addendum 7 §4).
    name: str
    version: str
    cognition: dict[str, ValueIR]
    config: dict[str, ValueIR]
    profile: str | None = None
    profile_refs: list[str] = field(default_factory=list)
    identity: dict[str, ValueIR] = field(default_factory=dict)
    governance: dict[str, ValueIR] = field(default_factory=dict)
    compatibility: dict[str, ValueIR] = field(default_factory=dict)
    inheritance: dict[str, ValueIR] = field(default_factory=dict)
    visibility: dict[str, ValueIR] = field(default_factory=dict)
    imports: dict[str, ValueIR] = field(default_factory=dict)
    overrides: dict[str, ValueIR] = field(default_factory=dict)
    capabilities: dict[str, ValueIR] = field(default_factory=dict)


@dataclass(slots=True)
class ClusterIR:
    name: str
    version: str
    cognition: dict[str, ValueIR]
    config: dict[str, ValueIR]
    profile: str | None = None
    profile_refs: list[str] = field(default_factory=list)
    identity: dict[str, ValueIR] = field(default_factory=dict)
    governance: dict[str, ValueIR] = field(default_factory=dict)
    compatibility: dict[str, ValueIR] = field(default_factory=dict)
    inheritance: dict[str, ValueIR] = field(default_factory=dict)
    visibility: dict[str, ValueIR] = field(default_factory=dict)
    imports: dict[str, ValueIR] = field(default_factory=dict)
    overrides: dict[str, ValueIR] = field(default_factory=dict)
    capabilities: dict[str, ValueIR] = field(default_factory=dict)


@dataclass(slots=True)
class PersonaEffectiveIR:
    name: str
    version: str
    fields: dict[str, ValueIR]
    profile: str | None = None
    identity_metadata: dict[str, ValueIR] = field(default_factory=dict)
    governance_metadata: dict[str, ValueIR] = field(default_factory=dict)
    behavioral_metadata: dict[str, ValueIR] = field(default_factory=dict)
    lifecycle_metadata: dict[str, ValueIR] = field(default_factory=dict)
    forensics_metadata: dict[str, ValueIR] = field(default_factory=dict)
    ethical_metadata: dict[str, ValueIR] = field(default_factory=dict)
    compatibility_metadata: dict[str, ValueIR] = field(default_factory=dict)
    # K.2 persona envelope fields (Batch K): mirror the canonical PersonaIR
    # surfaces in resolved form. No uses blocks; overrides exclude the
    # internal "_conflicts" namespace. Hydration into the runtime envelope
    # is deferred to K.4 (Addendum 7 §7).
    persona_cognition: dict[str, ValueIR] = field(default_factory=dict)
    persona_config: dict[str, ValueIR] = field(default_factory=dict)
    persona_overrides: dict[str, ValueIR] = field(default_factory=dict)
    persona_imports: dict[str, ValueIR] = field(default_factory=dict)
    persona_inheritance: dict[str, ValueIR] = field(default_factory=dict)
    persona_visibility: dict[str, ValueIR] = field(default_factory=dict)
    persona_capabilities: dict[str, ValueIR] = field(default_factory=dict)
    governance_envelope: GovernanceEnvelopeIR = field(default_factory=GovernanceEnvelopeIR)

    def pretty_governance(self) -> str:
        return self.governance_envelope.pretty(entity_label=f"Persona: {self.name}@{self.version}")


@dataclass(slots=True)
class ClusterEffectiveIR:
    name: str
    version: str
    fields: dict[str, ValueIR]
    profile: str | None = None
    identity_metadata: dict[str, ValueIR] = field(default_factory=dict)
    governance_metadata: dict[str, ValueIR] = field(default_factory=dict)
    behavioral_metadata: dict[str, ValueIR] = field(default_factory=dict)
    lifecycle_metadata: dict[str, ValueIR] = field(default_factory=dict)
    forensics_metadata: dict[str, ValueIR] = field(default_factory=dict)
    ethical_metadata: dict[str, ValueIR] = field(default_factory=dict)
    compatibility_metadata: dict[str, ValueIR] = field(default_factory=dict)
    governance_envelope: GovernanceEnvelopeIR = field(default_factory=GovernanceEnvelopeIR)

    def pretty_governance(self) -> str:
        return self.governance_envelope.pretty(entity_label=f"Cluster: {self.name}@{self.version}")


@dataclass(slots=True)
class AssemblyEffectiveIR:
    name: str
    version: str
    description: str | None
    inputs: dict[str, ValueIR]
    outputs: dict[str, ValueIR]
    uses: dict[str, NameVersionRef]
    nodes: dict[str, NodeIR]
    graph: GraphIR | NormalizedGraph
    memory: dict[str, ValueIR]
    hooks: dict[str, HookIR]
    signals: dict[str, SignalIR]
    extends: str | None = None
    origins: dict[str, str] = field(default_factory=dict)
    
    # H.3.3: Deterministic merge reporting, traces and conflicts
    merge_report: dict[str, Any] = field(default_factory=lambda: {"parent_chain": [], "fragment_order": [], "override_map": {}})
    conflicts: list[dict[str, Any]] = field(default_factory=list)
    inheritance_traces: list[dict[str, Any]] = field(default_factory=list)
    metadata: dict[str, ValueIR] = field(default_factory=dict)
    profile: str | None = None
    overrides_applied: bool = True
    governance_envelope: GovernanceEnvelopeIR = field(default_factory=GovernanceEnvelopeIR)

    def pretty_governance(self) -> str:
        return self.governance_envelope.pretty(entity_label=f"Assembly: {self.name}@{self.version}")


@dataclass(slots=True)
class NormalizedGraph:
    nodes: list[str]
    edges: list[EdgeIR]
    event_routes: list[EventRouteIR]
    error_routes: list[ErrorRouteIR]
    adjacency: dict[str, list[str]]
    reverse_adjacency: dict[str, list[str]]


@dataclass(slots=True)
class AssemblyRefIR:
    """A named assembly reference within a chorus declaration."""

    alias: str
    name: str
    version: str


@dataclass(slots=True)
class RoutingIR:
    values: dict[str, ValueIR]


@dataclass(slots=True)
class ProviderConfigIR:
    values: dict[str, ValueIR]


@dataclass(slots=True)
class MemoryConfigIR:
    values: dict[str, ValueIR]


@dataclass(slots=True)
class SafetyConfigIR:
    values: dict[str, ValueIR]


@dataclass(slots=True)
class ExecutionFlagsIR:
    values: dict[str, ValueIR]


@dataclass(slots=True)
class MetadataIR:
    values: dict[str, ValueIR]


@dataclass(slots=True)
class ResourceCategoryIR:
    name: str
    entries: dict[str, ScalarIR]


@dataclass(slots=True)
class ResourcesIR:
    categories: dict[str, ResourceCategoryIR]


@dataclass(slots=True)
class IngressEntryIR:
    name: str
    fields: dict[str, ScalarIR]


@dataclass(slots=True)
class IngressIR:
    entries: dict[str, IngressEntryIR]


@dataclass(slots=True)
class ArtifactPatternIR:
    kind: str
    pattern: str


@dataclass(slots=True)
class AllowIR:
    patterns: dict[str, ArtifactPatternIR | list[ArtifactPatternIR]]


@dataclass(slots=True)
class DenyIR:
    patterns: dict[str, ArtifactPatternIR | list[ArtifactPatternIR]]


@dataclass(slots=True)
class RegistryOverlayIR:
    entries: dict[str, ScalarIR]


@dataclass(slots=True)
class RunChorusIR:
    name: str
    version: str


@dataclass(slots=True)
class InvocationIR:
    kind: Literal["tool", "persona", "cluster", "memory", "custom"]
    target: str
    arguments: dict[str, ValueIR] = field(default_factory=dict)
    source_order: int = 0
    # J.3 (4A.4/4B.3): DSL surface identifier vs provider canonical target.
    # ``dsl_name`` is the CapitalCase DSL invocation name (e.g. ``FileRead``);
    # ``target`` is the provider canonical ID (e.g. ``file_read``). For legacy
    # snake_case DSL, ``dsl_name`` equals ``target`` (deprecated surface).
    dsl_name: str | None = None
    # WS6-C: authored stage-member alias (``persona X@v as alias``). None for
    # unaliased rows; carried unchanged into runtime and provenance.
    alias: str | None = None
    # J.2/J.3 determinism metadata (IR-internal, not emitted as source syntax):
    seq: int = 0  # Deterministic action sequence number (ORD-3, ORD-4)
    logical_tick: int = 0  # Logical-clock tick at action dispatch (TS-1)


@dataclass(slots=True)
class TransitionIR:
    kind: Literal["goto", "when", "on_error"]
    target_stage: str
    predicate: str | None = None
    source_order: int = 0
    origin: str | None = None


@dataclass(slots=True)
class WithBlockIR:
    """IR for aggregate with-blocks that scope invocations to specific personas."""
    target: str  # Persona name (e.g., "PersonaA", "PersonaB") or "_all" for all personas
    invocations: list[InvocationIR] = field(default_factory=list)
    source_order: int = 0
    # WS-LE LE-M3 (COMMISSION §12): the persona roster this with-block fans
    # out over, resolved at effective-IR lowering against the programme's
    # authored persona declarations (the SAME authoritative registry the
    # accepted WS5-A persona-carriage contract resolves name-only rows
    # against). Each entry is {"name": <str>, "version": <str>} in
    # deterministic (name, version) order; an explicit target resolves to a
    # singleton roster, "_all" to every authored persona. Zero matches for an
    # explicit target, ambiguous multi-version matches and an empty "_all"
    # roster fail loudly at lowering (no silent result loss). Carried
    # additively: with-blocks lowered before LE-M3 keep an empty roster and
    # remain runtime-rejected as unsupported (loud materialisation gate).
    persona_roster: list[dict[str, str]] = field(default_factory=list)


@dataclass(slots=True)
class StageGovernanceIR:
    metadata: dict[str, ValueIR] = field(default_factory=dict)


@dataclass(slots=True)
class DependencyEdgeIR:
    """Typed dependency edge for wait-list and barrier semantics (ORD-13…ORD-16).

    ``wait_for: list[str]`` is retained as a derived convenience view over these
    edges for backward compatibility.
    """

    target_stage: str  # Stage name to wait for
    seq: int = 0  # Deterministic edge sequence number
    barrier: bool = True  # Barrier semantics (ORD-14)
    source_order: int = 0


@dataclass(slots=True)
class ConcurrencyDeterminismIR:
    """Concurrency determinism scoring metadata (SC-1…SC-7)."""

    expected_runs: int = 0
    expected_unique_hashes: int = 1
    determinism_score: float = 1.0
    violations: list[str] = field(default_factory=list)  # e.g. "concurrency_determinism_violation"


@dataclass(slots=True)
class StageIR:
    id: str
    name: str
    invocations: list[InvocationIR] = field(default_factory=list)
    transitions: list[TransitionIR] = field(default_factory=list)
    governance: StageGovernanceIR | None = None
    source_order: int = 0
    # Metadata for raising (G.2.4-G.2.6):
    implicit_next: bool = False  # Goto to next stage was elided in lowering
    original_transitions_count: int = 0  # Track explicit transitions in source
    # Metadata for raising (G.2-C):
    implicit_when_true: bool = False  # "when true" transition was elided
    implicit_error_fallback: bool = False  # "on_error" fallback to global handler
    implicit_self_loop: bool = False  # "goto self" was elided (no side effects)
    # G.3: Parallel, wait, aggregate semantics
    parallel_mode: bool = False  # Stage has parallel qualifier (> parallel)
    parallel_actions: list[InvocationIR] = field(default_factory=list)  # Invocations in > parallel {...} block
    wait_for: list[str] = field(default_factory=list)  # Stage names to wait for (> wait A, B, C)
    aggregate_mode: bool = False  # Stage aggregates results (> aggregate)
    # G.4: With-blocks for aggregate stages
    with_blocks: list[WithBlockIR] = field(default_factory=list)  # Aggregate with-blocks (with <persona> {...})
    origin: str | None = None
    # G.5: Timeout, freeze, continue, partial semantics for parallel stages
    timeout_ms: int | None = None  # Timeout in milliseconds (only for parallel stages)
    timeout_mode: str | None = None  # Timeout mode: "continue", "partial", or "freeze"
    # J.2/J.3 determinism metadata (IR-internal, not emitted as source syntax):
    seq: int = 0  # Deterministic stage sequence number (ORD-1)
    canonical_order: int = 0  # Canonical topological order index (ORD-20)
    logical_tick: int = 0  # Logical-clock tick at stage dispatch (TS-1)
    # J.3 first-class concurrency qualifiers:
    parallel_strategy: str | None = None  # > parallel strategy <name>
    deterministic: bool = False  # > deterministic (determinism-critical assertion)
    barrier_stages: list[str] = field(default_factory=list)  # > barrier <stage> (J.3)
    dependency_edges: list[DependencyEdgeIR] = field(default_factory=list)  # Typed edges (ORD-13…16)
    replay_metadata: dict[str, ValueIR] = field(default_factory=dict)  # RPL-1…RPL-8
    # J.3 explicit stage typing (4B.4): populated from explicit anchors, never inferred.
    stage_type: str = "custom"  # persona | cluster | custom | memory | tool
    # WS6-C (PPRST, WS6C-DES-D02/D17): per-stage Persistent, Predicate-Ready
    # Resolution Symbol Table — the immutable Effective IR resolution contract
    # mapping the authoritative WS-3 member reference key to its symbol,
    # resolution contract (resolver identity, exact-reference query, reserved
    # predicate fields, dormant selection policy), single candidate, binding
    # (logical member ID, selected registry object, reserved execution
    # binding) and recovery fields. Populated at effective-IR construction
    # from the stage's persona-kind invocation rows; deep-copied with the
    # stage; additive and behaviour-neutral (empty for stages without
    # persona members). Execution-specific resolution evidence is recorded
    # outside this immutable contract (WS6C-DES-D21).
    member_resolution_table: dict[str, Any] = field(default_factory=dict)
    # WS6-D D2-L3 (COMMISSION-02 §8, IMP-04): immutable lexical ``let``
    # bindings declared in the stage body, in source order. The ordered list
    # is the stage-kind lexical scope (shadowing and branch scopes arrive at
    # D2-L4); bindings are immutable within the scope and evaluated before any
    # invocation row. Carried additively: stages without bindings keep their
    # exact prior shape. Deep-copied with the stage at effective-IR
    # construction; never mutates PPRST Registry identity resolution.
    binding_decls: list[BindingDeclIR] = field(default_factory=list)
    # WS6-D D2-L4 (COMMISSION-02 §§9–11, IMP-07): conditional execution
    # statements declared in the stage body, in source order. Each conditional
    # carries its typed condition operand and its (already validated) then /
    # else branch statement lists; the runtime pre-pass evaluates the
    # condition BEFORE any invocation row and executes exactly one branch via
    # the existing sequential invocation-row loop (no second scheduler).
    # Carried additively: stages without conditionals keep their exact prior
    # shape. Deep-copied with the stage at effective-IR construction.
    if_statements: list[ConditionalIR] = field(default_factory=list)
    # WS-LE LE-M3 (COMMISSION §11): bounded for-each iteration statements
    # declared in the stage body, in source order. Each statement carries its
    # typed collection operand, the immutable current-item (and optional
    # ordinal) binding names, and its validated in-source-order body list
    # (invocations, bindings, nested for-each only). The runtime pre-pass
    # resolves the collection, verifies finite iterability, enforces the
    # iteration ceiling and executes the body per iteration through the same
    # governed sequential invocation machinery (no second scheduler, no
    # mutable loop-carried state). Carried additively: stages without
    # for-each statements keep their exact prior shape. Deep-copied with the
    # stage at effective-IR construction.
    foreach_blocks: list[ForEachIR] = field(default_factory=list)


@dataclass(slots=True)
class BranchIR:
    """WS6-D D2-L4 (COMMISSION-02 §§9–11, IMP-07): one validated branch of a
    conditional statement.

    ``statements`` is the branch's in-source-order statement list: immutable
    ``let`` bindings (BindingDeclIR), invocation rows (InvocationIR) and
    nested conditionals (ConditionalIR). Branch lexical scope = stage scope ∪
    enclosing branch scopes; the runtime materialises this as a child
    LexicalScope of the stage scope.
    """

    statements: list["BindingDeclIR | InvocationIR | ConditionalIR"] = field(
        default_factory=list
    )


@dataclass(slots=True)
class ConditionalIR:
    """WS6-D D2-L4 (COMMISSION-02 §§9–11, IMP-07): one ``if`` / ``else``
    statement carried on its stage scope.

    ``condition`` carries the validated typed operand dict
    (literal/reference/expression) — the same canonical operand
    representation used by BindingDeclIR.value and DependencyIR.predicate —
    evaluated at runtime against the stage lexical scope through the single
    WS-3 resolver chain. Only Boolean conditions are admissible at evaluation
    (no implicit truthiness). ``else_branch`` is None when no ``else`` block
    is authored; an unselected absent else branch executes nothing.
    """

    condition: dict[str, Any]
    then_branch: BranchIR
    else_branch: BranchIR | None = None
    source_order: int = 0


@dataclass(slots=True)
class ForEachIR:
    """WS-LE LE-M3 (COMMISSION §11): one bounded ``for each`` iteration
    statement carried on its stage scope.

    ``collection`` carries the validated typed operand dict
    (literal/reference/expression) — the same canonical operand
    representation used by BindingDeclIR.value and ConditionalIR.condition —
    resolved at runtime through the single WS-3 resolver chain and verified
    finite/iterable before the loop runs. ``item_name`` (and the optional
    ``ordinal_name``) are bound immutably in a child lexical scope per
    iteration; ``body`` is the loop body's validated in-source-order
    statement list (invocations, bindings, nested for-each only — the
    grammar makes other loop-body statement kinds impossible).
    """

    item_name: str
    collection: dict[str, Any]
    body: list["BindingDeclIR | InvocationIR | ForEachIR"] = field(default_factory=list)
    ordinal_name: str | None = None
    source_order: int = 0


@dataclass(slots=True)
class BindingDeclIR:
    """WS6-D D2-L3 (COMMISSION-02 §8, IMP-04/LANG-D11): one immutable lexical
    ``let`` binding carried on its stage scope.

    WS-LE LE-M2: the same IR row also carries ``define`` publications via the
    additive ``kind`` field ('let' | 'define'). The ``'let'`` default keeps
    every pre-existing constructor call and serialised shape byte-identical.
    Publication semantics (single-assignment execution-scoped namespace) are
    enforced at the runtime seam, not here — this field is carriage only.

    ``value`` carries the validated typed operand dict (literal/reference/
    expression) following the accepted D2-L2 DependencyIR.predicate carriage
    precedent — one canonical operand representation through IR → ScenaAST
    materialisation → runtime evaluation, so the typed carriage cannot diverge
    from the evaluated payload. LexicalScopeIR remains the declared scope model
    for branch-scope chaining (D2-L4); at D2-L3 the stage's in-source-order
    declaration list IS the single stage-kind lexical scope.
    """

    name: str
    value: dict[str, Any]
    source_order: int = 0
    kind: str = "let"


@dataclass(slots=True, init=False)
class DependencyIR:
    """A typed dependency reference within a chorus/scena uses block.

    Backward compatibility:
    - Accepts either ``dependency_type=...`` (current) or ``kind=...`` (legacy).
    - ``alias`` is optional for call sites that do not require aliasing.
    """

    dependency_type: str
    name: str
    version: str
    alias: str
    # WS6-D D2-L2 (COMMISSION-02 §7, IMP-02/IMP-03, LANG-D03): predicate
    # filtering and versioned selection-policy carriage on uses entries. Both
    # default to None so classic (unfiltered) entries keep their existing IR
    # shape byte-for-byte. ``predicate`` carries the typed expression operand
    # dict produced by the AST visitor (literal/reference/expression); the
    # evaluation contract lives in chorais/runtime/uses_resolution.py and
    # never rewrites candidate identity. ``select_policy`` carries the
    # canonically unquoted versioned policy reference string ("name@version");
    # carriage is not execution — policy execution remains D3-deferred.
    predicate: dict[str, Any] | None = None
    select_policy: str | None = None

    def __init__(
        self,
        dependency_type: str | None = None,
        name: str = "",
        version: str = "",
        alias: str = "",
        *,
        kind: str | None = None,
        predicate: dict[str, Any] | None = None,
        select_policy: str | None = None,
    ) -> None:
        resolved_type = dependency_type if dependency_type is not None else kind
        if resolved_type is None:
            raise TypeError("DependencyIR requires 'dependency_type' (or legacy alias 'kind')")
        self.dependency_type = resolved_type
        self.name = name
        self.version = version
        self.alias = alias
        self.predicate = predicate
        self.select_policy = select_policy

    @property
    def kind(self) -> str:
        """Legacy alias for dependency_type."""
        return self.dependency_type


@dataclass(slots=True)
class ChorusIR:
    """IR for a top-level chorus declaration."""

    name: str
    version: str
    assemblies: dict[str, AssemblyRefIR] = field(default_factory=dict)
    routing: RoutingIR | None = None
    providers: ProviderConfigIR | None = None
    memory: MemoryConfigIR | None = None
    safety: SafetyConfigIR | None = None
    execution: ExecutionFlagsIR | None = None
    uses: list[DependencyIR] = field(default_factory=list)
    metadata: MetadataIR | None = None
    profile_refs: list[str] = field(default_factory=list)
    identity: dict[str, ValueIR] = field(default_factory=dict)
    governance: dict[str, ValueIR] = field(default_factory=dict)
    compatibility: dict[str, ValueIR] = field(default_factory=dict)
    # J.2/J.3 concurrency determinism metadata (SC-1…SC-7):
    concurrency_determinism: ConcurrencyDeterminismIR = field(default_factory=ConcurrencyDeterminismIR)


@dataclass(slots=True)
class ChorusEffectiveIR:
    """Fully resolved IR for a chorus declaration, suitable for execution planning."""

    name: str
    version: str
    assemblies: dict[str, AssemblyEffectiveIR]
    routing: dict[str, ValueIR] = field(default_factory=dict)
    providers: dict[str, ValueIR] = field(default_factory=dict)
    memory: dict[str, ValueIR] = field(default_factory=dict)
    safety: dict[str, ValueIR] = field(default_factory=dict)
    execution: dict[str, ValueIR] = field(default_factory=dict)
    uses: list[DependencyIR] = field(default_factory=list)
    metadata: dict[str, ValueIR] = field(default_factory=dict)
    identity_metadata: dict[str, ValueIR] = field(default_factory=dict)
    governance_metadata: dict[str, ValueIR] = field(default_factory=dict)
    behavioral_metadata: dict[str, ValueIR] = field(default_factory=dict)
    lifecycle_metadata: dict[str, ValueIR] = field(default_factory=dict)
    forensics_metadata: dict[str, ValueIR] = field(default_factory=dict)
    ethical_metadata: dict[str, ValueIR] = field(default_factory=dict)
    compatibility_metadata: dict[str, ValueIR] = field(default_factory=dict)
    governance_envelope: GovernanceEnvelopeIR = field(default_factory=GovernanceEnvelopeIR)

    def pretty_governance(self) -> str:
        return self.governance_envelope.pretty(entity_label=f"Chorus: {self.name}@{self.version}")


# ── Effective mirrors — consolidated re-typings (R-D P4.2, Batch M) ─────────
# These names are field-identical re-typings of the authored config/value twins
# declared above (canonicality-matrix §2.11: pure adapter classes). They are
# retained as explicit aliases so every construction site, isinstance check and
# ``__all__`` export keeps working while a single declaration owns the shape
# (M-R3: one implementation, one authority). Runtime reads these surfaces
# value-level through ``ScenaEffectiveIR`` fields, so no behavioural change.
ResourceCategoryEffectiveIR = ResourceCategoryIR
ResourcesEffectiveIR = ResourcesIR
ProviderConfigEffectiveIR = ProviderConfigIR
MemoryConfigEffectiveIR = MemoryConfigIR
SafetyEffectiveIR = SafetyConfigIR
IngressEntryEffectiveIR = IngressEntryIR
IngressEffectiveIR = IngressIR
AllowEffectiveIR = AllowIR
DenyEffectiveIR = DenyIR
RegistryOverlayEffectiveIR = RegistryOverlayIR
RunChorusEffectiveIR = RunChorusIR


@dataclass(slots=True)
class ScenaArtifactGraphEffectiveIR:
    personas: list[str] = field(default_factory=list)
    clusters: list[str] = field(default_factory=list)
    assemblies: list[str] = field(default_factory=list)
    choruses: list[str] = field(default_factory=list)


@dataclass(slots=True)
class ScenaEffectiveIR:
    name: str
    version: str
    extends: str | None = None
    origins: dict[str, str] = field(default_factory=dict)
    resources: ResourcesEffectiveIR = field(default_factory=lambda: ResourcesEffectiveIR(categories={}))
    providers: ProviderConfigEffectiveIR = field(default_factory=lambda: ProviderConfigEffectiveIR(values={}))
    memory: MemoryConfigEffectiveIR = field(default_factory=lambda: MemoryConfigEffectiveIR(values={}))
    safety: SafetyEffectiveIR = field(default_factory=lambda: SafetyEffectiveIR(values={}))
    ingress: IngressEffectiveIR = field(default_factory=lambda: IngressEffectiveIR(entries={}))
    allow: AllowEffectiveIR = field(default_factory=lambda: AllowEffectiveIR(patterns={}))
    deny: DenyEffectiveIR = field(default_factory=lambda: DenyEffectiveIR(patterns={}))
    registry: RegistryOverlayEffectiveIR = field(default_factory=lambda: RegistryOverlayEffectiveIR(entries={}))
    run: RunChorusEffectiveIR = field(default_factory=lambda: RunChorusEffectiveIR(name="", version=""))
    stages: dict[str, StageIR] = field(default_factory=dict)
    entry_stage: str | None = None
    uses: list[DependencyIR] = field(default_factory=list)
    artifact_graph: ScenaArtifactGraphEffectiveIR = field(default_factory=ScenaArtifactGraphEffectiveIR)
    metadata: dict[str, ValueIR] = field(default_factory=dict)
    governance_envelope: GovernanceEnvelopeIR = field(default_factory=GovernanceEnvelopeIR)
    
    # H.3.3: Deterministic merge reporting, traces and conflicts
    merge_report: dict[str, Any] = field(default_factory=lambda: {"parent_chain": [], "fragment_order": [], "override_map": {}})
    conflicts: list[dict[str, Any]] = field(default_factory=list)
    inheritance_traces: list[dict[str, Any]] = field(default_factory=list)
    # J.2/J.3 concurrency determinism metadata (propagated through effective-IR):
    stage_order: list[str] = field(default_factory=list)  # Canonical stage order (ORD-20)
    concurrency_determinism: ConcurrencyDeterminismIR = field(default_factory=ConcurrencyDeterminismIR)  # SC-1…SC-7
    replay_metadata: dict[str, ValueIR] = field(default_factory=dict)  # RPL-1…RPL-8

    def pretty_governance(self) -> str:
        return self.governance_envelope.pretty(entity_label=f"Scena: {self.name}@{self.version}")


@dataclass(slots=True)
class ScenaIR:
    """IR for a top-level scena declaration."""

    name: str
    version: str
    extends: str | None = None
    origins: dict[str, str] = field(default_factory=dict)
    resources: ResourcesIR = field(default_factory=lambda: ResourcesIR(categories={}))
    providers: ProviderConfigIR = field(default_factory=lambda: ProviderConfigIR(values={}))
    memory: MemoryConfigIR = field(default_factory=lambda: MemoryConfigIR(values={}))
    safety: SafetyConfigIR = field(default_factory=lambda: SafetyConfigIR(values={}))
    ingress: IngressIR = field(default_factory=lambda: IngressIR(entries={}))
    allow: AllowIR = field(default_factory=lambda: AllowIR(patterns={}))
    deny: DenyIR = field(default_factory=lambda: DenyIR(patterns={}))
    registry: RegistryOverlayIR = field(default_factory=lambda: RegistryOverlayIR(entries={}))
    run: RunChorusIR = field(default_factory=lambda: RunChorusIR(name="", version=""))
    stages: dict[str, StageIR] = field(default_factory=dict)
    entry_stage: str | None = None
    uses: list[DependencyIR] = field(default_factory=list)
    metadata: MetadataIR = field(default_factory=lambda: MetadataIR(values={}))
    profile_refs: list[str] = field(default_factory=list)
    identity: dict[str, ValueIR] = field(default_factory=dict)
    governance: dict[str, ValueIR] = field(default_factory=dict)
    compatibility: dict[str, ValueIR] = field(default_factory=dict)
    # WS3-D D5 (Option B): scena-level declared composition outputs, mirroring
    # AssemblyIR.outputs. Resolved/lowered into staged-scena output_bindings by the
    # run bootstrap; output declaration never implies memory persistence.
    outputs: dict[str, ValueIR] = field(default_factory=dict)
    # Metadata for raising (G.2.5):
    implicit_entry: bool = False  # Entry stage was inferred (not explicit)
    
    # H.3.3: Deterministic merge reporting, traces and conflicts
    merge_report: dict[str, Any] = field(default_factory=lambda: {"parent_chain": [], "fragment_order": [], "override_map": {}})
    conflicts: list[dict[str, Any]] = field(default_factory=list)
    inheritance_traces: list[dict[str, Any]] = field(default_factory=list)
    # Metadata for raising (G.2-C):
    block_presence: dict[str, Literal["explicit", "empty", "implicit"]] = field(
        default_factory=dict
    )  # Track whether each scena block was explicit, empty, or implicitly omitted
    # J.2/J.3 concurrency determinism metadata:
    stage_order: list[str] = field(default_factory=list)  # Canonical stage order (ORD-20)
    concurrency_determinism: ConcurrencyDeterminismIR = field(default_factory=ConcurrencyDeterminismIR)  # SC-1…SC-7
    replay_metadata: dict[str, ValueIR] = field(default_factory=dict)  # RPL-1…RPL-8


@dataclass(slots=True)
class ChordFileIR:
    """
    Root container for all top-level declarations in a Chord file.
    Addresses audit gap #1: missing root container for multiple declarations.
    """

    personas: dict[str, PersonaIR]
    clusters: dict[str, ClusterIR]
    assemblies: dict[str, AssemblyIR]
    profiles: dict[str, ProfileDefinitionIR] = field(default_factory=dict)
    postures: dict[str, PostureDefinitionIR] = field(default_factory=dict)
    expansions: dict[str, ExpansionIR] = field(default_factory=dict)
    choruses: dict[str, ChorusIR] = field(default_factory=dict)
    scenas: dict[str, ScenaIR] = field(default_factory=dict)


__all__ = [
    "AssemblyIR",
    "AssemblyRefIR",
    "ArtifactPatternIR",
    "BooleanIR",
    "ChordFileIR",
    "ChorusEffectiveIR",
    "ChorusIR",
    "ClusterEffectiveIR",
    "ClusterIR",
    "ConcurrencyDeterminismIR",
    "DependencyEdgeIR",
    "DependencyIR",
    "EdgeIR",
    "ExecutionFlagsIR",
    "ExpansionDependencyIR",
    "ExpansionIR",
    "AssemblyEffectiveIR",
    "ErrorRouteIR",
    "EventRouteIR",
    "GraphDirectiveIR",
    "GraphIR",
    "GovernanceEnvelopeIR",
    "HeredocIR",
    "HookIR",
    "InterpolatedStringIR",
    "InterpolationIR",
    "IngressEntryIR",
    "ListIR",
    "MapIR",
    "MemoryConfigIR",
    "MetadataIR",
    "NameVersionRef",
    "NodeIR",
    "NormalizedGraph",
    "NullIR",
    "NumberIR",
    "OverrideIR",
    "FilterCallIR",
    "PostureDefinitionIR",
    "PersonaEffectiveIR",
    "PersonaIR",
    "ProfileDefinitionIR",
    "ProviderConfigIR",
    "ReferenceIR",
    "ResourceCategoryEffectiveIR",
    "ResourceCategoryIR",
    "ResourcesEffectiveIR",
    "RegistryOverlayIR",
    "RegistryOverlayEffectiveIR",
    "ResourcesIR",
    "RunChorusEffectiveIR",
    "RunChorusIR",
    "RoutingIR",
    "InvocationIR",
    "ScenaArtifactGraphEffectiveIR",
    "ScenaEffectiveIR",
    "SafetyConfigIR",
    "SafetyEffectiveIR",
    "ScenaIR",
    "ScalarIR",
    "SignalIR",
    "StageGovernanceIR",
    "StageIR",
    "StringIR",
    "TransitionIR",
    "UseIR",
    "ProviderConfigEffectiveIR",
    "MemoryConfigEffectiveIR",
    "IngressEntryEffectiveIR",
    "IngressEffectiveIR",
    "AllowEffectiveIR",
    "DenyEffectiveIR",
    "AllowIR",
    "DenyIR",
    "IngressIR",
    "ValueIR",
    "WithBlockIR",
]
