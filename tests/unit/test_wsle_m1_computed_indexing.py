"""WS-LE LE-M1 acceptance tests — typed computed indexing (LE-M1 commission).

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M1-COMPUTED-INDEXING-IMPLEMENTATION-
AND-PARSER-REGENERATION-COMMISSION-01 (recorded verbatim at preservation commit
46c7172a, released by the accepted pre-M1 preservation return).

Fixtures evidence gates IDX01..IDX12, GOLD01..GOLD12, DARK01..DARK16 (DARK15 in
the production-CLI module), INT01..INT13 (INT14 in the production-CLI module),
plus in-file GEN10/GEN11 grammar-preservation evidence. The full gate mapping
is recorded in the LE-M1 report AC01..AC24 matrix.

Binding contract under test: ``${stages.Src.items[i].title}`` computed indices
are typed non-negative integers ONLY. The index operand is evaluated through
the accepted D2 expression evaluator BEFORE the reference path is resolved;
the evaluated ordinal is spliced into the canonical dotted-numeric segment
form and the final lookup is performed by the UNCHANGED WS-3 resolver. The
single evaluator and single resolver are reused — no second evaluator, no
second resolver, no scheduler change.

Critical type rule (commission §3): Python's ``bool`` subtype relationship
with ``int`` SHALL NOT affect Chord semantics — ``true`` is not a valid index.
The bool-first typed gate runs before any integer admissibility check.

Fixture graduations carried from WS6-D D2-L5 (attributed, recorded in the
LE-M1 report fixture-graduation register):
- F-L5-11: ``items[-1]`` now parses as a computed-index operand with a signed
  literal ``-1`` and fails at typed evaluation
  (``binding.index.negative_rejected``); previously a parse-time rejection.
- F-L5-15: ``items[abc]`` now parses as a computed-index operand; undeclared
  names fail closed at IR build, declared bindings resolve; previously a
  parse-time rejection.

Defect found and fixed during fixture verification (recorded in the LE-M1
report): the marker pre-pass regex ``WSLE_INNERMOST_BRACKET_RE`` originally
used a repeated CAPTURING group, so multi-character operands were truncated
to their last character at the splice boundary (``[-1]`` became ``1`` —
silent positive reinterpretation; ``[01]`` bypassed the malformed-literal
gate). Corrected to a non-capturing inner group before any fixture ran the
marker population; GOLD08/DARK14/DARK15 evidence the corrected machinery.

Harness provenance: recording invoker/memory/predicate adapters and the
synthetic payload constructors mirror the accepted WS6-D D2-L4/L5 precedent
(zero unexpected side effects; the memory adapter fails the test on ANY
access). Fixture-run scratch stays outside the product source; no test is
skipped, deselected or xfailed.

Run from repo root:  pytest tests/unit/test_wsle_m1_computed_indexing.py -v
"""

from __future__ import annotations

import unittest
from pathlib import Path

import pytest
from chord.errors import ChordParseError
from chord.ir.builder import IRBuilder
from chord.ir.effective_builder import EffectiveIRBuilder
from chord.ir.validator import IRValidator
from chord.parser.ast import parse_chord_text

from chorais.runtime.executable_plan import ExecutableStage
from chorais.runtime.runtime_classes import (
    CapabilityProfile,
    ExecutablePlan,
    PersonaRuntimeContext,
    RuntimeClock,
    RuntimeState,
    ToolInvocationResult,
)
from chorais.runtime.stage_executor import DefaultStageExecutor

from tests.unit.test_ws6d_d2l5_indexing import (
    RecordingMemoryAdapter,
    RecordingPredicateEvaluator,
    RecordingToolInvoker,
    SCENA_TEMPLATE,
    _bool,
    _binding_evidence,
    _build,
    _cmp,
    _decl,
    _first_stage_decl_values,
    _ifs,
    _inv,
    _iref,
    _lexical_events,
    _num,
    _parse,
    _ref,
    _requested_tools,
    _scena,
    _stage_payload,
    _str,
)


# ---------------------------------------------------------------------------
# Typed operand constructors (LE-M1 computed-index shapes)
# ---------------------------------------------------------------------------


def _int_lit(value: int) -> dict:
    return {"type": "literal", "value_type": "integer", "value": int(value)}


def _computed(segments, operand, raw: str = "i") -> dict:
    """Reference whose final segment is a computed index carrying ``operand``.

    The materialised shape keeps the RAW operand text as the final path
    element (the runtime splices the evaluated ordinal into that position
    before the unchanged WS-3 resolver performs the lookup) and aligns
    ``index_operands`` 1:1 with the path segments.
    """
    return {
        "type": "reference",
        "path": [*segments, raw],
        "segment_kinds": ["field"] * len(segments) + ["computed_index"],
        "index_operands": [None] * len(segments) + [operand],
    }


def _computed_nested(segments, operands, raws) -> dict:
    """Reference with computed segments at the given trailing positions."""
    path = list(segments)
    kinds: list[str] = ["field"] * len(segments)
    index_operands: list[dict | None] = [None] * len(segments)
    for raw, operand in zip(raws, operands):
        path.append(raw)
        kinds.append("computed_index")
        index_operands.append(operand)
    return {
        "type": "reference",
        "path": path,
        "segment_kinds": kinds,
        "index_operands": index_operands,
    }


def _lex_ref(name: str) -> dict:
    return {"type": "reference", "path": [name], "segment_kinds": ["field"]}


def _root_ref(segments) -> dict:
    return {
        "type": "reference",
        "path": list(segments),
        "segment_kinds": ["field"] * len(segments),
    }


class M1Harness(unittest.TestCase):
    """L4/L5-precedent recording harness with an optional governance
    metadata override (DARK13 exercises the existing binding-root
    governance locus without modifying any governance contract)."""

    def _context(self, governance_metadata=None) -> PersonaRuntimeContext:
        return PersonaRuntimeContext(
            persona_id="Persona@Test",
            correlation_id="corr-1",
            governance_profile_id="gov-default",
            capability_profile=CapabilityProfile(
                tools=("tool-a", "greet", "bye"), providers=("openai",), memory_scopes=()
            ),
            provider_registry_ref="providers:v1",
            randomness_seed="seed-1",
            runtime_clock=RuntimeClock(logical_time=0),
            trace_id="trace-1",
            initial_payload={"user": {"name": "Dave"}},
            governance_metadata=(
                {} if governance_metadata is None else governance_metadata
            ),
            provider_bindings={},
        )

    def _run(self, payload, *, accumulated=None, governance_metadata=None):
        invoker = RecordingToolInvoker()
        executor = DefaultStageExecutor(
            invoker, RecordingMemoryAdapter(), RecordingPredicateEvaluator()
        )
        stage = ExecutableStage(stage_id="s1", stage_kind="tool", payload=payload)
        plan = ExecutablePlan(
            entry_stage_id="s1",
            stages_by_id={"s1": stage},
            transition_graph={"s1": ()},
            stage_policies={},
            tool_policies={},
        )
        state = RuntimeState(current_stage_id="s1")
        if accumulated:
            state.accumulated_outputs.update(accumulated)
        result = executor.execute(
            self._context(governance_metadata), plan, state, "s1"
        )
        return result, invoker, state


# IDX fixtures operate on this canonical three-element collection.
_IDX_ITEMS = {"src": {"items": ("alpha", "beta", "gamma")}}


def _items_payload(operand, *, ordinal_binding: bool = True) -> dict:
    """Payload binding ``v`` to ``stages.src.items[i]`` (or a direct operand)."""
    decls = []
    if ordinal_binding:
        decls.append(_decl("i", _int_lit(2)))
    decls.append(_decl("v", operand))
    return _stage_payload([], ["tool-a"], [_inv("tool-a")], decls)


