"""HITL-3 Batch M — M.2.1 R-C transition/predicate mapping contract.

Pins the ratified lossless transition-kind mapping table (R-C, M-S9) across
the Chain-B vocabularies:

- ``TransitionIR.kind`` (goto | when | on_error) survives canonicalisation:
  ``goto`` → CanonicalTransition.type ``"goto"``,
  ``when`` → ``"conditional"``,
  ``on_error`` → ``"error"``.
- Untyped transitions retain canonical type ``"default"``; the predicate
  layer maps ``"default"`` to ``always`` (pre-existing fall-through in
  ``_normalise_predicate``).
- Authored ``on_error`` semantics must reach the executable plan as
  ``PredicateIR(kind="error")`` — the AF-4 degradation
  (``on_error`` → ``always``) is a correctness defect and must stay repaired.
- Kind-less transitions carrying a condition must NOT lose the condition
  (M-S9): canonical type stays ``"default"`` and the predicate stays
  ``conditional``.

Chain A (hydration → RuntimeScena) already receives ``TransitionIR.kind``
unchanged; the pins here guard Chain B.
"""

from __future__ import annotations

from typing import Any

import pytest

from chord.bootstrap.chord_to_scena import chord_to_scena
from chord.bootstrap.run_chord import _build_executable_plan
from chorais.runtime.context_builder import build_runtime_context
from chorais.scena.canonical import CanonicalScena
from chorais.scena.canonicalisation.passes.transition_normalisation import (
    TRANSITION_KIND_TO_CANONICAL_TYPE,
)
from chorais.scena.expansion.api import expand_scena
from chorais.scena.validated import (
    ValidatedMetadata,
    ValidatedScena,
    ValidatedStage,
    ValidatedTransition,
)


CONTRACT_CHORD = """
profile chorais@1.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}
assembly Main@1.0 {}
chorus > Suite@1.0 {
  assemblies { main Main@1.0 }
}

scena > TransitionKinds@1.0 {
  stage Start {
    tool noop()
    goto Mid
  }
  stage Mid {
    tool noop()
    when should_finish -> End
    on_error Recover
  }
  stage End {}
  stage Recover {}
  run { chorus: Suite@1.0 }
}
"""


def _canonical_transitions(canonical: CanonicalScena) -> dict[tuple[str, str], Any]:
    return {(t.from_, t.to): t for t in canonical.transitions}


def _plan_predicate_kinds(canonical: CanonicalScena) -> dict[tuple[str, str], str]:
    context = build_runtime_context(canonical, filename="contract.chord")
    plan = _build_executable_plan(context, canonical)
    kinds: dict[tuple[str, str], str] = {}
    for from_stage_id, edges in plan.transition_graph.items():
        for edge in edges:
            src = edge.from_stage_id.replace("stage_", "", 1)
            dst = edge.to_stage_id.replace("stage_", "", 1)
            kinds[(src, dst)] = edge.predicate_ir.kind
    return kinds


def test_mapping_table_is_pinned() -> None:
    assert TRANSITION_KIND_TO_CANONICAL_TYPE == {
        "goto": "goto",
        "when": "conditional",
        "on_error": "error",
        "default": "default",
    }


def test_on_error_survives_to_canonical_layer() -> None:
    canonical = chord_to_scena(CONTRACT_CHORD, filename="contract.chord")
    transitions = _canonical_transitions(canonical)
    assert ("Mid", "Recover") in transitions
    assert transitions[("Mid", "Recover")].type == "error"
    assert transitions[("Mid", "Recover")].condition is None


def test_on_error_predicate_is_error_in_executable_plan() -> None:
    canonical = chord_to_scena(CONTRACT_CHORD, filename="contract.chord")
    kinds = _plan_predicate_kinds(canonical)
    assert kinds[("Mid", "Recover")] == "error"


def test_goto_maps_to_goto_and_always_predicate() -> None:
    canonical = chord_to_scena(CONTRACT_CHORD, filename="contract.chord")
    transitions = _canonical_transitions(canonical)
    assert transitions[("Start", "Mid")].type == "goto"
    kinds = _plan_predicate_kinds(canonical)
    assert kinds[("Start", "Mid")] == "always"


def test_when_maps_to_conditional_with_expression_preserved() -> None:
    canonical = chord_to_scena(CONTRACT_CHORD, filename="contract.chord")
    transitions = _canonical_transitions(canonical)
    when_edge = transitions[("Mid", "End")]
    assert when_edge.type == "conditional"
    assert when_edge.condition == "should_finish"
    kinds = _plan_predicate_kinds(canonical)
    assert kinds[("Mid", "End")] == "conditional"


def _validated_scena_with_kindless_conditional_transition() -> ValidatedScena:
    return ValidatedScena(
        name="KindlessConditional",
        version=None,
        stages=(
            ValidatedStage(
                name="Alpha",
                type="custom",
                index=0,
                config={},
                metadata=ValidatedMetadata(values={}),
                schema=None,
            ),
            ValidatedStage(
                name="Beta",
                type="custom",
                index=1,
                config={},
                metadata=ValidatedMetadata(values={}),
                schema=None,
            ),
        ),
        transitions=(
            # Kind-less transition carrying a condition (expansion-synthesised
            # shape): the condition must NOT be dropped (M-S9).
            ValidatedTransition(
                from_="Alpha",
                to="Beta",
                index=0,
                condition="flag_set",
                kind="default",
                metadata=ValidatedMetadata(values={}),
                is_valid=True,
                error=None,
            ),
        ),
        overlays=(),
        expansions=(),
        metadata=ValidatedMetadata(values={}),
        errors=(),
    )


def test_kindless_transition_retains_default_and_condition() -> None:
    validated = _validated_scena_with_kindless_conditional_transition()
    expanded = expand_scena(validated, registry=None)
    from chorais.scena.canonicalisation.api import canonicalise

    canonical = canonicalise(expanded)
    transitions = _canonical_transitions(canonical)
    assert ("Alpha", "Beta") in transitions
    edge = transitions[("Alpha", "Beta")]
    assert edge.type == "default"
    assert edge.condition == "flag_set"

    from chorais.runtime.executable_plan import CanonicalTransition, PredicateIR, _normalise_predicate

    predicate = _normalise_predicate(
        CanonicalTransition(from_="Alpha", to="Beta", type="default", condition="flag_set")
    )
    assert isinstance(predicate, PredicateIR)
    assert predicate.kind == "conditional"
    assert predicate.expression == "flag_set"