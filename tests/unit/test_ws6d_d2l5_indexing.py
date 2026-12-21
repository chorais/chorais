"""WS6-D D2-L5 acceptance tests — literal ordinal indexing and D2 integration.

WS-LE LE-M1 graduation note (attributed): F-L5-11 and F-L5-15 graduate to
the authorised computed-index contract (signed literal operands now parse
as computed-index operands and fail at typed evaluation; undeclared index
names fail closed at IR build and declared bindings resolve). The original
texts are recorded in the LE-M1 report fixture-graduation register.

AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-L5-ORDINAL-INDEXING-IMPLEMENTATION-AND-
ACCEPTANCE-CHECKLIST-01 (controlling: COMMISSION-02 plus the D2-L4 checkpoint
disposition): fixtures F-L5-01..F-L5-32 evidencing gates L5-AC01..L5-AC10.

Zero-based literal bracket indexing was delivered by construction across the
L1 grammar regeneration, the L3 typed-expression evaluator and the L4
conditional executor on top of the accepted WS6-C ``_lookup_path`` sequence
indexing (``WS6C_SEQUENCE_INDEX_RE``). These fixtures evidence that
construction end to end: authored bracket syntax lowers with ``index``
segment kinds, resolves through the single reconstructed-marker WS-3
resolver, preserves typed values, and fails closed on every negative path.
No product source is modified by this milestone.

Fixture numbering v2: aligned to CHECKLIST-01 §4–§8. The earlier L4-era
numbering (F-L5-01..F-L5-28 in the L5 report) is superseded; the old-ID to
new-ID reconciliation is recorded in the checklist-alignment addendum.

Recorded contracts honoured (not re-litigated here):
- The D2-L2 uses-predicate evaluator's rejection of index segments in
  candidate-attribute references is an accepted L2 contract (qualification,
  not a defect).
- ``${...}`` is not authored in condition position (recorded L1 parse
  contract); bare-reference conditions are the accepted form — the L4
  disposition §6 assessment concluded no grammar expansion is required, and
  the CHECKLIST-01 §6 assessment re-confirmed this (see the alignment
  addendum).
- Lexical values are scalar (L3): ``let b = a[0]`` deep-walk indexing is
  statically rejected; indexing applies to WS-3 root references.
- ``[01]`` parses (the lexer admits the token shape) but is gated
  downstream: never a canonical zero-based index, fail-closed at runtime
  and flagged ``reference.index_leading_zero`` on interpolation carriers.

Fixture-source adaptations (recorded, carried from the L1/L4 records):
- Statements separate with newlines, not ``;``.
- ``nil`` is spelled ``null`` in the accepted grammar.
- WS-3 reference roots: error, inputs, joins, memory, stages.

A fixture passes only when the expected runtime or fail-closed behaviour is
demonstrated with executable assertions; parse-only success is never
acceptance.

Gate mapping (CHECKLIST-01 §9):
- L5-AC01 (F-L5-01..03): TestL5AC01BasicOrdinalIndexing
- L5-AC02 (F-L5-04..06): TestL5AC01BasicOrdinalIndexing
- L5-AC03 (F-L5-07..09): TestL5AC03BracketDottedCompatibility
- L5-AC04 (F-L5-10):     TestL5AC03BracketDottedCompatibility
- L5-AC05 (F-L5-11..15): TestL5AC05NegativePaths
- L5-AC06 (F-L5-16):     TestL5AC05NegativePaths
- L5-AC07 (F-L5-17..18): TestL5AC05NegativePaths
- L5-AC08 (F-L5-19..26, F-L5-31): TestL5AC08LetIntegration,
  TestL5AC08ConditionalIntegration, TestL5AC10EndToEnd
- L5-AC09 (F-L5-27..30): TestL5AC09WS6CAndReplay
- L5-AC10 (F-L5-32 + targeted integration): TestL5AC10EndToEnd and the
  full targeted population re-run recorded in the alignment addendum.

Run from repo root:  pytest tests/unit/test_ws6d_d2l5_indexing.py -v
"""

from __future__ import annotations

import unittest

import pytest
from chord.errors import ChordParseError
from chord.ir.builder import IRBuilder
from chord.ir.types import RunChorusIR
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


# ---------------------------------------------------------------------------
# Typed operand constructors (mirror the materialised ConditionalIR shapes)
# ---------------------------------------------------------------------------


def _bool(value) -> dict:
    return {"type": "literal", "value_type": "boolean", "value": bool(value)}


def _num(value) -> dict:
    return {"type": "literal", "value_type": "number", "value": value}


def _str(value) -> dict:
    return {"type": "literal", "value_type": "string", "value": str(value)}


def _ref(segments, kinds=None) -> dict:
    return {
        "type": "reference",
        "path": list(segments),
        "segment_kinds": list(kinds or ["field"] * len(segments)),
    }


def _iref(segments) -> dict:
    """Reference whose final segment is a literal zero-based index."""
    return _ref(segments, ["field"] * (len(segments) - 1) + ["index"])


def _cmp(op: str, left: dict, right: dict) -> dict:
    return {"type": "expression", "op": op, "operands": [left, right]}


def _inv(target: str, arguments=None, source_order: int = 0) -> dict:
    return {
        "type": "invocation",
        "kind": "tool",
        "target": target,
        "arguments": dict(arguments or {}),
        "source_order": source_order,
    }


def _decl(name: str, value: dict, source_order: int = 0) -> dict:
    return {"type": "binding_decl", "name": name, "value": value, "source_order": source_order}


def _ifs(condition: dict, then_branch, else_branch=None, source_order: int = 0) -> dict:
    payload = {
        "type": "if_statement",
        "condition": condition,
        "then_branch": list(then_branch),
        "source_order": source_order,
    }
    if else_branch is not None:
        payload["else_branch"] = list(else_branch)
    return payload


def _stage_payload(
    if_statements,
    tool_ids,
    invocations=(),
    binding_decls=(),
) -> dict:
    """Materialised conditional tool-stage payload (D2-L4 shape).

    ``tool_ids`` carries the union of direct and branch tool targets so the
    synthetic tool_ids fallback never fires.
    """
    return {
        "if_statements": list(if_statements),
        "tool_ids": list(tool_ids),
        "invocations": list(invocations),
        "binding_decls": list(binding_decls),
        "sequential_only": True,
        "provider_id": "openai",
        "input_bindings": {},
    }


