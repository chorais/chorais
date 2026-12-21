"""WS-LE LE-M2 acceptance tests — immutable define publication (LE-M2 commission).

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M2-IMMUTABLE-DEFINE-PUBLICATION-
IMPLEMENTATION-AND-ACCEPTANCE-COMMISSION-01 (recorded verbatim at
tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/, released after the accepted
LE-M1 final-acceptance disposition).

Fixtures evidence gates GOLD01..GOLD14, DARK01..DARK18, INT01..INT15
(INT16 lives in the production-CLI module), PUB01..PUB12. The full gate
mapping is recorded in the LE-M2 report AC01..AC26 matrix.

Binding contract under test: authored ``define answer = <expr>`` publishes
ONCE into the execution-scoped immutable publication namespace
(``__definitions__`` runtime key), consumed downstream through the
``definitions.`` WS-3 root by the UNCHANGED single resolver. ``let``
semantics are byte-identical to the accepted D2-L3 contract (lexical, local,
immutable). The single typed evaluator (``evaluate_expression_operand``) and
the single WS-3 resolver are reused — no second evaluator, no second
resolver, no scheduler change, no hidden memory write.

Mandatory fail-closed properties:
- duplicate publication of the same execution-scoped name fails
  (``definition.duplicate_publication``); no last-write-wins;
- parallel-stage publication fails (``definition.parallel_publication_rejected``);
- reserved names (root vocabulary + runtime keys) are unpublishable
  (``definition.reserved_name_rejected``);
- a failed evaluation leaves NO partially published value;
- publications never cross an execution boundary;
- publication evidence rides the existing accepted-output journal through
  the additive ``wsle-publication:1.0`` record contract (identity tuple
  ``(execution_id, stage_id, name, source_order)``, write-time digest
  verification, loud ``JournalConflictError`` on digest conflict) and the
  single additive ``definition_published`` trace event kind.

Harness provenance: recording invoker/memory/predicate adapters and the
synthetic payload constructors mirror the accepted WS6-D D2-L4/L5 and LE-M1
precedent (zero unexpected side effects; the memory adapter fails the test
on ANY access — publications are NOT hidden memory writes). Fixture-run
scratch stays outside the product source; no test is skipped, deselected or
xfailed.

Run from repo root:  pytest tests/unit/test_wsle_m2_define_publication.py -v
"""

from __future__ import annotations

import unittest
from pathlib import Path

import pytest
from chord.errors import ChordParseError
from chord.ir.builder import IRBuilder
from chord.ir.effective_builder import EffectiveIRBuilder
from chord.parser.ast import parse_chord_text

from chorais.runtime.accepted_output_journal import (
    AcceptedOutputJournal,
    JournalConflictError,
    PublicationRecord,
    WSLE_PUBLICATION_DISPOSITIONS,
    WSLE_PUBLICATION_SCHEMA_VERSION,
    journal_for_execution,
    output_digest,
    publication_record,
)
from chorais.runtime.canonical import canonical_digest
from chorais.runtime.executable_plan import ExecutableStage
from chorais.runtime.runtime_classes import (
    CapabilityProfile,
    ExecutablePlan,
    PersonaRuntimeContext,
    RuntimeClock,
    RuntimeState,
    ToolInvocationResult,
)
from chorais.runtime.stage_executor import (
    DEFINITIONS_PUBLICATIONS_KEY,
    DefaultStageExecutor,
)

from tests.unit.test_ws6d_d2l5_indexing import (
    RecordingMemoryAdapter,
    RecordingPredicateEvaluator,
    RecordingToolInvoker,
    _binding_evidence,
    _bool,
    _build,
    _cmp,
    _decl,
    _first_stage_decl_values,
    _inv,
    _iref,
    _lexical_events,
    _num,
    _parse,
    _ref,
    _scena,
    _stage_payload,
    _str,
)


# ---------------------------------------------------------------------------
# Typed operand and declaration constructors (LE-M2 define shapes)
# ---------------------------------------------------------------------------


def _int_lit(value: int) -> dict:
    return {"type": "literal", "value_type": "integer", "value": int(value)}


def _null_lit() -> dict:
    return {"type": "literal", "value_type": "null", "value": None}


def _define(name: str, value: dict, source_order: int = 0) -> dict:
    """Define declaration carrying the explicit publication kind.

    Without ``"kind": "define"`` the declaration silently rides the accepted
    ``let`` path (lexically bound, no publication) — every define fixture
    sets the kind explicitly (commission §2.1 authored form).
    """
    return {
        "type": "binding_decl",
        "name": name,
        "value": value,
        "source_order": source_order,
        "kind": "define",
    }


def _computed_index_ref(segments, index_name: str = "i") -> dict:
    """Reference whose final segment is a computed index on ``index_name``."""
    return {
        "type": "reference",
        "path": [*segments, index_name],
        "segment_kinds": ["field"] * len(segments) + ["computed_index"],
        "index_operands": [None] * len(segments)
        + [{"type": "reference", "path": [index_name], "segment_kinds": ["field"]}],
    }


def _pub_events(result) -> list:
    return [event for event in result.events if event["event_kind"] == "definition_published"]


def _refusal(result, *, binding=None, code=None):
    return [
        event
        for event in result.events
        if event["event_kind"] == "binding_refused"
        and (binding is None or event.get("metadata", {}).get("binding") == binding)
        and (code is None or event.get("metadata", {}).get("code") == code)
    ]


def _namespace(state) -> dict:
    publications = state.accumulated_outputs.get(DEFINITIONS_PUBLICATIONS_KEY)
    return publications if isinstance(publications, dict) else {}


_ENTRY_KEYS = {
    "value",
    "type",
    "stage_id",
    "source_order",
    "execution_id",
    "provenance",
    "digest",
}


def _src_outputs(value) -> dict:
    return {"src": {"output": value}}


_ITEMS = {"src": {"items": ("alpha", "beta", "gamma")}}


# ---------------------------------------------------------------------------
# Authored-syntax lowering helpers (L3/M1 precedent)
# ---------------------------------------------------------------------------

_FULL_PROFILES = """
profile chorais@1.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}

persona > cognition ProbeWorker@1.0.0 {
  profile: "chorais@1.0"
  description: "le-m2 integration persona"
}

cluster > cognition ProbeCluster@1.0.0 {
  profile: "chorais@1.0"
  description: "le-m2 integration cluster"
}

assembly Main@1.0.0 {
  profile: "chorais@1.0"
  description: "le-m2 integration assembly"
}

chorus > ProbeSuite@1.0.0 {
  assemblies {
    main Main@1.0.0
  }
}
"""


def full_source(body: str) -> str:
    return _FULL_PROFILES + (
        """scena > ProbeScena@1.0.0 {
"""
        + body
        + """  stage End {}
  entry_stage: T
  run {
    chorus: ProbeSuite@1.0.0
  }
}
"""
    )


def _publish_source(*, value_operand: str = "stages.Generate.output.response") -> str:
    return full_source(
        f"""  stage T : tool {{
    define answer = {value_operand}
    goto End
  }}
"""
    )


def _ast_stage_decls(source: str) -> list[dict]:
    parsed = _parse(source)
    scena_decl = next(d for d in parsed["declarations"] if d.get("type") == "scena")
    stages_container = next(b for b in scena_decl["body"] if "stages" in b)
    return stages_container["stages"][0]["binding_decls"]


class _ChorusRegistryStub:
    def __init__(self, choruses: dict) -> None:
        self._choruses = choruses

    def get_chorus(self, key: str):
        return self._choruses.get(key)

    def merged_registry_entries(self) -> dict:
        return {}


def _effective_ir(source: str):
    from tests.unit.test_ws6d_d2l5_indexing import _build as _build_ir

    file_ir = _build_ir(source)
    scena_ir = file_ir.scenas["ProbeScena@1.0.0"]
    effective = EffectiveIRBuilder(file_ir).build_scena_effective_ir(
        scena_ir, _ChorusRegistryStub(file_ir.choruses)
    )
    return file_ir, effective


# ---------------------------------------------------------------------------
# Recording harness (L4/M1 precedent: zero unexpected side effects)
# ---------------------------------------------------------------------------