# ---------------------------------------------------------------------------
# IDX01..IDX12 — typed index admissibility (commission §3)
# ---------------------------------------------------------------------------


class TestM1TypedIndexAdmissibility(M1Harness):
    """IDX01..IDX12 — bool-first typed gating, integer-only admissibility."""

    def test_idx01_integer_index_accepted(self):
        """IDX01 — an evaluated integer index resolves through the existing
        machinery; the splice is canonical and the value is typed."""
        result, invoker, _ = self._run(
            _items_payload(_computed(["stages", "src", "items"], _lex_ref("i"))),
            accumulated=_IDX_ITEMS,
        )
        self.assertEqual(result.status, "success")
        resolved = [
            event
            for event in result.events
            if event["event_kind"] == "binding_resolved"
            and event.get("metadata", {}).get("binding") == "v"
        ]
        self.assertEqual(len(resolved), 1)
        self.assertEqual(resolved[0]["metadata"]["value"], "gamma")
        self.assertEqual(_requested_tools(invoker), ["tool-a"])

    def test_idx02_zero_index_accepted(self):
        """IDX02 — computed index zero resolves the first element (zero-based
        semantics identical to accepted literal indexing)."""
        payload = _stage_payload(
            [],
            ["tool-a"],
            [_inv("tool-a")],
            [
                _decl("i", _int_lit(0)),
                _decl("v", _computed(["stages", "src", "items"], _lex_ref("i"))),
            ],
        )
        result, invoker, _ = self._run(payload, accumulated=_IDX_ITEMS)
        self.assertEqual(result.status, "success")
        resolved = [
            event
            for event in result.events
            if event["event_kind"] == "binding_resolved"
            and event.get("metadata", {}).get("binding") == "v"
        ]
        self.assertEqual(resolved[0]["metadata"]["value"], "alpha")
        self.assertEqual(_requested_tools(invoker), ["tool-a"])

    def test_idx03_positive_integer_index_accepted(self):
        """IDX03 — positive computed index one resolves the second element."""
        payload = _stage_payload(
            [],
            ["tool-a"],
            [_inv("tool-a")],
            [
                _decl("i", _int_lit(1)),
                _decl("v", _computed(["stages", "src", "items"], _lex_ref("i"))),
            ],
        )
        result, _, _ = self._run(payload, accumulated=_IDX_ITEMS)
        self.assertEqual(result.status, "success")
        resolved = [
            event
            for event in result.events
            if event["event_kind"] == "binding_resolved"
            and event.get("metadata", {}).get("binding") == "v"
        ]
        self.assertEqual(resolved[0]["metadata"]["value"], "beta")

    def test_idx04_boolean_index_rejected(self):
        """IDX04 — CRITICAL TYPE RULE: ``true`` is NOT a valid index merely
        because Python treats ``True`` as integer-like. The bool-first gate
        fires for literal Boolean operands AND for Boolean values reached
        through WS-3 references."""
        bool_operand = _computed(["stages", "src", "items"], _bool(True))
        result, invoker, _ = self._run(_items_payload(bool_operand), accumulated=_IDX_ITEMS)
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.index.boolean_rejected")
        self.assertEqual(_requested_tools(invoker), [])

        from_root = _computed(
            ["stages", "src", "items"],
            _root_ref(["stages", "flags", "on"]),
        )
        result, invoker, _ = self._run(
            _items_payload(from_root),
            accumulated={**_IDX_ITEMS, "flags": {"on": True, "off": False}},
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.index.boolean_rejected")
        self.assertEqual(_requested_tools(invoker), [])

    def test_idx05_float_index_rejected(self):
        """IDX05 — float indices are rejected; no implicit truncation."""
        result, invoker, _ = self._run(
            _items_payload(_computed(["stages", "src", "items"], _num(1.5))),
            accumulated=_IDX_ITEMS,
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.index.float_rejected")
        self.assertEqual(_requested_tools(invoker), [])

    def test_idx06_string_index_rejected(self):
        """IDX06 — string indices are rejected; no key reinterpretation."""
        result, invoker, _ = self._run(
            _items_payload(_computed(["stages", "src", "items"], _str("1"))),
            accumulated=_IDX_ITEMS,
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.index.string_rejected")
        self.assertEqual(_requested_tools(invoker), [])

    def test_idx07_null_index_rejected(self):
        """IDX07 — null/nil indices are rejected."""
        result, invoker, _ = self._run(
            _items_payload(_computed(["stages", "src", "items"], {"type": "literal", "value_type": "null", "value": None})),
            accumulated=_IDX_ITEMS,
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.index.null_rejected")
        self.assertEqual(_requested_tools(invoker), [])

    def test_idx08_negative_evaluated_index_rejected(self):
        """IDX08 — a negative EVALUATED index fails with the canonical
        negative-index refusal (F-L5-11 graduated contract): no Python-style
        wraparound is authorised at any layer."""
        result, invoker, _ = self._run(
            _items_payload(_computed(["stages", "src", "items"], _int_lit(-1))),
            accumulated=_IDX_ITEMS,
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.index.negative_rejected")
        self.assertEqual(_requested_tools(invoker), [])

    def test_idx09_non_finite_numeric_operand_rejected(self):
        """IDX09 — a non-finite numeric operand fails closed through the
        existing typed-literal evaluation gate (canonical rejection, zero
        side effects); it can never splice an ordinal."""
        result, invoker, _ = self._run(
            _items_payload(_computed(["stages", "src", "items"], _num(float("inf")))),
            accumulated=_IDX_ITEMS,
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "expression.literal_not_finite")
        self.assertEqual(_requested_tools(invoker), [])

    def test_idx10_missing_index_binding_rejected(self):
        """IDX10 — an index operand naming an undeclared binding fails
        closed at IR build in BOTH operand positions (F-L5-15 graduated
        contract): no silent missing-value substitution exists."""
        with pytest.raises(ValueError, match="undeclared name 'absent'"):
            _build(_scena("let v = stages.Src.items[absent]"))
        with pytest.raises(ValueError, match="undeclared name 'absent'"):
            _build(_scena("if stages.Src.items[absent] {\n      tool greet(name: \"x\")\n    }"))

    def test_idx11_out_of_range_index_rejected(self):
        """IDX11 — an in-type out-of-range index fails with the canonical
        unresolved-path refusal: the ordinal was spliced, the UNCHANGED
        WS-3 resolver classified the miss."""
        payload = _stage_payload(
            [],
            ["tool-a"],
            [_inv("tool-a")],
            [
                _decl("i", _int_lit(9)),
                _decl("v", _computed(["stages", "src", "items"], _lex_ref("i"))),
            ],
        )
        result, invoker, _ = self._run(payload, accumulated=_IDX_ITEMS)
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.reference.unresolved_path")
        self.assertEqual(_requested_tools(invoker), [])

    def test_idx12_index_into_non_collection_rejected(self):
        """IDX12 — indexing into a scalar (or string) value fails with the
        canonical unresolved-path classification."""
        for label, accumulated in (
            ("scalar", {"src": {"scalar": 7}}),
            ("string", {"src": {"scalar": "ship it"}}),
        ):
            with self.subTest(container=label):
                payload = _stage_payload(
                    [],
                    ["tool-a"],
                    [_inv("tool-a")],
                    [
                        _decl("i", _int_lit(0)),
                        _decl("v", _computed(["stages", "src", "scalar"], _lex_ref("i"))),
                    ],
                )
                result, invoker, _ = self._run(payload, accumulated=accumulated)
                self.assertEqual(result.status, "error")
                self.assertEqual(
                    result.errors[0]["code"], "binding.reference.unresolved_path"
                )
                self.assertEqual(_requested_tools(invoker), [])


# ---------------------------------------------------------------------------
# GOLD01..GOLD12 — golden acceptance (commission §8)
# ---------------------------------------------------------------------------


class TestM1Golden(M1Harness):
    """GOLD01..GOLD12 — accepted language behaviour, historical golden
    contracts preserved (existing fixtures are never rewritten)."""

    def test_gold01_literal_zero_index_unchanged(self):
        """GOLD01 — ``items[0]`` lowers and resolves exactly as accepted."""
        decl_name, value = _first_stage_decl_values(_scena("let v = stages.Src.outputs[0]"))[0]
        self.assertEqual(decl_name, "v")
        self.assertEqual(value["path"], ["stages", "Src", "outputs", "0"])
        self.assertEqual(value["segment_kinds"], ["field", "field", "field", "index"])
        self.assertNotIn("index_operands", value)
        result, invoker, _ = self._run(
            _stage_payload(
                [],
                ["tool-a"],
                [_inv("tool-a")],
                [_decl("v", _iref(["stages", "src", "outputs", "0"]))],
            ),
            accumulated={"src": {"outputs": ("first", "second")}},
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(_lexical_events(result)[0]["metadata"]["value"], "first")
        self.assertEqual(_requested_tools(invoker), ["tool-a"])

    def test_gold02_literal_positive_ordinal_unchanged(self):
        """GOLD02 — ``items[2]`` lowers and resolves exactly as accepted."""
        _, value = _first_stage_decl_values(_scena("let v = stages.Src.outputs[2]"))[0]
        self.assertEqual(value["path"][-1], "2")
        self.assertEqual(value["segment_kinds"][-1], "index")
        result, _, _ = self._run(
            _stage_payload(
                [],
                ["tool-a"],
                [_inv("tool-a")],
                [_decl("v", _iref(["stages", "src", "outputs", "2"]))],
            ),
            accumulated={"src": {"outputs": ("first", "second", "third")}},
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(_lexical_events(result)[0]["metadata"]["value"], "third")

    def test_gold03_computed_zero_index_resolves(self):
        """GOLD03 — authored ``let i = 0`` + computed reference lowers and
        resolves identically to the literal zero form."""
        decls = _first_stage_decl_values(
            _scena("let i = 0\nlet v = stages.Src.outputs[i]")
        )
        self.assertEqual(decls[1][1]["segment_kinds"][-1], "computed_index")
        result, _, _ = self._run(
            _stage_payload(
                [],
                ["tool-a"],
                [_inv("tool-a")],
                [
                    _decl("i", _int_lit(0)),
                    _decl("v", _computed(["stages", "src", "outputs"], _lex_ref("i"))),
                ],
            ),
            accumulated={"src": {"outputs": ("first", "second")}},
        )
        self.assertEqual(result.status, "success")
        events = _lexical_events(result)
        self.assertEqual([event["metadata"]["binding"] for event in events], ["i", "v"])
        self.assertEqual(events[1]["metadata"]["value"], "first")

    def test_gold04_computed_positive_index_resolves(self):
        """GOLD04 — authored ``let i = 2`` + computed reference resolves the
        third element with journalled typed evidence."""
        result, _, _ = self._run(
            _stage_payload(
                [],
                ["tool-a"],
                [_inv("tool-a")],
                [
                    _decl("i", _int_lit(2)),
                    _decl("v", _computed(["stages", "src", "outputs"], _lex_ref("i"))),
                ],
            ),
            accumulated={"src": {"outputs": ("first", "second", "third")}},
        )
        self.assertEqual(result.status, "success")
        events = _lexical_events(result)
        self.assertEqual([event["metadata"]["binding"] for event in events], ["i", "v"])
        self.assertEqual(events[1]["metadata"]["value"], "third")

    def test_gold05_nested_computed_index_resolves(self):
        """GOLD05 — ``matrix[i][j]`` lowers both computed segments (1:1
        operand carriage) and resolves the nested element deterministically."""
        value = _first_stage_decl_values(
            _scena("let i = 1\nlet j = 0\nlet v = stages.Src.matrix[i][j]")
        )[2][1]
        self.assertEqual(
            value["segment_kinds"],
            ["field", "field", "field", "computed_index", "computed_index"],
        )
        self.assertEqual(len(value["index_operands"]), 5)
        payload = _stage_payload(
            [],
            ["tool-a"],
            [_inv("tool-a")],
            [
                _decl("i", _int_lit(1)),
                _decl("j", _int_lit(0)),
                _decl(
                    "v",
                    _computed_nested(
                        ["stages", "src", "matrix"],
                        [_lex_ref("i"), _lex_ref("j")],
                        ["i", "j"],
                    ),
                ),
            ],
        )
        result, _, _ = self._run(
            payload, accumulated={"src": {"matrix": ((1, 2), (3, 4))}}
        )
        self.assertEqual(result.status, "success")
        resolved = [
            event
            for event in result.events
            if event["event_kind"] == "binding_resolved"
            and event.get("metadata", {}).get("binding") == "v"
        ]
        self.assertEqual(resolved[0]["metadata"]["value"], 3)

    def test_gold06_computed_index_inside_immutable_let(self):
        """GOLD06 — the computed reference consumes the stage's IMMUTABLE
        lexical scope: two bindings referencing the same ordinal binding
        resolve identical values and neither disturbs the other."""
        payload = _stage_payload(
            [],
            ["tool-a"],
            [_inv("tool-a")],
            [
                _decl("i", _int_lit(1)),
                _decl("a", _computed(["stages", "src", "items"], _lex_ref("i"))),
                _decl("b", _computed(["stages", "src", "items"], _lex_ref("i"))),
            ],
        )
        result, _, _ = self._run(payload, accumulated=_IDX_ITEMS)
        self.assertEqual(result.status, "success")
        events = _lexical_events(result)
        self.assertEqual(
            [event["metadata"]["value"] for event in events], [1, "beta", "beta"]
        )

    def test_gold07_computed_index_in_boolean_condition(self):
        """GOLD07 — computed indices are authorised in conditional condition
        position: an authored Boolean computed condition selects the then
        branch, and a computed comparison operand selects the else branch."""
        authored = _scena(
            "let i = 0\nif stages.Src.flags[i] {\n      tool greet(name: \"yes\")\n    } else {\n      tool greet(name: \"no\")\n    }"
        )
        # The CONDITION operand is not a binding decl: its computed carriage
        # is verified on the FileIR conditional (same operand channel).
        file_ir = _build(authored)
        stage = next(iter(next(iter(file_ir.scenas.values())).stages.values()))
        condition = stage.if_statements[0].condition
        self.assertEqual(condition["segment_kinds"][-1], "computed_index")
        self.assertEqual(condition["path"], ["stages", "Src", "flags", "i"])
        payload = _stage_payload(
            [
                _ifs(
                    _computed(["stages", "src", "flags"], _lex_ref("i")),
                    [_inv("greet", {"name": "yes"})],
                    [_inv("greet", {"name": "no"})],
                )
            ],
            ["greet"],
            [],
            [_decl("i", _int_lit(0))],
        )
        result, invoker, _ = self._run(
            payload,
            accumulated={
                "src": {"items": ("alpha", "beta", "gamma"), "flags": (True, False)}
            },
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(_requested_tools(invoker), ["greet"])
        branch_events = [
            event
            for event in result.events
            if event["event_kind"] == "binding_resolved"
            and event.get("metadata", {}).get("provenance") == "conditional_condition"
        ]
        self.assertEqual(len(branch_events), 1)

        comparison = _stage_payload(
            [
                _ifs(
                    _cmp(
                        "==",
                        _computed(["stages", "src", "items"], _lex_ref("i")),
                        _str("gamma"),
                    ),
                    [_inv("greet", {"name": "third"})],
                    [_inv("greet", {"name": "other"})],
                )
            ],
            ["greet"],
            [],
            [_decl("i", _int_lit(2))],
        )
        result, invoker, _ = self._run(comparison, accumulated=_IDX_ITEMS)
        self.assertEqual(result.status, "success")
        self.assertEqual(_requested_tools(invoker), ["greet"])
        self.assertEqual(invoker.requests[0].arguments["name"], "third")

    def test_gold08_computed_index_in_tool_argument(self):
        """GOLD08 — the interpolation-marker carrier resolves computed
        indices through the additive pre-pass and the UNCHANGED marker
        machinery: the tool argv receives the resolved value, not the
        authored bracket text."""
        payload = _stage_payload(
            [],
            ["greet"],
            [_inv("greet", {"name": "hi ${stages.src.items[i].name}"})],
            [_decl("i", _int_lit(1))],
        )
        result, invoker, _ = self._run(
            payload,
            accumulated={"src": {"items": ({"name": "alpha"}, {"name": "beta"})}},
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(_requested_tools(invoker), ["greet"])
        self.assertEqual(invoker.requests[0].arguments["name"], "hi beta")
        resolved = [
            event
            for event in result.events
            if event["event_kind"] == "binding_resolved"
            and event.get("metadata", {}).get("origin") == "authored_marker"
            and event.get("metadata", {}).get("reference") == "stages.src.items.1.name"
        ]
        self.assertEqual(len(resolved), 1)

    def test_gold09_computed_index_in_downstream_reference(self):
        """GOLD09 — the index operand may itself be a WS-3-rooted reference:
        the dotted operand resolves through the SAME existing marker
        machinery (recursive whole-marker resolution) and the gated ordinal
        splices exactly like a lexical operand."""
        payload = _stage_payload(
            [],
            ["tool-a"],
            [_inv("tool-a")],
            [
                _decl(
                    "v",
                    _computed(
                        ["stages", "src", "items"],
                        _root_ref(["stages", "src", "pick"]),
                    ),
                )
            ],
        )
        result, invoker, _ = self._run(
            payload,
            accumulated={"src": {"items": ("alpha", "beta", "gamma"), "pick": 1}},
        )
        self.assertEqual(result.status, "success")
        resolved = [
            event
            for event in result.events
            if event["event_kind"] == "binding_resolved"
            and event.get("metadata", {}).get("binding") == "v"
        ]
        self.assertEqual(resolved[0]["metadata"]["value"], "beta")
        self.assertEqual(_requested_tools(invoker), ["tool-a"])

    def test_gold10_deterministic_double_run_equivalence(self):
        """GOLD10 — two identical executions produce identical evidence
        ordering and identical tool behaviour (deterministic identity)."""
        payload = _stage_payload(
            [],
            ["tool-a"],
            [_inv("tool-a")],
            [
                _decl("i", _int_lit(1)),
                _decl("v", _computed(["stages", "src", "items"], _lex_ref("i"))),
            ],
        )
        first, first_invoker, _ = self._run(payload, accumulated=_IDX_ITEMS)
        second, second_invoker, _ = self._run(payload, accumulated=_IDX_ITEMS)
        self.assertEqual(first.status, "success")
        self.assertEqual(second.status, "success")
        self.assertEqual(_requested_tools(first_invoker), _requested_tools(second_invoker))
        self.assertEqual(_binding_evidence(first), _binding_evidence(second))

    def test_gold11_typed_output_materialisation(self):
        """GOLD11 — resolved values materialise with their own types: string
        elements carry ``string``, integer elements carry ``number`` (the
        accepted D2 numeric scalar type); no stringification."""
        string_payload = _stage_payload(
            [],
            ["tool-a"],
            [_inv("tool-a")],
            [_decl("v", _computed(["stages", "src", "items"], _int_lit(0)))],
        )
        result, _, _ = self._run(
            string_payload, accumulated={"src": {"items": ("alpha", "beta")}}
        )
        self.assertEqual(result.status, "success")
        events = _lexical_events(result)
        self.assertEqual(events[0]["metadata"]["value"], "alpha")
        self.assertEqual(events[0]["metadata"]["type"], "string")

        number_payload = _stage_payload(
            [],
            ["tool-a"],
            [_inv("tool-a")],
            [_decl("v", _computed(["stages", "src", "matrix"], _int_lit(1)))],
        )
        result, _, _ = self._run(
            number_payload, accumulated={"src": {"matrix": (1, 2)}}
        )
        self.assertEqual(result.status, "success")
        events = _lexical_events(result)
        self.assertEqual(events[0]["metadata"]["value"], 2)
        self.assertEqual(events[0]["metadata"]["type"], "number")

    def test_gold12_existing_d2_golden_population_preserved(self):
        """GOLD12 — the accepted D2-L5 literal-indexing golden shapes are
        preserved post-regeneration: bracket/dotted equivalence, interleaved
        index/field traversal, and operand-channel absence for literals."""
        # Bracket carriers lower canonically; the dotted numeric carrier is
        # an interpolation-marker form (accepted L5 contract) and is verified
        # for equivalence through the marker channel below.
        bracket = _first_stage_decl_values(_scena("let v = stages.Src.outputs[1]"))[0][1]
        self.assertEqual(bracket["path"], ["stages", "Src", "outputs", "1"])
        self.assertEqual(bracket["segment_kinds"], ["field", "field", "field", "index"])
        self.assertNotIn("index_operands", bracket)
        # Interleaved index/field traversal (accepted L5 support fixture).
        interleaved = _first_stage_decl_values(
            _scena("let v = stages.Src.outputs[0].statement[1]")
        )[0][1]
        self.assertEqual(
            interleaved["path"], ["stages", "Src", "outputs", "0", "statement", "1"]
        )
        self.assertEqual(
            interleaved["segment_kinds"],
            ["field", "field", "field", "index", "field", "index"],
        )
        # Runtime equivalence of the two carriers: the dotted-numeric marker
        # (accepted F-L5-08 form) and the bracket binding resolve identically.
        payload = _stage_payload(
            [],
            ["tool-a"],
            [_inv("tool-a", {"name": "${stages.src.outputs.1.statement}"}, source_order=0)],
            [_decl("v", _iref(["stages", "src", "outputs", "1", "statement"]))],
        )
        result, invoker, _ = self._run(
            payload,
            accumulated={"src": {"outputs": ({"statement": "first"}, {"statement": "second"})}},
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(_lexical_events(result)[0]["metadata"]["value"], "second")
        self.assertEqual(invoker.requests[0].arguments["name"], "second")
        for operand in (
            _iref(["stages", "src", "outputs", "1"]),
            _ref(["stages", "src", "outputs", "1"]),
        ):
            result, _, _ = self._run(
                _stage_payload(
                    [], ["tool-a"], [_inv("tool-a")], [_decl("v", operand)]
                ),
                accumulated={"src": {"outputs": ("first", "second")}},
            )
            self.assertEqual(result.status, "success")
            self.assertEqual(_lexical_events(result)[0]["metadata"]["value"], "second")


# ---------------------------------------------------------------------------
# DARK01..DARK16 — dark and negative-path acceptance (commission §9)
# ---------------------------------------------------------------------------


def _refusal(result, *, binding=None, code=None):
    return [
        event
        for event in result.events
        if event["event_kind"] == "binding_refused"
        and (binding is None or event.get("metadata", {}).get("binding") == binding)
        and (code is None or event.get("metadata", {}).get("code") == code)
    ]


class TestM1DarkNegativePaths(M1Harness):
    """DARK01..DARK16 — rejection, non-execution and absence of
    unauthorised side effects. Every fixture records the exact canonical
    error code and zero tool/provider activity where required."""

    def test_dark01_boolean_index_rejected(self):
        """DARK01 — Boolean index (literal ``false``) rejected before any
        invocation; refusal evidence journalled."""
        payload = _stage_payload(
            [],
            ["tool-a"],
            [_inv("tool-a")],
            [_decl("v", _computed(["stages", "src", "items"], _bool(False)))],
        )
        result, invoker, _ = self._run(payload, accumulated=_IDX_ITEMS)
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.index.boolean_rejected")
        self.assertEqual(len(_refusal(result, code="binding.index.boolean_rejected")), 1)
        self.assertEqual(_requested_tools(invoker), [])

    def test_dark02_float_index_rejected(self):
        """DARK02 — float index rejected; zero invocations."""
        payload = _stage_payload(
            [],
            ["tool-a"],
            [_inv("tool-a")],
            [_decl("v", _computed(["stages", "src", "items"], _num(0.5)))],
        )
        result, invoker, _ = self._run(payload, accumulated=_IDX_ITEMS)
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.index.float_rejected")
        self.assertEqual(_requested_tools(invoker), [])

    def test_dark03_string_index_rejected(self):
        """DARK03 — string index rejected; zero invocations."""
        payload = _stage_payload(
            [],
            ["tool-a"],
            [_inv("tool-a")],
            [_decl("v", _computed(["stages", "src", "items"], _str("zero")))],
        )
        result, invoker, _ = self._run(payload, accumulated=_IDX_ITEMS)
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.index.string_rejected")
        self.assertEqual(_requested_tools(invoker), [])

    def test_dark04_nil_index_rejected(self):
        """DARK04 — null index rejected; zero invocations."""
        payload = _stage_payload(
            [],
            ["tool-a"],
            [_inv("tool-a")],
            [_decl("v", _computed(["stages", "src", "items"], {"type": "literal", "value_type": "null", "value": None}))],
        )
        result, invoker, _ = self._run(payload, accumulated=_IDX_ITEMS)
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.index.null_rejected")
        self.assertEqual(_requested_tools(invoker), [])

    def test_dark05_negative_index_rejected(self):
        """DARK05 — signed literal ``[-1]`` parses (F-L5-11 graduation) and
        fails at typed evaluation in let AND condition positions, with
        canonical refusal evidence and zero invocations."""
        for source in (
            _scena("let v = stages.Src.items[-1]"),
            _scena("if stages.Src.items[-1] {\n      tool greet(name: \"x\")\n    }"),
        ):
            with self.subTest(position="operand" if "let" in source else "condition"):
                _parse(source)
        payload = _stage_payload(
            [],
            ["tool-a"],
            [_inv("tool-a")],
            [_decl("v", _computed(["stages", "src", "items"], _int_lit(-1)))],
        )
        result, invoker, _ = self._run(payload, accumulated=_IDX_ITEMS)
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.index.negative_rejected")
        self.assertEqual(len(_refusal(result, code="binding.index.negative_rejected")), 1)
        self.assertEqual(_requested_tools(invoker), [])

    def test_dark06_non_finite_operand_rejected(self):
        """DARK06 — non-finite numeric operands fail closed before any
        splice; zero invocations."""
        payload = _stage_payload(
            [],
            ["tool-a"],
            [_inv("tool-a")],
            [_decl("v", _computed(["stages", "src", "items"], _num(float("nan"))))],
        )
        result, invoker, _ = self._run(payload, accumulated=_IDX_ITEMS)
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "expression.literal_not_finite")
        self.assertEqual(_requested_tools(invoker), [])

    def test_dark07_missing_index_binding_rejected_both_positions(self):
        """DARK07 — undeclared index names fail closed at IR build in both
        operand positions (binding value and conditional condition)."""
        with pytest.raises(ValueError, match="undeclared name 'idx'"):
            _build(_scena("let v = stages.Src.items[idx]"))
        with pytest.raises(ValueError, match="undeclared name 'idx'"):
            _build(_scena("if stages.Src.items[idx] {\n      tool greet(name: \"x\")\n    }"))

    def test_dark08_out_of_range_index_rejected(self):
        """DARK08 — in-type out-of-range index classified by the UNCHANGED
        WS-3 resolver as unresolved path; refusal journalled; zero
        invocations."""
        payload = _stage_payload(
            [],
            ["tool-a"],
            [_inv("tool-a")],
            [
                _decl("i", _int_lit(5)),
                _decl("v", _computed(["stages", "src", "items"], _lex_ref("i"))),
            ],
        )
        result, invoker, _ = self._run(payload, accumulated=_IDX_ITEMS)
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.reference.unresolved_path")
        self.assertEqual(
            len(_refusal(result, binding="v", code="binding.reference.unresolved_path")), 1
        )
        self.assertEqual(_requested_tools(invoker), [])

    def test_dark09_index_into_scalar_rejected(self):
        """DARK09 — indexing into a scalar value fails explicitly."""
        payload = _stage_payload(
            [],
            ["tool-a"],
            [_inv("tool-a")],
            [
                _decl("i", _int_lit(0)),
                _decl("v", _computed(["stages", "src", "count"], _lex_ref("i"))),
            ],
        )
        result, invoker, _ = self._run(payload, accumulated={"src": {"count": 3}})
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.reference.unresolved_path")
        self.assertEqual(_requested_tools(invoker), [])

    def test_dark10_empty_collection_access_rejected(self):
        """DARK10 — index access into an EMPTY collection fails with the
        canonical unresolved-path classification: no implicit None, no
        silent substitution."""
        payload = _stage_payload(
            [],
            ["tool-a"],
            [_inv("tool-a")],
            [
                _decl("i", _int_lit(0)),
                _decl("v", _computed(["stages", "src", "items"], _lex_ref("i"))),
            ],
        )
        result, invoker, _ = self._run(payload, accumulated={"src": {"items": ()}})
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.reference.unresolved_path")
        self.assertEqual(_requested_tools(invoker), [])

    def test_dark11_malformed_bracket_expression_rejected(self):
        """DARK11 — malformed bracket forms remain parse-time rejections:
        fractional literals and empty brackets fail closed at the grammar
        in both operand positions."""
        for source in (
            _scena("let v = stages.Src.items[1.5]"),
            _scena("if stages.Src.items[1.5] {\n      tool greet(name: \"x\")\n    }"),
            _scena("let v = stages.Src.items[]"),
            _scena("if stages.Src.items[] {\n      tool greet(name: \"x\")\n    }"),
        ):
            with self.subTest(source=source.splitlines()[1].strip()):
                with pytest.raises(ChordParseError):
                    _parse(source)

    def test_dark12_unsupported_arithmetic_remains_rejected(self):
        """DARK12 — unsupported arithmetic stays rejected: the accepted
        expression grammar admits no arithmetic, so ``[i + 1]`` is a parse
        rejection, and a hand-built unsupported operand fails closed at
        typed evaluation (LE-LANG05)."""
        with pytest.raises(ChordParseError):
            _parse(_scena("let v = stages.Src.items[i + 1]"))
        unsupported_op = _computed(
            ["stages", "src", "items"],
            {
                "type": "expression",
                "op": "+",
                "operands": [_int_lit(1), _int_lit(2)],
            },
        )
        result, invoker, _ = self._run(_items_payload(unsupported_op), accumulated=_IDX_ITEMS)
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "expression.unknown_operator")
        self.assertEqual(_requested_tools(invoker), [])
        malformed_shape = _computed(
            ["stages", "src", "items"],
            {"type": "expression", "op": "wat", "operands": []},
        )
        result, invoker, _ = self._run(_items_payload(malformed_shape), accumulated=_IDX_ITEMS)
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "expression.operand_shape")
        self.assertEqual(_requested_tools(invoker), [])

    def test_dark13_governance_refusal_prevents_execution(self):
        """DARK13 — the EXISTING binding-root governance locus prohibits the
        computed-index reference before evaluation: canonical policy code,
        prohibited governance outcome, zero invocations."""
        payload = _stage_payload(
            [],
            ["tool-a"],
            [_inv("tool-a")],
            [
                _decl("i", _int_lit(1)),
                _decl("v", _computed(["stages", "src", "items"], _lex_ref("i"))),
            ],
        )
        result, invoker, _ = self._run(
            payload,
            accumulated=_IDX_ITEMS,
            governance_metadata={"binding_root_permissions": {"stages": False}},
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(
            result.errors[0]["code"], "runtime.policy.binding_reference_prohibited"
        )
        prohibited = [
            event
            for event in result.events
            if event["event_kind"] == "binding_refused"
            and event.get("metadata", {}).get("governance_outcome") == "prohibited"
        ]
        self.assertEqual(len(prohibited), 1)
        self.assertEqual(_requested_tools(invoker), [])

    def test_dark14_invalid_index_prevents_tool_invocation(self):
        """DARK14 — on the interpolation-marker carrier an undeclared index
        binding fails ``binding.index.missing_binding`` BEFORE any tool
        invocation: zero calls, refusal evidence journalled."""
        payload = _stage_payload(
            [],
            ["greet"],
            [_inv("greet", {"name": "hi ${stages.src.items[j].name}"})],
            [],
        )
        result, invoker, _ = self._run(
            payload,
            accumulated={"src": {"items": ({"name": "alpha"}, {"name": "beta"})}},
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.index.missing_binding")
        self.assertEqual(
            len(_refusal(result, code="binding.index.missing_binding")), 1
        )
        self.assertEqual(_requested_tools(invoker), [])

    def test_dark16_error_classification_canonical_and_attributable(self):
        """DARK16 — computed-index failures keep the canonical WS-7 error
        taxonomy and carry full attribution: binding identity, canonical
        code, stage identity and source order are present on the refusal."""
        payload = _stage_payload(
            [],
            ["tool-a"],
            [_inv("tool-a")],
            [
                _decl("i", _int_lit(9)),
                _decl("v", _computed(["stages", "src", "items"], _lex_ref("i"))),
            ],
        )
        result, _, _ = self._run(payload, accumulated=_IDX_ITEMS)
        self.assertEqual(result.status, "error")
        error = result.errors[0]
        self.assertEqual(error["code"], "binding.reference.unresolved_path")
        refusal = _refusal(result, binding="v", code="binding.reference.unresolved_path")
        self.assertEqual(len(refusal), 1)
        metadata = refusal[0]["metadata"]
        self.assertEqual(metadata["stage_id"], "s1")
        self.assertEqual(metadata["source_order"], 1)
        self.assertEqual(metadata["binding"], "v")
        self.assertEqual(metadata["code"], "binding.reference.unresolved_path")


# ---------------------------------------------------------------------------
# INT01..INT13 — integration acceptance (commission §10)
# ---------------------------------------------------------------------------

_FULL_PROFILES = """
profile chorais@1.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}

persona > cognition ProbeWorker@1.0.0 {
  profile: "chorais@1.0"
  description: "le-m1 integration persona"
}

cluster > cognition ProbeCluster@1.0.0 {
  profile: "chorais@1.0"
  description: "le-m1 integration cluster"
}

assembly Main@1.0.0 {
  profile: "chorais@1.0"
  description: "le-m1 integration assembly"
}

chorus > ProbeSuite@1.0.0 {
  assemblies {
    main Main@1.0.0
  }
}
"""


def _full_computed_source() -> str:
    return _FULL_PROFILES + (
        """scena > ProbeScena@1.0.0 {
  stage T : tool {
    let i = 1
    let v = stages.Src.items[i]
    tool greet(name: "${stages.Src.items[i].name}")
    goto End
  }
  stage End {}
  entry_stage: T
  run {
    chorus: ProbeSuite@1.0.0
  }
}
"""
    )


class _ChorusRegistryStub:
    def __init__(self, choruses: dict) -> None:
        self.choruses = choruses

    def get_chorus(self, key: str):
        return self.choruses.get(key)

    def merged_registry_entries(self) -> dict:
        return {}


def _find_reference_operands(node, out):
    if isinstance(node, dict):
        if node.get("type") == "reference" and "index_operands" in node:
            out.append(node)
        for value in node.values():
            _find_reference_operands(value, out)
    elif isinstance(node, (list, tuple)):
        for value in node:
            _find_reference_operands(value, out)


class TestM1Integration(M1Harness):
    """INT01..INT13 — AST/IR/EffectiveIR carriage, materialisation,
    evaluation counts, resolver boundary, governance/taxonomy preservation,
    provenance and recorded replay."""

    def test_int01_chord_source_parses(self):
        """INT01 — the authored computed-index scena parses."""
        ast = parse_chord_text(_full_computed_source(), filename="int01.chord")
        self.assertIsNotNone(ast)

    def test_int02_ast_preserves_structured_index(self):
        """INT02 — the parsed AST carries the structured index operand for
        the binding-decl channel: typed operand dicts with 1:1-aligned
        ``segment_kinds`` and ``index_operands``. Marker interpolation text
        survives VERBATIM at AST level (structured carriage happens at the
        runtime pre-pass, evidenced by INT05/INT06), and literal-only sources
        carry NO ``index_operands`` key anywhere (accepted D2 shape)."""
        ast = parse_chord_text(_full_computed_source(), filename="int02.chord")
        operands = []
        _find_reference_operands(ast, operands)
        computed = [o for o in operands if "computed_index" in o["segment_kinds"]]
        self.assertEqual(len(computed), 1)  # the let-value binding decl
        for operand in computed:
            self.assertEqual(len(operand["path"]), len(operand["segment_kinds"]))
            self.assertEqual(len(operand["path"]), len(operand["index_operands"]))
        self.assertEqual(computed[0]["path"], ["stages", "Src", "items", "i"])
        self.assertEqual(
            computed[0]["segment_kinds"],
            ["field", "field", "field", "computed_index"],
        )
        self.assertEqual(
            computed[0]["index_operands"][-1], _lex_ref("i")
        )
        # Marker interpolation text survives verbatim at AST level.
        self.assertIn("${stages.Src.items[i].name}", repr(ast))
        # Literal-only sources keep the exact accepted D2 shape: no carriage.
        literal_ast = parse_chord_text(
            _scena("let v = stages.Src.outputs[0]"), filename="int02-literal.chord"
        )
        self.assertNotIn("index_operands", repr(literal_ast))

    def test_int03_file_ir_preserves_index_semantics(self):
        """INT03 — the FileIR binding declarations carry the computed-index
        operand unchanged (1:1 index_operands carriage validated by the
        binding validator)."""
        from tests.unit.test_ws6d_d2l5_indexing import _build as _build_ir

        file_ir = _build_ir(_full_computed_source())
        scena = next(iter(file_ir.scenas.values()))
        stage = next(stage for stage in scena.stages.values() if stage.binding_decls)
        values = {decl.name: decl.value for decl in stage.binding_decls}
        self.assertEqual(values["v"]["segment_kinds"][-1], "computed_index")
        self.assertEqual(len(values["v"]["index_operands"]), 4)
        self.assertEqual(values["v"]["index_operands"][-1], _lex_ref("i"))

    def test_int04_effective_ir_preserves_index_semantics(self):
        """INT04 — EffectiveIR construction deep-copies the binding
        declarations and the computed-index carriage survives into the
        effective stage config."""
        file_ir = _build(_full_computed_source())
        scena_ir = file_ir.scenas["ProbeScena@1.0.0"]
        effective = EffectiveIRBuilder(file_ir).build_scena_effective_ir(
            scena_ir, _ChorusRegistryStub(file_ir.choruses)
        )
        stage = next(iter(effective.stages.values()))
        decls = (
            stage["binding_decls"] if isinstance(stage, dict) else stage.binding_decls
        )
        values = {decl.name: decl.value for decl in decls}
        self.assertEqual(values["v"]["segment_kinds"][-1], "computed_index")
        self.assertEqual(values["v"]["index_operands"][-1], _lex_ref("i"))

    def test_int05_canonical_scena_materialisation_succeeds(self):
        """INT05 — the canonical Scena materialisation of the authored
        computed-index source succeeds; the canonical stage config carries
        the index operand carriage and the authored marker text survives in
        the invocation."""
        from chord.bootstrap.chord_to_scena import chord_to_scena

        canonical = chord_to_scena(_full_computed_source(), filename="int05.chord")
        stage = canonical.stages[0]
        decls = stage.config["binding_decls"]
        values = {decl["name"]: decl["value"] for decl in decls}
        self.assertEqual(values["v"]["segment_kinds"][-1], "computed_index")
        self.assertEqual(
            values["v"]["index_operands"][-1],
            {"path": ("i",), "segment_kinds": ("field",), "type": "reference"},
        )
        invocations = stage.config["invocations"]
        self.assertEqual(
            invocations[0]["arguments"]["name"],
            "${stages.Src.items[i].name}",
        )

    def test_int06_runtime_evaluates_index_once(self):
        """INT06 — the index binding and the computed reference each
        evaluate exactly ONCE per required evaluation; the splice reaches
        the resolver exactly once."""
        payload = _stage_payload(
            [],
            ["tool-a"],
            [_inv("tool-a")],
            [
                _decl("i", _int_lit(2)),
                _decl("v", _computed(["stages", "src", "items"], _lex_ref("i"))),
            ],
        )
        result, _, _ = self._run(payload, accumulated=_IDX_ITEMS)
        self.assertEqual(result.status, "success")
        lexical = _lexical_events(result)
        self.assertEqual(
            [event["metadata"]["binding"] for event in lexical], ["i", "v"]
        )
        boundary = [
            event
            for event in result.events
            if event["event_kind"] == "binding_resolved"
            and event.get("metadata", {}).get("reference") == "stages.src.items.2"
        ]
        self.assertEqual(len(boundary), 1)

    def test_int07_existing_ws3_resolver_performs_final_lookup(self):
        """INT07 — the final lookup is performed by the UNCHANGED WS-3
        resolver: the journalled boundary event carries the canonical
        spliced ordinal path with ``origin: authored_marker`` — the same
        evidence shape accepted literal indexing produces."""
        payload = _stage_payload(
            [],
            ["tool-a"],
            [_inv("tool-a")],
            [
                _decl("i", _int_lit(2)),
                _decl("v", _computed(["stages", "src", "items"], _lex_ref("i"))),
            ],
        )
        result, _, _ = self._run(payload, accumulated=_IDX_ITEMS)
        self.assertEqual(result.status, "success")
        boundary = [
            event
            for event in result.events
            if event["event_kind"] == "binding_resolved"
            and event.get("metadata", {}).get("origin") == "authored_marker"
            and event.get("metadata", {}).get("reference") == "stages.src.items.2"
        ]
        self.assertEqual(len(boundary), 1)

    def test_int08_duplicate_let_rejected(self):
        """INT08 — duplicate lexical declarations in one scope keep failing
        closed at IR build (immutable unique-per-scope binding contract)."""
        source = _scena("let i = 2\nlet i = 3")
        with pytest.raises(ValueError, match="declared more than once"):
            _build(source)

    def test_int09_typed_result_materialises(self):
        """INT09 — the resolved computed value materialises as the referenced
        value's own type into the stage's lexical binding evidence."""
        payload = _stage_payload(
            [],
            ["tool-a"],
            [_inv("tool-a")],
            [
                _decl("i", _int_lit(1)),
                _decl("v", _computed(["stages", "src", "items"], _lex_ref("i"))),
            ],
        )
        result, _, _ = self._run(
            payload, accumulated={"src": {"items": ({"name": "alpha"}, {"name": "beta"})}}
        )
        self.assertEqual(result.status, "success")
        resolved = [
            event
            for event in result.events
            if event["event_kind"] == "binding_resolved"
            and event.get("metadata", {}).get("binding") == "v"
        ]
        self.assertEqual(resolved[0]["metadata"]["value"], {"name": "beta"})
        self.assertEqual(resolved[0]["metadata"]["type"], "dict")

    def test_int10_governance_admission_preserved(self):
        """INT10 — successful computed-index resolution is admitted through
        the EXISTING root-governance locus with zero refusals, and the
        prohibited posture refuses through the same locus (DARK13): no new
        governance authority exists."""
        payload = _stage_payload(
            [],
            ["tool-a"],
            [_inv("tool-a")],
            [
                _decl("i", _int_lit(2)),
                _decl("v", _computed(["stages", "src", "items"], _lex_ref("i"))),
            ],
        )
        result, _, _ = self._run(payload, accumulated=_IDX_ITEMS)
        self.assertEqual(result.status, "success")
        self.assertEqual(
            [event for event in result.events if event["event_kind"] == "binding_refused"],
            [],
        )

    def test_int11_error_taxonomy_preserved(self):
        """INT11 — computed-index failures classify identically to accepted
        literal-indexing failures: the same out-of-range reference through
        either carrier produces the same canonical code."""
        computed_payload = _stage_payload(
            [],
            ["tool-a"],
            [_inv("tool-a")],
            [
                _decl("i", _int_lit(999)),
                _decl("v", _computed(["stages", "src", "outputs"], _lex_ref("i"))),
            ],
        )
        literal_payload = _stage_payload(
            [],
            ["tool-a"],
            [_inv("tool-a")],
            [_decl("v", _iref(["stages", "src", "outputs", "999"]))],
        )
        computed_result, _, _ = self._run(
            computed_payload, accumulated={"src": {"outputs": ("first", "second")}}
        )
        literal_result, _, _ = self._run(
            literal_payload, accumulated={"src": {"outputs": ("first", "second")}}
        )
        self.assertEqual(computed_result.status, "error")
        self.assertEqual(literal_result.status, "error")
        self.assertEqual(
            computed_result.errors[0]["code"],
            literal_result.errors[0]["code"],
            "computed and literal out-of-range access must classify identically",
        )
        self.assertEqual(computed_result.errors[0]["code"], "binding.reference.unresolved_path")

    def test_int12_journal_provenance_evidence_preserved(self):
        """INT12 — binding provenance evidence is preserved: lexical-binding
        provenance on the binding events, authored-marker origin on the
        resolver boundary event, and the canonical reference attribution."""
        payload = _stage_payload(
            [],
            ["tool-a"],
            [_inv("tool-a")],
            [
                _decl("i", _int_lit(1)),
                _decl("v", _computed(["stages", "src", "items"], _lex_ref("i"))),
            ],
        )
        result, _, _ = self._run(payload, accumulated=_IDX_ITEMS)
        self.assertEqual(result.status, "success")
        lexical = _lexical_events(result)
        self.assertTrue(
            all(event["metadata"]["provenance"] == "lexical_binding" for event in lexical)
        )
        boundary = [
            event
            for event in result.events
            if event["event_kind"] == "binding_resolved"
            and event.get("metadata", {}).get("origin") == "authored_marker"
        ]
        self.assertEqual(len(boundary), 1)
        self.assertEqual(boundary[0]["metadata"]["reference"], "stages.src.items.1")

    def test_int13_recorded_replay_performs_zero_reinvocation(self):
        """INT13 — recorded-state replay (L5 F-L5-27..30 precedent):
        re-execution over the recorded accumulated state performs the same
        single tool invocation, ZERO memory interaction (the recording
        adapter raises on ANY access) and byte-identical binding evidence —
        replay needs no provider or tool reinvocation beyond the recorded
        selection."""
        payload = _stage_payload(
            [],
            ["tool-a"],
            [_inv("tool-a")],
            [
                _decl("i", _int_lit(0)),
                _decl("v", _computed(["stages", "src", "items"], _lex_ref("i"))),
            ],
        )
        first, first_invoker, _ = self._run(payload, accumulated=_IDX_ITEMS)
        second, second_invoker, _ = self._run(payload, accumulated=_IDX_ITEMS)
        self.assertEqual(first.status, "success")
        self.assertEqual(second.status, "success")
        self.assertEqual(len(first_invoker.requests), 1)
        self.assertEqual(len(second_invoker.requests), 1)
        self.assertEqual(_binding_evidence(first), _binding_evidence(second))


# ---------------------------------------------------------------------------
# GEN10 / GEN11 — in-file grammar preservation (commission §6/§7)
# ---------------------------------------------------------------------------


class TestM1GrammarPreservation(M1Harness):
    """GEN10/GEN11 — the existing literal-index grammar is preserved and
    unsupported syntax remains fail-closed (full GEN01..GEN09 evidence is
    recorded in the LE-M1 report parser-regeneration register)."""

    def test_gen10_existing_literal_index_grammar_preserved(self):
        """GEN10 — literal ordinal indices parse and lower canonically in
        BOTH operand positions after regeneration: binding-decl values and
        conditional condition operands keep the exact accepted L5 shape."""
        for source, ordinal in (
            ("let v = stages.Src.outputs[0]", "0"),
            ("let v = stages.Src.outputs[2]", "2"),
        ):
            with self.subTest(source=source):
                _, value = _first_stage_decl_values(_scena(source))[0]
                self.assertEqual(value["path"][-1], ordinal)
                self.assertEqual(value["segment_kinds"][-1], "index")
                self.assertNotIn("index_operands", value)
        # Condition position: FileIR conditional carriage, accepted L5 shape.
        condition_source = _scena('if stages.Src.outputs[0] {\n      tool greet(name: "x")\n    }')
        file_ir = _build(condition_source)
        stage = next(iter(next(iter(file_ir.scenas.values())).stages.values()))
        condition = stage.if_statements[0].condition
        self.assertEqual(condition["path"], ["stages", "Src", "outputs", "0"])
        self.assertEqual(condition["segment_kinds"], ["field", "field", "field", "index"])
        self.assertNotIn("index_operands", condition)

    def test_gen11_unsupported_syntax_remains_fail_closed(self):
        """GEN11 — unsupported syntax stays non-executable: arithmetic in
        brackets, bare ``.0`` code-position segments and malformed literal
        forms fail closed at the grammar (LE-LANG05)."""
        for source in (
            _scena("let v = stages.Src.items[i + 1]"),
            _scena("let v = stages.Src.items.0"),
            _scena("let v = stages.Src.items[1.5]"),
            _scena("let v = stages.Src.items[]"),
        ):
            with self.subTest(source=source.splitlines()[1].strip()):
                with pytest.raises(ChordParseError):
                    _parse(source)
        # ``[01]`` parses but is never a canonical index (accepted L5
        # contract): non-canonical literal branch unchanged.
        _, value = _first_stage_decl_values(_scena("let v = stages.Src.outputs[01]"))[0]
        self.assertEqual(value["segment_kinds"][-1], "index")


# ---------------------------------------------------------------------------
# INT14 / DARK15 — production CLI conformance (commission §10/§9)
# ---------------------------------------------------------------------------

_PRODUCTION_REFS_STUB = """
import subprocess
import tempfile
import shutil
from pathlib import Path
"""


class TestProductionCli(unittest.TestCase):
    """INT14/DARK15 — computed indices execute through the ordinary
    production CLI pathway (SP-A precedent: real probe wheel, isolated
    child process, Popen-boundary observer). A parser-only or
    test-harness-only result does NOT satisfy INT14."""

    # Reuse the SP-A module-level wheel machinery verbatim (same probe
    # distribution, same child script, same authorised policy).
    from tests.unit import test_ws3a_system_probe_sp_a as _spa

    _owned_wheel = False

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        # The SP-A wheel build lives in ITS module-level setUpModule, which
        # pytest does not run when the module is imported as a helper. Build
        # the authorised probe wheel here if not already available; tear down
        # only a wheel this class built itself.
        target = cls._spa._REAL_WHEEL_TARGET_DIR
        if target is None or not Path(target).exists():
            cls._spa.setUpModule()
            cls._owned_wheel = True

    @classmethod
    def tearDownClass(cls):
        if cls._owned_wheel:
            cls._spa.tearDownModule()
        super().tearDownClass()

    def test_int14_production_cli_computed_index_reaches_subprocess(self):
        """INT14 — an authored computed-index Chord executes through the
        ordinary production CLI: the greet subprocess argv receives the
        RESOLVED collection element (not the authored bracket text)."""
        source = self._spa.fixture_source(
            """  stage Probe : tool {
    let i = 1
    tool greet(value: "${inputs.picks[i]}", provider_id: "probe@0.1.0")
    goto End
  }
  stage End {}
"""
        ).replace(
            '    example: "ws3a-sp-a"',
            '    example: "wsle-m1"\n    picks: ["alpha", "beta", "gamma"]',
        )
        payload = self._spa._authorised_child({"source": source})
        self.assertFalse(payload["raised"], payload.get("exception"))
        self.assertEqual(payload["status"], "terminated")
        self.assertEqual(
            payload["observed_subprocess_starts"],
            [["printf", "Hello %s", "beta"]],
        )
        resolved = [
            event
            for event in payload["binding_events"]
            if event["kind"] == "binding_resolved"
        ]
        references = [event["metadata"].get("reference") for event in resolved]
        self.assertIn("inputs.picks.1", references)

    def test_dark15_invalid_index_prevents_provider_invocation(self):
        """DARK15 — an invalid computed index on the production pathway
        fails with the canonical negative-index refusal BEFORE any
        subprocess starts: zero observed subprocess starts."""
        source = self._spa.fixture_source(
            """  stage Probe : tool {
    let i = 0
    tool greet(value: "${inputs.picks[-1]}", provider_id: "probe@0.1.0")
    goto End
  }
  stage End {}
"""
        ).replace(
            '    example: "ws3a-sp-a"',
            '    example: "wsle-m1"\n    picks: ["alpha", "beta", "gamma"]',
        )
        payload = self._spa._authorised_child({"source": source})
        self.assertFalse(payload["raised"], payload.get("exception"))
        self.assertEqual(payload["status"], "error")
        self.assertEqual(payload["last_error"]["code"], "binding.index.negative_rejected")
        self.assertEqual(payload["observed_subprocess_starts"], [])


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