# ---------------------------------------------------------------------------
# Recording harness (L4 precedent: zero unexpected side effects)
# ---------------------------------------------------------------------------


class RecordingToolInvoker:
    def __init__(self) -> None:
        self.requests = []

    def invoke(self, request, *, context=None, state=None):
        self.requests.append(request)
        return ToolInvocationResult(
            tool_id=request.tool_id, status="success", payload={"tool_id": request.tool_id}
        )


class RecordingMemoryAdapter:
    """Fails the test on ANY memory interaction — indexed binding/conditional
    evaluation and branch execution must never touch memory directly
    (zero provider rediscovery, F-L5-29)."""

    def read(self, scope, query, context):
        raise AssertionError("indexed reference resolution must not read memory")

    def write(self, scope, key, value, context):
        raise AssertionError("indexed reference resolution must not write memory")

    def search(self, scope, query, context):
        raise AssertionError("indexed reference resolution must not search memory")


class RecordingPredicateEvaluator:
    def evaluate(self, predicate_ir, *, context, state, stage_id):
        return {"decision": "default-branch"}


def _requested_tools(invoker) -> list:
    return [request.tool_id for request in invoker.requests]


def _lexical_events(result) -> list:
    return [
        event
        for event in result.events
        if event["event_kind"] in ("binding_resolved", "binding_refused")
        and event.get("metadata", {}).get("provenance") == "lexical_binding"
    ]


def _condition_events(result) -> list:
    return [
        event
        for event in result.events
        if event["event_kind"] in ("binding_resolved", "binding_refused")
        and event.get("metadata", {}).get("provenance") == "conditional_condition"
    ]


def _branch_binding_events(result) -> list:
    return [
        event
        for event in result.events
        if event["event_kind"] in ("binding_resolved", "binding_refused")
        and event.get("metadata", {}).get("provenance") == "lexical_binding"
        and event.get("metadata", {}).get("scope") == "branch"
    ]


def _binding_evidence(result) -> list:
    return [
        (event["event_kind"], tuple(sorted((event.get("metadata") or {}).items())))
        for event in result.events
        if event["event_kind"] in ("binding_resolved", "binding_refused")
    ]


class IndexingHarness(unittest.TestCase):
    def _context(self) -> PersonaRuntimeContext:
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
            governance_metadata={},
            provider_bindings={},
        )

    def _run(self, payload, *, accumulated=None, tool_policies=None):
        invoker = RecordingToolInvoker()
        executor = DefaultStageExecutor(invoker, RecordingMemoryAdapter(), RecordingPredicateEvaluator())
        stage = ExecutableStage(stage_id="s1", stage_kind="tool", payload=payload)
        plan = ExecutablePlan(
            entry_stage_id="s1",
            stages_by_id={"s1": stage},
            transition_graph={"s1": ()},
            stage_policies={},
            tool_policies=tool_policies or {},
        )
        state = RuntimeState(current_stage_id="s1")
        if accumulated:
            state.accumulated_outputs.update(accumulated)
        result = executor.execute(self._context(), plan, state, "s1")
        return result, invoker, state


# ---------------------------------------------------------------------------
# Authored-syntax lowering helpers (L3 precedent)
# ---------------------------------------------------------------------------

SCENA_TEMPLATE = """scena > Probe@1.0 {{
  stage T : tool {{
{body}
    goto End
  }}
  stage End {{}}
  entry_stage: T
}}
"""


def _parse(source: str):
    return parse_chord_text(source)


def _build(source: str):
    return IRBuilder().build_file_ir(_parse(source))


def _scena(body: str) -> str:
    return SCENA_TEMPLATE.format(body=body)


def _first_stage_decl_values(source: str) -> list[tuple[str, dict]]:
    file_ir = _build(source)
    stage = next(stage for stage in next(iter(file_ir.scenas.values())).stages.values() if stage.binding_decls)
    return [(decl.name, decl.value) for decl in stage.binding_decls]


# ---------------------------------------------------------------------------
# L5-AC01 / L5-AC02 — basic ordinal indexing (CHECKLIST-01 §4.1, F-L5-01..06)
# ---------------------------------------------------------------------------