class M2Harness(unittest.TestCase):
    """Recording harness with parameterised execution identity (DARK06
    exercises the cross-execution isolation boundary) and a multi-stage
    runner for downstream consumption (GOLD11/INT08)."""

    def _context_for(self, trace_id="trace-1", governance_metadata=None):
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
            trace_id=trace_id,
            initial_payload={"user": {"name": "Dave"}},
            governance_metadata=(
                {} if governance_metadata is None else governance_metadata
            ),
            provider_bindings={},
        )

    def _run(self, payload, *, accumulated=None, governance_metadata=None, trace_id="trace-1"):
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
            self._context_for(trace_id, governance_metadata), plan, state, "s1"
        )
        return result, invoker, state, executor

    def _run_stages(
        self,
        payloads,
        order,
        *,
        accumulated=None,
        governance_metadata=None,
        trace_id="trace-1",
    ):
        """Execute the given stage payloads sequentially in ``order`` over ONE
        shared execution state (publication namespace persists across the
        stages — the downstream-consumption contract)."""
        invoker = RecordingToolInvoker()
        executor = DefaultStageExecutor(
            invoker, RecordingMemoryAdapter(), RecordingPredicateEvaluator()
        )
        stages_by_id = {
            sid: ExecutableStage(stage_id=sid, stage_kind="tool", payload=payloads[sid])
            for sid in payloads
        }
        plan = ExecutablePlan(
            entry_stage_id=order[0],
            stages_by_id=stages_by_id,
            transition_graph={sid: () for sid in payloads},
            stage_policies={},
            tool_policies={},
        )
        state = RuntimeState(current_stage_id=order[0])
        if accumulated:
            state.accumulated_outputs.update(accumulated)
        context = self._context_for(trace_id, governance_metadata)
        results = [executor.execute(context, plan, state, sid) for sid in order]
        return results, invoker, state, executor


def _publish_payload(value_operand, *, extra_decls=(), invocation_arg=None):
    decls = [_define("answer", value_operand)]
    decls.extend(extra_decls)
    invocations = [_inv("tool-a")] if invocation_arg is None else [
        _inv("tool-a", {"name": invocation_arg})
    ]
    return _stage_payload([], ["tool-a"], invocations, decls)


def _consume_payload(decls=(), arg="say ${definitions.answer}"):
    return _stage_payload(
        [], ["tool-a"], [_inv("tool-a", {"name": arg})], list(decls)
    )


# ---------------------------------------------------------------------------
# GOLD01..GOLD14 — golden acceptance (commission §10)
# ---------------------------------------------------------------------------


