"""Scena-level declared composition output lowering (WS3-D D5, Option B).

Lowers a staged scena's declared ``output``/``outputs`` block (carried on
``ScenaIR.outputs`` by the ratified Option B grammar/IR extension) into a
synthesized terminal stage whose ``output_bindings`` consume the existing
canonical runtime output-resolution pathway.

Ratified architecture (Output determination AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-
OUTPUT-ARCHITECTURE-DETERMINATION-01 §2):

- Carriage is L1-boundary consumption: lowering reads ``scena_ir.outputs``
  directly at the L1→L2 boundary, mirroring the ratified assembly-lowering
  pattern (which reads ``scena_ir.memory``/``assembly.outputs`` directly). No
  EffectiveIR or ScenaAST ``outputs`` carriage is introduced.
- Output resolution flows through the existing ``output_bindings`` pathway
  (``_execute_terminal_stage``): no second resolver, no competing output
  architecture.
- Authored ``${...}``/``{{...}}`` marker strings lower to the additive
  ``authored_value`` binding source, which resolves through the unchanged
  WS3-A marker contract (typed whole-marker carriage, embedded string
  substitution, WS3-C filter chains, governance refusals loud).
- An output whose name matches a declared scena memory slot lowers an
  additional ``_<name>_memory_write`` binding (mirroring assembly
  ``_lower_outputs``): this is the commissioned closure of the D3 residual
  (Chord-authored memory-WRITE for staged scenas). Output declaration never
  implies persistence beyond that authored slot pairing, and a memory slot
  never implies output publication (principles D-2/D-3).

Failure integrity (fail-closed, AP-1 fidelity):

- No ``outputs`` declared → the canonical scena is returned unchanged
  (golden byte-identity preserved).
- Assembly-lowered scenas (which already carry their own terminal
  ``output_bindings``) combined with scena-level outputs fail loud — authored
  intent is ambiguous, never silently merged.
- Nested references inside declared collections fail loud (lowering v1
  supports literal scalars, marker strings and plain scalar collections).
- Cyclic stage graphs (no sink stage) fail loud — outputs would be
  unreachable.
"""

from __future__ import annotations

from dataclasses import replace
import re
from typing import Any

from chord.errors import ChordIRError
from chord.ir.types import (
    BooleanIR,
    InterpolatedStringIR,
    ListIR,
    MapIR,
    NullIR,
    NumberIR,
    ReferenceIR,
    StringIR,
)
from chord.bootstrap.assembly_lowering import _declared_memory_slots
from chorais.runtime.hydration import value_to_python
from chorais.scena.canonical import (
    CanonicalMetadata,
    CanonicalOrigin,
    CanonicalScena,
    CanonicalStage,
    CanonicalTransition,
)

__all__ = ["lower_scena_outputs"]

# Byte-for-byte mirror of chorais.runtime.stage_executor.WS3A_MARKER_RE: the
# authored marker vocabulary is a shared language contract, not a runtime
# import dependency. Keep the two definitions in lockstep.
SCENA_OUTPUTS_MARKER_RE = re.compile(r"\$\{([^{}]*)\}|\{\{([^{}]*)\}\}")

_LOWERING_SCHEMA = "ws3-d/d5/scena-outputs"
_TERMINAL_STAGE_ID = "stage_ScenaOutputs"
_METADATA_KEY = "scena_outputs"


def _contains_marker(text: str) -> bool:
    return SCENA_OUTPUTS_MARKER_RE.search(text) is not None


def _assert_no_nested_markers(plain: Any, output_name: str) -> None:
    """Fail loud when a declared collection carries nested references.

    Lowering v1 (ratified) supports literal scalars, marker strings and plain
    collections of scalars. A reference embedded inside a declared list/map
    cannot lower to the v1 binding forms without a second resolver — refuse
    rather than silently flatten.
    """
    if isinstance(plain, str):
        if _contains_marker(plain):
            raise ChordIRError(
                f"scena output '{output_name}' declares a nested reference "
                f"inside a collection ({plain!r}); scena output lowering v1 "
                "supports literal scalars and marker strings, not nested "
                "references inside collections",
            )
        return
    if isinstance(plain, list):
        for item in plain:
            _assert_no_nested_markers(item, output_name)
        return
    if isinstance(plain, dict):
        for item in plain.values():
            _assert_no_nested_markers(item, output_name)


def _lower_output_value(output_name: str, value: Any) -> dict[str, Any]:
    """Lower one declared output value into a canonical binding form."""
    if isinstance(value, (ReferenceIR, InterpolatedStringIR)):
        # Rendered marker text (WS3-A AD-2 silent-serialisation form): a
        # reference is carried as authored text requiring resolution, never
        # as a bare dotted path masquerading as a literal.
        plain = value_to_python(value)
        return {"source": "authored_value", "marker": plain}
    if isinstance(value, (StringIR, NumberIR, BooleanIR, NullIR)):
        return {"source": "literal", "value": value_to_python(value)}
    if isinstance(value, (ListIR, MapIR)):
        plain = value_to_python(value)
        _assert_no_nested_markers(plain, output_name)
        return {"source": "literal", "value": plain}
    raise ChordIRError(
        f"scena output '{output_name}' uses unsupported value form "
        f"{type(value).__name__}; scena output lowering v1 supports literal "
        "scalars, marker strings and plain scalar collections",
    )


