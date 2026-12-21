"""WS-LE LE-M5 — canonical language-feature Chord fixture corpus runner.

Executes the 44 commissioned ``.chord`` corpus fixtures under
``tests/fixtures/wsle/language_features/`` (18 golden G01..G18, 16 dark
D01..D16, 10 integration I01..I10) through the canonical production
bootstrap pathway: ``chord_to_scena`` → ``ExecutablePlanBuilder`` →
``build_runtime_steps_from_plan`` → ``DefaultRuntimeLoop`` with the
existing ``DefaultStageExecutor`` and ``DefaultTransitionRouter``.

Governing instruments (recorded verbatim under
``tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/``):

- AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M4-FINAL-ACCEPTANCE-AND-M5-PROGRESSION-DISPOSITION-01
- AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M5-FINAL-INTEGRATION-REGRESSION-AND-CLOSURE-READINESS-COMMISSION-01
- AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M5-LANGUAGE-FEATURE-CHORD-FIXTURE-CORPUS-ADDENDUM-01
- AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M5-CHORD-FIXTURE-MANIFEST-ADDENDUM-01

Corpus contract (fixture-corpus addendum §7): a dark fixture SHALL NOT be
made to pass by weakening a rejection guard, and a golden fixture SHALL
NOT pass merely because the parser accepts the source — every test below
asserts its fixture's intended behavioural contract against the recorded
LE-M1..M4 accepted semantics. Documentation mappings remain EVIDENCE-PENDING.
"""

from __future__ import annotations

import unittest
from pathlib import Path
from typing import Any, Mapping

from chord.bootstrap.chord_to_scena import chord_to_scena
from chord.errors import ChordIRError, ChordParseError
from chorais.runtime.accepted_output_journal import (
    WS7_ERROR_TERMINATION_SCHEMA_VERSION,
    journal_for_execution,
    journals_for_execution_id,
    output_digest,
)
from chorais.runtime.executable_plan import (
    ExecutablePlan,
    ExecutablePlanBuilder,
    ExecutableStage,
)
from chorais.runtime.runtime_classes import (
    CapabilityProfile,
    PersonaRuntimeContext,
    RuntimeClock,
    RuntimeGovernanceMetadata,
    RuntimeState,
    build_runtime_steps_from_plan,
    canonical_error,
)
from chorais.runtime.runtime_loop import DefaultRuntimeLoop
from chorais.runtime.stage_executor import DefaultStageExecutor
from chorais.runtime.transition_router import DefaultTransitionRouter
from tests.unit.test_ws6d_d2l5_indexing import (
    RecordingMemoryAdapter,
    RecordingPredicateEvaluator,
    RecordingToolInvoker,
)
from tests.unit.test_ws7_m3_error_propagation import (
    _error_terminations,
    _records_of_kind,
    _single,
    _zero_call_spies,
)
from tests.unit.test_wsle_m4_error_stage import (
    FailingInvoker,
    GOOD_ERROR,
    PassEvaluator,
    run_error_stage,
)

FIXTURE_DIR = Path(__file__).resolve().parents[1] / "fixtures" / "wsle" / "language_features"


def load(category: str, stem: str) -> str:
    """Load an authored ``.chord`` corpus fixture verbatim."""
    return (FIXTURE_DIR / category / f"{stem}.chord").read_text(encoding="utf-8")


def runtime_context(trace_id: str) -> PersonaRuntimeContext:
    return PersonaRuntimeContext(
        persona_id="Persona@Test",
        correlation_id="corr-1",
        governance_profile_id="gov-default",
        capability_profile=CapabilityProfile(
            tools=("greet", "system_name"), providers=("probe",), memory_scopes=()
        ),
        provider_registry_ref="providers:v1",
        randomness_seed="seed-1",
        runtime_clock=RuntimeClock(logical_time=0),
        trace_id=trace_id,
        initial_payload={},
        governance_metadata={},
        provider_bindings={},
    )


def _governance() -> RuntimeGovernanceMetadata:
    return RuntimeGovernanceMetadata(
        governanceId="gov-default",
        governance_schema_version="chorais-governance:1.0.0",
        namespace="tests.wsle.m5",
        policySet="gov-default",
    )


def _tool_registry() -> dict[str, Any]:
    return {
        "greet": {"provider_id": "probe@0.1.0"},
        "system_name": {"provider_id": "probe@0.1.0"},
    }