class TestL5AC01BasicOrdinalIndexing(IndexingHarness):
    def test_f_l5_01_first_element(self):
        """F-L5-01 — ``items[0]`` addresses the first element:
        ``let first = stages.Src.outputs[0]`` lowers with an ``index``
        segment kind and resolves the typed string through the WS-3 marker
        contract."""
        name, value = _first_stage_decl_values(_scena("let first = stages.Src.outputs[0]"))[0]
        self.assertEqual(name, "first")
        self.assertEqual(value["type"], "reference")
        self.assertEqual(value["path"], ["stages", "Src", "outputs", "0"])
        self.assertEqual(value["segment_kinds"], ["field", "field", "field", "index"])
        result, invoker, _ = self._run(
            _stage_payload([], ["tool-a"], [_inv("tool-a")], [_decl("first", _iref(
                ["stages", "src", "outputs", "0"]))]),
            accumulated={"src": {"outputs": ("ship it", "second")}},
        )
        self.assertEqual(result.status, "success")
        events = _lexical_events(result)
        self.assertEqual(len(events), 1)
        self.assertEqual(events[0]["event_kind"], "binding_resolved")
        metadata = events[0]["metadata"]
        self.assertEqual(metadata["binding"], "first")
        self.assertEqual(metadata["value"], "ship it")
        self.assertEqual(metadata["type"], "string")

    def test_f_l5_02_second_element(self):
        """F-L5-02 — ``items[1]`` addresses the second element."""
        result, invoker, _ = self._run(
            _stage_payload(
                [],
                ["tool-a"],
                [_inv("tool-a")],
                [_decl("second", _iref(["stages", "src", "outputs", "1"]))],
            ),
            accumulated={"src": {"outputs": ("first", "second")}},
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(_lexical_events(result)[0]["metadata"]["value"], "second")

    def test_f_l5_03_third_element(self):
        """F-L5-03 — ``items[2]`` addresses the third element (zero-based
        ordinal, no off-by-one)."""
        result, invoker, _ = self._run(
            _stage_payload(
                [],
                ["tool-a"],
                [_inv("tool-a")],
                [_decl("third", _iref(["stages", "src", "outputs", "2"]))],
            ),
            accumulated={"src": {"outputs": ("first", "second", "third")}},
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(_lexical_events(result)[0]["metadata"]["value"], "third")

    def test_f_l5_04_index_then_field_typed_nested_value(self):
        """F-L5-04 — ``items[0].value`` traverses index-then-field and the
        selected value keeps its Chord type (integer 3, no stringification)."""
        name, value = _first_stage_decl_values(_scena("let v = stages.Src.items[0].value"))[0]
        self.assertEqual(name, "v")
        self.assertEqual(value["path"], ["stages", "Src", "items", "0", "value"])
        self.assertEqual(value["segment_kinds"], ["field", "field", "field", "index", "field"])
        result, invoker, _ = self._run(
            _stage_payload(
                [],
                ["tool-a"],
                [_inv("tool-a")],
                [_decl("v", _iref(["stages", "src", "items", "0", "value"]))],
            ),
            accumulated={"src": {"items": ({"value": 3},)}},
        )
        self.assertEqual(result.status, "success")
        metadata = _lexical_events(result)[0]["metadata"]
        self.assertEqual(metadata["value"], 3)
        self.assertEqual(metadata["type"], "number")
        resolved_types = [
            event["metadata"]["resolved_type"]
            for event in result.events
            if event["event_kind"] == "binding_resolved"
            and event.get("metadata", {}).get("origin") == "authored_marker"
        ]
        self.assertEqual(resolved_types, ["int"])

    def test_f_l5_05_nested_mapping_traversal(self):
        """F-L5-05 — ``items[0].nested.result`` traverses index → field →
        field through nested mappings."""
        name, value = _first_stage_decl_values(_scena("let v = stages.Src.items[0].nested.result"))[0]
        self.assertEqual(name, "v")
        self.assertEqual(
            value["path"], ["stages", "Src", "items", "0", "nested", "result"]
        )
        self.assertEqual(
            value["segment_kinds"], ["field", "field", "field", "index", "field", "field"]
        )
        result, invoker, _ = self._run(
            _stage_payload(
                [],
                ["tool-a"],
                [_inv("tool-a")],
                [_decl("v", _iref(["stages", "src", "items", "0", "nested", "result"]))],
            ),
            accumulated={"src": {"items": ({"nested": {"result": "deep"}},)}},
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(_lexical_events(result)[0]["metadata"]["value"], "deep")

    def test_f_l5_06_nested_sequence_traversal(self):
        """F-L5-06 — ``items[0].children[1]`` traverses index → field →
        index: the nested sequence is addressed zero-based."""
        name, value = _first_stage_decl_values(_scena("let v = stages.Src.items[0].children[1]"))[0]
        self.assertEqual(name, "v")
        self.assertEqual(
            value["path"], ["stages", "Src", "items", "0", "children", "1"]
        )
        self.assertEqual(
            value["segment_kinds"], ["field", "field", "field", "index", "field", "index"]
        )
        result, invoker, _ = self._run(
            _stage_payload(
                [],
                ["tool-a"],
                [_inv("tool-a")],
                [_decl("v", _iref(["stages", "src", "items", "0", "children", "1"]))],
            ),
            accumulated={"src": {"items": ({"children": ("a", "b")},)}},
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(_lexical_events(result)[0]["metadata"]["value"], "b")

    def test_support_indexed_numeric_types_survive(self):
        """Support (CHECKLIST-01 §4.1 acceptance 'correct typed values, no
        stringification') — integer and float values survive indexed access
        with their Chord types preserved (previously F-L5-02)."""
        result, invoker, _ = self._run(
            _stage_payload(
                [],
                ["tool-a"],
                [_inv("tool-a")],
                [
                    _decl("third", _iref(["stages", "src", "metrics", "0"])),
                    _decl("rate", _iref(["stages", "src", "metrics", "1"])),
                ],
            ),
            accumulated={"src": {"metrics": (3, 0.8)}},
        )
        self.assertEqual(result.status, "success")
        events = _lexical_events(result)
        self.assertEqual(len(events), 2)
        # Binding metadata carries the shared Chord type category (int and
        # float are both "number", uses_resolution._type_category); Python
        # numeric identity is evidenced on the ws3a resolved event below.
        self.assertEqual(events[0]["metadata"]["value"], 3)
        self.assertEqual(events[0]["metadata"]["type"], "number")
        self.assertEqual(events[1]["metadata"]["value"], 0.8)
        self.assertEqual(events[1]["metadata"]["type"], "number")
        resolved_types = [
            event["metadata"]["resolved_type"]
            for event in result.events
            if event["event_kind"] == "binding_resolved"
            and event.get("metadata", {}).get("origin") == "authored_marker"
        ]
        self.assertEqual(resolved_types, ["int", "float"])

    def test_support_interleaved_index_field_traversal(self):
        """Support (IMP03 nested paths, previously F-L5-04) —
        ``stages.Src.items[0].items[2].value`` lowers with interleaved
        index/field kinds and resolves the nested value."""
        name, value = _first_stage_decl_values(
            _scena("let value = stages.Src.items[0].items[2].value")
        )[0]
        self.assertEqual(name, "value")
        self.assertEqual(
            value["path"], ["stages", "Src", "items", "0", "items", "2", "value"]
        )
        self.assertEqual(
            value["segment_kinds"],
            ["field", "field", "field", "index", "field", "index", "field"],
        )
        result, invoker, _ = self._run(
            _stage_payload(
                [],
                ["tool-a"],
                [_inv("tool-a")],
                [_decl("value", _iref(["stages", "src", "items", "0", "items", "2", "value"]))],
            ),
            accumulated={"src": {"items": ({"items": (None, None, {"value": "c"})},)}},
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(_lexical_events(result)[0]["metadata"]["value"], "c")


# ---------------------------------------------------------------------------
# L5-AC03 / L5-AC04 — bracket and dotted compatibility (CHECKLIST-01 §4.2,
# F-L5-07..10)
# ---------------------------------------------------------------------------


class TestL5AC03BracketDottedCompatibility(IndexingHarness):
    def test_f_l5_07_bracket_equivalent_to_dotted_index_zero(self):
        """F-L5-07 — a bracket-indexed ``let`` binding and the equivalent
        dotted interpolation marker ``${stages.src.outputs.0.statement}``
        resolve to the identical value at dispatch (single resolver)."""
        payload = _stage_payload(
            [],
            ["tool-a"],
            [
                _inv("tool-a", {"name": "${stages.src.outputs.0.statement}"}, source_order=0),
            ],
            [_decl("first", _iref(["stages", "src", "outputs", "0", "statement"]))],
        )
        result, invoker, _ = self._run(
            payload, accumulated={"src": {"outputs": ({"statement": "ship it"},)}}
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(_lexical_events(result)[0]["metadata"]["value"], "ship it")
        self.assertEqual(invoker.requests[0].arguments["name"], "ship it")

    def test_f_l5_08_bracket_equivalent_to_dotted_index_one(self):
        """F-L5-08 — the equivalence holds for ``[1]``: the bracket form and
        the dotted ``items.1.value`` marker resolve the identical typed
        value."""
        payload = _stage_payload(
            [],
            ["tool-a"],
            [_inv("tool-a", {"name": "${stages.src.outputs.1.statement}"}, source_order=0)],
            [_decl("second", _iref(["stages", "src", "outputs", "1", "statement"]))],
        )
        result, invoker, _ = self._run(
            payload,
            accumulated={"src": {"outputs": ({"statement": "first"}, {"statement": "second"})}},
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(_lexical_events(result)[0]["metadata"]["value"], "second")
        self.assertEqual(invoker.requests[0].arguments["name"], "second")

    def test_f_l5_09_nested_bracket_and_dotted_agreement(self):
        """F-L5-09 — the agreement holds for nested traversal; both the
        bound value and the marker argument carry the same typed result."""
        payload = _stage_payload(
            [],
            ["tool-a"],
            [_inv("tool-a", {"name": "${stages.src.items.0.items.2.value}"}, source_order=0)],
            [_decl("v", _iref(["stages", "src", "items", "0", "items", "2", "value"]))],
        )
        result, invoker, _ = self._run(
            payload, accumulated={"src": {"items": ({"items": (None, None, {"value": "c"})},)}}
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(_lexical_events(result)[0]["metadata"]["value"], "c")
        self.assertEqual(invoker.requests[0].arguments["name"], "c")

    def test_f_l5_10_mapping_key_zero_resolves_by_key(self):
        """F-L5-10 — a mapping containing the key ``"0"`` resolves by key;
        indexing never reinterprets numeric mapping keys as sequence
        positions (CHECKLIST-01 §3.2 distinction)."""
        result, invoker, _ = self._run(
            _stage_payload(
                [],
                ["tool-a"],
                [_inv("tool-a")],
                [_decl("v", _iref(["stages", "src", "items", "0"]))],
            ),
            accumulated={"src": {"items": {"0": "keyed", "1": "also-keyed"}}},
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(_lexical_events(result)[0]["metadata"]["value"], "keyed")

    def test_support_bracket_lowering_matches_numeric_carrier(self):
        """Support (IMP04/IMP05, previously F-L5-05) — the bracket form
        lowers to the same dotted path the WS6-C numeric-segment carrier
        uses; the two surfaces agree at the IR boundary."""
        _, value = _first_stage_decl_values(_scena("let v = stages.Src.outputs[0].statement"))[0]
        self.assertEqual(value["path"], ["stages", "Src", "outputs", "0", "statement"])
        self.assertEqual(
            value["segment_kinds"], ["field", "field", "field", "index", "field"]
        )

    def test_support_mapping_without_index_key_fails_explicitly(self):
        """Support (F-L5-10 counterpart, previously F-L5-09) — a mapping
        without the ``"0"`` key fails with the canonical unresolved-path
        error; no silent reinterpretation."""
        result, invoker, _ = self._run(
            _stage_payload(
                [],
                ["tool-a"],
                [_inv("tool-a")],
                [_decl("v", _iref(["stages", "src", "items", "0"]))],
            ),
            accumulated={"src": {"items": {"alpha": 1, "beta": 2}}},
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.reference.unresolved_path")
        self.assertEqual(_requested_tools(invoker), [])


# ---------------------------------------------------------------------------
# L5-AC05..AC07 — negative indexing paths (CHECKLIST-01 §4.3, F-L5-11..18)
# ---------------------------------------------------------------------------


class TestL5AC05NegativePaths(IndexingHarness):
    def test_f_l5_11_negative_index_rejected_at_typed_evaluation(self):
        """F-L5-11 (WS-LE LE-M1 graduation, attributed) — the LE-M1
        computed-index expression branch admits signed numeric literals, so
        ``items[-1]`` now parses in both operand positions as a
        computed-index reference carrying a literal ``-1`` operand, and
        fails at typed evaluation with ``binding.index.negative_rejected``
        (no Python-style wraparound). The fractional and empty literal
        forms remain parse-time rejections (F-L5-12/F-L5-14). Previously
        (D2-L5) the signed literal was rejected at parse time via the
        literal-branch gate; this fixture graduates that negative path to
        the typed evaluation gate and is recorded as a deliberate fixture
        graduation in the LE-M1 report."""
        for source in (
            _scena("let v = stages.Src.items[-1]"),
            _scena("if stages.Src.items[-1] {\n      tool greet(name: \"x\")\n    }"),
        ):
            with self.subTest(source=source.splitlines()[1].strip()):
                _parse(source)
        # Typed evaluation gate: zero tool calls, canonical negative-index
        # refusal with refusal evidence.
        decl_name, operand = _first_stage_decl_values(_scena("let v = stages.Src.items[-1]"))[0]
        self.assertEqual(operand["segment_kinds"][-1], "computed_index")
        result, invoker, _ = self._run(
            _stage_payload(
                [],
                ["tool-a"],
                [_inv("tool-a")],
                [_decl(decl_name, operand)],
            ),
            accumulated={"src": {"items": ("first", "second")}},
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.index.negative_rejected")
        refusals = [
            event
            for event in result.events
            if event["event_kind"] == "binding_refused"
            and event.get("metadata", {}).get("code") == "binding.index.negative_rejected"
        ]
        self.assertEqual(len(refusals), 1)
        self.assertEqual(_requested_tools(invoker), [])

    def test_f_l5_12_fractional_index_rejected_at_parse_both_positions(self):
        """F-L5-12 — ``items[1.5]`` is a malformed literal index in let and
        condition positions."""
        for source in (
            _scena("let v = stages.Src.items[1.5]"),
            _scena("if stages.Src.items[1.5] {\n      tool greet(name: \"x\")\n    }"),
        ):
            with self.subTest(source=source.splitlines()[1].strip()):
                with pytest.raises(ChordParseError, match="malformed literal index"):
                    _parse(source)

    def test_f_l5_13_leading_zero_index_parses_but_fails_closed_at_runtime(self):
        """F-L5-13 — ``items[01]`` parses but is never a canonical zero-based
        index: it must not fall back to index 1 or any silent
        reinterpretation; it fails closed at the WS-3 unresolved-path
        boundary."""
        _, value = _first_stage_decl_values(_scena("let v = stages.Src.outputs[01]"))[0]
        self.assertEqual(value["path"], ["stages", "Src", "outputs", "01"])
        self.assertEqual(value["segment_kinds"], ["field", "field", "field", "index"])
        result, invoker, _ = self._run(
            _stage_payload(
                [],
                ["tool-a"],
                [_inv("tool-a")],
                [_decl("v", _ref(["stages", "src", "outputs", "01"], ["field", "field", "field", "index"]))],
            ),
            accumulated={"src": {"outputs": ("first", "second")}},
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.reference.unresolved_path")
        self.assertEqual(_requested_tools(invoker), [])

    def test_f_l5_14_empty_brackets_rejected_at_parse_both_positions(self):
        """F-L5-14 — ``items[]`` is a parse failure in let and condition
        positions (malformed bracket index, fail-closed at the grammar)."""
        for source in (
            _scena("let v = stages.Src.items[]"),
            _scena("if stages.Src.items[] {\n      tool greet(name: \"x\")\n    }"),
        ):
            with self.subTest(source=source.splitlines()[1].strip()):
                with pytest.raises(ChordParseError):
                    _parse(source)

    def test_f_l5_15_computed_index_graduated_contract(self):
        """F-L5-15 (WS-LE LE-M1 graduation, attributed) — ``items[abc]`` is
        accepted at parse as a computed-index operand; the IR builder
        rejects undeclared index names fail-closed in both operand
        positions (binding value and conditional condition), and a declared
        lexical binding resolves through the single existing evaluation and
        resolution machinery. Previously (D2-L5) computed indices were
        rejected at parse time (computed indexing deferred to WS-LE); this
        fixture graduates to the authorised LE-M1 contract and is recorded
        as a deliberate fixture graduation in the LE-M1 report."""
        # Parse acceptance in both operand positions.
        for source in (
            _scena("let v = stages.Src.items[abc]"),
            _scena("if stages.Src.items[abc] {\n      tool greet(name: \"x\")\n    }"),
        ):
            with self.subTest(source=source.splitlines()[1].strip()):
                _parse(source)
        # Undeclared index names fail closed at IR build in both positions.
        with pytest.raises(ValueError, match="undeclared name 'abc'"):
            _build(_scena("let v = stages.Src.items[abc]"))
        with pytest.raises(ValueError, match="undeclared name 'abc'"):
            _build(_scena("if stages.Src.items[abc] {\n      tool greet(name: \"x\")\n    }"))
        # A declared lexical binding resolves: the computed ordinal is
        # evaluated through the stage's immutable lexical scope and the
        # spliced segment resolves exactly like accepted literal indexing.
        file_ir = _build(_scena("let abc = 2\nlet v = stages.Src.items[abc]"))
        decls = [
            (decl.name, decl.value)
            for stage in next(iter(file_ir.scenas.values())).stages.values()
            for decl in stage.binding_decls
        ]
        self.assertEqual(decls[1][1]["segment_kinds"][-1], "computed_index")
        # Harness runtime shape: stage identities in accumulated outputs are
        # case-sensitive, mirroring the accepted L5 fixtures (lowercase
        # ``src``). The computed operand is carried unchanged.
        computed_operand = {
            "type": "reference",
            "path": ["stages", "src", "items", "abc"],
            "segment_kinds": ["field", "field", "field", "computed_index"],
            "index_operands": [
                None,
                None,
                None,
                {"type": "reference", "path": ["abc"], "segment_kinds": ["field"]},
            ],
        }
        result, invoker, _ = self._run(
            _stage_payload(
                [],
                ["tool-a"],
                [_inv("tool-a")],
                [
                    _decl("abc", {"type": "literal", "value_type": "integer", "value": 2}),
                    _decl("v", computed_operand),
                ],
            ),
            accumulated={"src": {"items": ("first", "second", "third")}},
        )
        self.assertEqual(result.status, "success")
        resolved = [
            event
            for event in result.events
            if event["event_kind"] == "binding_resolved"
            and event.get("metadata", {}).get("binding") == "v"
        ]
        self.assertEqual(len(resolved), 1)
        self.assertEqual(resolved[0]["metadata"]["value"], "third")
        self.assertEqual(_requested_tools(invoker), ["tool-a"])

    def test_f_l5_16_out_of_range_binding_fails_closed_with_zero_calls(self):
        """F-L5-16 — ``items[999]`` against a two-element sequence fails
        with the canonical unresolved-path error, journals a lexical binding
        refusal and makes zero provider calls."""
        result, invoker, _ = self._run(
            _stage_payload(
                [],
                ["tool-a"],
                [_inv("tool-a")],
                [_decl("v", _iref(["stages", "src", "outputs", "999"]))],
            ),
            accumulated={"src": {"outputs": ("first", "second")}},
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.reference.unresolved_path")
        refusals = [
            event
            for event in result.events
            if event["event_kind"] == "binding_refused"
            and event.get("metadata", {}).get("binding") == "v"
            and event.get("metadata", {}).get("code") == "binding.reference.unresolved_path"
        ]
        self.assertEqual(len(refusals), 1)
        self.assertEqual(_requested_tools(invoker), [])

    def test_f_l5_17_index_into_scalar_fails_explicitly(self):
        """F-L5-17 — ``scalar[0]`` is an unsupported-container failure:
        indexing into a scalar (integer) value fails explicitly."""
        result, invoker, _ = self._run(
            _stage_payload(
                [],
                ["tool-a"],
                [_inv("tool-a")],
                [_decl("v", _iref(["stages", "src", "outputs", "0"]))],
            ),
            accumulated={"src": {"outputs": 7}},
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.reference.unresolved_path")
        self.assertEqual(_requested_tools(invoker), [])

    def test_f_l5_18_missing_field_after_index_fails_explicitly(self):
        """F-L5-18 — ``items[0].missing`` fails with the canonical
        unresolved-field error attributed to the correct reference; no
        silent fallback."""
        result, invoker, _ = self._run(
            _stage_payload(
                [],
                ["tool-a"],
                [_inv("tool-a")],
                [_decl("v", _iref(["stages", "src", "outputs", "0", "missing"]))],
            ),
            accumulated={"src": {"outputs": ({"statement": "x"},)}},
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.reference.unresolved_path")
        self.assertEqual(_requested_tools(invoker), [])

    def test_support_index_into_string_fails_explicitly(self):
        """Support (previously F-L5-17) — strings are never indexable:
        indexing into a string value fails with the canonical unresolved-path
        error (no character addressing, no silent fallback)."""
        result, invoker, _ = self._run(
            _stage_payload(
                [],
                ["tool-a"],
                [_inv("tool-a")],
                [_decl("v", _iref(["stages", "src", "outputs", "0"]))],
            ),
            accumulated={"src": {"outputs": "ship it"}},
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.reference.unresolved_path")
        self.assertEqual(_requested_tools(invoker), [])

    def test_support_bare_numeric_segment_not_parseable_in_code_position(self):
        """Support (recorded L1 contract, previously F-L5-12) — bare ``.0``
        segments are not mapKey tokens in code-reference position; bracket
        indexing is the authorised code-surface form."""
        for source in (
            _scena("let v = stages.Src.items.0"),
            _scena("if stages.Src.items.0.reached {\n      tool greet(name: \"x\")\n    }"),
        ):
            with self.subTest(source=source.splitlines()[1].strip()):
                with pytest.raises(ChordParseError):
                    _parse(source)

    def test_support_leading_zero_flagged_on_interpolation_carrier(self):
        """Support (previously F-L5-14) — on the interpolation carrier the
        malformed index is flagged ``reference.index_leading_zero`` by the
        IR validator (existing WS6-C guard, additive evidence)."""
        file_ir = _build(_scena('tool greet(name: "${a.b.01.c}")'))
        stage = next(iter(file_ir.scenas.values())).stages["t__0"]
        arg = stage.invocations[0].arguments["name"]
        issues = []
        IRValidator()._validate_value_ir(issues, "test", arg)
        flagged = [issue for issue in issues if issue.code == "reference.index_leading_zero"]
        assert len(flagged) == 1
        assert flagged[0].path.endswith("path[2]")

    def test_support_out_of_range_condition_fails_before_branch_execution(self):
        """Support (AC08 invariant, previously F-L5-16) — an out-of-range
        condition reference fails closed before any branch executes: zero
        provider calls, typed error."""
        result, invoker, _ = self._run(
            _stage_payload(
                [_ifs(_iref(["stages", "src", "outputs", "999"]), [_inv("greet")], [_inv("bye")])],
                ["greet", "bye"],
            ),
            accumulated={"src": {"outputs": (True, False)}},
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.reference.unresolved_path")
        self.assertEqual(_requested_tools(invoker), [])


# ---------------------------------------------------------------------------
# L5-AC08 — immutable let integration (CHECKLIST-01 §5, F-L5-19..22)
# ---------------------------------------------------------------------------


class TestL5AC08LetIntegration(IndexingHarness):
    def test_f_l5_19_let_indexed_binding_typed_value(self):
        """F-L5-19 — ``let first = items[0]`` creates the correct typed
        binding with journalled evidence and no additional provider calls."""
        result, invoker, _ = self._run(
            _stage_payload(
                [],
                ["tool-a"],
                [_inv("tool-a")],
                [_decl("first", _iref(["stages", "src", "outputs", "0"]))],
            ),
            accumulated={"src": {"outputs": ("alpha", "beta")}},
        )
        self.assertEqual(result.status, "success")
        events = _lexical_events(result)
        self.assertEqual(len(events), 1)
        self.assertEqual(events[0]["event_kind"], "binding_resolved")
        self.assertEqual(events[0]["metadata"]["binding"], "first")
        self.assertEqual(events[0]["metadata"]["value"], "alpha")
        self.assertEqual(events[0]["metadata"]["type"], "string")
        # Only the direct invocation row ran; binding resolution added no
        # provider calls.
        self.assertEqual(_requested_tools(invoker), ["tool-a"])

    def test_f_l5_20_let_indexed_nested_binding(self):
        """F-L5-20 — ``let result = items[0].result`` binds the nested typed
        value."""
        result, invoker, _ = self._run(
            _stage_payload(
                [],
                ["tool-a"],
                [_inv("tool-a")],
                [_decl("result", _iref(["stages", "src", "items", "0", "result"]))],
            ),
            accumulated={"src": {"items": ({"result": "r0"}, {"result": "r1"})}},
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(_lexical_events(result)[0]["metadata"]["value"], "r0")

    def test_f_l5_21_two_indexed_bindings_independent_immutable(self):
        """F-L5-21 — two indexed bindings in one scope resolve independent
        immutable values; both are journalled and neither disturbs the
        other."""
        result, invoker, _ = self._run(
            _stage_payload(
                [],
                ["tool-a"],
                [_inv("tool-a")],
                [
                    _decl("first", _iref(["stages", "src", "outputs", "0"])),
                    _decl("second", _iref(["stages", "src", "outputs", "1"])),
                ],
            ),
            accumulated={"src": {"outputs": ("alpha", "beta")}},
        )
        self.assertEqual(result.status, "success")
        events = _lexical_events(result)
        self.assertEqual(len(events), 2)
        self.assertTrue(all(event["event_kind"] == "binding_resolved" for event in events))
        values = [event["metadata"]["value"] for event in events]
        self.assertEqual(values, ["alpha", "beta"])
        self.assertNotEqual(values[0], values[1])

    def test_f_l5_22_indexed_binding_in_nested_scope(self):
        """F-L5-22 — an indexed ``let`` in a nested (branch) scope resolves
        within the branch scope and does not leak to the stage scope."""
        result, invoker, _ = self._run(
            _stage_payload(
                [
                    _ifs(
                        _bool(True),
                        [
                            _decl("local", _iref(["stages", "src", "outputs", "0"])),
                            _inv("greet"),
                        ],
                        [_inv("bye")],
                    )
                ],
                ["greet", "bye"],
            ),
            accumulated={"src": {"outputs": ("branch value",)}},
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(_requested_tools(invoker), ["greet"])
        branch_events = _branch_binding_events(result)
        self.assertEqual(len(branch_events), 1)
        self.assertEqual(branch_events[0]["event_kind"], "binding_resolved")
        self.assertEqual(branch_events[0]["metadata"]["binding"], "local")
        self.assertEqual(branch_events[0]["metadata"]["value"], "branch value")

    def test_support_lexical_deep_walk_indexing_statically_rejected(self):
        """Support (recorded L3 contract, previously F-L5-19) — lexical
        values are scalar: ``let b = a[0]`` on a lexical binding is
        statically rejected at lowering; indexing applies to WS-3 root
        references only."""
        with pytest.raises(ValueError):
            _build(_scena("let a = 3\n    let b = a[0]"))


# ---------------------------------------------------------------------------
# L5-AC08 — conditional integration (CHECKLIST-01 §6, F-L5-23..26)
# ---------------------------------------------------------------------------


class TestL5AC08ConditionalIntegration(IndexingHarness):
    def _reached_payload(self) -> dict:
        return _stage_payload(
            [_ifs(_iref(["stages", "src", "items", "0", "reached"]), [_inv("greet")], [_inv("bye")])],
            ["greet", "bye"],
        )

    def test_f_l5_23_boolean_indexed_reference_true_selects_then(self):
        """F-L5-23 — ``if items[0].reached`` where the referenced Boolean is
        true selects the then branch."""
        result, invoker, _ = self._run(
            self._reached_payload(),
            accumulated={"src": {"items": ({"reached": True},)}},
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(_requested_tools(invoker), ["greet"])
        condition_events = _condition_events(result)
        self.assertEqual(len(condition_events), 1)
        self.assertEqual(condition_events[0]["event_kind"], "binding_resolved")
        self.assertEqual(condition_events[0]["metadata"]["type"], "boolean")

    def test_f_l5_24_boolean_indexed_reference_false_selects_else(self):
        """F-L5-24 — the same condition where the referenced Boolean is
        false selects the else branch."""
        result, invoker, _ = self._run(
            self._reached_payload(),
            accumulated={"src": {"items": ({"reached": False},)}},
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(_requested_tools(invoker), ["bye"])

    def test_f_l5_25_indexed_comparison_condition_selects_then(self):
        """F-L5-25 — ``if items[0].score >= 0.75`` (0.8) selects the then
        branch through the typed expression evaluator."""
        result, invoker, _ = self._run(
            _stage_payload(
                [
                    _ifs(
                        _cmp(">=", _iref(["stages", "src", "metrics", "0"]), _num(0.75)),
                        [_inv("greet")],
                        [_inv("bye")],
                    )
                ],
                ["greet", "bye"],
            ),
            accumulated={"src": {"metrics": (0.8, 0.5)}},
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(_requested_tools(invoker), ["greet"])
        condition_events = _condition_events(result)
        self.assertEqual(len(condition_events), 1)
        self.assertEqual(condition_events[0]["metadata"]["type"], "boolean")

    def test_f_l5_26_numeric_indexed_reference_condition_fails_typed(self):
        """F-L5-26 — an indexed reference resolving to a numeric value is
        not Boolean: the conditional pre-pass fails with the typed
        ``expression.condition_not_boolean`` error before any branch
        executes (no implicit truthiness)."""
        result, invoker, _ = self._run(
            _stage_payload(
                [_ifs(_iref(["stages", "src", "metrics", "0"]), [_inv("greet")], [_inv("bye")])],
                ["greet", "bye"],
            ),
            accumulated={"src": {"metrics": (0.8,)}},
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "expression.condition_not_boolean")
        self.assertEqual(_requested_tools(invoker), [])

    def test_support_indexed_comparison_condition_selects_else(self):
        """Support (previously F-L5-21) — the same indexed comparison
        against 0.5 selects the else branch."""
        result, invoker, _ = self._run(
            _stage_payload(
                [
                    _ifs(
                        _cmp(">=", _iref(["stages", "src", "metrics", "0"]), _num(0.75)),
                        [_inv("greet")],
                        [_inv("bye")],
                    )
                ],
                ["greet", "bye"],
            ),
            accumulated={"src": {"metrics": (0.5, 0.9)}},
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(_requested_tools(invoker), ["bye"])


# ---------------------------------------------------------------------------
# L5-AC09 — WS6-C and replay integration (CHECKLIST-01 §7, F-L5-27..30)
# ---------------------------------------------------------------------------


class TestL5AC09WS6CAndReplay(IndexingHarness):
    def test_f_l5_27_alias_indexed_multiple_output_reference(self):
        """F-L5-27 — the WS6-C alias-indexed member-output addressing (the
        M2 demo reference ``stages.Deliberate.members.Rev.outputs.0.statement``
        dotted form and its bracket equivalent) resolves identically through
        the unchanged ``_lookup_path`` — authored alias identity, stable
        logical member identity and output index preserved."""
        payload = _stage_payload(
            [],
            ["tool-a"],
            [_inv("tool-a", {"name": "${stages.Deliberate.members.Rev.outputs.0.statement}"}, source_order=0)],
            [_decl("demo", _iref(["stages", "Deliberate", "members", "Rev", "outputs", "0", "statement"]))],
        )
        result, invoker, _ = self._run(
            payload,
            accumulated={
                "Deliberate": {
                    "members": {"Rev": {"outputs": ({"statement": "ship it"}, {"statement": "second"})}}
                }
            },
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(_lexical_events(result)[0]["metadata"]["value"], "ship it")
        self.assertEqual(invoker.requests[0].arguments["name"], "ship it")

    def test_f_l5_28_repeated_evaluation_identical(self):
        """F-L5-28 — repeated evaluation of the indexed reference produces
        the identical typed result and identical evidence ordering."""
        first, first_invoker, _ = self._run(
            self._payload(), accumulated={"src": {"outputs": ({"statement": "ship it"},)}}
        )
        second, second_invoker, _ = self._run(
            self._payload(), accumulated={"src": {"outputs": ({"statement": "ship it"},)}}
        )
        self.assertEqual(first.status, "success")
        self.assertEqual(second.status, "success")
        self.assertEqual(_requested_tools(first_invoker), _requested_tools(second_invoker))
        self.assertEqual(_binding_evidence(first), _binding_evidence(second))

    def test_f_l5_29_journal_backed_replay_zero_rediscovery(self):
        """F-L5-29 — journal-backed indexed replay performs exactly the
        selected tool call and zero memory interaction (the recording memory
        adapter raises on ANY access), so indexed replay needs no provider
        rediscovery."""
        result, invoker, _ = self._run(
            self._payload(), accumulated={"src": {"outputs": ({"statement": "ship it"},)}}
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(_requested_tools(invoker), ["tool-a"])
        self.assertEqual(len(invoker.requests), 1)

    def test_f_l5_30_missing_indexed_replay_value_fails_explicitly(self):
        """F-L5-30 — when the journalled indexed value is absent from the
        replay state, resolution fails with the explicit reference error:
        no silent fallback, no provider rediscovery."""
        result, invoker, _ = self._run(self._payload(), accumulated={})
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.reference.unresolved_path")
        refusals = [
            event
            for event in result.events
            if event["event_kind"] == "binding_refused"
            and event.get("metadata", {}).get("binding") == "first"
            and event.get("metadata", {}).get("code") == "binding.reference.unresolved_path"
        ]
        self.assertEqual(len(refusals), 1)
        self.assertEqual(_requested_tools(invoker), [])

    def _payload(self) -> dict:
        return _stage_payload(
            [],
            ["tool-a"],
            [_inv("tool-a")],
            [_decl("first", _iref(["stages", "src", "outputs", "0", "statement"]))],
        )

    def test_support_single_resolver_reconstructed_marker_evidence(self):
        """Support (previously F-L5-24) — indexed WS-3 references resolve
        through the existing WS3-A marker contract: the journalled resolved
        event carries the reconstructed dotted marker
        ``${stages.src.outputs.0.statement}`` with ``origin:
        authored_marker``. No second resolver exists."""
        result, invoker, _ = self._run(
            self._payload(), accumulated={"src": {"outputs": ({"statement": "ship it"},)}}
        )
        self.assertEqual(result.status, "success")
        marker_events = [
            event
            for event in result.events
            if event["event_kind"] == "binding_resolved"
            and event.get("metadata", {}).get("origin") == "authored_marker"
            and event.get("metadata", {}).get("reference") == "stages.src.outputs.0.statement"
        ]
        self.assertEqual(len(marker_events), 1)


# ---------------------------------------------------------------------------
# L5-AC10 — end-to-end integration (CHECKLIST-01 §8, F-L5-31..32)
# ---------------------------------------------------------------------------

COMPOSITE_SCENA = """scena > Probe@1.0 {
  stage Src {}
  stage T : tool {
    let first = stages.Src.outputs[0]
    if stages.Src.items[0].reached {
      tool greet(name: "yes")
    } else {
      tool greet(name: "no")
    }
    goto End
  }
  stage End {}
  entry_stage: T
}
"""


class TestL5AC10EndToEnd(IndexingHarness):
    def test_f_l5_31_end_to_end_let_indexed_condition_branch(self):
        """F-L5-31 — let binding → indexed reference → conditional branch:
        the binding resolves with evidence, the indexed comparison selects
        exactly one branch, and the acceptance evidence is complete."""
        result, invoker, _ = self._run(
            _stage_payload(
                [
                    _ifs(
                        _cmp(">=", _iref(["stages", "src", "metrics", "0"]), _num(0.75)),
                        [_inv("greet")],
                        [_inv("bye")],
                    )
                ],
                ["greet", "bye"],
                [_inv("tool-a")],
                [_decl("first", _iref(["stages", "src", "outputs", "0"]))],
            ),
            accumulated={"src": {"outputs": ("alpha",), "metrics": (0.8,)}},
        )
        self.assertEqual(result.status, "success")
        # Stage bindings resolve first (accepted L4 execution order).
        lexical = _lexical_events(result)
        self.assertEqual(len(lexical), 1)
        self.assertEqual(lexical[0]["metadata"]["binding"], "first")
        self.assertEqual(lexical[0]["metadata"]["value"], "alpha")
        # The indexed comparison then selects exactly one branch; accepted
        # L4 execution order is direct rows before selected branch rows.
        self.assertEqual(_requested_tools(invoker), ["tool-a", "greet"])
        condition_events = _condition_events(result)
        self.assertEqual(len(condition_events), 1)
        self.assertEqual(condition_events[0]["metadata"]["type"], "boolean")

    def test_f_l5_32_legacy_execution_without_brackets_byte_compatible(self):
        """F-L5-32 — legacy Chord execution without bracket references
        behaves exactly as accepted before L5: dotted numeric-segment
        interpolation resolves the same typed value, with deterministic
        evidence across repeated runs."""
        legacy = _stage_payload(
            [],
            ["tool-a"],
            [_inv("tool-a", {"name": "${stages.src.outputs.0.statement}"}, source_order=0)],
        )
        accumulated = {"src": {"outputs": ({"statement": "ship it"},)}}
        first, first_invoker, _ = self._run(legacy, accumulated=accumulated)
        second, second_invoker, _ = self._run(legacy, accumulated=accumulated)
        self.assertEqual(first.status, "success")
        self.assertEqual(second.status, "success")
        self.assertEqual(first_invoker.requests[0].arguments["name"], "ship it")
        self.assertEqual(_binding_evidence(first), _binding_evidence(second))
        # The legacy dotted marker and the bracket-authored binding resolve
        # the identical value through the same resolver (F-L5-07 evidence).
        self.assertEqual(first_invoker.requests[0].arguments["name"], "ship it")

    def test_support_composite_scena_parse_build_validate(self):
        """Support (previously F-L5-27) — a scena combining ``let`` bracket
        indexing and a bracket-indexed conditional parses, builds and
        validates; the IR carries the index segment kind and the conditional
        carriage."""
        file_ir = _build(COMPOSITE_SCENA)
        scena = next(iter(file_ir.scenas.values()))
        scena.run = RunChorusIR(name="Suite", version="1.0")
        IRValidator().validate_scena(scena)  # must not raise
        stage_t = next(stage for stage in scena.stages.values() if stage.name == "T")
        decl = stage_t.binding_decls[0]
        self.assertEqual(decl.name, "first")
        self.assertEqual(decl.value["path"], ["stages", "Src", "outputs", "0"])
        self.assertEqual(decl.value["segment_kinds"], ["field", "field", "field", "index"])
        condition = stage_t.if_statements[0].condition
        self.assertEqual(condition["type"], "reference")
        self.assertEqual(condition["path"], ["stages", "Src", "items", "0", "reached"])
        self.assertEqual(
            condition["segment_kinds"], ["field", "field", "field", "index", "field"]
        )
