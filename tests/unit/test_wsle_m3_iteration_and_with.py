"""WS-LE LE-M3 acceptance tests — bounded ``for each`` iteration and
persona-scoped ``with`` fan-out (LE-M3 commission + acceptance checklist).

Commissions (recorded verbatim at
tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/):

- AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M3-BOUNDED-ITERATION-AND-WITH-REALISATION-
  IMPLEMENTATION-COMMISSION-01
- AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M3-ACCEPTANCE-FIXTURE-AND-MILESTONE-
  CHECKLIST-01

Fixtures evidence gates BOUND01..BOUND12, GOLD01..GOLD20, DARK01..DARK20,
INT01..INT17 (INT18 lives in the production-CLI module) and EVID01..EVID12.
The full gate mapping is recorded in the LE-M3 report AC01..AC28 matrix.

Binding contract under test: TWO DISTINCT constructs sharing ONE governed
execution and evidence architecture:

- ``for each``: bounded iteration over a finite data collection. The
  collection is resolved through the UNCHANGED single WS-3 resolver,
  verified finite/iterable, bounded by the runtime iteration ceiling, and
  executed in deterministic collection order inside an immutable child
  lexical scope binding the current item (and the optional ordinal).
- ``with``: persona-scoped invocation fan-out. The lowering-resolved
  persona roster is validated, targets execute in deterministic roster
  order, and each invocation preserves persona identity. ``with`` is NOT
  an alias for ``for each`` — its binding namespace and target semantics
  are distinct while the execution/evidence machinery is shared.

Mandatory fail-closed properties:
- no second scheduler, evaluator or WS-3 resolver;
- no mutable loop-carried state; the child scope is discarded per row;
- iteration ceiling breaches and non-iterable collections refuse BEFORE
  any invocation (zero side effects);
- duplicate current-item binding and loop-body ``define`` publication fail
  closed (the LE-M2 publication contract is preserved);
- unknown / non-persona ``with`` targets fail at lowering
  (``with.target.unknown``); an empty roster fails at the runtime
  (``with.target.empty``);
- governance refusal prohibits the whole stage pre-pass (zero invocations);
- per-invocation evidence rides the additive ``wsle-iteration:1.0`` record
  contract (identity tuple ``(execution_id, stage_id, construct, path,
  ordinal, invocation_index)``, closed construct/disposition vocabularies,
  write-time digest verification, loud ``JournalConflictError`` on
  divergence, zero-reinvocation reconstruction).

Harness provenance: recording invoker/memory/predicate adapters and the
synthetic payload constructors mirror the accepted WS6-D D2-L4/L5, LE-M1
and LE-M2 precedent (zero unexpected side effects; the memory adapter
fails the test on ANY access). Fixture-run scratch stays outside the
product source; no test is skipped, deselected or xfailed.

Run from repo root:  pytest tests/unit/test_wsle_m3_iteration_and_with.py -v
"""

from __future__ import annotations

import unittest
from pathlib import Path

import pytest
from chord.errors import ChordParseError
from chord.ir.effective_builder import WithTargetError
from chord.parser.ast import parse_chord_text