class TestM2Golden(M2Harness):
    def test_gold01_simple_scalar_publication(self):
        """GOLD01 — a simple scalar define publishes once and reaches the
        tool-argument interpolation marker in the SAME stage: the resolved
        value (not the authored marker text) reaches the invoker."""
        payload = _publish_payload(_str("hello"), invocation_arg="say ${definitions.answer}")
        result, invoker, state, _ = self._run(payload)
        self.assertEqual(result.status, "success")
        self.assertEqual(_namespace(state)["answer"]["value"], "hello")
        self.assertEqual(invoker.requests[0].arguments["name"], "say hello")
        self.assertEqual(len(_pub_events(result)), 1)

    def test_gold02_string_publication(self):
        """GOLD02 — a string publication carries the exact typed identity:
        type classification, canonical digest and journalled value_type."""
        payload = _publish_payload(_str("chorais-mvp"))
        result, invoker, state, executor = self._run(payload)
        self.assertEqual(result.status, "success")
        entry = _namespace(state)["answer"]
        self.assertEqual(entry["type"], "string")
        self.assertEqual(entry["digest"], canonical_digest("chorais-mvp"))
        event = _pub_events(result)[0]
        self.assertEqual(event["metadata"]["type"], "string")
        self.assertEqual(event["metadata"]["value_digest"], canonical_digest("chorais-mvp"))
        journal = journal_for_execution("trace-1", executor)
        (record,) = journal.publication_records()
        self.assertEqual(record.payload["value_type"], "string")
        self.assertEqual(record.payload["value_digest"], canonical_digest("chorais-mvp"))

    def test_gold03_boolean_publication(self):
        """GOLD03 — a Boolean publication preserves the typed value."""
        result, _, state, _ = self._run(_publish_payload(_bool(True)))
        self.assertEqual(result.status, "success")
        entry = _namespace(state)["answer"]
        self.assertEqual(entry["type"], "boolean")
        self.assertIs(entry["value"], True)

    def test_gold04_integer_publication(self):
        """GOLD04 — an integer publication preserves the typed value
        (Chord type classification ``number``, value identity exact)."""
        result, _, state, _ = self._run(_publish_payload(_int_lit(7)))
        self.assertEqual(result.status, "success")
        entry = _namespace(state)["answer"]
        self.assertEqual(entry["type"], "number")
        self.assertEqual(entry["value"], 7)

    def test_gold05_float_publication(self):
        """GOLD05 — a float publication preserves the typed value."""
        result, _, state, _ = self._run(_publish_payload(_num(2.5)))
        self.assertEqual(result.status, "success")
        entry = _namespace(state)["answer"]
        self.assertEqual(entry["type"], "number")
        self.assertEqual(entry["value"], 2.5)

    def test_gold06_null_publication(self):
        """GOLD06 — a null publication succeeds with typed absence carriage;
        whole-reference consumption of the published null then fails closed
        at the existing ``binding.reference.absent`` boundary inside binding
        VALUE operands (no silent None substitution)."""
        payload = _publish_payload(
            _null_lit(), extra_decls=[_decl("echo", _ref(["definitions", "answer"]))]
        )
        result, _, state, _ = self._run(payload)
        self.assertEqual(result.status, "error")
        entry = _namespace(state)["answer"]
        self.assertEqual(entry["type"], "null")
        self.assertIsNone(entry["value"])
        self.assertEqual(len(_pub_events(result)), 1)
        self.assertEqual(
            [e["code"] for e in result.errors], ["binding.reference.absent"]
        )

    def test_gold07_typed_collection_publication(self):
        """GOLD07 — a typed collection publication preserves the collection
        identity (tuple carriage, element order and digest)."""
        payload = _publish_payload(_ref(["stages", "src", "items"]))
        result, _, state, _ = self._run(payload, accumulated=_ITEMS)
        self.assertEqual(result.status, "success")
        entry = _namespace(state)["answer"]
        self.assertEqual(entry["type"], "tuple")
        self.assertEqual(entry["value"], ("alpha", "beta", "gamma"))
        self.assertEqual(entry["digest"], canonical_digest(("alpha", "beta", "gamma")))

    def test_gold08_publication_from_existing_let(self):
        """GOLD08 — define consumes an existing immutable lexical let from
        the SAME stage scope and publishes the evaluated value."""
        payload_ordered = _stage_payload(
            [],
            ["tool-a"],
            [_inv("tool-a", {"name": "say ${definitions.answer}"})],
            [
                _decl("base", _str("hello"), source_order=0),
                _define("answer", _ref(["base"]), source_order=1),
            ],
        )
        result, invoker, state, _ = self._run(payload_ordered)
        self.assertEqual(result.status, "success")
        self.assertEqual(_namespace(state)["answer"]["value"], "hello")
        self.assertEqual(invoker.requests[0].arguments["name"], "say hello")

    def test_gold09_publication_from_ws3_stage_output(self):
        """GOLD09 — define resolves a WS-3 stages-root reference through the
        UNCHANGED resolver and publishes the typed output object."""
        payload = _publish_payload(_ref(["stages", "src", "output"]))
        result, _, state, _ = self._run(
            payload, accumulated=_src_outputs({"response": "hi"})
        )
        self.assertEqual(result.status, "success")
        entry = _namespace(state)["answer"]
        self.assertEqual(entry["value"], {"response": "hi"})
        self.assertEqual(entry["type"], "dict")

    def test_gold10_publication_from_le_m1_computed_index_result(self):
        """GOLD10 — define consumes an LE-M1 computed-index reference: the
        index operand evaluates first, the ordinal splices into the canonical
        segment form and the UNCHANGED WS-3 resolver performs the lookup."""
        payload = _stage_payload(
            [],
            ["tool-a"],
            [_inv("tool-a")],
            [
                _decl("i", _int_lit(1)),
                _define("first", _computed_index_ref(["stages", "src", "items"]), source_order=1),
            ],
        )
        result, _, state, _ = self._run(payload, accumulated=_ITEMS)
        self.assertEqual(result.status, "success")
        self.assertEqual(_namespace(state)["first"]["value"], "beta")

    def test_gold11_downstream_stage_consumption(self):
        """GOLD11 — a publication created in stage s1 is consumed downstream
        in stage s2 through BOTH the tool-argument interpolation marker and a
        bare lexical binding value; the namespace persists across stages."""
        results, invoker, state, _ = self._run_stages(
            {
                "s1": _publish_payload(_str("hello")),
                "s2": _consume_payload(decls=[_decl("echo", _ref(["definitions", "answer"]))]),
            },
            ["s1", "s2"],
        )
        self.assertEqual(results[0].status, "success")
        self.assertEqual(results[1].status, "success")
        self.assertEqual(invoker.requests[-1].arguments["name"], "say hello")
        lexical = _lexical_events(results[1])
        echoes = [e for e in lexical if e["metadata"].get("binding") == "echo"]
        self.assertEqual(len(echoes), 1)
        self.assertEqual(echoes[0]["metadata"]["value"], "hello")
        self.assertEqual(echoes[0]["metadata"]["type"], "string")
        self.assertEqual(_namespace(state)["answer"]["value"], "hello")

    def test_gold12_deterministic_double_run_equivalence(self):
        """GOLD12 — two independent executions of the same payload produce
        byte-identical binding evidence, publication events and namespace
        entries (deterministic publication, replay-safe identity)."""
        payload = _publish_payload(_str("hello"))
        first, _, first_state, _ = self._run(payload)
        second, _, second_state, _ = self._run(payload)
        self.assertEqual(first.status, "success")
        self.assertEqual(second.status, "success")
        self.assertEqual(_binding_evidence(first), _binding_evidence(second))
        self.assertEqual(
            [tuple(sorted(e["metadata"].items())) for e in _pub_events(first)],
            [tuple(sorted(e["metadata"].items())) for e in _pub_events(second)],
        )
        self.assertEqual(_namespace(first_state), _namespace(second_state))

    def test_gold13_publication_provenance_preserved(self):
        """GOLD13 — the publication provenance reference is identical across
        the namespace entry, the trace event and the journalled record; the
        record identity tuple is exactly (execution, stage, name, order)."""
        payload = _publish_payload(_str("hello"))
        result, _, state, executor = self._run(payload)
        self.assertEqual(result.status, "success")
        entry = _namespace(state)["answer"]
        expected_provenance = "stage:s1:define:answer:0"
        self.assertEqual(entry["provenance"], expected_provenance)
        event = _pub_events(result)[0]
        self.assertEqual(event["metadata"]["provenance"], expected_provenance)
        journal = journal_for_execution("trace-1", executor)
        (record,) = journal.publication_records()
        self.assertEqual(record.payload["provenance_reference"], expected_provenance)
        self.assertEqual(
            (record.execution_id, record.stage_id, record.name, record.source_order),
            ("trace-1", "s1", "answer", 0),
        )

    def test_gold14_existing_d2_le_m1_golden_behaviour_unchanged(self):
        """GOLD14 — the accepted D2-L5 literal-indexing and LE-M1 computed-
        indexing golden shapes are unchanged alongside define, and pure-let
        stages carry NO publication evidence and NO namespace."""
        # D2-L5 literal-index let + marker equivalence (accepted golden).
        payload = _stage_payload(
            [],
            ["tool-a"],
            [_inv("tool-a", {"name": "${stages.src.outputs.1.statement}"}, source_order=0)],
            [_decl("v", _iref(["stages", "src", "outputs", "1", "statement"]))],
        )
        result, invoker, state, _ = self._run(
            payload,
            accumulated={"src": {"outputs": ({"statement": "first"}, {"statement": "second"})}},
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(_lexical_events(result)[0]["metadata"]["value"], "second")
        self.assertEqual(invoker.requests[0].arguments["name"], "second")
        self.assertEqual(_pub_events(result), [])
        self.assertNotIn(DEFINITIONS_PUBLICATIONS_KEY, state.accumulated_outputs)
        # D2 duplicate-let rejection unchanged.
        dup = _stage_payload(
            [],
            ["tool-a"],
            [_inv("tool-a")],
            [_decl("x", _num(1)), _decl("x", _num(2))],
        )
        dup_result, _, _, _ = self._run(dup)
        self.assertEqual(dup_result.status, "error")
        self.assertEqual([e["code"] for e in dup_result.errors], ["binding.duplicate"])
        # LE-M1 computed-index let unchanged.
        m1_payload = _stage_payload(
            [],
            ["tool-a"],
            [_inv("tool-a")],
            [
                _decl("i", _int_lit(2)),
                _decl("v", _computed_index_ref(["stages", "src", "items"]), source_order=1),
            ],
        )
        m1_result, _, m1_state, _ = self._run(m1_payload, accumulated=_ITEMS)
        self.assertEqual(m1_result.status, "success")
        lexical = [e for e in _lexical_events(m1_result) if e["metadata"].get("binding") == "v"]
        self.assertEqual(lexical[0]["metadata"]["value"], "gamma")
        self.assertNotIn(DEFINITIONS_PUBLICATIONS_KEY, m1_state.accumulated_outputs)


# ---------------------------------------------------------------------------
# DARK01..DARK18 — dark and negative-path acceptance (commission §11)
# ---------------------------------------------------------------------------


class TestM2DarkNegativePaths(M2Harness):
    def test_dark01_duplicate_publication(self):
        """DARK01 — a second define of the same execution-scoped name within
        one stage fails closed with the canonical duplicate code; the FIRST
        publication survives unchanged (no last-write-wins)."""
        payload = _stage_payload(
            [],
            ["tool-a"],
            [_inv("tool-a")],
            [
                _define("answer", _str("first"), source_order=0),
                _define("answer", _str("second"), source_order=1),
            ],
        )
        result, _, state, _ = self._run(payload)
        self.assertEqual(result.status, "error")
        self.assertEqual([e["code"] for e in result.errors], ["definition.duplicate_publication"])
        (refusal,) = _refusal(result, binding="answer", code="definition.duplicate_publication")
        self.assertEqual(refusal["metadata"]["stage_id"], "s1")
        self.assertEqual(refusal["metadata"]["source_order"], 1)
        self.assertEqual(_namespace(state)["answer"]["value"], "first")

    def test_dark02_publication_overwrite_attempt(self):
        """DARK02 — a LATER stage attempting to republish the same name fails
        closed; the original published value is untouched."""
        results, _, state, _ = self._run_stages(
            {
                "s1": _publish_payload(_str("first")),
                "s2": _publish_payload(_str("second")),
            },
            ["s1", "s2"],
        )
        self.assertEqual(results[0].status, "success")
        self.assertEqual(results[1].status, "error")
        self.assertEqual(
            [e["code"] for e in results[1].errors], ["definition.duplicate_publication"]
        )
        self.assertEqual(_namespace(state)["answer"]["value"], "first")
        self.assertEqual(_namespace(state)["answer"]["stage_id"], "s1")

    def test_dark03_missing_source_binding(self):
        """DARK03 — a define whose source binding is missing fails closed at
        the existing WS-3 unresolved boundary; nothing is published."""
        payload = _publish_payload(_ref(["stages", "src", "missing"]))
        result, _, state, _ = self._run(payload, accumulated=_src_outputs({"response": "hi"}))
        self.assertEqual(result.status, "error")
        self.assertEqual(
            [e["code"] for e in result.errors], ["binding.reference.unresolved_path"]
        )
        self.assertEqual(_namespace(state), {})

    def test_dark04_invalid_expression(self):
        """DARK04 — an invalid expression operand fails closed through the
        accepted typed evaluator (unknown operator, no silent acceptance)."""
        payload = _publish_payload(
            _cmp("bogus", _bool(True), _bool(False))
        )
        result, _, state, _ = self._run(payload)
        self.assertEqual(result.status, "error")
        self.assertEqual([e["code"] for e in result.errors], ["expression.unknown_operator"])
        self.assertEqual(_namespace(state), {})

    def test_dark05_forward_reference_before_publication(self):
        """DARK05 — consumption of a publication that does not exist YET
        fails closed at the consuming stage (no speculative/lazy evaluation,
        forward references prohibited)."""
        results, _, state, _ = self._run_stages(
            {
                "s1": _publish_payload(_str("hello")),
                "s2": _consume_payload(decls=[_decl("echo", _ref(["definitions", "later"]))]),
            },
            ["s1", "s2"],
        )
        self.assertEqual(results[0].status, "success")
        self.assertEqual(results[1].status, "error")
        self.assertEqual(
            [e["code"] for e in results[1].errors], ["binding.reference.unresolved_path"]
        )
        self.assertNotIn("later", _namespace(state))

    def test_dark06_cross_execution_publication_access(self):
        """DARK06 — a publication never crosses an execution boundary: a
        fresh execution (new trace identity, fresh state) cannot resolve it,
        and journal reconstruction under a foreign execution identity fails
        typed (no silent leakage)."""
        first, _, first_state, first_executor = self._run(_publish_payload(_str("hello")))
        self.assertEqual(first.status, "success")
        second, _, second_state, _ = self._run(
            _consume_payload(decls=[_decl("echo", _ref(["definitions", "answer"]))]),
            trace_id="trace-2",
        )
        self.assertEqual(second.status, "error")
        self.assertEqual(
            [e["code"] for e in second.errors], ["binding.reference.unresolved_path"]
        )
        self.assertEqual(_namespace(second_state), {})
        journal = journal_for_execution("trace-1", first_executor)
        (record,) = journal.publication_records()
        foreign = AcceptedOutputJournal("trace-2")
        with pytest.raises(ValueError):
            foreign.reconstruct_publication(record)

    def test_dark07_publication_name_collision(self):
        """DARK07 — reserved names (AD-1 root vocabulary, runtime keys, the
        publication namespace root itself, dunder names) are unpublishable:
        typed reserved-name refusal, nothing published."""
        for name in (
            "stages",
            "inputs",
            "joins",
            "memory",
            "error",
            "definitions",
            "__x",
            "__definitions__",
        ):
            with self.subTest(name=name):
                payload = _stage_payload(
                    [],
                    ["tool-a"],
                    [_inv("tool-a")],
                    [_define(name, _str("hello"))],
                )
                result, _, state, _ = self._run(payload)
                self.assertEqual(result.status, "error")
                self.assertEqual(
                    [e["code"] for e in result.errors],
                    ["definition.reserved_name_rejected"],
                )
                self.assertEqual(_namespace(state), {})

    def test_dark08_parallel_conflicting_publication(self):
        """DARK08 — a parallel-block stage attempting a publication fails
        closed before execution (no nondeterministic winner selection)."""
        parallel_rows = [{"kind": "tool", "target": "tool-a", "arguments": {}, "source_order": 0}]
        payload = _stage_payload(
            [], ["tool-a"], [_inv("tool-a")], [_define("answer", _str("hello"))]
        )
        payload["parallel_invocations"] = list(parallel_rows)
        result, _, state, _ = self._run(payload)
        self.assertEqual(result.status, "error")
        self.assertEqual(
            [e["code"] for e in result.errors],
            ["definition.parallel_publication_rejected"],
        )
        self.assertEqual(_namespace(state), {})
        self.assertEqual(_pub_events(result), [])

    def test_dark09_invalid_publication_type(self):
        """DARK09 — invalid publication type/identity metadata fails typed
        validation at the additive evidence boundary (closed vocabularies,
        write-time digest verification); no record is stored and the runtime
        namespace carries no side effect."""
        base = dict(
            execution_id="trace-1",
            stage_id="s1",
            name="answer",
            source_order=0,
            value_type="string",
            value_digest=canonical_digest("hello"),
            provenance_reference="stage:s1:define:answer:0",
        )
        with pytest.raises(ValueError):
            publication_record(**{**base, "value_type": ""})
        with pytest.raises(ValueError):
            publication_record(**{**base, "event_kind": "definition_overwritten"})
        with pytest.raises(ValueError):
            publication_record(**{**base, "disposition": "overwritten"})
        with pytest.raises(TypeError):
            publication_record(**{**base, "source_order": True})
        journal = AcceptedOutputJournal("trace-1")
        payload = publication_record(**base)
        journal.record_publication(
            PublicationRecord(
                execution_id="trace-1",
                stage_id="s1",
                name="answer",
                source_order=0,
                record_digest=output_digest(dict(payload)),
                payload=payload,
            )
        )
        forged_payload = dict(payload)
        forged_payload["value_type"] = "boolean"
        with pytest.raises(ValueError):
            journal.record_publication(
                PublicationRecord(
                    execution_id="trace-1",
                    stage_id="s1",
                    name="answer",
                    source_order=0,
                    record_digest=output_digest(dict(payload)),
                    payload=forged_payload,
                )
            )
        self.assertEqual(len(journal.publication_records()), 1)

    def test_dark10_no_partial_publication_after_evaluation_failure(self):
        """DARK10 — a failed evaluation leaves NO partially published value:
        the failing publication name is absent from the namespace and the
        earlier COMPLETE publication in the same stage is atomic."""
        payload = _stage_payload(
            [],
            ["tool-a"],
            [_inv("tool-a")],
            [
                _define("good", _str("a"), source_order=0),
                _define("bad", _ref(["stages", "src", "missing"]), source_order=1),
            ],
        )
        result, _, state, _ = self._run(payload, accumulated=_src_outputs({"response": "hi"}))
        self.assertEqual(result.status, "error")
        self.assertEqual(
            [e["code"] for e in result.errors], ["binding.reference.unresolved_path"]
        )
        namespace = _namespace(state)
        self.assertNotIn("bad", namespace)
        self.assertEqual(namespace["good"]["value"], "a")

    def test_dark11_governance_refusal_before_publication(self):
        """DARK11 — the EXISTING binding-root governance locus prohibits the
        define's source reference BEFORE any publication: canonical policy
        code, prohibited governance outcome, zero invocations, zero
        publications."""
        payload = _publish_payload(_ref(["stages", "src", "output"]))
        result, invoker, state, _ = self._run(
            payload,
            accumulated=_src_outputs({"response": "hi"}),
            governance_metadata={"binding_root_permissions": {"stages": False}},
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(
            [e["code"] for e in result.errors],
            ["runtime.policy.binding_reference_prohibited"],
        )
        prohibited = [
            event
            for event in result.events
            if event["event_kind"] == "binding_refused"
            and event.get("metadata", {}).get("governance_outcome") == "prohibited"
        ]
        self.assertEqual(len(prohibited), 1)
        self.assertTrue(_requested_tools_zero(invoker))
        self.assertEqual(_namespace(state), {})
        self.assertEqual(_pub_events(result), [])

    def test_dark12_publication_after_terminal_error(self):
        """DARK12 — declarations evaluate in source order and a terminal
        failure stops the stage: a define declared AFTER the failing
        declaration is never evaluated, never published, never journalled."""
        payload = _stage_payload(
            [],
            ["tool-a"],
            [_inv("tool-a")],
            [
                _define("bad", _ref(["stages", "src", "missing"]), source_order=0),
                _define("answer", _str("a"), source_order=1),
            ],
        )
        result, _, state, _ = self._run(payload, accumulated=_src_outputs({"response": "hi"}))
        self.assertEqual(result.status, "error")
        self.assertEqual(
            [e["code"] for e in result.errors], ["binding.reference.unresolved_path"]
        )
        self.assertEqual(_namespace(state), {})
        self.assertEqual(_pub_events(result), [])

    def test_dark13_tampered_publication_journal_record(self):
        """DARK13 — a tampered publication journal record fails closed:
        forged payload/digest pairs are rejected at write time, conflicting
        reconstruction raises ``JournalConflictError`` and the authoritative
        record's integrity verification still holds."""
        payload = publication_record(
            execution_id="trace-1",
            stage_id="s1",
            name="answer",
            source_order=0,
            value_type="string",
            value_digest=canonical_digest("hello"),
            provenance_reference="stage:s1:define:answer:0",
        )
        journal = AcceptedOutputJournal("trace-1")
        good = PublicationRecord(
            execution_id="trace-1",
            stage_id="s1",
            name="answer",
            source_order=0,
            record_digest=output_digest(dict(payload)),
            payload=payload,
        )
        journal.record_publication(good)
        tampered_payload = dict(payload)
        tampered_payload["value_digest"] = "0" * 64
        with pytest.raises(ValueError):
            journal.record_publication(
                PublicationRecord(
                    execution_id="trace-1",
                    stage_id="s1",
                    name="answer",
                    source_order=0,
                    record_digest=good.record_digest,
                    payload=tampered_payload,
                )
            )
        forged = PublicationRecord(
            execution_id="trace-1",
            stage_id="s1",
            name="answer",
            source_order=0,
            record_digest="f" * 64,
            payload=payload,
        )
        with pytest.raises(JournalConflictError):
            journal.reconstruct_publication(forged)
        self.assertTrue(journal.verify_publication_integrity(good))
        self.assertEqual(len(journal.publication_records()), 1)

    def test_dark14_conflicting_replay_record(self):
        """DARK14 — a conflicting replay record (same publication identity,
        different typed value identity) raises ``JournalConflictError``; the
        authoritative record is unchanged."""
        payload = publication_record(
            execution_id="trace-1",
            stage_id="s1",
            name="answer",
            source_order=0,
            value_type="string",
            value_digest=canonical_digest("hello"),
            provenance_reference="stage:s1:define:answer:0",
        )
        journal = AcceptedOutputJournal("trace-1")
        journal.record_publication(
            PublicationRecord(
                execution_id="trace-1",
                stage_id="s1",
                name="answer",
                source_order=0,
                record_digest=output_digest(dict(payload)),
                payload=payload,
            )
        )
        conflicting_payload = dict(payload)
        conflicting_payload["value_digest"] = canonical_digest("other")
        with pytest.raises(JournalConflictError):
            journal.record_publication(
                PublicationRecord(
                    execution_id="trace-1",
                    stage_id="s1",
                    name="answer",
                    source_order=0,
                    record_digest=output_digest(dict(conflicting_payload)),
                    payload=conflicting_payload,
                )
            )
        (record,) = journal.publication_records()
        self.assertEqual(record.payload["value_digest"], canonical_digest("hello"))

    def test_dark15_missing_replay_record(self):
        """DARK15 — reconstruction of a publication whose recorded evidence
        is missing fails typed (never fabricates an acceptance)."""
        journal = AcceptedOutputJournal("trace-1")
        payload = publication_record(
            execution_id="trace-1",
            stage_id="sX",
            name="ghost",
            source_order=0,
            value_type="string",
            value_digest=canonical_digest("hello"),
            provenance_reference="stage:sX:define:ghost:0",
        )
        with pytest.raises(ValueError):
            journal.reconstruct_publication(
                PublicationRecord(
                    execution_id="trace-1",
                    stage_id="sX",
                    name="ghost",
                    source_order=0,
                    record_digest=output_digest(dict(payload)),
                    payload=payload,
                )
            )

    def test_dark16_no_provider_reinvocation_during_replay(self):
        """DARK16 — recorded replay performs the SAME recorded tool selection
        and nothing more: identical invocation counts, identical publication
        evidence, and journal-backed reconstruction performs ZERO invoker
        interaction."""
        payload = _publish_payload(_str("hello"))
        first, first_invoker, first_state, first_executor = self._run(payload)
        second, second_invoker, second_state, _ = self._run(payload)
        self.assertEqual(first.status, "success")
        self.assertEqual(second.status, "success")
        self.assertEqual(len(first_invoker.requests), 1)
        self.assertEqual(len(second_invoker.requests), 1)
        self.assertEqual(_namespace(first_state), _namespace(second_state))
        journal = journal_for_execution("trace-1", first_executor)
        (record,) = journal.publication_records()
        before = len(second_invoker.requests)
        reconstructed = journal.reconstruct_publication(record)
        self.assertEqual(reconstructed["value_digest"], canonical_digest("hello"))
        self.assertEqual(len(second_invoker.requests), before)

    def test_dark17_no_registry_rediscovery_during_replay(self):
        """DARK17 — replay machinery engages NO provider/Registry/CSP
        rediscovery: the persona-executor/provider-adapter machinery is never
        touched during the recorded replay and journal reconstruction (any
        engagement raises through the recording stub)."""

        class _NoRediscoveryPersonaExecutor:
            def __getattr__(self, name):
                raise AssertionError(
                    f"provider/registry machinery attribute {name!r} engaged "
                    "during replay — registry rediscovery is prohibited"
                )

        payload = _publish_payload(_str("hello"))
        invoker = RecordingToolInvoker()
        executor = DefaultStageExecutor(
            invoker,
            RecordingMemoryAdapter(),
            RecordingPredicateEvaluator(),
            persona_executor=_NoRediscoveryPersonaExecutor(),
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
        result = executor.execute(self._context_for(), plan, state, "s1")
        self.assertEqual(result.status, "success")
        journal = journal_for_execution("trace-1", executor)
        (record,) = journal.publication_records()
        reconstructed = journal.reconstruct_publication(record)
        self.assertEqual(reconstructed["value_digest"], canonical_digest("hello"))
        # Replay of the consuming stage over the recorded namespace state
        # also engages no provider machinery.
        results, _, _, _ = self._run_stages(
            {"s2": _consume_payload()},
            ["s2"],
            accumulated={
                DEFINITIONS_PUBLICATIONS_KEY: {
                    "answer": {
                        "value": "hello",
                        "type": "string",
                        "stage_id": "s1",
                        "source_order": 0,
                        "execution_id": "trace-1",
                        "provenance": "stage:s1:define:answer:0",
                        "digest": canonical_digest("hello"),
                    }
                }
            },
        )
        self.assertEqual(results[0].status, "success")

    def test_dark18_unsupported_mutable_assignment_syntax(self):
        """DARK18 — unsupported mutable-assignment syntax remains fail-closed
        at the grammar: a bare ``name = value`` statement is a parse error
        (define is the ONLY wider-scope publication form)."""
        with pytest.raises(ChordParseError):
            _parse(_scena('answer = "x"'))


def _requested_tools_zero(invoker) -> bool:
    return len(invoker.requests) == 0


# ---------------------------------------------------------------------------
# INT01..INT15 — integration acceptance (commission §12; INT16 below)
# ---------------------------------------------------------------------------


class TestM2Integration(M2Harness):
    def test_int01_chord_source_parses(self):
        """INT01 — the authored define scena parses through the regenerated
        grammar."""
        ast = parse_chord_text(_publish_source(), filename="int01.chord")
        self.assertIsNotNone(ast)

    def test_int02_ast_preserves_publication_declaration(self):
        """INT02 — the parsed AST carries the define declaration with the
        additive ``kind`` carriage and the typed value operand; the let
        default keeps existing shapes byte-identical."""
        decls = _ast_stage_decls(_publish_source())
        self.assertEqual(len(decls), 1)
        self.assertEqual(decls[0]["kind"], "define")
        self.assertEqual(decls[0]["name"], "answer")
        self.assertEqual(
            decls[0]["value"],
            {
                "type": "reference",
                "path": ["stages", "Generate", "output", "response"],
                "segment_kinds": ["field", "field", "field", "field"],
            },
        )
        # A let in the same grammar keeps the exact accepted shape (no kind
        # key at AST level beyond the default carriage).
        let_decls = _ast_stage_decls(full_source(
            """  stage T : tool {
    let v = stages.Generate.output.response
    goto End
  }
"""
        ))
        self.assertEqual(
            let_decls[0],
            {
                "type": "binding_decl",
                "name": "v",
                "value": {
                    "type": "reference",
                    "path": ["stages", "Generate", "output", "response"],
                    "segment_kinds": ["field", "field", "field", "field"],
                },
                "source_order": 0,
            },
        )

    def test_int03_file_ir_preserves_publication_declaration(self):
        """INT03 — the FileIR binding declaration carries the additive
        ``kind`` ('define') with the validated typed operand unchanged."""
        file_ir = IRBuilder().build_file_ir(_parse(_publish_source()))
        scena = next(iter(file_ir.scenas.values()))
        stage = next(stage for stage in scena.stages.values() if stage.binding_decls)
        (decl,) = stage.binding_decls
        self.assertEqual(decl.kind, "define")
        self.assertEqual(decl.name, "answer")
        self.assertEqual(
            decl.value,
            {
                "type": "reference",
                "path": ["stages", "Generate", "output", "response"],
                "segment_kinds": ["field", "field", "field", "field"],
            },
        )

    def test_int04_effective_ir_preserves_publication_declaration(self):
        """INT04 — EffectiveIR construction deep-copies the define
        declaration; the kind carriage survives into the effective stage."""
        _, effective = _effective_ir(_publish_source())
        stage = next(iter(effective.stages.values()))
        decls = stage["binding_decls"] if isinstance(stage, dict) else stage.binding_decls
        self.assertEqual([(d.name, d.kind) for d in decls], [("answer", "define")])

    def test_int05_canonical_scena_materialisation_succeeds(self):
        """INT05 — the canonical Scena materialisation of the authored define
        source succeeds; the canonical stage config carries the kind and the
        typed operand."""
        from chord.bootstrap.chord_to_scena import chord_to_scena

        canonical = chord_to_scena(_publish_source(), filename="int05.chord")
        stage = canonical.stages[0]
        decls = stage.config["binding_decls"]
        self.assertEqual(len(decls), 1)
        self.assertEqual(decls[0]["kind"], "define")
        self.assertEqual(decls[0]["name"], "answer")
        self.assertEqual(
            decls[0]["value"],
            {
                "type": "reference",
                "path": ("stages", "Generate", "output", "response"),
                "segment_kinds": ("field", "field", "field", "field"),
            },
        )

    def test_int06_runtime_evaluates_typed_expression(self):
        """INT06 — the runtime evaluates the define operand through the
        accepted typed evaluator exactly once per publication: one
        ``definition_published`` event, typed value, canonical digest."""
        payload = _publish_payload(_ref(["stages", "src", "output"]))
        result, _, state, _ = self._run(payload, accumulated=_src_outputs({"response": "hi"}))
        self.assertEqual(result.status, "success")
        events = _pub_events(result)
        self.assertEqual(len(events), 1)
        entry = _namespace(state)["answer"]
        self.assertEqual(entry["value"], {"response": "hi"})
        self.assertEqual(entry["digest"], canonical_digest({"response": "hi"}))
        self.assertEqual(events[0]["metadata"]["value_digest"], entry["digest"])

    def test_int07_publication_commits_atomically(self):
        """INT07 — atomic publication: a successful commit hands out a fully
        assembled namespace entry; a failed evaluation commits NOTHING for
        the failing publication (no partial value)."""
        payload = _publish_payload(_str("hello"))
        result, _, state, _ = self._run(payload)
        self.assertEqual(result.status, "success")
        self.assertEqual(set(_namespace(state)["answer"].keys()), _ENTRY_KEYS)
        failing = _publish_payload(_ref(["stages", "src", "missing"]))
        failing_result, _, failing_state, _ = self._run(
            failing, accumulated=_src_outputs({"response": "hi"})
        )
        self.assertEqual(failing_result.status, "error")
        self.assertEqual(_namespace(failing_state), {})

    def test_int08_downstream_ws3_binding_resolves_publication(self):
        """INT08 — downstream consumption rides the EXISTING WS-3 resolver:
        the ``definitions`` root resolves with governance outcome ``allowed``
        and the same single-resolver provenance metadata."""
        results, invoker, _, _ = self._run_stages(
            {
                "s1": _publish_payload(_str("hello")),
                "s2": _consume_payload(),
            },
            ["s1", "s2"],
        )
        self.assertEqual(results[1].status, "success")
        resolved = [
            event
            for event in results[1].events
            if event["event_kind"] == "binding_resolved"
            and event.get("metadata", {}).get("reference") == "definitions.answer"
        ]
        self.assertGreaterEqual(len(resolved), 1)
        for event in resolved:
            self.assertEqual(event["metadata"]["root"], "definitions")
            self.assertEqual(event["metadata"]["governance_outcome"], "allowed")
            self.assertEqual(event["metadata"]["origin"], "authored_marker")
        self.assertEqual(invoker.requests[-1].arguments["name"], "say hello")

    def test_int09_existing_lexical_let_unchanged(self):
        """INT09 — the accepted D2-L3 let contract is byte-identical in a
        mixed stage: lexical provenance events, lexical duplicate rejection
        and NO publication side effects for lets."""
        payload = _stage_payload(
            [],
            ["tool-a"],
            [_inv("tool-a")],
            [
                _decl("x", _str("a")),
                _define("answer", _ref(["x"]), source_order=1),
            ],
        )
        result, _, state, _ = self._run(payload)
        self.assertEqual(result.status, "success")
        lexical = [e for e in _lexical_events(result) if e["metadata"].get("binding") == "x"]
        self.assertEqual(len(lexical), 1)
        self.assertEqual(lexical[0]["metadata"]["provenance"], "lexical_binding")
        self.assertEqual(lexical[0]["metadata"]["value"], "a")
        self.assertEqual(lexical[0]["metadata"]["type"], "string")
        self.assertNotIn("x", _namespace(state))
        dup = _stage_payload(
            [],
            ["tool-a"],
            [_inv("tool-a")],
            [_decl("x", _num(1)), _decl("x", _num(2))],
        )
        dup_result, _, _, _ = self._run(dup)
        self.assertEqual(dup_result.status, "error")
        self.assertEqual([e["code"] for e in dup_result.errors], ["binding.duplicate"])

    def test_int10_le_m1_computed_indexing_remains_compatible(self):
        """INT10 — LE-M1 computed indexing remains compatible alongside
        define: a literal-index let, a computed-index let and a computed-
        index define all resolve through the same single resolver."""
        payload = _stage_payload(
            [],
            ["tool-a"],
            [_inv("tool-a")],
            [
                _decl("i", _int_lit(1)),
                _decl("lit", _iref(["stages", "src", "items", "0"]), source_order=1),
                _decl("comp", _computed_index_ref(["stages", "src", "items"]), source_order=2),
                _define("first", _computed_index_ref(["stages", "src", "items"]), source_order=3),
            ],
        )
        result, _, state, _ = self._run(payload, accumulated=_ITEMS)
        self.assertEqual(result.status, "success")
        lexical = {e["metadata"]["binding"]: e["metadata"]["value"] for e in _lexical_events(result)}
        self.assertEqual(lexical["lit"], "alpha")
        self.assertEqual(lexical["comp"], "beta")
        self.assertEqual(_namespace(state)["first"]["value"], "beta")

    def test_int11_governance_admission_preserved(self):
        """INT11 — governance admission is preserved end to end: publication
        evaluation admits through the existing reference-governance locus and
        downstream consumption records the allowed outcome."""
        results, _, _, _ = self._run_stages(
            {"s1": _publish_payload(_str("hello")), "s2": _consume_payload()},
            ["s1", "s2"],
        )
        self.assertEqual(results[0].status, "success")
        self.assertEqual(results[1].status, "success")
        refused = [
            event
            for event in results[0].events + results[1].events
            if event["event_kind"] == "binding_refused"
        ]
        self.assertEqual(refused, [])

    def test_int12_canonical_error_taxonomy_preserved(self):
        """INT12 — define failures carry the canonical error taxonomy: code,
        message, origin and metadata (stage identity, binding, source order)
        — the same canonical shape as every runtime failure."""
        payload = _stage_payload(
            [],
            ["tool-a"],
            [_inv("tool-a")],
            [
                _define("answer", _str("a"), source_order=0),
                _define("answer", _str("b"), source_order=1),
            ],
        )
        result, _, _, _ = self._run(payload)
        self.assertEqual(result.status, "error")
        (error,) = result.errors
        self.assertEqual(
            set(error.keys()), {"severity", "code", "message", "origin", "metadata"}
        )
        self.assertEqual(error["severity"], "error")
        self.assertEqual(error["code"], "definition.duplicate_publication")
        self.assertEqual(error["origin"], "stage_executor")
        self.assertEqual(error["metadata"]["stage_id"], "s1")
        self.assertEqual(error["metadata"]["binding"], "answer")

    def test_int13_journal_integrity_verified(self):
        """INT13 — the publication journal record verifies: record digest
        matches the payload, integrity recomputation holds and the record
        schema is the additive ``wsle-publication:1.0`` contract."""
        payload = _publish_payload(_str("hello"))
        result, _, _, executor = self._run(payload)
        self.assertEqual(result.status, "success")
        journal = journal_for_execution("trace-1", executor)
        (record,) = journal.publication_records()
        self.assertEqual(record.payload["schema_version"], WSLE_PUBLICATION_SCHEMA_VERSION)
        self.assertEqual(record.record_digest, output_digest(dict(record.payload)))
        self.assertTrue(journal.verify_publication_integrity(record))

    def test_int14_recorded_replay_reconstructs_publication(self):
        """INT14 — recorded replay reconstructs the published value from the
        journalled evidence: schema, identity, typed value identity and
        provenance are recoverable with ZERO reinvocation (pure in-memory
        journal operation)."""
        payload = _publish_payload(_str("hello"))
        result, invoker, _, executor = self._run(payload)
        self.assertEqual(result.status, "success")
        journal = journal_for_execution("trace-1", executor)
        (record,) = journal.publication_records()
        reconstructed = journal.reconstruct_publication(record)
        self.assertEqual(reconstructed["schema_version"], WSLE_PUBLICATION_SCHEMA_VERSION)
        self.assertEqual(reconstructed["event_kind"], "definition_published")
        self.assertEqual(reconstructed["disposition"], "published")
        self.assertEqual(reconstructed["value_type"], "string")
        self.assertEqual(reconstructed["value_digest"], canonical_digest("hello"))
        self.assertEqual(reconstructed["provenance_reference"], "stage:s1:define:answer:0")
        before = len(invoker.requests)
        journal.reconstruct_publication(record)
        self.assertEqual(len(invoker.requests), before)

    def test_int15_zero_reinvocation_and_rediscovery(self):
        """INT15 — recorded replay over the recorded namespace state performs
        the recorded selection only: identical invocation counts, zero memory
        interaction (the adapter raises on ANY access) and zero provider/
        registry machinery engagement."""

        class _NoRediscoveryPersonaExecutor:
            def __getattr__(self, name):
                raise AssertionError(
                    f"provider/registry machinery attribute {name!r} engaged "
                    "during replay — rediscovery is prohibited"
                )

        publish_payload = _publish_payload(_str("hello"))
        first, first_invoker, first_state, _ = self._run(publish_payload)
        second, second_invoker, second_state, _ = self._run(publish_payload)
        self.assertEqual(first.status, "success")
        self.assertEqual(second.status, "success")
        self.assertEqual(len(first_invoker.requests), len(second_invoker.requests))
        self.assertEqual(_namespace(first_state), _namespace(second_state))
        invoker = RecordingToolInvoker()
        executor = DefaultStageExecutor(
            invoker,
            RecordingMemoryAdapter(),
            RecordingPredicateEvaluator(),
            persona_executor=_NoRediscoveryPersonaExecutor(),
        )
        stage = ExecutableStage(stage_id="s2", stage_kind="tool", payload=_consume_payload())
        plan = ExecutablePlan(
            entry_stage_id="s2",
            stages_by_id={"s2": stage},
            transition_graph={"s2": ()},
            stage_policies={},
            tool_policies={},
        )
        replay_state = RuntimeState(current_stage_id="s2")
        replay_state.accumulated_outputs.update(
            {DEFINITIONS_PUBLICATIONS_KEY: _namespace(first_state)}
        )
        replay_result = executor.execute(self._context_for(), plan, replay_state, "s2")
        self.assertEqual(replay_result.status, "success")
        self.assertEqual(invoker.requests[-1].arguments["name"], "say hello")


# ---------------------------------------------------------------------------
# PUB01..PUB12 — publication-specific acceptance (commission §13)
# ---------------------------------------------------------------------------


class TestM2PublicationGates(M2Harness):
    def test_pub01_execution_scoped_namespace_established(self):
        """PUB01 — the execution-scoped publication namespace is established
        under the reserved runtime key; the namespace root itself is never
        author-addressable through references."""
        payload = _publish_payload(_str("hello"))
        result, _, state, _ = self._run(payload)
        self.assertEqual(result.status, "success")
        self.assertIn(DEFINITIONS_PUBLICATIONS_KEY, state.accumulated_outputs)
        self.assertEqual(set(_namespace(state)["answer"].keys()), _ENTRY_KEYS)
        # The runtime key is reserved and never author-accessible.
        shadow = _stage_payload(
            [],
            ["tool-a"],
            [_inv("tool-a", {"name": "${definitions.__definitions__}"})],
            [],
        )
        shadow_result, _, _, _ = self._run(shadow)
        self.assertEqual(shadow_result.status, "error")
        self.assertEqual(
            [e["code"] for e in shadow_result.errors],
            ["runtime.policy.binding_reserved_key"],
        )

    def test_pub02_publication_identity_deterministic(self):
        """PUB02 — the publication identity (execution, stage, name,
        source-order, value digest, provenance) is deterministic across
        independent identical executions."""
        payload = _publish_payload(_str("hello"))
        first, _, first_state, first_executor = self._run(payload)
        second, _, second_state, second_executor = self._run(payload)
        self.assertEqual(_namespace(first_state), _namespace(second_state))
        j1 = journal_for_execution("trace-1", first_executor)
        j2 = journal_for_execution("trace-1", second_executor)
        self.assertEqual(
            j1.publication_records()[0].payload, j2.publication_records()[0].payload
        )

    def test_pub03_single_assignment_enforced(self):
        """PUB03 — single-assignment is enforced: one publication per name
        per execution; every subsequent attempt fails closed."""
        payload = _stage_payload(
            [],
            ["tool-a"],
            [_inv("tool-a")],
            [
                _define("answer", _str("first"), source_order=0),
                _define("answer", _str("second"), source_order=1),
            ],
        )
        result, _, state, _ = self._run(payload)
        self.assertEqual(result.status, "error")
        self.assertEqual([e["code"] for e in result.errors], ["definition.duplicate_publication"])
        self.assertEqual(_namespace(state)["answer"]["value"], "first")
        self.assertEqual(len(_pub_events(result)), 1)

    def test_pub04_duplicate_publication_rejected(self):
        """PUB04 — duplicate publication is rejected with the canonical code
        and the refusal carries stage and publication identity."""
        results, _, state, _ = self._run_stages(
            {
                "s1": _publish_payload(_str("first")),
                "s2": _publish_payload(_str("second")),
            },
            ["s1", "s2"],
        )
        self.assertEqual(results[1].status, "error")
        (refusal,) = _refusal(
            results[1], binding="answer", code="definition.duplicate_publication"
        )
        self.assertEqual(refusal["metadata"]["stage_id"], "s2")
        self.assertEqual(_namespace(state)["answer"]["value"], "first")

    def test_pub05_typed_values_preserved(self):
        """PUB05 — typed values survive publication unchanged across every
        accepted typed category."""
        cases = [
            ("string", _str("hello"), "hello", "string"),
            ("boolean", _bool(False), False, "boolean"),
            ("integer", _int_lit(7), 7, "number"),
            ("float", _num(2.5), 2.5, "number"),
            ("null", _null_lit(), None, "null"),
        ]
        for label, operand, expected_value, expected_type in cases:
            with self.subTest(case=label):
                result, _, state, _ = self._run(_publish_payload(operand))
                self.assertEqual(result.status, "success")
                entry = _namespace(state)["answer"]
                self.assertEqual(entry["value"], expected_value)
                self.assertEqual(entry["type"], expected_type)
        result, _, state, _ = self._run(
            _publish_payload(_ref(["stages", "src", "items"])), accumulated=_ITEMS
        )
        self.assertEqual(result.status, "success")
        entry = _namespace(state)["answer"]
        self.assertEqual(entry["value"], ("alpha", "beta", "gamma"))
        self.assertEqual(entry["type"], "tuple")

    def test_pub06_source_provenance_preserved(self):
        """PUB06 — source provenance (originating stage, source-order
        position, provenance reference) is preserved on the namespace entry,
        the trace event and the journalled record."""
        payload = _stage_payload(
            [],
            ["tool-a"],
            [_inv("tool-a")],
            [
                _decl("base", _str("hello"), source_order=0),
                _define("answer", _ref(["base"]), source_order=1),
            ],
        )
        result, _, state, executor = self._run(payload)
        self.assertEqual(result.status, "success")
        entry = _namespace(state)["answer"]
        self.assertEqual(entry["stage_id"], "s1")
        self.assertEqual(entry["source_order"], 1)
        self.assertEqual(entry["provenance"], "stage:s1:define:answer:1")
        event = _pub_events(result)[0]
        self.assertEqual(event["metadata"]["provenance"], "stage:s1:define:answer:1")
        journal = journal_for_execution("trace-1", executor)
        (record,) = journal.publication_records()
        self.assertEqual(record.stage_id, "s1")
        self.assertEqual(record.source_order, 1)
        self.assertEqual(record.payload["provenance_reference"], "stage:s1:define:answer:1")

    def test_pub07_no_partial_publication(self):
        """PUB07 — a failed evaluation never leaves a partially published
        value (atomicity at the publication boundary)."""
        payload = _publish_payload(_ref(["stages", "src", "missing"]))
        result, _, state, _ = self._run(payload, accumulated=_src_outputs({"response": "hi"}))
        self.assertEqual(result.status, "error")
        self.assertEqual(_namespace(state), {})
        self.assertEqual(_pub_events(result), [])

    def test_pub08_no_cross_execution_leakage(self):
        """PUB08 — publications never leak across executions: a fresh
        execution identity resolves nothing from a prior execution."""
        first, _, _, _ = self._run(_publish_payload(_str("hello")))
        self.assertEqual(first.status, "success")
        second, _, second_state, _ = self._run(_consume_payload(), trace_id="trace-2")
        self.assertEqual(second.status, "error")
        self.assertEqual(
            [e["code"] for e in second.errors], ["binding.reference.unresolved_path"]
        )
        self.assertEqual(_namespace(second_state), {})

    def test_pub09_no_mutable_global_state(self):
        """PUB09 — publication creates NO mutable global state: the memory
        adapter is never touched (it raises on ANY access), the namespace is
        execution-state-local (fresh states do not share the mapping) and
        no module-level registry exists."""
        result, _, state, _ = self._run(
            _publish_payload(_str("hello"), invocation_arg="say ${definitions.answer}")
        )
        self.assertEqual(result.status, "success")
        fresh_state = RuntimeState(current_stage_id="s1")
        self.assertNotIn(DEFINITIONS_PUBLICATIONS_KEY, fresh_state.accumulated_outputs)
        second, _, second_state, _ = self._run(_publish_payload(_str("hello")))
        self.assertEqual(second.status, "success")
        self.assertIsNot(_namespace(state), _namespace(second_state))

    def test_pub10_parallel_conflicts_fail_closed(self):
        """PUB10 — parallel publication conflicts fail closed before any
        execution (no nondeterministic winner selection is authorised)."""
        parallel_rows = [{"kind": "tool", "target": "tool-a", "arguments": {}, "source_order": 0}]
        payload = _stage_payload(
            [], ["tool-a"], [_inv("tool-a")], [_define("answer", _str("hello"))]
        )
        payload["parallel_invocations"] = list(parallel_rows)
        result, _, state, _ = self._run(payload)
        self.assertEqual(result.status, "error")
        self.assertEqual(
            [e["code"] for e in result.errors],
            ["definition.parallel_publication_rejected"],
        )
        self.assertEqual(_namespace(state), {})

    def test_pub11_journal_and_replay_integrity_preserved(self):
        """PUB11 — journal and replay integrity are preserved: write-time
        digest verification, integrity recomputation and journal-backed
        reconstruction all hold on the additive record contract."""
        payload = _publish_payload(_str("hello"))
        result, _, _, executor = self._run(payload)
        self.assertEqual(result.status, "success")
        journal = journal_for_execution("trace-1", executor)
        (record,) = journal.publication_records()
        self.assertEqual(record.record_digest, output_digest(dict(record.payload)))
        self.assertTrue(journal.verify_publication_integrity(record))
        reconstructed = journal.reconstruct_publication(record)
        self.assertEqual(reconstructed["value_digest"], canonical_digest("hello"))
        self.assertEqual(reconstructed["execution_id"], "trace-1")
        self.assertEqual(reconstructed["stage_id"], "s1")
        self.assertEqual(reconstructed["name"], "answer")
        self.assertEqual(reconstructed["source_order"], 0)

    def test_pub12_le_m3_compatibility_contract(self):
        """PUB12 — the publication contract is LE-M3-compatible: published
        values cannot be overwritten by later iterations/fan-out (duplicate
        fails closed), iteration-local lets stay local, publications exist
        only for committed publications and the reserved-name gate blocks
        namespace shadowing."""
        results, _, state, _ = self._run_stages(
            {
                "s1": _publish_payload(_str("hello")),
                "s2": _stage_payload(
                    [],
                    ["tool-a"],
                    [_inv("tool-a")],
                    [
                        _decl("loop_local", _str("x"), source_order=0),
                        _define("answer", _str("second"), source_order=1),
                    ],
                ),
            },
            ["s1", "s2"],
        )
        self.assertEqual(results[0].status, "success")
        self.assertEqual(results[1].status, "error")
        self.assertEqual(
            [e["code"] for e in results[1].errors], ["definition.duplicate_publication"]
        )
        namespace = _namespace(state)
        self.assertEqual(namespace["answer"]["value"], "hello")
        self.assertNotIn("loop_local", namespace)
        # Publications exist only for COMMITTED publications; the closed
        # disposition vocabulary records exactly one disposition.
        self.assertEqual(WSLE_PUBLICATION_DISPOSITIONS, ("published",))
        # The namespace root itself cannot be shadowed by a publication.
        shadow = _stage_payload(
            [], ["tool-a"], [_inv("tool-a")], [_define("__definitions__", _str("x"))]
        )
        shadow_result, _, _, _ = self._run(shadow)
        self.assertEqual(shadow_result.status, "error")
        self.assertEqual(
            [e["code"] for e in shadow_result.errors],
            ["definition.reserved_name_rejected"],
        )


# ---------------------------------------------------------------------------
# INT16 — production CLI conformance (commission §12)
# ---------------------------------------------------------------------------


class TestProductionCli(unittest.TestCase):
    """INT16 — an authored define publication and its downstream
    ``definitions.*`` consumption execute through the ordinary production
    CLI pathway (SP-A precedent: real probe wheel, isolated child process,
    Popen-boundary observer). A parser-only or test-harness-only result
    does NOT satisfy INT16."""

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

    def test_int16_production_cli_define_publication_and_consumption(self):
        """INT16 — define publishes the resolved stage output through the
        production runtime, and the downstream greet subprocess argv
        receives the PUBLISHED value via the ``definitions`` root (not an
        unresolved interpolation token)."""
        source = self._spa.fixture_source(
            """  stage Note : tool {
    tool system_name(provider_id: "probe@0.1.0")
    goto Publish
  }
  stage Publish {
    define answer = stages.stage_Note.system_name.output_text
    goto Consume
  }
  stage Consume : tool {
    tool greet(value: "say ${definitions.answer}", provider_id: "probe@0.1.0")
    goto End
  }
  stage End {}
"""
        ).replace('    example: "ws3a-sp-a"', '    example: "wsle-m2"')
        payload = self._spa._authorised_child({"source": source})
        self.assertFalse(payload["raised"], payload.get("exception"))
        self.assertEqual(payload["status"], "terminated")

        # Two subprocesses: the system_name probe, then the greet call
        # whose argv embeds the PUBLISHED value verbatim.
        starts = payload["observed_subprocess_starts"]
        self.assertEqual(len(starts), 2)
        self.assertEqual(starts[0], ["uname", "-s"])
        system_name_value = payload["outputs"]["stage_Note"]["system_name"][
            "output_text"
        ]
        self.assertEqual(starts[1], ["printf", "Hello %s", "say " + system_name_value])

        # The greet tool output embeds exactly the published value (the
        # probe tool renders "Hello <value>" from its argv).
        greet = payload["outputs"]["stage_Consume"]["greet"]
        self.assertEqual(greet.get("output_text"), f"Hello say {system_name_value}")

        # Publication consumption rode the canonical WS-3 resolution locus
        # with the definitions root.
        resolved = [
            event
            for event in payload["binding_events"]
            if event["kind"] == "binding_resolved"
        ]
        references = [event["metadata"].get("reference") for event in resolved]
        self.assertIn("stages.stage_Note.system_name.output_text", references)
        self.assertIn("definitions.answer", references)
        definitions_events = [
            event
            for event in resolved
            if event["metadata"].get("reference") == "definitions.answer"
        ]
        self.assertEqual(definitions_events[0]["metadata"]["root"], "definitions")


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
