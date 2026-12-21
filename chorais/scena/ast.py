"""Scena semantic AST contracts (X.5.0.1)."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
import copy
import json
from types import MappingProxyType
from typing import Any, Mapping

from chord.ir.types import (
    BindingDeclIR,
    BooleanIR,
    ConditionalIR,
    ForEachIR,
    HeredocIR,
    InterpolatedStringIR,
    InvocationIR,
    NullIR,
    NumberIR,
    ScenaEffectiveIR,
    StringIR,
)

# NOTE (WS-1): ENTRY_STAGE_METADATA_KEY is imported lazily inside
# from_effective_ir. A module-level import creates a genuine import cycle
# (ast -> canonical -> expansion -> validated -> ast) that only stays latent
# when consumers happen to import canonical first. Do not hoist it.

# EBC-1A (WS-1, D6 Area 1a/1c): L1 effective-IR fields wired into runtime
# consumption (providers/memory/entry_stage) versus carried into the recorded
# materialisation block. Recorded fields are dispositioned DEFERRED-AUTHORISED
# in the machine-checkable conformance artefact; none is silently discarded.
_RECORDED_MATERIALISATION_FIELDS = (
    "safety",
    "ingress",
    "allow",
    "deny",
    "resources",
    "artifact_graph",
    "governance_envelope",
    "stage_order",
    "concurrency_determinism",
    "replay_metadata",
)


def _freeze_mapping(value: Mapping[str, Any] | dict[str, Any]) -> Mapping[str, Any]:
    return MappingProxyType(dict(value))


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

    Literal string parts pass through; interpolation parts render the
    dotted reference path inside the authored ``${...}`` marker (a
    ``:format`` suffix is appended when authored, and authored filter
    calls render in pipe form — WS3-C, byte-mirrored with
    ``chorais/runtime/hydration.py``). Deterministic and JSON-safe.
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


def _memory_scopes_from_authored_block(memory_values: dict[str, Any]) -> dict[str, Any]:
    """Normalise an authored top-level ``memory{}`` block into the canonical
    scope-keyed ``memory_scopes`` shape the runtime context builder consumes
    (mirrors ``chord/bootstrap/assembly_lowering.py::_memory_scopes_metadata``).

    Slot defaults mirror assembly lowering: ``scope="session"``,
    ``writable=True``. Authored slot keys beyond scope/writable are carried
    through losslessly (superset of the assembly shape) — never silently
    discarded. Slot names are visited in sorted order for determinism.
    """
    scopes: dict[str, Any] = {}
    for slot_name in sorted(memory_values.keys()):
        slot = memory_values[slot_name] if isinstance(memory_values[slot_name], dict) else {}
        scope = "session"
        writable = True
        extra: dict[str, Any] = {}
        for key, value in slot.items():
            if key == "scope":
                scope = str(value) if value is not None else scope
            elif key == "writable":
                writable = bool(value)
            else:
                extra[key] = value
        scopes.setdefault(scope, {"slots": {}})
        scopes[scope]["slots"][slot_name] = {"writable": writable, **extra}
    return scopes


def _to_python_value(value: Any) -> Any:
    # EBC-1A (WS-1, D6 Area 2a): unresolved interpolation/heredoc IR must not
    # leak raw dataclass objects into stage config (the audit's raw-IR-object
    # leak, ast.py:14-33). Fully resolved interpolations arrive as StringIR
    # (handled by the .value branch below); a surviving InterpolatedStringIR
    # is SERIALISED to its authored ``${...}`` string form rather than raised:
    # the accepted query-parameter pathway (HITL-2.0 Batch A,
    # tests/unit/test_query_propagation_x10.py over
    # tests/fixtures/chorus/full.chord) legitimately carries unresolved
    # interpolations through materialisation for downstream resolution, and a
    # raise would break that accepted suite. A raw heredoc (no interpolations)
    # is a faithful literal and materialises its content; a heredoc carrying
    # interpolations has no observed legitimate carriage pathway and fails
    # loudly instead.
    if isinstance(value, InterpolatedStringIR):
        return "".join(_render_interpolation_part(part) for part in value.parts)
    if isinstance(value, HeredocIR):
        if value.interpolations is not None:
            raise ValueError(
                "Heredoc IR with unresolved interpolations cannot be "
                "materialised into scena stage config (EBC-1A: no silent "
                "raw-IR leakage)"
            )
        return value.content
    if hasattr(value, "value"):
        return _to_python_value(getattr(value, "value"))
    if hasattr(value, "entries") and isinstance(getattr(value, "entries"), dict):
        return {
            key: _to_python_value(item)
            for key, item in getattr(value, "entries").items()
        }
    if hasattr(value, "items") and isinstance(getattr(value, "items"), list):
        return [_to_python_value(item) for item in getattr(value, "items")]
    if isinstance(value, dict):
        return {key: _to_python_value(item) for key, item in value.items()}
    if isinstance(value, list):
        return [_to_python_value(item) for item in value]
    if isinstance(value, tuple):
        return tuple(_to_python_value(item) for item in value)
    return value


def _branch_invocation_payload(invocation: InvocationIR) -> dict[str, Any]:
    """WS6-D D2-L4 (COMMISSION-02 §10): materialise one branch invocation row
    into the same tagged payload shape the direct-row carriage emits, with the
    EBC-1B authored provider selection popped onto the payload (per-row
    precedence preserved; the stage-level default binding is unaffected).
    """
    arguments_payload = {
        key: _to_python_value(invocation.arguments[key])
        for key in sorted(invocation.arguments)
    }
    payload: dict[str, Any] = {
        "type": "invocation",
        "kind": invocation.kind,
        "target": invocation.target,
        "arguments": arguments_payload,
        "source_order": invocation.source_order,
    }
    if invocation.kind == "tool" and "provider_id" in arguments_payload:
        payload["provider_id"] = arguments_payload.pop("provider_id")
    return payload


def _branch_statement_payload(statement: Any) -> dict[str, Any]:
    """WS6-D D2-L4 (COMMISSION-02 §10): materialise one branch statement into
    its tagged runtime-consumable payload (binding_decl / invocation /
    nested if_statement), preserving in-source-order carriage.
    """
    if isinstance(statement, ConditionalIR):
        return _conditional_statement_payload(statement)
    if isinstance(statement, BindingDeclIR):
        return {
            "type": "binding_decl",
            "name": statement.name,
            "value": copy.deepcopy(statement.value),
            "source_order": statement.source_order,
        }
    if isinstance(statement, InvocationIR):
        return _branch_invocation_payload(statement)
    raise ValueError(
        "scena.materialisation.unsupported_branch_statement: branch "
        f"statement {type(statement).__name__} has no D2-L4 materialisation "
        "contract (EBC-1: no silent executable-construct disappearance)."
    )


def _conditional_statement_payload(conditional: ConditionalIR) -> dict[str, Any]:
    """WS6-D D2-L4 (COMMISSION-02 §10): materialise one ConditionalIR into
    the tagged ``if_statement`` payload the runtime conditional pre-pass
    consumes. The typed condition operand dict is deep-copied unchanged;
    ``else_branch`` is emitted only when authored (add-only discipline — an
    absent else stays absent rather than materialising as an empty branch).
    """
    payload: dict[str, Any] = {
        "type": "if_statement",
        "condition": copy.deepcopy(conditional.condition),
        "then_branch": [
            _branch_statement_payload(statement)
            for statement in conditional.then_branch.statements
        ],
        "source_order": conditional.source_order,
    }
    if conditional.else_branch is not None:
        payload["else_branch"] = [
            _branch_statement_payload(statement)
            for statement in conditional.else_branch.statements
        ]
    return payload


def _walk_conditional_tool_targets(conditional_payloads: list[dict[str, Any]]) -> list[str]:
    """WS6-D D2-L4: collect branch tool-invocation targets in walk order
    (then branch before else branch, depth-first through nested conditionals)
    so the stage-level ``tool_ids`` admission carriage covers branch rows.
    """
    targets: list[str] = []

    def _walk_statements(statements: list[dict[str, Any]]) -> None:
        for statement in statements:
            if statement.get("type") == "invocation":
                if statement.get("kind") == "tool":
                    target = statement.get("target")
                    if target and target not in targets:
                        targets.append(target)
            elif statement.get("type") == "if_statement":
                _walk_statements(statement.get("then_branch") or [])
                _walk_statements(statement.get("else_branch") or [])

    for payload in conditional_payloads:
        _walk_statements(payload.get("then_branch") or [])
        _walk_statements(payload.get("else_branch") or [])
    return targets


def _scena_binding_decl_payload(decl: Any) -> dict[str, Any]:
    """WS-LE LE-M2: materialise one stage binding declaration, add-only.

    Historical contract (WS6-D D2-L3): the fixed-key dict
    ``{type, name, value, source_order}`` is byte-identical for ``let``.
    ``define`` declarations (``BindingDeclIR.kind == 'define'``) carry the
    additional ``kind`` key so the runtime publication seam can distinguish
    the authored construct — without it the materialisation would silently
    degrade a define to a let (EBC-1 class failure)."""
    payload = {
        "type": "binding_decl",
        "name": decl.name,
        "value": copy.deepcopy(decl.value),
        "source_order": decl.source_order,
    }
    if getattr(decl, "kind", "let") == "define":
        payload["kind"] = "define"
    return payload


def _foreach_statement_payload(statement: Any) -> dict[str, Any]:
    """WS-LE LE-M3 (COMMISSION §11): materialise one ``for each`` loop-body
    statement into its tagged runtime-consumable payload (binding_decl /
    invocation / nested foreach_block), preserving in-source-order carriage.
    """
    if isinstance(statement, BindingDeclIR):
        return _scena_binding_decl_payload(statement)
    if isinstance(statement, InvocationIR):
        return _branch_invocation_payload(statement)
    if isinstance(statement, ForEachIR):
        return _foreach_block_payload(statement)
    raise ValueError(
        "scena.materialisation.unsupported_foreach_statement: loop-body "
        f"statement {type(statement).__name__} has no LE-M3 materialisation "
        "contract (EBC-1: no silent executable-construct disappearance)."
    )


def _foreach_block_payload(block: ForEachIR) -> dict[str, Any]:
    """WS-LE LE-M3 (COMMISSION §11): materialise one ``ForEachIR`` into the
    tagged ``foreach_block`` payload the runtime bounded-iteration pre-pass
    consumes. The validated typed collection operand dict is deep-copied
    unchanged; ``ordinal_name`` is emitted only when authored (add-only
    discipline).
    """
    payload: dict[str, Any] = {
        "type": "foreach_block",
        "item_name": block.item_name,
        "collection": copy.deepcopy(block.collection),
        "body": [
            _foreach_statement_payload(statement) for statement in block.body
        ],
        "source_order": block.source_order,
    }
    if block.ordinal_name:
        payload["ordinal_name"] = block.ordinal_name
    return payload


def _with_block_payload(block: Any) -> dict[str, Any]:
    """WS-LE LE-M3 (COMMISSION §12): materialise one roster-bearing
    ``WithBlockIR`` into the tagged ``with_block`` payload the runtime
    persona fan-out pre-pass consumes. The lowering-resolved persona roster
    is deep-copied unchanged; block invocations keep their authored order.
    """
    return {
        "type": "with_block",
        "target": block.target,
        "persona_roster": copy.deepcopy(block.persona_roster),
        "invocations": [
            _branch_invocation_payload(invocation)
            for invocation in block.invocations
        ],
        "source_order": block.source_order,
    }


def _walk_foreach_tool_targets(foreach_payloads: list[dict[str, Any]]) -> list[str]:
    """WS-LE LE-M3: collect loop-body tool-invocation targets in walk order
    (depth-first through nested foreach blocks) so the stage-level
    ``tool_ids`` admission carriage covers per-iteration executions too.
    """
    targets: list[str] = []

    def _walk_statements(statements: list[dict[str, Any]]) -> None:
        for statement in statements:
            if statement.get("type") == "invocation":
                if statement.get("kind") == "tool":
                    target = statement.get("target")
                    if target and target not in targets:
                        targets.append(target)
            elif statement.get("type") == "foreach_block":
                _walk_statements(statement.get("body") or [])

    for payload in foreach_payloads:
        _walk_statements(payload.get("body") or [])
    return targets


def _walk_with_tool_targets(with_payloads: list[dict[str, Any]]) -> list[str]:
    """WS-LE LE-M3: collect with-block tool-invocation targets in block-then
    authored order so the stage-level ``tool_ids`` admission carriage covers
    per-target fan-out executions too.
    """
    targets: list[str] = []
    for payload in with_payloads:
        for statement in payload.get("invocations") or []:
            if statement.get("kind") == "tool":
                target = statement.get("target")
                if target and target not in targets:
                    targets.append(target)
    return targets


@dataclass(frozen=True)
class StageAST:
    name: str
    type: str
    order: int | None = None
    rank: int | None = None
    config: Mapping[str, Any] = field(default_factory=dict)
    metadata: MetadataAST | None = None

    def __post_init__(self) -> None:
        if not self.name:
            raise ValueError("StageAST.name must be non-empty")
        if not self.type:
            raise ValueError("StageAST.type must be non-empty")
        if self.order is not None and not isinstance(self.order, int):
            raise ValueError("StageAST.order must be an integer when provided")
        if self.rank is not None and not isinstance(self.rank, int):
            raise ValueError("StageAST.rank must be an integer when provided")
        if isinstance(self.config, dict):
            object.__setattr__(self, "config", _freeze_mapping(self.config))

    def to_dict(self) -> dict[str, Any]:
        """Convert StageAST to dictionary for debugging and serialisation."""
        return {
            "name": self.name,
            "type": self.type,
            "order": self.order,
            "rank": self.rank,
            "config": dict(self.config),
            "metadata": self.metadata.to_dict() if self.metadata else None,
        }


@dataclass(frozen=True)
class TransitionAST:
    from_: str
    to: str
    condition: str | None = None
    kind: str = "default"  # authored transition kind (TransitionIR.kind): "goto"|"when"|"on_error"|"default"
    metadata: MetadataAST | None = None

    def __post_init__(self) -> None:
        if not self.from_ or not self.to:
            raise ValueError("TransitionAST from_ and to must be non-empty")

    def to_dict(self) -> dict[str, Any]:
        """Convert TransitionAST to dictionary for debugging and serialisation."""
        return {
            "from_": self.from_,
            "to": self.to,
            "condition": self.condition,
            "kind": self.kind,
            "metadata": self.metadata.to_dict() if self.metadata else None,
        }


# Closed authored transition-kind vocabulary (WU-2 §4.1; frozen posture per
# G4). "never" is reserved-but-unused: legal but error-precedence unreachable
# and never scheduled. Edge-kind legality (A3/R5) validates against this set —
# NOT against stage categories.
AUTHORED_TRANSITION_KINDS = frozenset({"goto", "when", "on_error", "default", "never"})


@dataclass(frozen=True)
class OverlayAST:
    target: str
    values: Mapping[str, Any] = field(default_factory=dict)
    metadata: MetadataAST | None = None

    def __post_init__(self) -> None:
        if not self.target:
            raise ValueError("OverlayAST.target must be non-empty")
        if isinstance(self.values, dict):
            object.__setattr__(self, "values", _freeze_mapping(self.values))

    def to_dict(self) -> dict[str, Any]:
        """Convert OverlayAST to dictionary for debugging and serialisation."""
        return {
            "target": self.target,
            "values": dict(self.values),
            "metadata": self.metadata.to_dict() if self.metadata else None,
        }


@dataclass(frozen=True)
class ExpansionAST:
    name: str
    source: str | None = None
    stages: tuple[StageAST, ...] = ()
    metadata: MetadataAST | None = None

    def __post_init__(self) -> None:
        if not self.name:
            raise ValueError("ExpansionAST.name must be non-empty")
        if isinstance(self.stages, list):
            object.__setattr__(self, "stages", tuple(self.stages))

    def to_dict(self) -> dict[str, Any]:
        """Convert ExpansionAST to dictionary for debugging and serialisation."""
        return {
            "name": self.name,
            "source": self.source,
            "stages": [stage.to_dict() for stage in self.stages],
            "metadata": self.metadata.to_dict() if self.metadata else None,
        }



@dataclass(frozen=True)
class MetadataAST:
    values: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if isinstance(self.values, dict):
            object.__setattr__(self, "values", _freeze_mapping(self.values))

    def to_dict(self) -> dict[str, Any]:
        """Convert MetadataAST to dictionary for debugging and serialisation."""
        return {"values": dict(self.values)}



@dataclass(frozen=True)
class VersionAST:
    raw: str
    major: int = 0
    minor: int = 0
    patch: int = 0

    @classmethod
    def from_string(cls, raw: str) -> "VersionAST":
        parts = [p for p in raw.split(".") if p]
        numbers = [int(part) if part.isdigit() else 0 for part in parts]
        while len(numbers) < 3:
            numbers.append(0)
        return cls(raw=raw, major=numbers[0], minor=numbers[1], patch=numbers[2])


@dataclass(frozen=True)
class ScenaAST:
    name: str
    version: VersionAST
    extends: str | None = None
    stages: tuple[StageAST, ...] = ()
    transitions: tuple[TransitionAST, ...] = ()
    overlays: tuple[OverlayAST, ...] = ()
    expansions: tuple[ExpansionAST, ...] = ()
    metadata: MetadataAST = field(default_factory=MetadataAST)
    source_order: tuple[str, ...] = ()
    origins: Mapping[str, str] = field(default_factory=dict)
    # EBC-1A (WS-1, D6 Area 1d): authored top-level entry stage, carried from
    # the effective IR. Canonicalisation consumes it through the metadata hint
    # chain seeded in from_effective_ir.
    entry_stage: str | None = None
    # EBC-1A (WS-1, D6 Area 1a/1c): L1 effective-IR fields that are authored
    # but not yet runtime-consumed, carried here (never silently discarded);
    # fates are dispositioned in the machine-checkable conformance artefact.
    recorded_materialisation: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not self.name:
            raise ValueError("ScenaAST.name must be non-empty")
        if isinstance(self.stages, list):
            object.__setattr__(self, "stages", tuple(self.stages))
        if isinstance(self.transitions, list):
            object.__setattr__(self, "transitions", tuple(self.transitions))
        if isinstance(self.overlays, list):
            object.__setattr__(self, "overlays", tuple(self.overlays))
        if isinstance(self.expansions, list):
            object.__setattr__(self, "expansions", tuple(self.expansions))
        if isinstance(self.source_order, list):
            object.__setattr__(self, "source_order", tuple(self.source_order))
        if isinstance(self.origins, dict):
            object.__setattr__(self, "origins", _freeze_mapping(self.origins))
        if isinstance(self.recorded_materialisation, dict):
            object.__setattr__(
                self, "recorded_materialisation", _freeze_mapping(self.recorded_materialisation)
            )

    def to_dict(self) -> dict[str, Any]:
        """Convert ScenaAST to dictionary for debugging and serialisation."""
        payload: dict[str, Any] = {
            "name": self.name,
            "version": self.version.raw,
            "stages": [stage.to_dict() for stage in self.stages],
            "transitions": [trans.to_dict() for trans in self.transitions],
            "overlays": [overlay.to_dict() for overlay in self.overlays],
            "expansions": [exp.to_dict() for exp in self.expansions],
            "metadata": self.metadata.to_dict(),
            "source_order": list(self.source_order),
            "origins": dict(self.origins),
        }
        # EBC-1A (WS-1): carried fields surface in the canonical payload only
        # when authored, keeping existing digests unchanged for compositions
        # that author none of them.
        if self.entry_stage is not None:
            payload["entry_stage"] = self.entry_stage
        if self.recorded_materialisation:
            payload["recorded_materialisation"] = dict(self.recorded_materialisation)
        return payload

    @classmethod
    def from_effective_ir(cls, effective_ir: ScenaEffectiveIR) -> "ScenaAST":
        stage_rows = sorted(
            effective_ir.stages.values(),
            key=lambda stage: (stage.source_order, stage.name, stage.id),
        )

        stage_names_seen: set[str] = set()
        stage_name_by_id: dict[str, str] = {}
        for stage in stage_rows:
            if stage.name in stage_names_seen:
                raise ValueError(f"Duplicate stage name in effective IR: {stage.name}")
            stage_names_seen.add(stage.name)
            stage_name_by_id[stage.id] = stage.name

        stages: list[StageAST] = []
        transitions: list[TransitionAST] = []

        for stage in stage_rows:
            invocations = [
                {
                    "kind": invocation.kind,
                    "target": invocation.target,
                    "arguments": {
                        key: _to_python_value(invocation.arguments[key])
                        for key in sorted(invocation.arguments)
                    },
                    "source_order": invocation.source_order,
                }
                for invocation in sorted(
                    stage.invocations,
                    key=lambda inv: (inv.source_order, inv.kind, inv.target),
                )
            ]

            stage_transitions = sorted(
                stage.transitions,
                key=lambda transition: (transition.source_order, transition.target_stage),
            )
            transition_payloads = []
            for transition in stage_transitions:
                target_stage_name = stage_name_by_id.get(transition.target_stage, transition.target_stage)
                if target_stage_name not in stage_names_seen:
                    raise ValueError(
                        f"Stage '{stage.name}' transition references unknown stage: {transition.target_stage}"
                    )

                predicate = _to_python_value(transition.predicate)
                if predicate is not None and not isinstance(predicate, str):
                    predicate = json.dumps(predicate, sort_keys=True, separators=(",", ":"))

                transition_payloads.append(
                    {
                        "kind": transition.kind,
                        "target_stage": target_stage_name,
                        "predicate": predicate,
                        "source_order": transition.source_order,
                    }
                )

                transitions.append(
                    TransitionAST(
                        from_=stage.name,
                        to=target_stage_name,
                        condition=predicate if transition.kind == "when" else None,
                        kind=transition.kind,
                        metadata=MetadataAST(
                            values={
                                "kind": transition.kind,
                                "source_order": transition.source_order,
                            }
                        ),
                    )
                )

            # J.3 (4B.4): stage kind comes from the explicit StageIR.stage_type
            # (populated from explicit typing anchors at lowering), never inferred
            # from invocation kinds or names.
            stage_kind = getattr(stage, "stage_type", None) or "custom"

            # WS-4 L-ADMIT (AUTHORITY-CHORAIS-MVP-ER-01-WS4-...-01, closed-
            # vocabulary admission): scheduling qualifiers are carried into the
            # stage config under their admitted runtime-consumption keys. The
            # runtime remains the single loud validator for strategy and
            # timeout values (parse_strategy / resolve_join_deadlines), so
            # authored values pass through unvalidated here — duplicating
            # validation at materialisation would create a second diagnostic
            # pathway.
            #
            # barrier_stages remain REJECTED-LOUD: no runtime consumer for
            # barrier semantics exists in the admitted WS-4 scope, and a
            # barrier silently ignored would violate EBC-1 (no silent
            # executable-construct disappearance).
            barrier_stages = getattr(stage, "barrier_stages", None) or []
            if barrier_stages:
                raise ValueError(
                    "scena.materialisation.unsupported_barrier_qualifier: "
                    f"stage '{stage.name}' declares barrier stage(s) "
                    f"{', '.join(sorted({str(b) for b in barrier_stages}))} "
                    "whose synchronisation semantics have no runtime "
                    "consumer in the admitted WS-4 realisation scope; "
                    "executing the stage without the barrier would silently "
                    "discard the authored semantics, so materialisation "
                    "fails explicitly (EBC-1: no silent executable-construct "
                    "disappearance)."
                )

            stage_scheduling_keys: dict[str, Any] = {}
            parallel_mode = bool(getattr(stage, "parallel_mode", False))
            parallel_actions = getattr(stage, "parallel_actions", None) or []
            if parallel_mode:
                # Emitted whenever parallel_mode is authored. When
                # parallel_actions are also present, the runtime's Level-B
                # block takes precedence over the Level-S marker; when only
                # the marker is authored, parallel_actions is empty and the
                # runtime consumes the marker posture.
                stage_scheduling_keys["execution_parallel"] = True
                if parallel_actions:
                    stage_scheduling_keys["parallel_invocations"] = [
                        {
                            "kind": invocation.kind,
                            "target": invocation.target,
                            "arguments": {
                                key: _to_python_value(invocation.arguments[key])
                                for key in sorted(invocation.arguments)
                            },
                            "source_order": invocation.source_order,
                        }
                        for invocation in sorted(
                            parallel_actions,
                            key=lambda inv: (inv.source_order, inv.kind, inv.target),
                        )
                    ]
            parallel_strategy = getattr(stage, "parallel_strategy", None)
            if parallel_strategy:
                stage_scheduling_keys["parallel_strategy"] = str(parallel_strategy)
            timeout_ms = getattr(stage, "timeout_ms", None)
            if timeout_ms is not None:
                stage_scheduling_keys["timeout_ms"] = int(timeout_ms)
            timeout_mode = getattr(stage, "timeout_mode", None)
            if timeout_mode:
                stage_scheduling_keys["timeout_mode"] = str(timeout_mode)
            wait_for = getattr(stage, "wait_for", None) or []
            if wait_for:
                stage_scheduling_keys["wait_for"] = [str(name) for name in wait_for]
            if getattr(stage, "aggregate_mode", False):
                stage_scheduling_keys["aggregate_mode"] = True
            if getattr(stage, "deterministic", False):
                stage_scheduling_keys["deterministic"] = True

            # EBC-1A/1F (WS-1, D6 Area 6b companion): aggregate with-blocks
            # (`with Persona { ... }`) scope their invocations to specific
            # personas. The materialisation hop reads only ``stage.invocations``,
            # so with-block invocations would silently vanish; the hop reads no
            # qualifier that the scheduling check above would catch (with-blocks
            # are legal in any stage body). Persona-scoped invocation execution
            # is excluded from WS-1, so the stage fails loudly here, naming the
            # scoped targets. ``as``-blocks need no check: the IR builder
            # flattens them into the stage invocation list (builder.py:1085–1102)
            # and they are consumed by the normal invocation carriage.
            # EBC-1A/1F (WS-1, D6 Area 6b companion): aggregate with-blocks
            # (`with Persona { ... }`) scope their invocations to specific
            # personas. The materialisation hop reads only ``stage.invocations``,
            # so with-block invocations would silently vanish; the hop reads no
            # qualifier that the scheduling check above would catch (with-blocks
            # are legal in any stage body).
            #
            # WS-LE LE-M3 (COMMISSION §16, with-materialisation graduation):
            # the blanket rejection is retired for TOOL-kind stages carrying
            # roster-bearing with-blocks — the supported with-form whose
            # persona roster was resolved fail-closed at Effective-IR lowering
            # and whose block invocations now materialise into the runtime
            # fan-out pre-pass carriage. Non-tool stage kinds keep the loud
            # same-code rejection (persona-scoped execution has no consumer
            # there), and a with-block without a lowering-resolved roster
            # (pre-M3 shape) keeps the loud same-code rejection: materialising
            # it without the roster would silently lose the fan-out semantics
            # (EBC-1: no silent executable-construct disappearance).
            with_blocks = getattr(stage, "with_blocks", None) or []
            with_block_payloads: list[dict[str, Any]] = []
            if with_blocks:
                scoped_targets = sorted(
                    {
                        str(getattr(block, "target", ""))
                        for block in with_blocks
                        if getattr(block, "target", None)
                    }
                )
                if stage_kind != "tool":
                    raise ValueError(
                        "scena.materialisation.unsupported_with_blocks: "
                        f"stage '{stage.name}' (kind '{stage_kind}') declares "
                        f"{len(with_blocks)} with-block(s) scoping invocations to "
                        f"{', '.join(scoped_targets)}; persona-scoped invocation "
                        "execution has no runtime consumer for this stage kind, "
                        "and the block invocations would silently vanish at "
                        "materialisation, so materialisation fails explicitly "
                        "(EBC-1: no silent executable-construct disappearance)."
                    )
                for block in with_blocks:
                    if not (getattr(block, "persona_roster", None) or []):
                        raise ValueError(
                            "scena.materialisation.unsupported_with_blocks: "
                            f"stage '{stage.name}' declares a with-block scoping "
                            f"invocations to '{block.target}' that carries no "
                            "lowering-resolved persona roster; without the roster "
                            "the persona fan-out semantics would silently vanish "
                            "at materialisation, so materialisation fails "
                            "explicitly (EBC-1: no silent executable-construct "
                            "disappearance)."
                        )
                with_block_payloads = [
                    _with_block_payload(block)
                    for block in sorted(
                        with_blocks,
                        key=lambda block: block.source_order,
                    )
                ]

            stage_metadata_values: dict[str, Any] = {}
            if stage.governance is not None:
                stage_metadata_values["governance"] = {
                    key: _to_python_value(stage.governance.metadata[key])
                    for key in sorted(stage.governance.metadata)
                }

            stage_config = {
                "kind": stage_kind,
                "stage_id": stage.id,
                "source_order": stage.source_order,
                "invocations": invocations,
                "transitions": transition_payloads,
            }
            # WS-4 L-ADMIT: closed-vocabulary scheduling carriage. Keys are
            # added only when authored, so qualifier-free stages keep their
            # exact prior config shape (existing digests unchanged).
            stage_config.update(stage_scheduling_keys)
            # WS6-D D2-L3 (COMMISSION-02 §8, IMP-04): immutable lexical
            # binding carriage into the runtime-consumed stage config.
            # Emitted only when authored (add-only discipline): binding-free
            # stages keep their exact prior config shape. The payload is the
            # validated typed operand dict deep-copied from the StageIR
            # carriage, already fail-closed at lowering; the runtime evaluates
            # it in source order before any invocation row.
            stage_binding_decls = getattr(stage, "binding_decls", None) or []
            if stage_binding_decls:
                stage_config["binding_decls"] = [
                    _scena_binding_decl_payload(decl)
                    for decl in sorted(
                        stage_binding_decls,
                        key=lambda decl: (decl.source_order, decl.name),
                    )
                ]

            # WS-LE LE-M3 (COMMISSION §11, IMP): bounded ``for each`` iteration
            # carriage into the runtime-consumed stage config. Emitted only
            # when authored (add-only discipline): foreach-free stages keep
            # their exact prior config shape. Loop bodies execute after the
            # direct invocation rows and branch rows, in per-block source
            # order, so per-iteration binding evaluation is deterministic.
            stage_foreach_blocks = getattr(stage, "foreach_blocks", None) or []
            if stage_foreach_blocks:
                stage_config["foreach_blocks"] = [
                    _foreach_block_payload(block)
                    for block in sorted(
                        stage_foreach_blocks,
                        key=lambda block: block.source_order,
                    )
                ]

            # WS-LE LE-M3 (COMMISSION §12, IMP): with-block fan-out carriage.
            # Emitted only when authored (add-only discipline).
            if with_block_payloads:
                stage_config["with_blocks"] = with_block_payloads
            # EBC-1B (WS-1, D6 Area 4a): extract authored provider selection
            # from tool-invocation arguments into the invocation payload and
            # the stage-level provider_id. Precedence (recorded): the first
            # authored selection in source order wins at stage level; per-
            # invocation selections are preserved on each payload. "default"
            # applies only when nothing is authored.
            extracted_provider: str | None = None
            for invocation_payload in invocations:
                if invocation_payload.get("kind") != "tool":
                    continue
                arguments_payload = invocation_payload.get("arguments")
                if isinstance(arguments_payload, dict) and "provider_id" in arguments_payload:
                    authored_provider = arguments_payload.pop("provider_id")
                    if isinstance(authored_provider, str) and authored_provider:
                        invocation_payload["provider_id"] = authored_provider
                        if extracted_provider is None:
                            extracted_provider = authored_provider

            # WS-4 L-ADMIT addendum: Level-I parallel block rows receive the
            # identical EBC-1B provider-selection extraction. The builder
            # empties ``invocations`` for parallel stages, so without this
            # pass the authored per-row provider selection stays buried in
            # the row arguments and the block dispatch binds the default
            # provider (observed: runtime.tool.unsupported_capability with
            # provider_id "tool-provider"). Pop order is the row sort order
            # (source_order, kind, target), preserving the EBC-1B precedence
            # rule that the first authored selection in source order wins.
            parallel_invocation_payloads = stage_config.get("parallel_invocations")
            if isinstance(parallel_invocation_payloads, (list, tuple)):
                for invocation_payload in parallel_invocation_payloads:
                    if not isinstance(invocation_payload, dict) or invocation_payload.get("kind") != "tool":
                        continue
                    arguments_payload = invocation_payload.get("arguments")
                    if isinstance(arguments_payload, dict) and "provider_id" in arguments_payload:
                        authored_provider = arguments_payload.pop("provider_id")
                        if isinstance(authored_provider, str) and authored_provider:
                            invocation_payload["provider_id"] = authored_provider
                            if extracted_provider is None:
                                extracted_provider = authored_provider

            # WS6-D D2-L4 (COMMISSION-02 §§9–11, IMP-07): conditional
            # execution carriage into the runtime-consumed stage config.
            # Emitted only when authored (add-only discipline): conditional-
            # free stages keep their exact prior config shape. Branch rows
            # execute AFTER the direct invocation rows (existing sequential
            # ordering preserved), so the EBC-1B stage-level provider rule
            # ("first authored selection in source order wins") keeps direct
            # rows ahead of branch rows; a branch row contributes its authored
            # provider selection to the stage-level default only when no
            # direct or parallel row authored one.
            conditional_payloads = [
                _conditional_statement_payload(conditional)
                for conditional in sorted(
                    getattr(stage, "if_statements", None) or [],
                    key=lambda conditional: conditional.source_order,
                )
            ]
            if conditional_payloads:
                stage_config["if_statements"] = conditional_payloads

            # For tool stages, add tool_ids from invocations (and Level-I
            # parallel rows: those rows are the stage's only invocations when
            # a parallel block is authored). WS6-D D2-L4: branch tool rows
            # are appended in walk order so governance admission and the
            # tool_ids gate cover branch executions too.
            if stage_kind == "tool":
                parallel_tool_targets = [
                    inv["target"]
                    for inv in (parallel_invocation_payloads or ())
                    if isinstance(inv, dict) and inv.get("kind") == "tool"
                ]
                branch_tool_targets = _walk_conditional_tool_targets(conditional_payloads)
                # WS-LE LE-M3: loop-body and with-block tool rows join the
                # stage-level admission carriage in walk order (branch rows,
                # then per-iteration loop rows, then per-target fan-out rows)
                # so governance admission covers every executable invocation.
                foreach_tool_targets = _walk_foreach_tool_targets(
                    stage_config.get("foreach_blocks") or []
                )
                with_tool_targets = _walk_with_tool_targets(with_block_payloads)
                tool_ids = [inv["target"] for inv in invocations if inv.get("kind") == "tool"] or parallel_tool_targets
                admission_targets = (
                    branch_tool_targets
                    + foreach_tool_targets
                    + with_tool_targets
                )
                if tool_ids:
                    tool_ids = tool_ids + [target for target in admission_targets if target not in tool_ids]
                elif admission_targets:
                    tool_ids = admission_targets
                if tool_ids:
                    stage_config["tool_ids"] = tool_ids
                    # Set defaults for tool stage configuration
                    if extracted_provider is not None:
                        stage_config["provider_id"] = extracted_provider
                    elif "provider_id" not in stage_config:
                        stage_config["provider_id"] = "default"
                    if "sequential_only" not in stage_config:
                        stage_config["sequential_only"] = True
            
            stages.append(
                StageAST(
                    name=stage.name,
                    type=stage_kind,
                    order=stage.source_order,
                    config=stage_config,
                    metadata=MetadataAST(values=stage_metadata_values) if stage_metadata_values else None,
                )
            )

        overlays = tuple(
            OverlayAST(
                target=name,
                values={"value": _to_python_value(value)},
            )
            for name, value in effective_ir.registry.entries.items()
        )

        expansions = tuple(
            ExpansionAST(
                name=dependency.name,
                source=dependency.dependency_type,
                stages=(),
            )
            for dependency in effective_ir.uses
        )

        source_order: list[str] = []
        source_order.extend(stage.name for stage in stages)
        source_order.extend(overlay.target for overlay in overlays)
        source_order.extend(expansion.name for expansion in expansions)

        metadata_values: dict[str, Any] = {
            key: _to_python_value(value)
            for key, value in effective_ir.metadata.items()
        }

        # EBC-1A (WS-1, D6 Area 1b): authored top-level providers{}/memory{}
        # blocks wire into the canonical metadata keys the runtime context
        # builder consumes ("providers" / "memory_scopes"). Precedence
        # (recorded): the authored top-level block wins per key over
        # metadata{}-embedded values; metadata-embedded values fill the rest.
        #
        # Seeding is gated on inline stage materialisation: when the scena has
        # no inline stages, the canonical "providers"/"memory_scopes" metadata
        # keys are owned by assembly lowering (ALPHA-DEMO:4 WP1), which writes
        # them from the same authored scena blocks and refuses to clobber
        # pre-existing values (assembly_lowering.py metadata guard). Seeding
        # ahead of lowering would trip that guard and break accepted
        # assembly-shaped compositions; lowering already fulfils the 1b wiring
        # obligation for those scenas.
        if stage_rows and effective_ir.providers.values:
            merged_providers = dict(metadata_values.get("providers") or {})
            merged_providers.update(
                {
                    key: _to_python_value(value)
                    for key, value in effective_ir.providers.values.items()
                }
            )
            metadata_values["providers"] = merged_providers
        if stage_rows and effective_ir.memory.values:
            # WS3-D (D5, memory pairing): the runtime context builder consumes
            # "memory_scopes" SCOPE-KEYED (context_builder.py §8; governance
            # allowlist = registry keys = scope names). The canonical shape is
            # ratified by assembly lowering for stage-less scenas
            # (assembly_lowering.py::_memory_scopes_metadata); staged scenas
            # must normalise the authored slot-keyed block into the same shape
            # or the scope allowlist would contain slot names and every
            # authored memory write would be refused as scope-disallowed.
            # Precedence (recorded): metadata{}-embedded values fill the rest;
            # the authored top-level block wins per SCOPE key (per-key
            # precedence preserved at scope granularity). Authored slot keys
            # beyond scope/writable are carried through losslessly (superset
            # of the assembly shape); no silent discard.
            plain_memory = {
                key: _to_python_value(value)
                for key, value in effective_ir.memory.values.items()
            }
            merged_memory = dict(metadata_values.get("memory_scopes") or {})
            merged_memory.update(_memory_scopes_from_authored_block(plain_memory))
            metadata_values["memory_scopes"] = merged_memory

        # EBC-1A (WS-1, D6 Area 1d): the authored top-level entry stage is
        # seeded into the canonical metadata hint chain, which honours it ahead
        # of the derive heuristic and fails loudly (SCENA_CANON_ENTRY_STAGE_UNKNOWN)
        # on an unknown reference. Precedence (recorded): a top-level
        # entry_stage wins over a metadata{}-authored entry_stage_id.
        #
        # ScenaEffectiveIR carries entry_stage as a resolved Chord-side stage
        # id but drops ScenaIR.implicit_entry, so authoredness must be
        # reconstructed here: the IR builder infers the first stage (source
        # order) when entry_stage is not authored. Seeding in the inferred
        # case would override the canonical derivation rule for every
        # composition, so the hint is seeded only when the resolved entry
        # differs from that inferred default — i.e. only for explicit,
        # non-default authoring. The hint chain accepts a canonical stage
        # name (or stage_<name> id); Chord-side ids (slug__source_order) are
        # a foreign namespace, so the seeded value is the resolved NAME.
        # Recorded limitation: an explicit entry_stage naming the inferred
        # default stage remains indistinguishable from inference and is not
        # seeded (the canonical derivation decides; dispositioned in the
        # WS-1 conformance artefact).
        resolved_entry_stage = getattr(effective_ir, "entry_stage", None)
        if resolved_entry_stage and stage_rows:
            inferred_default_id = stage_rows[0].id
            if resolved_entry_stage != inferred_default_id:
                entry_stage_row = effective_ir.stages.get(resolved_entry_stage)
                entry_stage_name = getattr(entry_stage_row, "name", None)
                if entry_stage_name:
                    from chorais.scena.canonical import ENTRY_STAGE_METADATA_KEY

                    metadata_values[ENTRY_STAGE_METADATA_KEY] = str(entry_stage_name)

        # EBC-1A (WS-1, D6 Area 1a/1c): L1 fields not yet runtime-consumed are
        # carried into the recorded materialisation block when authored — never
        # silently discarded. Fates are dispositioned in the conformance
        # artefact (chord/conformance/dispositions.py).
        recorded_materialisation: dict[str, Any] = {}
        for recorded_field in _RECORDED_MATERIALISATION_FIELDS:
            recorded_value = getattr(effective_ir, recorded_field, None)
            if recorded_value is None:
                continue
            try:
                recorded_payload = asdict(recorded_value)
            except TypeError:
                recorded_payload = recorded_value
            if not recorded_payload:
                continue
            recorded_materialisation[recorded_field] = _to_python_value(recorded_payload)

        metadata = MetadataAST(values=metadata_values)

        return cls(
            name=effective_ir.name,
            version=VersionAST.from_string(effective_ir.version),
            stages=tuple(stages),
            transitions=tuple(transitions),
            overlays=overlays,
            expansions=expansions,
            metadata=metadata,
            source_order=tuple(source_order),
            entry_stage=resolved_entry_stage or None,
            recorded_materialisation=recorded_materialisation,
        )


def ast_path(*path_components: str) -> tuple[str, ...]:
    """Construct an AST path tuple for identifying node locations in the tree.
    
    Usage: ast_path("scena", "stages", "0") → ("scena", "stages", "0")
    """
    return tuple(str(component) for component in path_components)


def pretty_print(node: Any, indent: int = 0) -> str:
    """Generate human-readable string representation of an AST node.
    
    Recursively formats the node with indentation for readability.
    """
    indent_str = "  " * indent
    
    if isinstance(node, ScenaAST):
        lines = [f"{indent_str}ScenaAST:"]
        lines.append(f"{indent_str}  name: {node.name}")
        lines.append(f"{indent_str}  version: {node.version.raw}")
        if node.stages:
            lines.append(f"{indent_str}  stages:")
            for stage in node.stages:
                lines.append(pretty_print(stage, indent + 2))
        if node.transitions:
            lines.append(f"{indent_str}  transitions:")
            for trans in node.transitions:
                lines.append(pretty_print(trans, indent + 2))
        if node.overlays:
            lines.append(f"{indent_str}  overlays:")
            for overlay in node.overlays:
                lines.append(pretty_print(overlay, indent + 2))
        if node.expansions:
            lines.append(f"{indent_str}  expansions:")
            for exp in node.expansions:
                lines.append(pretty_print(exp, indent + 2))
        return "\n".join(lines)
    
    elif isinstance(node, StageAST):
        lines = [f"{indent_str}StageAST: {node.name} ({node.type})"]
        if node.order is not None:
            lines.append(f"{indent_str}  order: {node.order}")
        if node.rank is not None:
            lines.append(f"{indent_str}  rank: {node.rank}")
        if node.config:
            lines.append(f"{indent_str}  config: {dict(node.config)}")
        if node.metadata:
            lines.append(f"{indent_str}  metadata: {dict(node.metadata.values)}")
        return "\n".join(lines)
    
    elif isinstance(node, TransitionAST):
        lines = [f"{indent_str}TransitionAST: {node.from_} → {node.to}"]
        if node.condition:
            lines.append(f"{indent_str}  condition: {node.condition}")
        if node.metadata:
            lines.append(f"{indent_str}  metadata: {dict(node.metadata.values)}")
        return "\n".join(lines)
    
    elif isinstance(node, OverlayAST):
        lines = [f"{indent_str}OverlayAST: target={node.target}"]
        if node.values:
            lines.append(f"{indent_str}  values: {dict(node.values)}")
        if node.metadata:
            lines.append(f"{indent_str}  metadata: {dict(node.metadata.values)}")
        return "\n".join(lines)
    
    elif isinstance(node, ExpansionAST):
        lines = [f"{indent_str}ExpansionAST: {node.name}"]
        if node.source:
            lines.append(f"{indent_str}  source: {node.source}")
        if node.stages:
            lines.append(f"{indent_str}  stages:")
            for stage in node.stages:
                lines.append(pretty_print(stage, indent + 2))
        if node.metadata:
            lines.append(f"{indent_str}  metadata: {dict(node.metadata.values)}")
        return "\n".join(lines)
    
    elif isinstance(node, MetadataAST):
        return f"{indent_str}MetadataAST: {dict(node.values)}"
    
    else:
        return f"{indent_str}{str(node)}"


__all__ = [
    "ScenaAST",
    "StageAST",
    "TransitionAST",
    "OverlayAST",
    "ExpansionAST",
    "MetadataAST",
    "VersionAST",
    "ast_path",
    "pretty_print",
]