def run_plan(src: str, trace_id: str, seeds: Mapping[str, Any] | None = None, code: str | None = None):
    """Full plan-level run of an authored Chord document through the ordinary
    governed production pathway. ``code`` scripts the tool invoker failure
    (governance/dark/error journeys); ``seeds`` pre-populates accumulated
    stage outputs (the ``stages.Src`` reference resolves against the
    accumulated key ``stage_Src``)."""
    canonical = chord_to_scena(src)
    builder = ExecutablePlanBuilder(
        governance_resolver=lambda _: {"stage_policies": {}},
        tool_registry=_tool_registry(),
    )
    plan = builder.build(canonical, runtime_context(trace_id))
    steps = build_runtime_steps_from_plan(
        plan=plan,
        governance=_governance(),
        persona_id="Persona@Test",
        cluster_id="Cluster@Test",
    )
    invoker = FailingInvoker(code) if code else RecordingToolInvoker()
    loop = DefaultRuntimeLoop(
        stage_executor=DefaultStageExecutor(invoker, RecordingMemoryAdapter(), PassEvaluator()),
        transition_router=DefaultTransitionRouter(predicate_evaluator=PassEvaluator()),
    )
    state = RuntimeState(current_stage_id=plan.entry_stage_id)
    if seeds:
        state.accumulated_outputs.update(seeds)
    result = loop.run(
        context=runtime_context(trace_id),
        plan=plan,
        state=state,
        runtime_steps=steps,
    )
    return plan, result, invoker


def stage_level_run(
    src: str,
    stage_name: str,
    seeds: Mapping[str, Any] | None = None,
    trace_id: str = "trace-m5-stage",
):
    """Bridge an authored Chord document to the stage executor for one named
    stage, preserving the iteration/binding evidence surfaces (iteration
    records bind to the executing executor; binding events ride the
    stage-level result events)."""
    canonical = chord_to_scena(src)
    builder = ExecutablePlanBuilder(
        governance_resolver=lambda _: {"stage_policies": {}},
        tool_registry=_tool_registry(),
    )
    plan = builder.build(canonical, runtime_context(trace_id))
    plan_stage = plan.stages_by_id[f"stage_{stage_name}"]
    stage = ExecutableStage(
        stage_id="s1", stage_kind=plan_stage.stage_kind, payload=dict(plan_stage.payload)
    )
    single = ExecutablePlan(
        entry_stage_id="s1",
        stages_by_id={"s1": stage},
        transition_graph={"s1": ()},
        stage_policies={},
        tool_policies={},
    )
    invoker = RecordingToolInvoker()
    executor = DefaultStageExecutor(invoker, RecordingMemoryAdapter(), RecordingPredicateEvaluator())
    state = RuntimeState(current_stage_id="s1")
    if seeds:
        state.accumulated_outputs.update(seeds)
    result = executor.execute(runtime_context(trace_id), single, state, "s1")
    return result, invoker, executor


def failure_codes(result) -> list[str]:
    """Union of canonical and stage-level error codes, first-seen order."""
    codes: list[str] = []
    for error in list(getattr(result, "canonical_errors", None) or []) + list(
        getattr(result, "errors", None) or []
    ):
        code = error["code"] if isinstance(error, Mapping) else str(error)
        if code not in codes:
            codes.append(code)
    return codes


def invocation_values(invoker) -> list[str]:
    """Greet ``value`` argument per recorded invocation, in row order."""
    values = []
    for request in invoker.requests:
        args = dict(request.arguments)
        values.append(args.get("value"))
    return values


def _binding_events(result, provenance: str) -> list:
    return [
        event
        for event in result.events
        if event["event_kind"] == "binding_resolved"
        and (event.get("metadata") or {}).get("provenance") == provenance
    ]


def _foreach_binding_values(result) -> list:
    return [event["metadata"]["value"] for event in _binding_events(result, "foreach_binding")]


def _iteration_records(executor, trace_id: str) -> list:
    journal = journal_for_execution(trace_id, executor)
    return journal.iteration_records()


# ---------------------------------------------------------------------------
# Golden corpus — G01..G18 (fixture-corpus addendum §3)
# ---------------------------------------------------------------------------