def lower_scena_outputs(
    canonical_scena: CanonicalScena,
    file_ir: Any,
    scena_ir: Any,
    *,
    filename: str | None = None,
) -> CanonicalScena:
    """Lower declared scena outputs into a synthesized terminal output stage.

    Returns ``canonical_scena`` unchanged when no outputs are declared. Raises
    ``ChordIRError`` (loud, fail-closed) on authoring ambiguity or unsupported
    declared forms.

    ``file_ir`` is accepted for signature symmetry with
    :func:`chord.bootstrap.assembly_lowering.lower_assembly_stages` and is
    reserved for future fail-early authoring validation; all v1 lowering
    decisions derive from ``scena_ir``.
    """
    outputs = getattr(scena_ir, "outputs", None) or {}
    if not outputs:
        return canonical_scena

    metadata_values = dict(canonical_scena.metadata.values) if canonical_scena.metadata else {}

    # ── Conflict guard: assembly lowering owns its own terminal bindings ────
    if "assembly_lowering" in metadata_values:
        raise ChordIRError(
            "scena declares both assembly-lowered outputs and scena-level "
            "outputs; authored output intent is ambiguous — declare outputs "
            "in exactly one place",
        )

    memory_slots = _declared_memory_slots(scena_ir)
    output_bindings: dict[str, Any] = {}
    memory_evidence: dict[str, Any] = {}
    for output_name, output_value in outputs.items():
        binding = _lower_output_value(output_name, output_value)
        output_bindings[output_name] = binding

        slot = memory_slots.get(output_name)
        if slot is not None:
            # Authored slot pairing (mirrors assembly _lower_outputs): the
            # declared output value is additionally persisted to the named
            # memory scope. This is authoring-selected, not implicit.
            write_key = f"_{output_name}_memory_write"
            output_bindings[write_key] = {
                "source": "memory_write",
                "scope": slot["scope"],
                "key": output_name,
                "value": dict(binding),
            }
            memory_evidence[output_name] = {
                "binding_key": write_key,
                "scope": slot["scope"],
            }

    stage_ids = {stage.id for stage in canonical_scena.stages}
    if _TERMINAL_STAGE_ID in stage_ids:
        raise ChordIRError(
            f"scena output lowering would synthesize stage "
            f"'{_TERMINAL_STAGE_ID}' but a stage with that id already "
            "exists; refusing to clobber",
        )

    # ── Sink attachment: every stage without an outgoing transition ────────
    # Transition endpoints are resolved through the same dual key the runtime
    # plan builder uses (ExecutablePlanBuilder._build_stage_id_lookup): both
    # canonical stage ids and authored stage names resolve to the stage id.
    # Authored transitions typically reference stage names ('goto End'), so
    # raw from_ strings must not be compared against stage ids directly.
    id_by_key: dict[str, str] = {}
    for stage in canonical_scena.stages:
        id_by_key[stage.id] = stage.id
        id_by_key[stage.name] = stage.id
    resolved_sources = {
        id_by_key[str(transition.from_)]
        for transition in canonical_scena.transitions
        if str(transition.from_) in id_by_key
    }
    sinks = [stage.id for stage in canonical_scena.stages if stage.id not in resolved_sources]
    if not sinks:
        raise ChordIRError(
            "scena output lowering found no sink stage (cyclic stage graph); "
            "declared outputs would be unreachable",
        )

    stages = list(canonical_scena.stages)
    stages.append(
        CanonicalStage(
            id=_TERMINAL_STAGE_ID,
            name="ScenaOutputs",
            type="terminal",
            config={"output_bindings": output_bindings},
            index=len(stages),
            origin=CanonicalOrigin(
                "expansion",
                source_name="scena_outputs_lowering",
                path="scena_outputs_lowering.stage_ScenaOutputs",
            ),
        )
    )

    transitions = list(canonical_scena.transitions)
    for position, sink in enumerate(sinks):
        transitions.append(
            CanonicalTransition(
                from_=sink,
                to=_TERMINAL_STAGE_ID,
                type="default",
                index=len(canonical_scena.transitions) + position,
                origin=CanonicalOrigin(
                    "expansion",
                    source_name="scena_outputs_lowering",
                    path=f"scena_outputs_lowering.transition[{position}]",
                ),
            )
        )

    # ── Metadata carriage (authored output order + CLI presentation input) ──
    if _METADATA_KEY in metadata_values:
        raise ChordIRError(
            "scena output lowering would overwrite existing scena metadata "
            f"key '{_METADATA_KEY}'; refusing to clobber authored metadata",
        )
    metadata_values[_METADATA_KEY] = {
        "schema": _LOWERING_SCHEMA,
        "names": list(outputs.keys()),
        "terminal_stage": _TERMINAL_STAGE_ID,
        "memory_writes": memory_evidence,
    }

    # Provenance carriage follows the ratified synthesis pattern
    # (_synthesize_default_stages / assembly lowering): the canonical
    # structure hash is preserved as-is; lowering evidence lives in metadata.
    return replace(
        canonical_scena,
        stages=tuple(stages),
        transitions=tuple(transitions),
        metadata=CanonicalMetadata(values=metadata_values),
    )