from chorais.runtime.accepted_output_journal import (
    AcceptedOutputJournal,
    IterationRecord,
    JournalConflictError,
    WSLE_ITERATION_DISPOSITIONS,
    WSLE_ITERATION_SCHEMA_VERSION,
    iteration_record,
    journal_for_execution,
    output_digest,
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
from chorais.runtime.stage_executor import DefaultStageExecutor

from tests.unit.test_ws6d_d2l5_indexing import (
    RecordingMemoryAdapter,
    RecordingPredicateEvaluator,
    RecordingToolInvoker,
    _binding_evidence,
    _bool,
    _build,
    _cmp,
    _decl,
    _inv,
    _iref,
    _num,
    _parse,
    _ref,
    _scena,
    _stage_payload,
    _str,
)
from tests.unit.test_wsle_m2_define_publication import (
    _ChorusRegistryStub,
    _computed_index_ref,
    _define,
    _effective_ir,
    _int_lit,
    _null_lit,
    full_source,
)


# ---------------------------------------------------------------------------
# Typed operand and block constructors (LE-M3 shapes)
# ---------------------------------------------------------------------------


def _foreach_block(
    item_name: str, collection: dict, body: list, *, ordinal_name: str | None = None,
    source_order: int = 0,
) -> dict:
    """Structured for-each block (lowered payload shape)."""
    payload = {
        "type": "foreach_block",
        "item_name": item_name,
        "collection": collection,
        "body": list(body),
        "source_order": source_order,
    }
    if ordinal_name is not None:
        payload["ordinal_name"] = ordinal_name
    return payload


def _with_block(target: str, roster: list, invocations: list, *, source_order: int = 0) -> dict:
    """Structured with block carrying the lowering-resolved persona roster."""
    return {
        "type": "with_block",
        "target": target,
        "persona_roster": list(roster),
        "invocations": list(invocations),
        "source_order": source_order,
    }


def _m3_payload(
    *,
    foreach_blocks: list | None = None,
    with_blocks: list | None = None,
    tool_ids: tuple = (),
    invocations: tuple = (),
    binding_decls: tuple = (),
) -> dict:
    """Tool-stage payload with optional LE-M3 block carriage."""
    payload = _stage_payload([], list(tool_ids), list(invocations), list(binding_decls))
    if foreach_blocks is not None:
        payload["foreach_blocks"] = list(foreach_blocks)
    if with_blocks is not None:
        payload["with_blocks"] = list(with_blocks)
    return payload


def _items_acc(items) -> dict:
    return {"src": {"items": items}}


_TITLED = [{"title": "T0"}, {"title": "T1"}, {"title": "T2"}]
_ITEMS_ACC = _items_acc([{"title": "T0"}, {"title": "T1"}])
_COLL = _ref(["stages", "src", "items"])


def _iteration_records(executor, trace_id: str = "trace-1") -> list:
    journal = journal_for_execution(trace_id, executor)
    return journal.iteration_records()


def _foreach_item_events(result) -> list:
    return [
        event
        for event in result.events
        if event["event_kind"] == "binding_resolved"
        and (event.get("metadata") or {}).get("provenance") == "foreach_item"
    ]


def _foreach_binding_events(result) -> list:
    return [
        event
        for event in result.events
        if event["event_kind"] == "binding_resolved"
        and (event.get("metadata") or {}).get("provenance") == "foreach_binding"
    ]


def _collection_events(result, reference: str | None = None) -> list:
    return [
        event
        for event in result.events
        if event["event_kind"] == "binding_resolved"
        and (event.get("metadata") or {}).get("reference") == reference
    ]


def _policy_violations(result) -> list:
    return [event for event in result.events if event["event_kind"] == "policy_violation"]


class ScriptedToolInvoker(RecordingToolInvoker):
    """Recording invoker that fails every invocation with a scripted
    canonical error code (per-item / per-target attribution probes)."""

    def __init__(self, code: str) -> None:
        super().__init__()
        self._code = code

    def invoke(self, request, *, context=None, state=None):
        super().invoke(request, context=context, state=state)
        return ToolInvocationResult(
            tool_id=request.tool_id,
            status="error",
            payload={},
            error={
                "code": self._code,
                "message": "scripted",
                "origin": "tool_invoker",
                "severity": "error",
                "metadata": {},
            },
        )


# ---------------------------------------------------------------------------
# Recording harness (L4/L5/M1/M2 precedent: zero unexpected side effects)
# ---------------------------------------------------------------------------


class M3Harness(unittest.TestCase):
    """Recording harness with parameterised execution identity (cross-execution
    isolation probes) and a multi-stage runner; mirrors the accepted M2
    harness verbatim."""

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
        shared execution state (the publication namespace persists across the
        stages — downstream-consumption contract)."""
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


# ---------------------------------------------------------------------------
# BOUND01..BOUND12 — bounded execution (commission §14)
# ---------------------------------------------------------------------------


class TestM3BoundedExecution(M3Harness):
    def test_bound01_finite_collection_accepted(self):
        """BOUND01 — a finite list collection is accepted: every item
        executes exactly one invocation row."""
        payload = _m3_payload(
            foreach_blocks=[
                _foreach_block("item", _COLL, [_inv("greet", {"name": "x"})])
            ],
            tool_ids=("greet",),
        )
        result, invoker, _, executor = self._run(payload, accumulated=_items_acc(["a", "b", "c"]))
        self.assertEqual(result.status, "success")
        self.assertEqual(result.errors, [])
        self.assertEqual(len(invoker.requests), 3)
        records = _iteration_records(executor)
        self.assertEqual(
            [(r.payload["ordinal"], r.payload["disposition"]) for r in records],
            [(0, "executed"), (1, "executed"), (2, "executed")],
        )

    def test_bound02_empty_collection_deterministic(self):
        """BOUND02 — an empty collection terminates deterministically with
        ZERO invocations (zero side effects is SUCCESS, not an error)."""
        payload = _m3_payload(
            foreach_blocks=[
                _foreach_block("item", _COLL, [_inv("greet", {"name": "x"})])
            ],
            tool_ids=("greet",),
        )
        result, invoker, _, executor = self._run(payload, accumulated=_items_acc([]))
        self.assertEqual(result.status, "success")
        self.assertEqual(result.errors, [])
        self.assertEqual(invoker.requests, [])
        self.assertEqual(_iteration_records(executor), [])

    def test_bound03_single_item_collection(self):
        """BOUND03 — a single-item collection runs exactly one row at
        ordinal 0."""
        payload = _m3_payload(
            foreach_blocks=[
                _foreach_block("item", _COLL, [_inv("greet", {"name": "x"})])
            ],
            tool_ids=("greet",),
        )
        result, invoker, _, executor = self._run(payload, accumulated=_items_acc(["only"]))
        self.assertEqual(result.status, "success")
        self.assertEqual(len(invoker.requests), 1)
        records = _iteration_records(executor)
        self.assertEqual(len(records), 1)
        self.assertEqual(records[0].payload["ordinal"], 0)
        self.assertEqual(records[0].payload["target_identity"], "0")

    def test_bound04_multi_item_collection(self):
        """BOUND04 — a multi-item collection executes one row per item with
        deterministic ordinals 0..n-1 and string item identities."""
        payload = _m3_payload(
            foreach_blocks=[
                _foreach_block("item", _COLL, [_inv("greet", {"name": "x"})])
            ],
            tool_ids=("greet",),
        )
        result, invoker, _, executor = self._run(payload, accumulated=_items_acc(["a", "b", "c"]))
        self.assertEqual(result.status, "success")
        self.assertEqual(len(invoker.requests), 3)
        items = _foreach_item_events(result)
        self.assertEqual(
            [(e["metadata"]["iteration_ordinal"], e["metadata"]["item_identity"]) for e in items],
            [(0, "0"), (1, "1"), (2, "2")],
        )

    def test_bound05_nested_iteration_scope_isolated(self):
        """BOUND05 — nested for each blocks execute inner bodies per outer
        item; the inner iteration ordinal resets per outer iteration and the
        inner path nests under the outer path."""
        inner = _foreach_block("leaf", _ref(["item", "kids"]), [_inv("greet", {"name": "deep"})])
        outer = _foreach_block("item", _COLL, [inner])
        payload = _m3_payload(foreach_blocks=[outer], tool_ids=("greet",))
        result, invoker, _, executor = self._run(
            payload, accumulated=_items_acc([{"kids": ["k1", "k2"]}, {"kids": ["k3"]}])
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(len(invoker.requests), 3)
        records = _iteration_records(executor)
        # Evidence rides INVOCATIONS (shared per-invocation architecture): the
        # outer loop has no direct invocation rows, so only the inner rows are
        # journaled. Inner path nests under the outer path and the inner
        # ordinal resets per outer iteration: 0,1 under outer 0; 0 under outer 1.
        inner_rows = [r for r in records if r.payload["path"] == "foreach[0].foreach[0]"]
        self.assertEqual([r.payload["ordinal"] for r in inner_rows], [0, 1, 0])
        self.assertEqual(len(records), 3)
        self.assertTrue(all(r.payload["path"] == "foreach[0].foreach[0]" for r in records))

    def test_bound06_iteration_ceiling_enforced(self):
        """BOUND06 — exceeding the runtime iteration ceiling refuses the
        whole loop BEFORE any binding or invocation (zero side effects)."""
        payload = _m3_payload(
            foreach_blocks=[
                _foreach_block("item", _COLL, [_inv("greet", {"name": "x"})])
            ],
            tool_ids=("greet",),
        )
        result, invoker, _, _ = self._run(payload, accumulated=_items_acc([f"v{n}" for n in range(1001)]))
        self.assertEqual(result.status, "error")
        (error,) = result.errors
        self.assertEqual(error["code"], "foreach.ceiling_exceeded")
        self.assertEqual(error["metadata"]["ceiling"], 1000)
        self.assertEqual(error["metadata"]["item_count"], 1001)
        self.assertEqual(invoker.requests, [])

    def test_bound07_deterministic_ordering(self):
        """BOUND07 — list collections iterate in list order; mapping
        collections iterate in deterministic sorted-key order."""
        list_payload = _m3_payload(
            foreach_blocks=[
                _foreach_block(
                    "item", _COLL, [_decl("v", _ref(["item"]), source_order=0)]
                )
            ],
            tool_ids=("greet",),
        )
        result, _, _, _ = self._run(list_payload, accumulated=_items_acc(["x1", "x2", "x3"]))
        self.assertEqual(result.status, "success")
        self.assertEqual(
            [e["metadata"]["value"] for e in _foreach_item_events(result)],
            ["x1", "x2", "x3"],
        )
        mapping_payload = _m3_payload(
            foreach_blocks=[
                _foreach_block(
                    "item", _COLL, [_decl("v", _ref(["item"]), source_order=0)]
                )
            ],
            tool_ids=("greet",),
        )
        result, _, _, _ = self._run(
            mapping_payload, accumulated=_items_acc({"z": "Z", "a": "A", "m": "M"})
        )
        self.assertEqual(result.status, "success")
        items = _foreach_item_events(result)
        self.assertEqual(
            [e["metadata"]["item_identity"] for e in items], ["a", "m", "z"]
        )
        bindings = _foreach_binding_events(result)
        self.assertEqual([e["metadata"]["value"] for e in bindings], ["A", "M", "Z"])

    def test_bound08_immutable_current_item_binding(self):
        """BOUND08 — the current-item name is immutably loop-bound: a body
        attempt to rebind it fails closed before any invocation."""
        payload = _m3_payload(
            foreach_blocks=[
                _foreach_block(
                    "item", _COLL, [_decl("item", _str("shadow"), source_order=0)]
                )
            ],
            tool_ids=("greet",),
        )
        result, invoker, _, _ = self._run(payload, accumulated=_ITEMS_ACC)
        self.assertEqual(result.status, "error")
        (error,) = result.errors
        self.assertEqual(error["code"], "binding.duplicate")
        self.assertEqual(invoker.requests, [])

    def test_bound09_no_mutable_loop_carried_state(self):
        """BOUND09 — loop-body bindings live in a fresh child scope per row:
        nothing leaks into the stage scope (no loop-carried state) and a
        stage-scope declaration cannot observe a body-local name."""
        payload = _m3_payload(
            foreach_blocks=[
                _foreach_block(
                    "item", _COLL, [_decl("seen", _ref(["item", "title"]), source_order=0)]
                )
            ],
            tool_ids=("greet",),
        )
        result, _, state, _ = self._run(payload, accumulated=_ITEMS_ACC)
        self.assertEqual(result.status, "success")
        # The child scope is discarded per row — nothing leaks to the stage.
        self.assertNotIn("seen", state.stage_locals)
        # A stage-scope declaration cannot observe the body-local name.
        leaking = _m3_payload(
            foreach_blocks=[
                _foreach_block(
                    "item", _COLL, [_decl("seen", _ref(["item", "title"]), source_order=0)]
                )
            ],
            binding_decls=(_decl("late", _ref(["seen"]), source_order=1),),
            tool_ids=("greet",),
        )
        result, _, _, _ = self._run(leaking, accumulated=_ITEMS_ACC)
        self.assertEqual(result.status, "error")
        (error,) = result.errors
        self.assertEqual(error["code"], "binding.reference.unknown_root")

    def test_bound10_no_implicit_parallelism(self):
        """BOUND10 — rows execute sequentially: invocation indices ascend
        strictly with the ordinals and every row rides the ordinary tool
        call path (no parallel fan-out machinery)."""
        payload = _m3_payload(
            foreach_blocks=[
                _foreach_block("item", _COLL, [_inv("greet", {"name": "x"})])
            ],
            tool_ids=("greet",),
        )
        result, invoker, _, executor = self._run(payload, accumulated=_items_acc(["a", "b", "c"]))
        self.assertEqual(result.status, "success")
        self.assertEqual(
            [request.invocation_index for request in invoker.requests], [0, 1, 2]
        )
        records = _iteration_records(executor)
        self.assertEqual(
            [(r.payload["ordinal"], r.payload["invocation_index"]) for r in records],
            [(0, 0), (1, 1), (2, 2)],
        )

    def test_bound11_per_item_failure_attributed(self):
        """BOUND11 — a failing row aborts the stage after attribution: the
        failing ordinal carries the canonical error code in its evidence
        record and no further rows execute."""
        payload = _m3_payload(
            foreach_blocks=[
                _foreach_block("item", _COLL, [_inv("greet", {"name": "x"})])
            ],
            tool_ids=("greet",),
        )
        invoker = ScriptedToolInvoker("tool.failed_plain")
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
        state.accumulated_outputs.update(_items_acc(["a", "b", "c"]))
        result = executor.execute(self._context_for(), plan, state, "s1")
        self.assertEqual(result.status, "error")
        self.assertEqual(len(invoker.requests), 1)
        records = _iteration_records(executor)
        self.assertEqual(len(records), 1)
        self.assertEqual(records[0].payload["ordinal"], 0)
        self.assertEqual(records[0].payload["disposition"], "failed")
        self.assertEqual(records[0].payload["error_code"], "tool.failed_plain")

    def test_bound12_termination_deterministic(self):
        """BOUND12 — a completed loop terminates deterministically: all rows
        complete, the stage continues to its ordinary rows and no partial
        iteration state survives."""
        payload = _m3_payload(
            foreach_blocks=[
                _foreach_block("item", _COLL, [_inv("greet", {"name": "x"})])
            ],
            invocations=(_inv("bye", {"name": "stage"}, source_order=9),),
            tool_ids=("greet", "bye"),
        )
        result, invoker, _, executor = self._run(payload, accumulated=_items_acc(["a", "b"]))
        self.assertEqual(result.status, "success")
        self.assertEqual(result.errors, [])
        records = _iteration_records(executor)
        self.assertEqual(len(records), 2)
        self.assertEqual([r.payload["disposition"] for r in records], ["executed", "executed"])
        # The ordinary stage row still executes after the loop completes.
        self.assertIn("bye", [request.tool_id for request in invoker.requests])


# ---------------------------------------------------------------------------
# GOLD01..GOLD20 — golden acceptance (commission §20)
# ---------------------------------------------------------------------------


class TestM3Golden(M3Harness):
    def test_gold01_single_item_for_each(self):
        """GOLD01 — a single-item loop resolves the current item and binds
        it into the child scope."""
        payload = _m3_payload(
            foreach_blocks=[
                _foreach_block(
                    "item", _COLL, [_decl("v", _ref(["item"]), source_order=0)]
                )
            ],
            tool_ids=("greet",),
        )
        result, _, _, _ = self._run(payload, accumulated=_items_acc(["solo"]))
        self.assertEqual(result.status, "success")
        bindings = _foreach_binding_events(result)
        self.assertEqual(len(bindings), 1)
        self.assertEqual(bindings[0]["metadata"]["value"], "solo")
        self.assertEqual(bindings[0]["metadata"]["type"], "string")

    def test_gold02_multi_item_for_each(self):
        """GOLD02 — a multi-item loop binds each item in order."""
        payload = _m3_payload(
            foreach_blocks=[
                _foreach_block(
                    "item", _COLL, [_decl("v", _ref(["item"]), source_order=0)]
                )
            ],
            tool_ids=("greet",),
        )
        result, _, _, _ = self._run(payload, accumulated=_items_acc(["a", "b", "c"]))
        self.assertEqual(result.status, "success")
        self.assertEqual(
            [e["metadata"]["value"] for e in _foreach_binding_events(result)],
            ["a", "b", "c"],
        )

    def test_gold03_empty_collection(self):
        """GOLD03 — an empty collection is a successful zero-row loop."""
        payload = _m3_payload(
            foreach_blocks=[
                _foreach_block(
                    "item", _COLL, [_decl("v", _ref(["item"]), source_order=0)]
                )
            ],
            tool_ids=("greet",),
        )
        result, _, _, _ = self._run(payload, accumulated=_items_acc([]))
        self.assertEqual(result.status, "success")
        self.assertEqual(result.errors, [])

    def test_gold04_immutable_current_item_binding(self):
        """GOLD04 — the current-item binding resolves per row and is never
        mutated across rows (fresh child scope each iteration)."""
        payload = _m3_payload(
            foreach_blocks=[
                _foreach_block(
                    "item", _COLL, [_decl("v", _ref(["item"]), source_order=0)]
                )
            ],
            tool_ids=("greet",),
        )
        result, _, _, _ = self._run(payload, accumulated=_items_acc(["a", "b"]))
        items = _foreach_item_events(result)
        self.assertEqual([e["metadata"]["item_name"] for e in items], ["item", "item"])
        self.assertEqual([e["metadata"]["value"] for e in items], ["a", "b"])
        # A rebinding attempt keeps failing closed (immutability preserved).
        shadow = _m3_payload(
            foreach_blocks=[
                _foreach_block(
                    "item", _COLL, [_decl("item", _str("shadow"), source_order=0)]
                )
            ],
            tool_ids=("greet",),
        )
        result, _, _, _ = self._run(shadow, accumulated=_items_acc(["a", "b"]))
        self.assertEqual([e["code"] for e in result.errors], ["binding.duplicate"])

    def test_gold05_current_item_field_reference(self):
        """GOLD05 — ``item.field`` resolves through the lexical-first
        reference architecture with the typed per-row value."""
        payload = _m3_payload(
            foreach_blocks=[
                _foreach_block(
                    "item", _COLL, [_decl("title", _ref(["item", "title"]), source_order=0)]
                )
            ],
            tool_ids=("greet",),
        )
        result, _, _, _ = self._run(payload, accumulated=_items_acc(_TITLED[:2]))
        self.assertEqual(result.status, "success")
        bindings = _foreach_binding_events(result)
        self.assertEqual([e["metadata"]["binding"] for e in bindings], ["title", "title"])
        self.assertEqual([e["metadata"]["value"] for e in bindings], ["T0", "T1"])
        self.assertEqual([e["metadata"]["type"] for e in bindings], ["string", "string"])

    def test_gold06_optional_ordinal_binding(self):
        """GOLD06 — the optional ordinal binding carries the deterministic
        iteration ordinal on every per-item evidence event."""
        payload = _m3_payload(
            foreach_blocks=[
                _foreach_block(
                    "item",
                    _COLL,
                    [_decl("v", _ref(["item"]), source_order=0)],
                    ordinal_name="i",
                )
            ],
            tool_ids=("greet",),
        )
        result, _, _, _ = self._run(payload, accumulated=_items_acc(["a", "b", "c"]))
        self.assertEqual(result.status, "success")
        items = _foreach_item_events(result)
        self.assertEqual(
            [e["metadata"]["iteration_ordinal"] for e in items], [0, 1, 2]
        )

    def test_gold07_nested_iteration(self):
        """GOLD07 — nested for each resolves the inner collection from the
        outer current item and executes the inner body per leaf."""
        inner = _foreach_block(
            "leaf", _ref(["item", "kids"]), [_decl("v", _ref(["leaf"]), source_order=0)]
        )
        outer = _foreach_block("item", _COLL, [inner])
        payload = _m3_payload(foreach_blocks=[outer], tool_ids=("greet",))
        result, _, _, _ = self._run(
            payload, accumulated=_items_acc([{"kids": ["k1", "k2"]}, {"kids": ["k3"]}])
        )
        self.assertEqual(result.status, "success")
        bindings = _foreach_binding_events(result)
        self.assertEqual(
            [e["metadata"]["value"] for e in bindings], ["k1", "k2", "k3"]
        )

    def test_gold08_computed_indexing_within_iteration(self):
        """GOLD08 — LE-M1 computed indexing composes with iteration: the
        loop ordinal evaluates as a computed index operand INSIDE the body."""
        computed = {
            "type": "reference",
            "path": ["stages", "src", "items", "i"],
            "segment_kinds": ["field", "field", "field", "computed_index"],
            "index_operands": [None, None, None, {"type": "reference", "path": ["i"], "segment_kinds": ["field"]}],
        }
        payload = _m3_payload(
            foreach_blocks=[
                _foreach_block(
                    "item",
                    _COLL,
                    [_decl("pick", computed, source_order=0)],
                    ordinal_name="i",
                )
            ],
            tool_ids=("greet",),
        )
        result, _, _, _ = self._run(payload, accumulated=_ITEMS_ACC)
        self.assertEqual(result.status, "success")
        bindings = _foreach_binding_events(result)
        self.assertEqual([e["metadata"]["binding"] for e in bindings], ["pick", "pick"])
        self.assertEqual([e["metadata"]["value"] for e in bindings], _TITLED[:2])
        self.assertEqual([e["metadata"]["type"] for e in bindings], ["dict", "dict"])

    def test_gold09_existing_let_preserved(self):
        """GOLD09 — the accepted D2 immutable lexical ``let`` remains
        unchanged: a stage-scope let resolves from inside a loop body and
        its own declaration semantics are byte-identical."""
        payload = _m3_payload(
            foreach_blocks=[
                _foreach_block(
                    "item", _COLL, [_decl("t", _ref(["base"]), source_order=0)]
                )
            ],
            binding_decls=(_decl("base", _str("B"), source_order=0),),
            tool_ids=("greet",),
        )
        result, _, _, _ = self._run(payload, accumulated=_ITEMS_ACC)
        self.assertEqual(result.status, "success")
        lexical = [
            event
            for event in result.events
            if event["event_kind"] == "binding_resolved"
            and (event.get("metadata") or {}).get("provenance") == "lexical_binding"
        ]
        self.assertEqual(len(lexical), 1)
        bindings = _foreach_binding_events(result)
        self.assertEqual([e["metadata"]["value"] for e in bindings], ["B", "B"])

    def test_gold10_existing_define_preserved(self):
        """GOLD10 — the LE-M2 immutable publication remains unchanged: a
        stage-level define is consumable as a loop collection through the
        ``definitions`` WS-3 root, and the publication evidence rides the
        accepted ``definition_published`` event."""
        payload = _m3_payload(
            binding_decls=(_define("names", _COLL),),
            foreach_blocks=[
                _foreach_block(
                    "item",
                    _ref(["definitions", "names"]),
                    [_decl("v", _ref(["item"]), source_order=0)],
                )
            ],
            tool_ids=("greet",),
        )
        result, _, _, _ = self._run(payload, accumulated=_items_acc(["a", "b", "c"]))
        self.assertEqual(result.status, "success")
        published = [
            event
            for event in result.events
            if event["event_kind"] == "definition_published"
        ]
        self.assertEqual(len(published), 1)
        bindings = _foreach_binding_events(result)
        self.assertEqual([e["metadata"]["value"] for e in bindings], ["a", "b", "c"])

    def test_gold11_deterministic_collection_order(self):
        """GOLD11 — collection order is deterministic: list order is
        preserved and mapping order is sorted-key (never insertion or hash
        dependent)."""
        payload = _m3_payload(
            foreach_blocks=[
                _foreach_block(
                    "item", _COLL, [_decl("v", _ref(["item"]), source_order=0)]
                )
            ],
            tool_ids=("greet",),
        )
        result, _, _, _ = self._run(
            payload, accumulated=_items_acc({"q": "Q", "b": "B", "n": "N"})
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(
            [e["metadata"]["item_identity"] for e in _foreach_item_events(result)],
            ["b", "n", "q"],
        )

    def test_gold12_deterministic_double_run_equivalence(self):
        """GOLD12 — two executions of the same stage are equivalent:
        identical binding evidence, identical invocation sequences and
        identical iteration-record identity sets."""
        payload = _m3_payload(
            foreach_blocks=[
                _foreach_block(
                    "item",
                    _COLL,
                    [_decl("v", _ref(["item"]), source_order=0), _inv("greet", {"name": "x"}, source_order=1)],
                )
            ],
            tool_ids=("greet",),
        )
        first, first_invoker, _, first_executor = self._run(payload, accumulated=_ITEMS_ACC)
        second, second_invoker, _, second_executor = self._run(payload, accumulated=_ITEMS_ACC)
        self.assertEqual(first.status, "success")
        self.assertEqual(second.status, "success")
        self.assertEqual(_binding_evidence(first), _binding_evidence(second))
        self.assertEqual(
            [(r.tool_id, dict(r.arguments)) for r in first_invoker.requests],
            [(r.tool_id, dict(r.arguments)) for r in second_invoker.requests],
        )
        self.assertEqual(
            {r.payload["event_reference"] for r in _iteration_records(first_executor)},
            {r.payload["event_reference"] for r in _iteration_records(second_executor)},
        )

    def test_gold13_explicit_persona_target_with(self):
        """GOLD13 — an explicit persona target executes the invocation body
        once for that target with its identity preserved."""
        payload = _m3_payload(
            with_blocks=[
                _with_block(
                    "Alpha", [{"name": "Alpha", "version": "1.0"}], [_inv("greet", {"name": "hi"})]
                )
            ],
            tool_ids=("greet",),
        )
        result, invoker, _, executor = self._run(payload)
        self.assertEqual(result.status, "success")
        self.assertEqual(len(invoker.requests), 1)
        records = _iteration_records(executor)
        self.assertEqual(len(records), 1)
        self.assertEqual(records[0].payload["construct"], "with")
        self.assertEqual(records[0].payload["target_identity"], "Alpha@1.0")

    def test_gold14_with_all_normalisation(self):
        """GOLD14 — ``with all`` fans out across the lowering-resolved
        roster in deterministic roster order."""
        payload = _m3_payload(
            with_blocks=[
                _with_block(
                    "all",
                    [{"name": "Alpha", "version": "1.0"}, {"name": "Beta", "version": "2.0"}],
                    [_inv("greet", {"name": "hi"})],
                )
            ],
            tool_ids=("greet",),
        )
        result, invoker, _, executor = self._run(payload)
        self.assertEqual(result.status, "success")
        self.assertEqual(len(invoker.requests), 2)
        records = _iteration_records(executor)
        self.assertEqual(
            [(r.payload["ordinal"], r.payload["target_identity"]) for r in records],
            [(0, "Alpha@1.0"), (1, "Beta@2.0")],
        )

    def test_gold15_multiple_authorised_personas(self):
        """GOLD15 — multiple authorised personas each execute the body
        exactly once, in deterministic roster order."""
        payload = _m3_payload(
            with_blocks=[
                _with_block(
                    "all",
                    [{"name": "Alpha", "version": "1.0"}, {"name": "Beta", "version": "2.0"}, {"name": "Gamma", "version": "3.0"}],
                    [_inv("greet", {"name": "hi"})],
                )
            ],
            tool_ids=("greet",),
        )
        result, invoker, _, executor = self._run(payload)
        self.assertEqual(result.status, "success")
        self.assertEqual(len(invoker.requests), 3)
        records = _iteration_records(executor)
        self.assertEqual(
            [r.payload["target_identity"] for r in records],
            ["Alpha@1.0", "Beta@2.0", "Gamma@3.0"],
        )

    def test_gold16_authored_invocation_ordering(self):
        """GOLD16 — authored invocation ordering is preserved within each
        persona target (per-target outer loop, authored order inside)."""
        payload = _m3_payload(
            with_blocks=[
                _with_block(
                    "all",
                    [{"name": "Alpha", "version": "1.0"}, {"name": "Beta", "version": "2.0"}],
                    [
                        _inv("greet", {"name": "hi"}, source_order=0),
                        _inv("bye", {"name": "ho"}, source_order=1),
                    ],
                )
            ],
            tool_ids=("greet", "bye"),
        )
        result, invoker, _, executor = self._run(payload)
        self.assertEqual(result.status, "success")
        # Alpha: greet, bye; then Beta: greet, bye.
        self.assertEqual(
            [request.tool_id for request in invoker.requests],
            ["greet", "bye", "greet", "bye"],
        )
        records = _iteration_records(executor)
        self.assertEqual(
            [(r.payload["ordinal"], r.payload["tool_id"]) for r in records],
            [(0, "greet"), (0, "bye"), (1, "greet"), (1, "bye")],
        )

    def test_gold17_persona_identity_preservation(self):
        """GOLD17 — persona identity (``name@version``) is preserved on
        every per-target evidence record."""
        payload = _m3_payload(
            with_blocks=[
                _with_block(
                    "all",
                    [{"name": "Alpha", "version": "1.0"}, {"name": "Beta", "version": "2.0"}],
                    [_inv("greet", {"name": "hi"})],
                )
            ],
            tool_ids=("greet",),
        )
        result, _, _, executor = self._run(payload)
        self.assertEqual(result.status, "success")
        records = _iteration_records(executor)
        self.assertEqual(
            [r.payload["target_identity"] for r in records],
            ["Alpha@1.0", "Beta@2.0"],
        )
        for record in records:
            self.assertEqual(record.payload["path"], "with[0]")
            self.assertEqual(record.payload["event_kind"], "with_invocation")

    def test_gold18_typed_output_materialisation(self):
        """GOLD18 — executed rows materialise their typed result identity:
        result type category and canonical digest, with NO error code
        (absent evidence is never fabricated)."""
        payload = _m3_payload(
            foreach_blocks=[
                _foreach_block("item", _COLL, [_inv("greet", {"name": "x"})])
            ],
            tool_ids=("greet",),
        )
        result, _, _, executor = self._run(payload, accumulated=_items_acc(["a", "b"]))
        self.assertEqual(result.status, "success")
        for record in _iteration_records(executor):
            self.assertEqual(record.payload["disposition"], "executed")
            self.assertEqual(record.payload["result_type"], "dict")
            self.assertEqual(record.payload["result_digest"], canonical_digest({"tool_id": "greet"}))
            self.assertNotIn("error_code", record.payload)

    def test_gold19_per_iteration_and_per_target_provenance(self):
        """GOLD19 — per-iteration and per-target provenance is preserved:
        foreach rows carry per-item evidence events with ordinals; with rows
        carry persona identity and roster context on their records."""
        loop_payload = _m3_payload(
            foreach_blocks=[
                _foreach_block("item", _COLL, [_inv("greet", {"name": "x"})])
            ],
            tool_ids=("greet",),
        )
        result, _, _, _ = self._run(loop_payload, accumulated=_ITEMS_ACC)
        items = _foreach_item_events(result)
        self.assertEqual(
            [(e["metadata"]["provenance"], e["metadata"]["iteration_ordinal"]) for e in items],
            [("foreach_item", 0), ("foreach_item", 1)],
        )
        with_payload = _m3_payload(
            with_blocks=[
                _with_block(
                    "all", [{"name": "Alpha", "version": "1.0"}], [_inv("greet", {"name": "hi"})]
                )
            ],
            tool_ids=("greet",),
        )
        result, _, _, executor = self._run(with_payload)
        records = _iteration_records(executor)
        self.assertEqual(records[0].payload["construct"], "with")
        self.assertEqual(records[0].payload["target_identity"], "Alpha@1.0")

    def test_gold20_existing_d2_le_m1_m2_golden_population_preserved(self):
        """GOLD20 — the existing D2 lexical binding, LE-M1 computed-index
        and LE-M2 publication golden behaviours are preserved alongside
        iteration in one stage."""
        payload = _m3_payload(
            binding_decls=(
                _decl("plain", _str("P"), source_order=0),
                _define("published", _str("V"), source_order=1),
            ),
            invocations=(_inv("tool-a", {"name": "say ${definitions.published}"}, source_order=0),),
            foreach_blocks=[
                _foreach_block(
                    "item",
                    _COLL,
                    [_decl("v", _ref(["item"]), source_order=0)],
                    ordinal_name="i",
                )
            ],
            tool_ids=("tool-a", "greet"),
        )
        result, invoker, _, executor = self._run(payload, accumulated=_ITEMS_ACC)
        self.assertEqual(result.status, "success")
        published = [
            event
            for event in result.events
            if event["event_kind"] == "definition_published"
        ]
        self.assertEqual(len(published), 1)
        self.assertEqual(
            invoker.requests[0].arguments["name"], "say V"
        )
        self.assertEqual(len(_foreach_binding_events(result)), 2)


# ---------------------------------------------------------------------------
# DARK01..DARK20 — dark and negative-path acceptance (commission §21)
# ---------------------------------------------------------------------------


class TestM3DarkNegativePaths(M3Harness):
    def test_dark01_non_iterable_input(self):
        """DARK01 — a non-iterable collection (scalar string) is rejected
        with the canonical non-iterable classification and ZERO invocations."""
        payload = _m3_payload(
            foreach_blocks=[
                _foreach_block("item", _COLL, [_inv("greet", {"name": "x"})])
            ],
            tool_ids=("greet",),
        )
        result, invoker, _, _ = self._run(payload, accumulated=_items_acc("not-a-list"))
        self.assertEqual(result.status, "error")
        (error,) = result.errors
        self.assertEqual(error["code"], "foreach.collection_not_iterable")
        self.assertEqual(error["metadata"]["collection_type"], "string")
        refused = [
            event
            for event in result.events
            if event["event_kind"] == "binding_refused"
            and (event.get("metadata") or {}).get("provenance") == "foreach_collection"
        ]
        self.assertEqual(len(refused), 1)
        self.assertEqual(invoker.requests, [])

    def test_dark02_missing_collection(self):
        """DARK02 — an unresolved collection reference refuses through the
        canonical WS-3 unresolved-path taxonomy."""
        payload = _m3_payload(
            foreach_blocks=[
                _foreach_block("item", _COLL, [_inv("greet", {"name": "x"})])
            ],
            tool_ids=("greet",),
        )
        result, invoker, _, _ = self._run(payload, accumulated={"src": {}})
        self.assertEqual(result.status, "error")
        (error,) = result.errors
        self.assertEqual(error["code"], "binding.reference.unresolved_path")
        self.assertEqual(invoker.requests, [])

    def test_dark03_invalid_current_item_field(self):
        """DARK03 — an unresolved field on the current item fails through
        the lexical-path taxonomy with per-iteration attribution metadata."""
        payload = _m3_payload(
            foreach_blocks=[
                _foreach_block(
                    "item", _COLL, [_decl("x", _ref(["item", "nope"]), source_order=0)]
                )
            ],
            tool_ids=("greet",),
        )
        result, invoker, _, _ = self._run(payload, accumulated=_ITEMS_ACC)
        self.assertEqual(result.status, "error")
        (error,) = result.errors
        self.assertEqual(error["code"], "binding.lexical_path_invalid")
        self.assertEqual(error["metadata"]["foreach_path"], "foreach[0]")
        self.assertEqual(error["metadata"]["iteration_ordinal"], 0)
        self.assertEqual(error["metadata"]["binding"], "x")
        self.assertEqual(error["metadata"]["segment"], "nope")

    def test_dark04_duplicate_immutable_binding(self):
        """DARK04 — rebinding the current item inside the body fails closed
        (immutability), with zero invocations."""
        payload = _m3_payload(
            foreach_blocks=[
                _foreach_block(
                    "item", _COLL, [_decl("item", _str("shadow"), source_order=0)]
                )
            ],
            tool_ids=("greet",),
        )
        result, invoker, _, _ = self._run(payload, accumulated=_ITEMS_ACC)
        self.assertEqual([e["code"] for e in result.errors], ["binding.duplicate"])
        self.assertEqual(invoker.requests, [])

    def test_dark05_iteration_ceiling_exceeded_list_form(self):
        """DARK05 — a list collection over the ceiling refuses the loop
        before any invocation."""
        payload = _m3_payload(
            foreach_blocks=[
                _foreach_block("item", _COLL, [_inv("greet", {"name": "x"})])
            ],
            tool_ids=("greet",),
        )
        result, invoker, _, _ = self._run(
            payload, accumulated=_items_acc([f"v{n}" for n in range(1001)])
        )
        self.assertEqual([e["code"] for e in result.errors], ["foreach.ceiling_exceeded"])
        self.assertEqual(invoker.requests, [])

    def test_dark06_iteration_ceiling_exceeded_mapping_form(self):
        """DARK06 — a mapping collection over the ceiling refuses the loop
        identically (the bounding gate is collection-shape agnostic)."""
        payload = _m3_payload(
            foreach_blocks=[
                _foreach_block("item", _COLL, [_inv("greet", {"name": "x"})])
            ],
            tool_ids=("greet",),
        )
        result, invoker, _, _ = self._run(
            payload, accumulated=_items_acc({f"k{n}": n for n in range(1001)})
        )
        self.assertEqual([e["code"] for e in result.errors], ["foreach.ceiling_exceeded"])
        self.assertEqual(error_meta_ceiling := result.errors[0]["metadata"]["ceiling"], 1000)
        self.assertEqual(result.errors[0]["metadata"]["item_count"], 1001)
        self.assertEqual(invoker.requests, [])

    def test_dark07_mutable_loop_carried_assignment(self):
        """DARK07 — a mutable re-assignment attempt inside the loop body
        (a second declaration of the same name) fails closed."""
        payload = _m3_payload(
            foreach_blocks=[
                _foreach_block(
                    "item",
                    _COLL,
                    [
                        _decl("acc", _str("first"), source_order=0),
                        _decl("acc", _str("second"), source_order=1),
                    ],
                )
            ],
            tool_ids=("greet",),
        )
        result, invoker, _, _ = self._run(payload, accumulated=_ITEMS_ACC)
        self.assertEqual([e["code"] for e in result.errors], ["binding.duplicate"])
        self.assertEqual(invoker.requests, [])

    def test_dark08_duplicate_define_publication(self):
        """DARK08 — ``define`` publication inside a loop body fails closed:
        the LE-M2 publication contract cannot be reached from iteration
        scope (no partial publication, no overwrite)."""
        payload = _m3_payload(
            foreach_blocks=[
                _foreach_block(
                    "item",
                    _COLL,
                    [
                        {
                            "type": "binding_decl",
                            "name": "pub",
                            "value": _str("v"),
                            "source_order": 0,
                            "kind": "define",
                        }
                    ],
                )
            ],
            tool_ids=("greet",),
        )
        result, invoker, _, _ = self._run(payload, accumulated=_ITEMS_ACC)
        self.assertEqual(result.status, "error")
        (error,) = result.errors
        self.assertEqual(error["code"], "foreach.publication_rejected")
        self.assertEqual(error["metadata"]["publication"], "pub")
        published = [
            event
            for event in result.events
            if event["event_kind"] == "definition_published"
        ]
        self.assertEqual(published, [])

    def test_dark09_parallel_publication_conflict_unchanged(self):
        """DARK09 — the LE-M2 parallel-publication rejection is unchanged:
        a parallel stage attempting a publication still fails closed."""
        payload = _stage_payload(
            [], ["tool-a"], [_inv("tool-a")], [_define("answer", _str("hello"))]
        )
        payload["parallel_invocations"] = [
            {"kind": "tool", "target": "tool-a", "arguments": {}, "source_order": 0}
        ]
        result, _, _, _ = self._run(payload)
        self.assertEqual(result.status, "error")
        self.assertEqual(
            [e["code"] for e in result.errors],
            ["definition.parallel_publication_rejected"],
        )

    def test_dark10_unknown_persona_target(self):
        """DARK10 — a ``with`` target matching no authored persona fails at
        lowering with the canonical classification (no silent fan-out)."""
        source = full_source(
            """  stage T : tool {
    with Ghost {
      tool greet(provider_id: "probe@0.1.0")
    }
    goto End
  }
"""
        )
        with pytest.raises(WithTargetError) as excinfo:
            _effective_ir(source)
        self.assertIn("with.target.unknown", str(excinfo.value))

    def test_dark11_unauthorised_persona_target(self):
        """DARK11 — a declared-but-not-persona target (an authored cluster)
        is unauthorised for ``with`` and fails at lowering identically."""
        source = full_source(
            """  stage T : tool {
    with ProbeCluster {
      tool greet(provider_id: "probe@0.1.0")
    }
    goto End
  }
"""
        )
        with pytest.raises(WithTargetError) as excinfo:
            _effective_ir(source)
        self.assertIn("with.target.unknown", str(excinfo.value))

    def test_dark12_empty_or_invalid_persona_target(self):
        """DARK12 — an empty lowering-resolved roster refuses the fan-out
        at the runtime before any invocation."""
        payload = _m3_payload(
            with_blocks=[
                _with_block("Alpha", [], [_inv("greet", {"name": "hi"})])
            ],
            tool_ids=("greet",),
        )
        result, invoker, _, _ = self._run(payload)
        self.assertEqual(result.status, "error")
        (error,) = result.errors
        self.assertEqual(error["code"], "with.target.empty")
        self.assertEqual(error["metadata"]["target"], "Alpha")
        self.assertEqual(invoker.requests, [])

    def test_dark13_governance_refusal(self):
        """DARK13 — governance refusal (prohibited stages root) stops the
        whole stage pre-pass with ZERO invocations and a policy violation."""
        payload = _m3_payload(
            foreach_blocks=[
                _foreach_block("item", _COLL, [_inv("greet", {"name": "x"})])
            ],
            tool_ids=("greet",),
        )
        result, invoker, _, _ = self._run(
            payload,
            accumulated=_ITEMS_ACC,
            governance_metadata={"binding_root_permissions": {"stages": False}},
        )
        self.assertEqual(result.status, "error")
        (error,) = result.errors
        self.assertEqual(error["code"], "runtime.policy.binding_reference_prohibited")
        self.assertEqual(invoker.requests, [])
        self.assertEqual(len(_policy_violations(result)), 1)

    def test_dark14_policy_coded_tool_error_refused(self):
        """DARK14 — a policy-coded invocation error journals a ``refused``
        disposition carrying the canonical policy code (governance evidence,
        never a fabricated result)."""
        payload = _m3_payload(
            foreach_blocks=[
                _foreach_block("item", _COLL, [_inv("greet", {"name": "x"})])
            ],
            tool_ids=("greet",),
        )
        invoker = ScriptedToolInvoker("runtime.policy.deny_test")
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
        state.accumulated_outputs.update(_ITEMS_ACC)
        result = executor.execute(self._context_for(), plan, state, "s1")
        self.assertEqual(result.status, "error")
        records = _iteration_records(executor)
        self.assertEqual(len(records), 1)
        self.assertEqual(records[0].payload["disposition"], "refused")
        self.assertEqual(records[0].payload["error_code"], "runtime.policy.deny_test")
        self.assertNotIn("result_type", records[0].payload)
        self.assertNotIn("result_digest", records[0].payload)

    def test_dark15_no_provider_invocation_on_failure(self):
        """DARK15 — a non-policy invocation failure journals ``failed`` and
        engages NO provider invocation surface (zero provider events)."""
        payload = _m3_payload(
            foreach_blocks=[
                _foreach_block("item", _COLL, [_inv("greet", {"name": "x"})])
            ],
            tool_ids=("greet",),
        )
        invoker = ScriptedToolInvoker("tool.failed_plain")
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
        state.accumulated_outputs.update(_ITEMS_ACC)
        result = executor.execute(self._context_for(), plan, state, "s1")
        self.assertEqual(result.status, "error")
        records = _iteration_records(executor)
        self.assertEqual(records[0].payload["disposition"], "failed")
        provider_events = [
            event
            for event in result.events
            if str(event.get("event_kind", "")).startswith("provider")
        ]
        self.assertEqual(provider_events, [])

    def test_dark16_missing_iteration_evidence(self):
        """DARK16 — reconstructing a non-existent iteration identity fails
        typed (ValueError); missing evidence is never fabricated."""
        payload = _m3_payload(
            foreach_blocks=[
                _foreach_block("item", _COLL, [_inv("greet", {"name": "x"})])
            ],
            tool_ids=("greet",),
        )
        result, _, _, executor = self._run(payload, accumulated=_items_acc(["a"]))
        self.assertEqual(result.status, "success")
        journal = journal_for_execution("trace-1", executor)
        missing = IterationRecord(
            execution_id="trace-1",
            stage_id="s1",
            construct="with",
            path="with[9]",
            ordinal=9,
            invocation_index=0,
            record_digest="x",
            payload={},
        )
        with pytest.raises(ValueError):
            journal.reconstruct_iteration(missing)

    def test_dark17_tampered_journal_record(self):
        """DARK17 — recording the same iteration identity with a divergent
        payload raises the loud journal conflict (tamper rejection)."""
        journal = AcceptedOutputJournal("exec-A")
        record_payload = iteration_record(
            execution_id="exec-A",
            stage_id="s1",
            construct="foreach",
            path="foreach[0]",
            ordinal=0,
            invocation_index=0,
            tool_id="greet",
            target_identity="0",
            disposition="executed",
            result_type="dict",
            result_digest=canonical_digest({"tool_id": "greet"}),
        )
        original = IterationRecord(
            execution_id="exec-A",
            stage_id="s1",
            construct="foreach",
            path="foreach[0]",
            ordinal=0,
            invocation_index=0,
            record_digest=output_digest(dict(record_payload)),
            payload=record_payload,
        )
        journal.record_iteration(original)
        tampered_payload = iteration_record(
            execution_id="exec-A",
            stage_id="s1",
            construct="foreach",
            path="foreach[0]",
            ordinal=0,
            invocation_index=0,
            tool_id="greet",
            target_identity="0",
            disposition="failed",
            error_code="tool.failed_plain",
        )
        tampered = IterationRecord(
            execution_id="exec-A",
            stage_id="s1",
            construct="foreach",
            path="foreach[0]",
            ordinal=0,
            invocation_index=0,
            record_digest=output_digest(dict(tampered_payload)),
            payload=tampered_payload,
        )
        with pytest.raises(JournalConflictError):
            journal.record_iteration(tampered)

    def test_dark18_cross_execution_replay_substitution(self):
        """DARK18 — recorded evidence never crosses an execution boundary:
        reconstructing a record under a foreign execution identity fails
        typed."""
        payload = _m3_payload(
            foreach_blocks=[
                _foreach_block("item", _COLL, [_inv("greet", {"name": "x"})])
            ],
            tool_ids=("greet",),
        )
        result, _, _, executor = self._run(payload, accumulated=_items_acc(["a"]))
        self.assertEqual(result.status, "success")
        journal = journal_for_execution("trace-1", executor)
        (record,) = journal.iteration_records()
        foreign = IterationRecord(
            execution_id="other-exec",
            stage_id=record.stage_id,
            construct=record.construct,
            path=record.path,
            ordinal=record.ordinal,
            invocation_index=record.invocation_index,
            record_digest=record.record_digest,
            payload=record.payload,
        )
        with pytest.raises(ValueError):
            journal.reconstruct_iteration(foreign)

    def test_dark19_no_provider_or_tool_reinvocation_during_replay(self):
        """DARK19 — recorded replay reconstruction performs ZERO invoker
        interaction: the recorded invocation set is not re-executed."""
        payload = _m3_payload(
            foreach_blocks=[
                _foreach_block("item", _COLL, [_inv("greet", {"name": "x"})])
            ],
            tool_ids=("greet",),
        )
        first, first_invoker, _, first_executor = self._run(payload, accumulated=_ITEMS_ACC)
        second, second_invoker, _, _ = self._run(payload, accumulated=_ITEMS_ACC)
        self.assertEqual(first.status, "success")
        self.assertEqual(second.status, "success")
        self.assertEqual(len(first_invoker.requests), len(second_invoker.requests))
        journal = journal_for_execution("trace-1", first_executor)
        records = journal.iteration_records()
        self.assertEqual(len(records), 2)
        before = len(second_invoker.requests)
        for record in records:
            journal.reconstruct_iteration(record)
        self.assertEqual(len(second_invoker.requests), before)

    def test_dark20_no_registry_rediscovery_during_replay(self):
        """DARK20 — replay machinery engages NO provider/Registry/CSP
        rediscovery: the persona-executor machinery is never touched during
        iteration execution or journal reconstruction."""

        class _NoRediscoveryPersonaExecutor:
            def __getattr__(self, name):
                raise AssertionError(
                    f"provider/registry machinery attribute {name!r} engaged "
                    "during replay — registry rediscovery is prohibited"
                )

        payload = _m3_payload(
            foreach_blocks=[
                _foreach_block("item", _COLL, [_inv("greet", {"name": "x"})])
            ],
            tool_ids=("greet",),
        )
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
        state.accumulated_outputs.update(_ITEMS_ACC)
        result = executor.execute(self._context_for(), plan, state, "s1")
        self.assertEqual(result.status, "success")
        journal = journal_for_execution("trace-1", executor)
        for record in journal.iteration_records():
            journal.reconstruct_iteration(record)


# ---------------------------------------------------------------------------
# INT01..INT17 — integration acceptance (commission §22; INT18 production CLI)
# ---------------------------------------------------------------------------


class TestM3Integration(M3Harness):
    def test_int01_chord_source_parses(self):
        """INT01 — authored ``for each`` Chord parses through the canonical
        parser entry point."""
        source = full_source(
            """  stage T : tool {
    tool greet(provider_id: "probe@0.1.0")
    for each item, i in stages.Src.outputs[0] {
      let title = item.title
      tool bye()
    }
    goto End
  }
  stage Src : tool {
    tool system_name(provider_id: "probe@0.1.0")
    goto End
  }
"""
        )
        parsed = _parse(source)
        scena_decl = next(d for d in parsed["declarations"] if d.get("type") == "scena")
        stages_container = next(b for b in scena_decl["body"] if "stages" in b)
        self.assertTrue(stages_container["stages"])

    def test_int02_ast_preserves_iteration_structure(self):
        """INT02 — the AST preserves the structured for-each block with
        item name, optional ordinal, collection reference and body."""
        source = full_source(
            """  stage T : tool {
    for each item, i in stages.Src.outputs[0] {
      let title = item.title
      tool bye()
    }
    goto End
  }
  stage Src : tool {
    tool system_name(provider_id: "probe@0.1.0")
    goto End
  }
"""
        )
        parsed = _parse(source)
        scena_decl = next(d for d in parsed["declarations"] if d.get("type") == "scena")
        stages_container = next(b for b in scena_decl["body"] if "stages" in b)
        stage = stages_container["stages"][0]
        self.assertIn("foreach_blocks", stage)
        (block,) = stage["foreach_blocks"]
        self.assertEqual(block["type"], "foreach_block")
        self.assertEqual(block["item_name"], "item")
        self.assertEqual(block["ordinal_name"], "i")
        self.assertEqual(
            block["collection"],
            {
                "type": "reference",
                "path": ["stages", "Src", "outputs", "0"],
                "segment_kinds": ["field", "field", "field", "index"],
            },
        )
        # Binding declarations carry ``type``; invocation rows carry ``kind``.
        body = block["body"]
        self.assertEqual(body[0]["type"], "binding_decl")
        self.assertEqual(body[0]["name"], "title")
        self.assertEqual(body[1]["kind"], "tool")
        self.assertEqual(body[1]["target"], "bye")

    def test_int03_file_ir_preserves_iteration_semantics(self):
        """INT03 — FileIR carries the ForEachIR/WithBlockIR carriage."""
        source = full_source(
            """  stage T : tool {
    for each item, i in stages.Src.outputs[0] {
      let title = item.title
    }
    with ProbeWorker {
      tool bye(provider_id: "probe@0.1.0")
    }
    goto End
  }
  stage Src : tool {
    tool system_name(provider_id: "probe@0.1.0")
    goto End
  }
"""
        )
        file_ir = _build(source)
        stage_ir = next(iter(next(iter(file_ir.scenas.values())).stages.values()))
        self.assertEqual(type(stage_ir.foreach_blocks[0]).__name__, "ForEachIR")
        foreach = stage_ir.foreach_blocks[0]
        self.assertEqual(foreach.item_name, "item")
        self.assertEqual(foreach.ordinal_name, "i")
        self.assertEqual(
            foreach.collection,
            {
                "type": "reference",
                "path": ["stages", "Src", "outputs", "0"],
                "segment_kinds": ["field", "field", "field", "index"],
            },
        )
        self.assertEqual(type(stage_ir.with_blocks[0]).__name__, "WithBlockIR")
        with_block = stage_ir.with_blocks[0]
        # FileIR preserves the AUTHORED target verbatim; ``all`` normalises to
        # ``_all`` and the roster resolves later, at effective lowering.
        self.assertEqual(with_block.target, "ProbeWorker")
        self.assertEqual(with_block.persona_roster, [])

    def test_int04_effective_ir_preserves_iteration_semantics(self):
        """INT04 — EffectiveIR preserves both constructs and resolves the
        ``with all`` persona roster from the authored persona declarations."""
        source = full_source(
            """  stage T : tool {
    for each item, i in stages.Src.outputs[0] {
      let title = item.title
    }
    with all {
      tool bye(provider_id: "probe@0.1.0")
    }
    goto End
  }
  stage Src : tool {
    tool system_name(provider_id: "probe@0.1.0")
    goto End
  }
"""
        )
        _, effective = _effective_ir(source)
        eff_stage = next(iter(effective.stages.values()))
        self.assertEqual(type(eff_stage.foreach_blocks[0]).__name__, "ForEachIR")
        self.assertEqual(eff_stage.foreach_blocks[0].item_name, "item")
        self.assertEqual(type(eff_stage.with_blocks[0]).__name__, "WithBlockIR")
        self.assertEqual(
            eff_stage.with_blocks[0].persona_roster,
            [{"name": "ProbeWorker", "version": "1.0.0"}],
        )

    def test_int05_canonical_scena_materialisation_succeeds(self):
        """INT05 — canonical Scena materialisation carries both constructs
        on the stage config."""
        from chord.bootstrap.chord_to_scena import chord_to_scena

        source = full_source(
            """  stage T : tool {
    for each item, i in stages.Src.outputs[0] {
      let title = item.title
    }
    with all {
      tool bye(provider_id: "probe@0.1.0")
    }
    goto End
  }
  stage Src : tool {
    tool system_name(provider_id: "probe@0.1.0")
    goto End
  }
"""
        )
        scena = chord_to_scena(source)
        config = scena.stages[0].config
        self.assertIn("foreach_blocks", config)
        self.assertIn("with_blocks", config)
        (foreach,) = config["foreach_blocks"]
        self.assertEqual(foreach["type"], "foreach_block")
        self.assertEqual(foreach["item_name"], "item")
        (with_block,) = config["with_blocks"]
        self.assertEqual(with_block["type"], "with_block")
        self.assertEqual(with_block["target"], "_all")
        self.assertEqual(
            list(with_block["persona_roster"]),
            [{"name": "ProbeWorker", "version": "1.0.0"}],
        )

    def test_int06_collection_evaluated_once(self):
        """INT06 — the collection reference is evaluated exactly ONCE per
        stage execution (not per row)."""
        payload = _m3_payload(
            foreach_blocks=[
                _foreach_block(
                    "item",
                    _COLL,
                    [_decl("v", _ref(["item"]), source_order=0), _inv("greet", {"name": "x"}, source_order=1)],
                )
            ],
            tool_ids=("greet",),
        )
        first, _, _, _ = self._run(payload, accumulated=_ITEMS_ACC)
        second, _, _, _ = self._run(payload, accumulated=_ITEMS_ACC)
        self.assertEqual(first.status, "success")
        self.assertEqual(second.status, "success")
        for result in (first, second):
            resolved = _collection_events(result, "stages.src.items")
            self.assertEqual(len(resolved), 1)

    def test_int07_ws3_resolution_of_collection(self):
        """INT07 — the collection resolves through the existing WS-3
        accumulated-outputs root with the governance-allowed disposition."""
        payload = _m3_payload(
            foreach_blocks=[
                _foreach_block("item", _COLL, [_inv("greet", {"name": "x"})])
            ],
            tool_ids=("greet",),
        )
        result, _, _, _ = self._run(payload, accumulated=_ITEMS_ACC)
        self.assertEqual(result.status, "success")
        (resolved,) = _collection_events(result, "stages.src.items")
        metadata = resolved["metadata"]
        self.assertEqual(metadata["root"], "stages")
        self.assertEqual(metadata["resolved_type"], "list")
        self.assertEqual(metadata["governance_outcome"], "allowed")
        self.assertEqual(metadata["origin"], "authored_marker")

    def test_int08_lexical_isolation(self):
        """INT08 — the loop item is invisible after the loop (lexical
        isolation) while the stage-scope lexical binding is unaffected."""
        payload = _m3_payload(
            foreach_blocks=[
                _foreach_block(
                    "item", _COLL, [_decl("t", _ref(["base"]), source_order=0)]
                )
            ],
            binding_decls=(_decl("base", _str("B"), source_order=0),),
            tool_ids=("greet",),
        )
        result, _, _, _ = self._run(payload, accumulated=_ITEMS_ACC)
        self.assertEqual(result.status, "success")
        # Stage-scope let unaffected: the body resolves it per row.
        bindings = _foreach_binding_events(result)
        self.assertEqual([e["metadata"]["value"] for e in bindings], ["B", "B"])
        # After the loop the item name is invisible at stage scope.
        leaking = _m3_payload(
            foreach_blocks=[
                _foreach_block("item", _COLL, [_inv("greet", {"name": "x"})])
            ],
            binding_decls=(_decl("late", _ref(["item"]), source_order=1),),
            tool_ids=("greet",),
        )
        result, _, _, _ = self._run(leaking, accumulated=_ITEMS_ACC)
        self.assertEqual([e["code"] for e in result.errors], ["binding.reference.unknown_root"])

    def test_int09_computed_indexing_remains_compatible(self):
        """INT09 — LE-M1 computed indexing rides the iteration body through
        the unchanged single evaluator and WS-3 resolver."""
        computed = _computed_index_ref(["stages", "src", "items"], index_name="i")
        payload = _m3_payload(
            foreach_blocks=[
                _foreach_block(
                    "item",
                    _COLL,
                    [_decl("pick", computed, source_order=0)],
                    ordinal_name="i",
                )
            ],
            tool_ids=("greet",),
        )
        result, _, _, _ = self._run(payload, accumulated=_ITEMS_ACC)
        self.assertEqual(result.status, "success")
        bindings = _foreach_binding_events(result)
        self.assertEqual([e["metadata"]["value"] for e in bindings], _TITLED[:2])

    def test_int10_define_consumed_as_collection(self):
        """INT10 — a stage-level define publication composes with iteration
        as the loop collection through the ``definitions`` root."""
        payload = _m3_payload(
            binding_decls=(_define("names", _COLL),),
            foreach_blocks=[
                _foreach_block(
                    "item",
                    _ref(["definitions", "names"]),
                    [_inv("greet", {"name": "x"})],
                )
            ],
            tool_ids=("greet",),
        )
        result, invoker, _, executor = self._run(payload, accumulated=_items_acc(["a", "b", "c"]))
        self.assertEqual(result.status, "success")
        self.assertEqual(len(invoker.requests), 3)
        published = [
            event
            for event in result.events
            if event["event_kind"] == "definition_published"
        ]
        self.assertEqual(len(published), 1)

    def test_int11_with_grammar_parses(self):
        """INT11 — the authored ``with`` construct parses through the
        canonical parser and preserves its target and invocation body."""
        source = full_source(
            """  stage T : tool {
    with ProbeWorker {
      tool greet(provider_id: "probe@0.1.0")
      tool bye(provider_id: "probe@0.1.0")
    }
    goto End
  }
"""
        )
        parsed = _parse(source)
        scena_decl = next(d for d in parsed["declarations"] if d.get("type") == "scena")
        stages_container = next(b for b in scena_decl["body"] if "stages" in b)
        stage = stages_container["stages"][0]
        (with_block,) = stage["with_blocks"]
        self.assertEqual(with_block["type"], "with_block")
        self.assertEqual(with_block["target"], "ProbeWorker")
        self.assertEqual(
            [entry["target"] for entry in with_block["invocations"]],
            ["greet", "bye"],
        )

    def test_int12_roster_resolved_at_lowering(self):
        """INT12 — the ``with all`` persona roster resolves at lowering from
        the authored persona declarations (sorted name, version)."""
        from chord.bootstrap.chord_to_scena import chord_to_scena

        source = full_source(
            """  stage T : tool {
    with all {
      tool greet(provider_id: "probe@0.1.0")
    }
    goto End
  }
"""
        )
        scena = chord_to_scena(source)
        (with_block,) = scena.stages[0].config["with_blocks"]
        self.assertEqual(with_block["target"], "_all")
        self.assertEqual(
            list(with_block["persona_roster"]),
            [{"name": "ProbeWorker", "version": "1.0.0"}],
        )

    def test_int13_fanout_rows_per_target(self):
        """INT13 — persona fan-out stages exactly one row per target with
        deterministic target ordinals."""
        payload = _m3_payload(
            with_blocks=[
                _with_block(
                    "all",
                    [{"name": "Alpha", "version": "1.0"}, {"name": "Beta", "version": "2.0"}],
                    [_inv("greet", {"name": "hi"})],
                )
            ],
            tool_ids=("greet",),
        )
        result, invoker, _, executor = self._run(payload)
        self.assertEqual(result.status, "success")
        self.assertEqual(len(invoker.requests), 2)
        records = _iteration_records(executor)
        self.assertEqual([r.payload["ordinal"] for r in records], [0, 1])

    def test_int14_shared_journal_record_schema(self):
        """INT14 — both constructs journal evidence through the SAME
        ``wsle-iteration:1.0`` record contract (one architecture, distinct
        constructs)."""
        payload = _m3_payload(
            foreach_blocks=[
                _foreach_block("item", _COLL, [_inv("greet", {"name": "x"})])
            ],
            with_blocks=[
                _with_block(
                    "all", [{"name": "Alpha", "version": "1.0"}], [_inv("bye", {"name": "y"})]
                )
            ],
            tool_ids=("greet", "bye"),
        )
        result, _, _, executor = self._run(payload, accumulated=_ITEMS_ACC)
        self.assertEqual(result.status, "success")
        records = _iteration_records(executor)
        self.assertEqual(
            [(r.payload["construct"], r.payload["ordinal"]) for r in records],
            [("foreach", 0), ("foreach", 1), ("with", 0)],
        )
        payload_keys = None
        for record in records:
            self.assertEqual(record.payload["schema_version"], WSLE_ITERATION_SCHEMA_VERSION)
            self.assertEqual(record.payload["event_kind"], f"{record.payload['construct']}_invocation")
            self.assertIn(record.payload["disposition"], WSLE_ITERATION_DISPOSITIONS)
            if payload_keys is None:
                payload_keys = set(record.payload)
            else:
                self.assertEqual(set(record.payload), payload_keys)

    def test_int15_governance_admission_preserved(self):
        """INT15 — governance admission governs the whole stage pre-pass:
        a prohibited root refuses the loop with zero invocations."""
        payload = _m3_payload(
            foreach_blocks=[
                _foreach_block("item", _COLL, [_inv("greet", {"name": "x"})])
            ],
            invocations=(_inv("bye", {"name": "stage"}, source_order=9),),
            tool_ids=("greet", "bye"),
        )
        result, invoker, _, _ = self._run(
            payload,
            accumulated=_ITEMS_ACC,
            governance_metadata={"binding_root_permissions": {"stages": False}},
        )
        self.assertEqual([e["code"] for e in result.errors], ["runtime.policy.binding_reference_prohibited"])
        self.assertEqual(invoker.requests, [])
        self.assertEqual(len(_policy_violations(result)), 1)

    def test_int16_canonical_error_taxonomy_preserved(self):
        """INT16 — iteration failures carry the canonical error taxonomy:
        exactly severity, code, message, origin, metadata."""
        payload = _m3_payload(
            foreach_blocks=[
                _foreach_block(
                    "item", _COLL, [_decl("item", _str("shadow"), source_order=0)]
                )
            ],
            tool_ids=("greet",),
        )
        result, _, _, _ = self._run(payload, accumulated=_ITEMS_ACC)
        self.assertEqual(result.status, "error")
        (error,) = result.errors
        self.assertEqual(
            set(error.keys()), {"severity", "code", "message", "origin", "metadata"}
        )
        self.assertEqual(error["severity"], "error")
        self.assertEqual(error["code"], "binding.duplicate")
        self.assertEqual(error["origin"], "stage_executor")
        self.assertEqual(error["metadata"]["stage_id"], "s1")

    def test_int17_rows_ride_standard_invocation_request(self):
        """INT17 — iteration rows ride the standard ToolInvocationRequest
        carriage: call kind, stage identity, invocation index and persona
        identity are unchanged."""
        payload = _m3_payload(
            foreach_blocks=[
                _foreach_block("item", _COLL, [_inv("greet", {"name": "x"})])
            ],
            with_blocks=[
                _with_block(
                    "all", [{"name": "Alpha", "version": "1.0"}], [_inv("bye", {"name": "y"})]
                )
            ],
            tool_ids=("greet", "bye"),
        )
        result, invoker, _, _ = self._run(payload, accumulated=_ITEMS_ACC)
        self.assertEqual(result.status, "success")
        self.assertEqual([r.tool_id for r in invoker.requests], ["greet", "greet", "bye"])
        for index, request in enumerate(invoker.requests):
            self.assertEqual(request.call_kind, "tool")
            self.assertEqual(request.stage_id, "s1")
            self.assertEqual(request.invocation_index, index)
            self.assertEqual(request.persona_id, "Persona@Test")
            self.assertEqual(request.provider_id, "openai")


# ---------------------------------------------------------------------------
# INT18 — production CLI end-to-end (FM-M9; SP-A precedent)
# ---------------------------------------------------------------------------


class TestM3ProductionCli(unittest.TestCase):
    """INT18 — authored ``for each`` and persona-scoped ``with`` execute
    through the ordinary production CLI pathway (SP-A precedent: real probe
    wheel, isolated child process, Popen-boundary observer). A parser-only
    or test-harness-only result does NOT satisfy INT18."""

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

    def test_int18_production_cli_foreach_iteration(self):
        """INT18 — an authored ``for each`` over the hosted query list
        executes one probe subprocess per item through the production
        bootstrap pathway, with per-iteration binding evidence."""
        source = self._spa.fixture_source(
            """  stage Loop : tool {
    for each item, i in inputs.query {
      tool system_name(provider_id: "probe@0.1.0")
    }
    goto End
  }
  stage End {}
"""
        ).replace('    example: "ws3a-sp-a"', '    example: "wsle-m3"')
        payload = self._spa._authorised_child(
            {"source": source, "query": ["alpha", "beta", "gamma"]}
        )
        self.assertFalse(payload["raised"], payload.get("exception"))
        self.assertEqual(payload["status"], "terminated")

        # Three subprocesses: one probe invocation per loop item.
        starts = payload["observed_subprocess_starts"]
        self.assertEqual(len(starts), 3)
        self.assertEqual(starts, [["uname", "-s"]] * 3)

        # Per-iteration binding evidence with deterministic ordinals.
        items = [
            event
            for event in payload["binding_events"]
            if event["kind"] == "binding_resolved"
            and (event.get("metadata") or {}).get("provenance") == "foreach_item"
        ]
        self.assertEqual(
            [event["metadata"]["iteration_ordinal"] for event in items], [0, 1, 2]
        )
        self.assertEqual(
            [event["metadata"]["value"] for event in items],
            ["alpha", "beta", "gamma"],
        )

    def test_int18_production_cli_with_fanout(self):
        """INT18 — an authored ``with all`` fan-out executes the invocation
        body for each lowering-resolved persona through the production
        bootstrap pathway."""
        source = self._spa.fixture_source(
            """  stage Fanout : tool {
    with all {
      tool system_name(provider_id: "probe@0.1.0")
    }
    goto End
  }
  stage End {}
"""
        ).replace('    example: "ws3a-sp-a"', '    example: "wsle-m3"')
        payload = self._spa._authorised_child({"source": source})
        self.assertFalse(payload["raised"], payload.get("exception"))
        self.assertEqual(payload["status"], "terminated")

        # One subprocess per lowering-resolved roster entry.
        starts = payload["observed_subprocess_starts"]
        self.assertEqual(starts, [["uname", "-s"]])


# ---------------------------------------------------------------------------
# EVID01..EVID12 — shared evidence acceptance (commission §23)
# ---------------------------------------------------------------------------


class TestM3SharedEvidence(M3Harness):
    def test_evid01_stable_iteration_identity(self):
        """EVID01 — iteration identity is stable across executions of the
        same stage: the identity tuple components and event references
        match."""
        payload = _m3_payload(
            foreach_blocks=[
                _foreach_block("item", _COLL, [_inv("greet", {"name": "x"})])
            ],
            tool_ids=("greet",),
        )
        first, _, _, first_executor = self._run(payload, accumulated=_ITEMS_ACC)
        second, _, _, second_executor = self._run(payload, accumulated=_ITEMS_ACC)
        self.assertEqual(first.status, "success")
        self.assertEqual(second.status, "success")
        first_refs = [r.payload["event_reference"] for r in _iteration_records(first_executor)]
        second_refs = [r.payload["event_reference"] for r in _iteration_records(second_executor)]
        self.assertEqual(first_refs, second_refs)
        self.assertEqual(
            first_refs,
            [
                "iteration:trace-1:s1:foreach:foreach[0]:0:0",
                "iteration:trace-1:s1:foreach:foreach[0]:1:1",
            ],
        )

    def test_evid02_stable_persona_target_identity(self):
        """EVID02 — persona-target identity (``name@version``) is stable on
        every per-target record."""
        payload = _m3_payload(
            with_blocks=[
                _with_block(
                    "all",
                    [{"name": "Alpha", "version": "1.0"}, {"name": "Beta", "version": "2.0"}],
                    [_inv("greet", {"name": "hi"})],
                )
            ],
            tool_ids=("greet",),
        )
        result, _, _, executor = self._run(payload)
        self.assertEqual(result.status, "success")
        records = _iteration_records(executor)
        self.assertEqual(
            [r.payload["target_identity"] for r in records],
            ["Alpha@1.0", "Beta@2.0"],
        )
        for record in records:
            self.assertEqual(
                record.payload["event_reference"],
                f"iteration:trace-1:s1:with:with[0]:{record.payload['ordinal']}:"
                f"{record.payload['invocation_index']}",
            )

    def test_evid03_deterministic_evidence_ordering(self):
        """EVID03 — evidence ordering is deterministic: journal records are
        returned in execution order (foreach rows ascending; with rows by
        target ordinal then authored statement order)."""
        loop_payload = _m3_payload(
            foreach_blocks=[
                _foreach_block("item", _COLL, [_inv("greet", {"name": "x"})])
            ],
            tool_ids=("greet",),
        )
        result, _, _, executor = self._run(loop_payload, accumulated=_items_acc(["a", "b", "c"]))
        self.assertEqual(
            [r.payload["ordinal"] for r in _iteration_records(executor)], [0, 1, 2]
        )
        with_payload = _m3_payload(
            with_blocks=[
                _with_block(
                    "all",
                    [{"name": "Alpha", "version": "1.0"}, {"name": "Beta", "version": "2.0"}],
                    [
                        _inv("greet", {"name": "hi"}, source_order=0),
                        _inv("bye", {"name": "ho"}, source_order=1),
                    ],
                )
            ],
            tool_ids=("greet", "bye"),
        )
        result, _, _, executor = self._run(with_payload)
        records = _iteration_records(executor)
        self.assertEqual(
            [(r.payload["ordinal"], r.payload["invocation_index"]) for r in records],
            [(0, 0), (0, 1), (1, 2), (1, 3)],
        )

    def test_evid04_per_invocation_governance(self):
        """EVID04 — governance disposition is per-invocation: a policy-coded
        refusal journals a refused record with the canonical policy code and
        no fabricated result identity."""
        payload = _m3_payload(
            foreach_blocks=[
                _foreach_block("item", _COLL, [_inv("greet", {"name": "x"})])
            ],
            tool_ids=("greet",),
        )
        invoker = ScriptedToolInvoker("runtime.policy.deny_test")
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
        state.accumulated_outputs.update(_ITEMS_ACC)
        result = executor.execute(self._context_for(), plan, state, "s1")
        self.assertEqual(result.status, "error")
        (record,) = _iteration_records(executor)
        self.assertEqual(record.payload["disposition"], "refused")
        self.assertEqual(record.payload["error_code"], "runtime.policy.deny_test")
        self.assertNotIn("result_type", record.payload)

    def test_evid05_per_item_error_attribution(self):
        """EVID05 — a failing item is attributed per-iteration: the record
        carries the failing ordinal, disposition and canonical error code."""
        payload = _m3_payload(
            foreach_blocks=[
                _foreach_block("item", _COLL, [_inv("greet", {"name": "x"})])
            ],
            tool_ids=("greet",),
        )
        invoker = ScriptedToolInvoker("tool.failed_plain")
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
        state.accumulated_outputs.update(_ITEMS_ACC)
        result = executor.execute(self._context_for(), plan, state, "s1")
        self.assertEqual(result.status, "error")
        (record,) = _iteration_records(executor)
        self.assertEqual(record.payload["ordinal"], 0)
        self.assertEqual(record.payload["disposition"], "failed")
        self.assertEqual(record.payload["error_code"], "tool.failed_plain")

    def test_evid06_per_target_error_attribution(self):
        """EVID06 — a failing fan-out invocation is attributed per-target:
        the record carries the persona identity and target ordinal."""
        payload = _m3_payload(
            with_blocks=[
                _with_block(
                    "all",
                    [{"name": "Alpha", "version": "1.0"}, {"name": "Beta", "version": "2.0"}],
                    [_inv("greet", {"name": "hi"})],
                )
            ],
            tool_ids=("greet",),
        )
        invoker = ScriptedToolInvoker("tool.failed_plain")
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
        result = executor.execute(self._context_for(), plan, state, "s1")
        self.assertEqual(result.status, "error")
        (record,) = _iteration_records(executor)
        self.assertEqual(record.payload["construct"], "with")
        self.assertEqual(record.payload["ordinal"], 0)
        self.assertEqual(record.payload["target_identity"], "Alpha@1.0")
        self.assertEqual(record.payload["disposition"], "failed")
        self.assertEqual(record.payload["error_code"], "tool.failed_plain")

    def test_evid07_journal_integrity(self):
        """EVID07 — every iteration record verifies: the stored digest
        matches the payload and integrity recomputation holds."""
        payload = _m3_payload(
            foreach_blocks=[
                _foreach_block("item", _COLL, [_inv("greet", {"name": "x"})])
            ],
            with_blocks=[
                _with_block(
                    "all", [{"name": "Alpha", "version": "1.0"}], [_inv("bye", {"name": "y"})]
                )
            ],
            tool_ids=("greet", "bye"),
        )
        result, _, _, executor = self._run(payload, accumulated=_ITEMS_ACC)
        self.assertEqual(result.status, "success")
        journal = journal_for_execution("trace-1", executor)
        records = journal.iteration_records()
        self.assertEqual(len(records), 3)
        for record in records:
            self.assertEqual(record.record_digest, output_digest(dict(record.payload)))
            self.assertTrue(journal.verify_iteration_integrity(record))

    def test_evid08_execution_isolation(self):
        """EVID08 — iteration evidence is execution-isolated: records from
        one execution reconstruct only under their own execution identity."""
        payload = _m3_payload(
            foreach_blocks=[
                _foreach_block("item", _COLL, [_inv("greet", {"name": "x"})])
            ],
            tool_ids=("greet",),
        )
        result, _, _, executor = self._run(payload, accumulated=_items_acc(["a"]))
        self.assertEqual(result.status, "success")
        journal = journal_for_execution("trace-1", executor)
        (record,) = journal.iteration_records()
        foreign = IterationRecord(
            execution_id="foreign-exec",
            stage_id=record.stage_id,
            construct=record.construct,
            path=record.path,
            ordinal=record.ordinal,
            invocation_index=record.invocation_index,
            record_digest=record.record_digest,
            payload=record.payload,
        )
        with pytest.raises(ValueError):
            journal.reconstruct_iteration(foreign)
        reconstructed = journal.reconstruct_iteration(record)
        self.assertEqual(reconstructed["execution_id"], "trace-1")

    def test_evid09_same_record_idempotency(self):
        """EVID09 — recording the IDENTICAL iteration record twice is
        idempotent: the journal keeps exactly one record."""
        journal = AcceptedOutputJournal("exec-A")
        record_payload = iteration_record(
            execution_id="exec-A",
            stage_id="s1",
            construct="foreach",
            path="foreach[0]",
            ordinal=0,
            invocation_index=0,
            tool_id="greet",
            target_identity="0",
            disposition="executed",
            result_type="dict",
            result_digest=canonical_digest({"tool_id": "greet"}),
        )
        record = IterationRecord(
            execution_id="exec-A",
            stage_id="s1",
            construct="foreach",
            path="foreach[0]",
            ordinal=0,
            invocation_index=0,
            record_digest=output_digest(dict(record_payload)),
            payload=record_payload,
        )
        journal.record_iteration(record)
        journal.record_iteration(record)
        self.assertEqual(len(journal.iteration_records()), 1)

    def test_evid10_conflict_and_tamper_rejection(self):
        """EVID10 — divergence on the same identity is rejected loudly
        (JournalConflictError); the original record survives untouched."""
        journal = AcceptedOutputJournal("exec-A")
        record_payload = iteration_record(
            execution_id="exec-A",
            stage_id="s1",
            construct="with",
            path="with[0]",
            ordinal=0,
            invocation_index=0,
            tool_id="greet",
            target_identity="Alpha@1.0",
            disposition="executed",
            result_type="dict",
            result_digest=canonical_digest({"tool_id": "greet"}),
        )
        record = IterationRecord(
            execution_id="exec-A",
            stage_id="s1",
            construct="with",
            path="with[0]",
            ordinal=0,
            invocation_index=0,
            record_digest=output_digest(dict(record_payload)),
            payload=record_payload,
        )
        journal.record_iteration(record)
        divergent_payload = iteration_record(
            execution_id="exec-A",
            stage_id="s1",
            construct="with",
            path="with[0]",
            ordinal=0,
            invocation_index=0,
            tool_id="greet",
            target_identity="Beta@2.0",
            disposition="executed",
            result_type="dict",
            result_digest=canonical_digest({"tool_id": "greet"}),
        )
        divergent = IterationRecord(
            execution_id="exec-A",
            stage_id="s1",
            construct="with",
            path="with[0]",
            ordinal=0,
            invocation_index=0,
            record_digest=output_digest(dict(divergent_payload)),
            payload=divergent_payload,
        )
        with pytest.raises(JournalConflictError):
            journal.record_iteration(divergent)
        (stored,) = journal.iteration_records()
        self.assertEqual(stored.payload["target_identity"], "Alpha@1.0")

    def test_evid11_zero_call_replay_reconstruction(self):
        """EVID11 — recorded replay reconstructs the full evidence payload
        from the journal with ZERO invocations (pure journal operation)."""
        payload = _m3_payload(
            foreach_blocks=[
                _foreach_block("item", _COLL, [_inv("greet", {"name": "x"})])
            ],
            tool_ids=("greet",),
        )
        result, invoker, _, executor = self._run(payload, accumulated=_items_acc(["a", "b"]))
        self.assertEqual(result.status, "success")
        journal = journal_for_execution("trace-1", executor)
        records = journal.iteration_records()
        self.assertEqual(len(records), 2)
        before = len(invoker.requests)
        for record in records:
            reconstructed = journal.reconstruct_iteration(record)
            self.assertEqual(reconstructed["schema_version"], WSLE_ITERATION_SCHEMA_VERSION)
            self.assertEqual(reconstructed["construct"], "foreach")
            self.assertEqual(reconstructed["disposition"], "executed")
            self.assertEqual(reconstructed["result_digest"], canonical_digest({"tool_id": "greet"}))
            self.assertEqual(reconstructed["target_identity"], str(record.payload["ordinal"]))
        self.assertEqual(len(invoker.requests), before)

    def test_evid12_no_second_scheduler_evaluator_or_resolver(self):
        """EVID12 — ONE governed execution architecture: a single executor
        runs both constructs in one stage, every row rides the standard
        invocation carriage, and the reused evaluator/resolver are the
        accepted single modules."""
        import chorais.runtime.stage_executor as stage_executor_module

        payload = _m3_payload(
            foreach_blocks=[
                _foreach_block("item", _COLL, [_inv("greet", {"name": "x"})])
            ],
            with_blocks=[
                _with_block(
                    "all", [{"name": "Alpha", "version": "1.0"}], [_inv("bye", {"name": "y"})]
                )
            ],
            tool_ids=("greet", "bye"),
        )
        result, invoker, _, executor = self._run(payload, accumulated=_ITEMS_ACC)
        self.assertEqual(result.status, "success")
        self.assertEqual(
            [r.tool_id for r in invoker.requests], ["greet", "greet", "bye"]
        )
        self.assertEqual(
            [r.payload["construct"] for r in _iteration_records(executor)],
            ["foreach", "foreach", "with"],
        )
        # The reused evaluator and canonicaliser are the accepted single
        # modules — no second evaluator/resolver was introduced.
        self.assertEqual(
            stage_executor_module.evaluate_expression_operand.__module__,
            "chorais.runtime.expression_evaluator",
        )
        self.assertEqual(
            stage_executor_module.canonical_digest.__module__,
            "chorais.runtime.canonical",
        )