class TestGoldenCorpus(unittest.TestCase):
    """LE-M5-CF-G01..G18 — accepted behaviour demonstrated successfully
    through the canonical production bootstrap."""

    def test_g01_basic_execution(self):
        """G01 — a minimal authored tool stage executes one greet invocation
        with its literal argument and terminates deterministically."""
        _, result, invoker = run_plan(load("golden", "g01_basic_execution"), "trace-m5cf-g01")
        self.assertEqual(result.status, "terminated")
        self.assertEqual(result.final_stage_id, "stage_End")
        self.assertEqual(result.termination_reason, "no_outgoing_transitions")
        self.assertEqual(len(invoker.requests), 1)
        self.assertEqual(invoker.requests[0].tool_id, "greet")
        self.assertEqual(dict(invoker.requests[0].arguments), {"value": "hello"})
        self.assertEqual(result.canonical_errors, [])

    def test_g02_typed_scalar_expressions(self):
        """G02 — string, integer and Boolean lets gate three then-branch
        invocations in row order."""
        _, result, invoker = run_plan(
            load("golden", "g02_typed_scalar_expressions"), "trace-m5cf-g02"
        )
        self.assertEqual(result.status, "terminated")
        self.assertEqual(invocation_values(invoker), ["string-matched", "int-matched", "bool-matched"])

    def test_g03_immutable_lexical_let_chain(self):
        """G03 — a bare-identifier let resolves the earlier lexical binding
        (let b = a carries a's value), proven through a chained comparison."""
        seeds = {"stage_Src": {"outputs": ["alpha", "beta"]}}
        _, result, invoker = run_plan(
            load("golden", "g03_immutable_lexical_let_chain"), "trace-m5cf-g03", seeds=seeds
        )
        self.assertEqual(result.status, "terminated")
        self.assertEqual(invocation_values(invoker), ["chain-resolved"])

    def test_g04_boolean_condition(self):
        """G04 — a Boolean let binding gates the then-branch exactly once."""
        _, result, invoker = run_plan(load("golden", "g04_boolean_condition"), "trace-m5cf-g04")
        self.assertEqual(result.status, "terminated")
        self.assertEqual(invocation_values(invoker), ["on"])

    def test_g05_if_else_branching(self):
        """G05 — a false condition selects the else branch."""
        _, result, invoker = run_plan(load("golden", "g05_if_else_branching"), "trace-m5cf-g05")
        self.assertEqual(result.status, "terminated")
        self.assertEqual(invocation_values(invoker), ["else-branch"])

    def test_g06_numeric_comparison(self):
        """G06 — a WS-3 referenced integer compared with >= selects the
        then-branch (high)."""
        seeds = {"stage_Src": {"score": 3}}
        _, result, invoker = run_plan(load("golden", "g06_numeric_comparison"), "trace-m5cf-g06", seeds=seeds)
        self.assertEqual(result.status, "terminated")
        self.assertEqual(invocation_values(invoker), ["high"])

    def test_g07_literal_ordinal_indexing(self):
        """G07 — zero-based literal bracket indexing resolves outputs[0]."""
        seeds = {"stage_Src": {"outputs": ["alpha", "beta"]}}
        _, result, invoker = run_plan(
            load("golden", "g07_literal_ordinal_indexing"), "trace-m5cf-g07", seeds=seeds
        )
        self.assertEqual(result.status, "terminated")
        self.assertEqual(invocation_values(invoker), ["literal-index-alpha"])

    def test_g08_computed_indexing(self):
        """G08 — LE-M1 computed indexing: a non-negative integer let indexes
        a WS-3 reference (outputs[1] resolves "beta")."""
        seeds = {"stage_Src": {"outputs": ["alpha", "beta"]}}
        _, result, invoker = run_plan(load("golden", "g08_computed_indexing"), "trace-m5cf-g08", seeds=seeds)
        self.assertEqual(result.status, "terminated")
        self.assertEqual(invocation_values(invoker), ["computed-beta"])

    def test_g09_nested_reference_indexing(self):
        """G09 — nested bracket indexing outputs[0].statement[1] resolves the
        deeply nested value "s1"."""
        seeds = {"stage_Src": {"outputs": [{"statement": ["s0", "s1"]}]}}
        _, result, invoker = run_plan(
            load("golden", "g09_nested_reference_indexing"), "trace-m5cf-g09", seeds=seeds
        )
        self.assertEqual(result.status, "terminated")
        self.assertEqual(invocation_values(invoker), ["nested-s1"])

    def test_g10_immutable_define_publication(self):
        """G10 — define publishes an immutable value consumed by a later
        interpolation within the publishing run ("published published-value")."""
        seeds = {"stage_Src": {"outputs": ["published-value"]}}
        _, result, invoker = run_plan(
            load("golden", "g10_immutable_define_publication"), "trace-m5cf-g10", seeds=seeds
        )
        self.assertEqual(result.status, "terminated")
        self.assertEqual(invocation_values(invoker), ["pre", "published published-value"])

    def test_g11_downstream_define_consumption(self):
        """G11 — a publication defined in Try is consumed downstream in the
        Consume stage ("say" then "echo" carry the published value)."""
        seeds = {"stage_Src": {"outputs": ["published-value"]}}
        _, result, invoker = run_plan(
            load("golden", "g11_downstream_define_consumption"), "trace-m5cf-g11", seeds=seeds
        )
        self.assertEqual(result.status, "terminated")
        self.assertEqual(invocation_values(invoker), ["say published-value", "echo published-value"])

    def test_g12_bounded_foreach(self):
        """G12 — bounded for each executes one invocation row per item in
        deterministic collection order."""
        seeds = {"stage_Src": {"outputs": ["alpha", "beta"]}}
        _, result, invoker = run_plan(load("golden", "g12_bounded_foreach"), "trace-m5cf-g12", seeds=seeds)
        self.assertEqual(result.status, "terminated")
        self.assertEqual(invocation_values(invoker), ["visit", "visit"])

    def test_g13_current_item_references(self):
        """G13 — immutable current-item binding: item.title resolves each
        item's title through the accepted binding surface (bare tool
        arguments are string literals by the recorded D2-L1 contract, so the
        resolved values are asserted on the stage-level binding events, not
        the literal arguments)."""
        seeds = {"stage_Src": {"outputs": [{"title": "alpha"}, {"title": "beta"}]}}
        result, invoker, executor = stage_level_run(
            load("golden", "g13_current_item_references"), "Try", seeds=seeds, trace_id="trace-m5cf-g13"
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(len(invoker.requests), 2)
        # Bare tool argument remains the literal identifier (D2-L1 contract);
        # the per-item typed VALUE evidence rides the per-item
        # binding_resolved events (the current-item binding surface).
        self.assertEqual(dict(invoker.requests[0].arguments), {"value": "item.title"})
        items = _binding_events(result, "foreach_item")
        self.assertEqual([event["metadata"]["value"] for event in items], [{"title": "alpha"}, {"title": "beta"}])
        self.assertEqual([event["metadata"]["iteration_ordinal"] for event in items], [0, 1])
        records = _iteration_records(executor, "trace-m5cf-g13")
        self.assertEqual([record.payload["ordinal"] for record in records], [0, 1])
        self.assertEqual([record.payload["path"] for record in records], ["foreach[0]", "foreach[0]"])

    def test_g14_nested_bounded_iteration(self):
        """G14 — nested bounded iteration executes the leaf row once per
        inner item (2 + 1 invocations) with deterministic nested paths and
        per-collection ordinals."""
        seeds = {"stage_Src": {"outputs": [{"kids": ["x", "y"]}, {"kids": ["z"]}]}}
        _, plan_result, invoker = run_plan(
            load("golden", "g14_nested_bounded_iteration"), "trace-m5cf-g14", seeds=seeds
        )
        self.assertEqual(plan_result.status, "terminated")
        self.assertEqual(invocation_values(invoker), ["leaf", "leaf", "leaf"])
        result, _, executor = stage_level_run(
            load("golden", "g14_nested_bounded_iteration"), "Try", seeds=seeds, trace_id="trace-m5cf-g14b"
        )
        records = _iteration_records(executor, "trace-m5cf-g14b")
        self.assertEqual(
            [(record.payload["path"], record.payload["ordinal"]) for record in records],
            [("foreach[0].foreach[0]", 0), ("foreach[0].foreach[0]", 1), ("foreach[0].foreach[0]", 0)],
        )

    def test_g15_persona_scoped_with(self):
        """G15 — persona-scoped with fans the body out to the named persona
        with its identity preserved in the iteration record."""
        result, invoker, executor = stage_level_run(
            load("golden", "g15_persona_scoped_with"), "Try", trace_id="trace-m5cf-g15"
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(len(invoker.requests), 1)
        records = _iteration_records(executor, "trace-m5cf-g15")
        self.assertEqual(len(records), 1)
        record = records[0]
        self.assertEqual(record.payload["construct"], "with")
        self.assertEqual(record.payload["path"], "with[0]")
        self.assertEqual(record.payload["ordinal"], 0)
        self.assertEqual(record.payload["target_identity"], "ProbeWorker@1.0.0")

    def test_g16_with_all_fanout(self):
        """G16 — with all fans out to the full authored persona roster in
        deterministic sorted order with per-target ordinals."""
        result, invoker, executor = stage_level_run(
            load("golden", "g16_with_all_fanout"), "Try", trace_id="trace-m5cf-g16"
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(len(invoker.requests), 2)
        records = _iteration_records(executor, "trace-m5cf-g16")
        self.assertEqual(
            [record.payload["target_identity"] for record in records],
            ["ProbeHelper@1.0.0", "ProbeWorker@1.0.0"],
        )
        self.assertEqual([record.payload["ordinal"] for record in records], [0, 1])

    def test_g17_error_stage_handled_terminated(self):
        """G17 — authored stage ...: error is reached through the existing
        on_error transition, handled-and-terminated failed-but-complete with
        the full WS-7 error-termination evidence chain."""
        _, result, _ = run_plan(
            load("golden", "g17_error_stage_handled_terminated"),
            "trace-m5cf-g17",
            code="runtime.tool.execution_failed",
        )
        self.assertEqual(result.status, "terminated")
        self.assertEqual(result.final_stage_id, "stage_HandleFailure")
        self.assertEqual(result.termination_reason, "no_outgoing_transitions")
        self.assertTrue(result.canonical_errors)
        journals = journals_for_execution_id("trace-m5cf-g17")
        records = _error_terminations(journals)
        self.assertEqual(
            [record.event_kind for record in records],
            ["error_raised", "transition_selected", "error_classified"],
        )
        classified = _single(journals, "error_classified")
        self.assertEqual(classified.payload["handling_disposition"], "handled")
        self.assertEqual(classified.payload["governance_disposition"], "admitted")
        self.assertEqual(classified.payload["schema_version"], WS7_ERROR_TERMINATION_SCHEMA_VERSION)
        self.assertEqual(classified.record_digest, output_digest(dict(classified.payload)))
        journal = journals[0]
        self.assertTrue(journal.verify_error_termination_integrity(classified))

    def test_g18_on_error_transition(self):
        """G18 — the existing on_error transition selects the authored ERROR
        handler, error.* lets resolve the canonical code, the handler's goto
        continues to End (handled-and-continued), and the handler's fallback
        outputs are journalled with the original diagnostic identity
        preserved."""
        _, result, _ = run_plan(
            load("golden", "g18_on_error_transition"),
            "trace-m5cf-g18",
            code="runtime.tool.execution_failed",
        )
        self.assertEqual(result.status, "terminated")
        self.assertEqual(result.final_stage_id, "stage_End")
        self.assertEqual(result.termination_reason, "no_outgoing_transitions")
        self.assertEqual(
            [error["code"] for error in result.canonical_errors],
            ["runtime.tool.execution_failed", "runtime.tool.execution_failed"],
        )
        journals = journals_for_execution_id("trace-m5cf-g18")
        records = _error_terminations(journals)
        self.assertEqual(
            [record.event_kind for record in records],
            ["error_raised", "transition_selected", "error_classified"],
        )
        selected = _single(journals, "transition_selected")
        self.assertEqual(selected.payload["transition_reference"], "stage_Try:stage_HandleFailure:1")
        raised = _single(journals, "error_raised")
        self.assertEqual(raised.payload["original_error_code"], "TOOL-E-42")
        handler_outputs = result.accumulated_outputs["stage_HandleFailure"]
        self.assertEqual(
            sorted(handler_outputs.keys()), ["error", "fallback", "recovery_strategy"]
        )
        self.assertEqual(
            handler_outputs["fallback"],
            {"code": "runtime.tool.execution_failed", "note": "handled"},
        )


# ---------------------------------------------------------------------------
# Dark corpus — D01..D16 (fixture-corpus addendum §4)
# ---------------------------------------------------------------------------


class TestDarkCorpus(unittest.TestCase):
    """LE-M5-CF-D01..D16 — unsupported or prohibited behaviour rejected with
    the expected typed error, refusal or parse failure. No rejection guard
    is weakened by any assertion here."""

    def test_d01_mutable_assignment_rejected(self):
        """D01 — a duplicate let in the same lexical scope is rejected at
        lowering with the immutability contract message."""
        with self.assertRaises(ChordIRError) as ctx:
            chord_to_scena(load("dark", "d01_duplicate_let"))
        self.assertIn("declared more than once in the same lexical scope", str(ctx.exception))

    def test_d02_non_boolean_condition_rejected(self):
        """D02 — a non-Boolean condition value is rejected at evaluation with
        the typed condition error."""
        seeds = {"stage_Src": {"count": 2}}
        _, result, _ = run_plan(load("dark", "d02_non_boolean_condition"), "trace-m5cf-d02", seeds=seeds)
        self.assertEqual(result.status, "error")
        self.assertIn("expression.condition_not_boolean", failure_codes(result))

    def test_d03_invalid_numeric_comparison_rejected(self):
        """D03 — a string/integer >= comparison is rejected with the typed
        comparison error."""
        _, result, _ = run_plan(load("dark", "d03_invalid_numeric_comparison"), "trace-m5cf-d03")
        self.assertEqual(result.status, "error")
        self.assertIn("expression.typed_comparison_invalid", failure_codes(result))

    def test_d04_negative_index_rejected(self):
        """D04 — a negative computed index is rejected with the negative-index
        binding error."""
        seeds = {"stage_Src": {"outputs": ["alpha", "beta"]}}
        _, result, _ = run_plan(load("dark", "d04_negative_index"), "trace-m5cf-d04", seeds=seeds)
        self.assertEqual(result.status, "error")
        self.assertIn("binding.index.negative_rejected", failure_codes(result))

    def test_d05_non_integer_index_rejected(self):
        """D05 — a non-integer literal index is rejected at parse with the
        malformed-literal-index message."""
        with self.assertRaises(ChordParseError) as ctx:
            chord_to_scena(load("dark", "d05_non_integer_index"))
        self.assertIn("malformed literal index '1.5'", str(ctx.exception))

    def test_d06_out_of_range_index_rejected(self):
        """D06 — an out-of-range index is rejected with the unresolved-path
        binding error."""
        seeds = {"stage_Src": {"outputs": ["only"]}}
        _, result, _ = run_plan(load("dark", "d06_out_of_range_index"), "trace-m5cf-d06", seeds=seeds)
        self.assertEqual(result.status, "error")
        self.assertIn("binding.reference.unresolved_path", failure_codes(result))

    def test_d07_duplicate_define_publication_rejected(self):
        """D07 — a duplicate define publication across stages is rejected
        with the duplicate-publication error; the First stage's invocation
        fires before the Second stage's duplicate is detected."""
        seeds = {"stage_Src": {"outputs": ["dup"]}}
        _, result, invoker = run_plan(load("dark", "d07_duplicate_define_cross_stage"), "trace-m5cf-d07", seeds=seeds)
        self.assertEqual(len(invoker.requests), 1)
        self.assertIn("definition.duplicate_publication", failure_codes(result))

    def test_d08_forward_publication_reference_rejected(self):
        """D08 — a forward publication reference is rejected with the
        unresolved-path binding error and ZERO invocations (the interpolation
        fails before the row executes)."""
        seeds = {"stage_Src": {"outputs": ["later"]}}
        _, result, invoker = run_plan(
            load("dark", "d08_forward_publication_reference"), "trace-m5cf-d08", seeds=seeds
        )
        self.assertIn("binding.reference.unresolved_path", failure_codes(result))
        self.assertEqual(len(invoker.requests), 0)

    def test_d09_non_iterable_collection_rejected(self):
        """D09 — a non-iterable for each collection is rejected with the
        typed collection error."""
        seeds = {"stage_Src": {"outputs": "not-a-list"}}
        _, result, _ = run_plan(load("dark", "d09_non_iterable_collection"), "trace-m5cf-d09", seeds=seeds)
        self.assertEqual(result.status, "error")
        self.assertIn("foreach.collection_not_iterable", failure_codes(result))

    def test_d10_iteration_ceiling_exceeded_rejected(self):
        """D10 — exceeding the bounded-iteration ceiling is rejected with the
        ceiling error and ZERO invocations."""
        seeds = {"stage_Src": {"outputs": [f"item-{n}" for n in range(1001)]}}
        _, result, invoker = run_plan(load("dark", "d10_iteration_ceiling"), "trace-m5cf-d10", seeds=seeds)
        self.assertIn("foreach.ceiling_exceeded", failure_codes(result))
        self.assertEqual(len(invoker.requests), 0)

    def test_d11_unknown_persona_rejected(self):
        """D11 — an unknown with target is rejected at lowering; the bootstrap
        wraps the WithTargetError classification in ChordIRError with the
        typed with.target.unknown classification riding the message."""
        with self.assertRaises(ChordIRError) as ctx:
            chord_to_scena(load("dark", "d11_unknown_persona"))
        self.assertIn("with.target.unknown", str(ctx.exception))

    def test_d12_unsupported_with_stage_kind_rejected(self):
        """D12 — a with block in a stage without the tool anchor is rejected
        at materialisation with the unsupported-with-blocks classification."""
        with self.assertRaises(ChordIRError) as ctx:
            chord_to_scena(load("dark", "d12_with_unsupported_stage_kind"))
        self.assertIn("scena.materialisation.unsupported_with_blocks", str(ctx.exception))

    def test_d13_unsupported_error_stage_body_rejected(self):
        """D13 — a for each row inside an authored ERROR-stage body is
        rejected with the LE-M4 typed body restriction."""
        with self.assertRaises(ChordIRError) as ctx:
            chord_to_scena(load("dark", "d13_error_stage_body_foreach"))
        self.assertIn("scena.stage.error_stage_body_disallowed", str(ctx.exception))

    def test_d14_unsupported_recovery_strategy_rejected(self):
        """D14 — dual-form rejection of unsupported recovery strategy
        vocabulary. Form 1: the authored configuration row is parse-rejected
        (authored ERROR-stage bodies admit no configuration-row syntax).
        Form 2: the runtime-executed configuration value fails closed with
        runtime.stage.recovery_strategy_unsupported and NO error_classified
        record. Recorded qualification: the accepted strategy value 'fallback'
        remains accepted (handled_error status) — the vocabulary is closed
        over terminate/fallback only, not extended."""
        with self.assertRaises(ChordParseError) as ctx:
            chord_to_scena(load("dark", "d14_unsupported_recovery_strategy"))
        self.assertIn("mismatched input", str(ctx.exception))
        result, journals, _, _ = run_error_stage(
            {"recovery_strategy": "restart"}, incoming=dict(GOOD_ERROR)
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(failure_codes(result), ["runtime.stage.recovery_strategy_unsupported"])
        self.assertEqual(_records_of_kind(journals, "error_classified"), [])
        accepted, accepted_journals, _, _ = run_error_stage(
            {"recovery_strategy": "fallback"}, incoming=dict(GOOD_ERROR)
        )
        self.assertEqual(accepted.status, "handled_error")
        self.assertEqual(len(_records_of_kind(accepted_journals, "error_classified")), 1)

    def test_d15_governance_refusal_uninterceptable(self):
        """D15 — a governance-refused error terminates at the tool stage with
        reason policy_violation; the authored ERROR handler is never entered
        and the refusal disposition is recorded without an error_classified
        record."""
        _, result, _ = run_plan(
            load("dark", "d15_governance_refusal"),
            "trace-m5cf-d15",
            code="runtime.policy.tool_disallowed",
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(result.final_stage_id, "stage_Try")
        self.assertEqual(result.termination_reason, "policy_violation")
        self.assertEqual(failure_codes(result), ["runtime.policy.tool_disallowed"])
        self.assertNotIn("stage_HandleFailure", result.accumulated_outputs)
        journals = journals_for_execution_id("trace-m5cf-d15")
        records = _error_terminations(journals)
        kinds = [record.event_kind for record in records]
        self.assertEqual(kinds, ["error_raised", "termination"])
        termination = _single(journals, "termination")
        self.assertEqual(termination.payload["handling_disposition"], "refused")
        self.assertEqual(termination.payload["governance_disposition"], "refused")

    def test_d16_try_catch_finally_rejected(self):
        """D16 — structured try/catch remains rejected at parse; the finer-
        grained protocol is reserved for a future DX/RC programme and never
        accepted by the current grammar."""
        with self.assertRaises(ChordParseError) as ctx:
            chord_to_scena(load("dark", "d16_try_catch_finally"))
        self.assertIn("mismatched input", str(ctx.exception))


# ---------------------------------------------------------------------------
# Integration corpus — I01..I10 (fixture-corpus addendum §5)
# ---------------------------------------------------------------------------


class TestIntegrationCorpus(unittest.TestCase):
    """LE-M5-CF-I01..I10 — multi-feature execution journeys through the
    canonical production bootstrap."""

    def test_i01_stage_output_reference(self):
        """I01 — a stage's recorded tool output is referenced downstream
        through the WS-3 surface and typed into a later interpolation.
        The system_name invocation carries no value argument (provider_id
        only); the greet invocation resolves "src system_name" from the
        recorded stage output."""
        _, result, invoker = run_plan(load("integration", "i01_stage_output_reference"), "trace-m5cf-i01")
        self.assertEqual(result.status, "terminated")
        self.assertEqual(result.final_stage_id, "stage_End")
        self.assertEqual(len(invoker.requests), 2)
        self.assertEqual(invoker.requests[0].tool_id, "system_name")
        self.assertIsNone(dict(invoker.requests[0].arguments).get("value"))
        self.assertEqual(invoker.requests[1].tool_id, "greet")
        self.assertEqual(dict(invoker.requests[1].arguments), {"value": "src system_name"})

    def test_i02_conditional_tool_invocation(self):
        """I02 — a typed expression gating a tool invocation dispatches the
        high branch from the referenced score."""
        seeds = {"stage_Src": {"score": 3}}
        _, result, invoker = run_plan(
            load("integration", "i02_conditional_tool_invocation"), "trace-m5cf-i02", seeds=seeds
        )
        self.assertEqual(result.status, "terminated")
        self.assertEqual(invocation_values(invoker), ["dispatch-high"])

    def test_i03_computed_index_define_downstream(self):
        """I03 — computed indexing feeds an immutable publication consumed
        downstream ("picked beta" then "downstream beta")."""
        seeds = {"stage_Src": {"outputs": ["alpha", "beta"]}}
        _, result, invoker = run_plan(
            load("integration", "i03_computed_index_define_downstream"), "trace-m5cf-i03", seeds=seeds
        )
        self.assertEqual(result.status, "terminated")
        self.assertEqual(invocation_values(invoker), ["picked beta", "downstream beta"])

    def test_i04_collection_foreach_typed(self):
        """I04 — a returned collection drives bounded for each with one typed
        result per item and deterministic ordinals."""
        seeds = {"stage_Src": {"outputs": ["a", "b", "c"]}}
        _, result, invoker = run_plan(
            load("integration", "i04_collection_foreach_typed"), "trace-m5cf-i04", seeds=seeds
        )
        self.assertEqual(result.status, "terminated")
        self.assertEqual(invocation_values(invoker), ["visit", "visit", "visit"])
        result_s, _, executor = stage_level_run(
            load("integration", "i04_collection_foreach_typed"), "Try", seeds=seeds, trace_id="trace-m5cf-i04b"
        )
        records = _iteration_records(executor, "trace-m5cf-i04b")
        self.assertEqual([record.payload["ordinal"] for record in records], [0, 1, 2])
        self.assertEqual([record.payload["path"] for record in records], ["foreach[0]"] * 3)

    def test_i05_nested_iteration_current_item(self):
        """I05 — nested iteration resolves current-item references across
        both collection levels with deterministic nested paths and ordinals."""
        seeds = {"stage_Src": {"outputs": [{"kids": ["a", "b"]}, {"kids": ["c"]}]}}
        _, result, invoker = run_plan(
            load("integration", "i05_nested_iteration_current_item"), "trace-m5cf-i05", seeds=seeds
        )
        self.assertEqual(result.status, "terminated")
        self.assertEqual(invocation_values(invoker), ["visit", "visit", "visit"])
        result_s, _, executor = stage_level_run(
            load("integration", "i05_nested_iteration_current_item"), "Try", seeds=seeds, trace_id="trace-m5cf-i05b"
        )
        records = _iteration_records(executor, "trace-m5cf-i05b")
        # The recorded path is the deterministic BLOCK-NESTING path (the same
        # convention as G14); per-collection ordinals restart per outer item
        # and the invocation_index distinguishes the instances in row order.
        self.assertEqual(
            [(record.payload["path"], record.payload["ordinal"]) for record in records],
            [
                ("foreach[0].foreach[0]", 0),
                ("foreach[0].foreach[0]", 1),
                ("foreach[0].foreach[0]", 0),
            ],
        )
        self.assertEqual(
            [record.payload["invocation_index"] for record in records], [0, 1, 2]
        )
        self.assertEqual(
            len({record.payload["event_reference"] for record in records}), 3
        )

    def test_i06_persona_roster_with(self):
        """I06 — a persona roster drives with-all fan-out (sorted roster)
        followed by a named-persona scope on the downstream stage, with
        per-scope iteration records and deterministic target ordering."""
        _, result, invoker = run_plan(load("integration", "i06_persona_roster_with"), "trace-m5cf-i06")
        self.assertEqual(result.status, "terminated")
        self.assertEqual(result.final_stage_id, "stage_End")
        self.assertEqual(len(invoker.requests), 3)
        self.assertEqual(invocation_values(invoker), ["fanout", "fanout", "named"])
        result_all, _, executor_all = stage_level_run(
            load("integration", "i06_persona_roster_with"), "Try", trace_id="trace-m5cf-i06a"
        )
        records_all = _iteration_records(executor_all, "trace-m5cf-i06a")
        self.assertEqual(
            [record.payload["target_identity"] for record in records_all],
            ["ProbeHelper@1.0.0", "ProbeWorker@1.0.0"],
        )
        result_named, _, executor_named = stage_level_run(
            load("integration", "i06_persona_roster_with"), "Named", trace_id="trace-m5cf-i06b"
        )
        records_named = _iteration_records(executor_named, "trace-m5cf-i06b")
        self.assertEqual(
            [record.payload["target_identity"] for record in records_named],
            ["ProbeWorker@1.0.0"],
        )

    def test_i07_error_handling_journey(self):
        """I07 — tool failure → on_error → authored ERROR stage: the handler
        resolves error.* lets, its goto continues to End, and the fallback
        output carries the canonical code (handled-and-continued)."""
        _, result, _ = run_plan(
            load("integration", "i07_error_handling_journey"),
            "trace-m5cf-i07",
            code="runtime.tool.execution_failed",
        )
        self.assertEqual(result.status, "terminated")
        self.assertEqual(result.final_stage_id, "stage_End")
        journals = journals_for_execution_id("trace-m5cf-i07")
        self.assertEqual(
            [record.event_kind for record in _error_terminations(journals)],
            ["error_raised", "transition_selected", "error_classified"],
        )
        handler_outputs = result.accumulated_outputs["stage_HandleFailure"]
        self.assertEqual(
            handler_outputs["fallback"],
            {"code": "runtime.tool.execution_failed", "note": "handled"},
        )

    def test_i08_failed_but_complete(self):
        """I08 — an unhandled tool failure terminates failed-but-complete at
        the tool stage with the unhandled_error boundary and exactly the
        error_raised + termination evidence (no fabricated classification)."""
        _, result, _ = run_plan(
            load("integration", "i08_failed_but_complete"),
            "trace-m5cf-i08",
            code="runtime.tool.execution_failed",
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(result.final_stage_id, "stage_Try")
        self.assertEqual(result.termination_reason, "unhandled_error")
        self.assertEqual(
            [error["code"] for error in result.canonical_errors],
            ["runtime.tool.execution_failed"],
        )
        journals = journals_for_execution_id("trace-m5cf-i08")
        records = _error_terminations(journals)
        self.assertEqual([record.event_kind for record in records], ["error_raised", "termination"])
        termination = _single(journals, "termination")
        self.assertEqual(termination.payload["termination_kind"], "terminate_error")
        self.assertEqual(termination.payload["termination_reason"], "unhandled_error")

    def test_i09_journal_replay(self):
        """I09 — a journalled handled-error execution replays its classified
        disposition through the recorded-replay contract with ZERO provider,
        tool and Registry/CSP reinvocation, exact payload equality and intact
        record digests."""
        _, result, _ = run_plan(
            load("integration", "i09_journal_replay"),
            "trace-m5cf-i09",
            code="runtime.tool.execution_failed",
        )
        self.assertEqual(result.status, "terminated")
        journal = journals_for_execution_id("trace-m5cf-i09")[0]
        classified = _single(journals_for_execution_id("trace-m5cf-i09"), "error_classified")
        with _zero_call_spies():
            reconstructed = journal.reconstruct_error_termination(classified)
        self.assertEqual(dict(reconstructed), dict(classified.payload))
        self.assertEqual(classified.record_digest, output_digest(dict(classified.payload)))
        self.assertTrue(journal.verify_error_termination_integrity(classified))
        selected = _single(journals_for_execution_id("trace-m5cf-i09"), "transition_selected")
        self.assertEqual(selected.payload["transition_reference"], "stage_Try:stage_HandleFailure:1")

    def test_i10_multi_feature_journey(self):
        """I10 — a multi-feature Chord combining immutable lets, if/else,
        computed indexing, immutable define interpolation and bounded for
        each executes five invocations in authored row order."""
        seeds = {"stage_Src": {"outputs": ["alpha", "beta"]}}
        _, result, invoker = run_plan(load("integration", "i10_multi_feature_journey"), "trace-m5cf-i10", seeds=seeds)
        self.assertEqual(result.status, "terminated")
        self.assertEqual(result.final_stage_id, "stage_End")
        # Recorded executor contract: the interpolation-bearing invocation
        # rides the plan invocations (uses-resolution) surface and executes
        # first, followed by the remaining body rows in authored order —
        # deterministic and identical across the plan-level and stage-level
        # execution surfaces.
        self.assertEqual(
            invocation_values(invoker),
            ["summary alpha", "threshold-met", "picked-beta", "loop", "loop"],
        )


if __name__ == "__main__":
    unittest.main()
