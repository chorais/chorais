"""WS-LE LE-M4 fixtures — authored ERROR-stage reachability and ON_ERROR
integration (Model A').

Authority instruments recorded at HEAD 5cfd7f6e:

- AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M3-AND-PRE-M4-DOCUMENTATION-FINAL-ACCEPTANCE-01
  (LE-M4 entry released subject to commission gates),
- AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M4-AUTHORED-ERROR-STAGE-AND-ON-ERROR-INTEGRATION-COMMISSION-01
  (Model A' commission: GOLD01..16, DARK01..20, INT01..18, EH01..12,
  AC01..AC26; strict parser regeneration; no second error executor, no
  exception engine, no recovery machinery),
- AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M4-ON-ERROR-TERMINAL-FAILURE-AND-FUTURE-STRUCTURED-EXCEPTION-COMPATIBILITY-ADDENDUM-01
  (NORM01..16 normative gates + NF01..12 conformance fixtures: on_error is
  Chord's FINAL governed error-disposition boundary before terminal failure;
  terminal failure is a completed failed execution, not a suspended or
  automatically recoverable one; try/catch/finally remains reserved for a
  future DX/RC programme and existing on_error Chord files require no
  rewriting or migration).

Population map (commission §22-§25, addendum §13-§14):

- GOLD01..GOLD16  : authored ERROR-stage carriage and handled/unhandled paths.
- DARK01..DARK20  : refusals, gates, unsupported strategies, journal integrity.
- INT01..INT18    : parse → AST → FileIR → EffectiveIR → canonical → plan →
                    runtime → journal/replay → production CLI.
- EH01..EH12      : error-handling acceptance (executor reuse, precedence,
                    identity, termination classification).
- NORM01..NORM16  : normative addendum gates.
- NF01..NF12      : mandatory conformance fixtures.

The Model A' implementation reuses the existing runtime ERROR executor and
ON_ERROR router; an authored ``stage X : error { ... }`` anchor is carried
through AST/FileIR/EffectiveIR/canonical Scena and dispatched by the
pre-existing ``_execute_error_stage`` pathway. Handler bodies are restricted
to immutable lexical bindings and transitions (builder fail-closed gate
``scena.stage.error_stage_body_disallowed``); the existing runtime
recovery_strategy vocabulary stays closed at terminate/fallback.

Pause #12 remains binding: no snapshot/checkpoint/restart/recovery/retry
machinery is exercised or authorised anywhere in this module.
"""

from __future__ import annotations

import hashlib
import json
import unittest
from dataclasses import fields as dataclass_fields, is_dataclass
from pathlib import Path
from unittest import mock

from chord.bootstrap.chord_to_scena import chord_to_scena
from chord.errors import ChordIRError, ChordParseError
from chord.ir.builder import IRBuilder
from chord.ir.types import InvocationIR
from chord.ir.validator import IRValidator, ScenaValidationError as IRScenaValidationError
from chord.parser.ast import parse_chord_text
from chorais.runtime.accepted_output_journal import (
    AcceptedOutputJournal,
    ErrorTerminationRecord,
    JournalConflictError,
    WS7_ERROR_TERMINATION_SCHEMA_VERSION,
    error_termination_record,
    journals_for_execution_id,
    output_digest,
)
from chorais.runtime.error_registry import taxonomy_entry_for_code
from chorais.runtime.executable_plan import (
    ExecutablePlan,
    ExecutablePlanBuilder,
    ExecutableStage,
    ExecutableTransition,
    PredicateIR,
)
from chorais.runtime.provider_adapter import DefaultProviderAdapter
from chorais.runtime.runtime_classes import (
    CapabilityProfile,
    PersonaRuntimeContext,
    RuntimeClock,
    RuntimeGovernanceMetadata,
    RuntimeState,
    StageResult,
    ToolInvocationResult,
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
    _binding_evidence,
    _decl,
    _inv,
    _ref,
    _str,
)
from tests.unit.test_ws7_m1_governance_evidence import (
    m1_evidence,
    m1_full_policy,
    m1_governed_payload,
    m1_run,
    m1_tool_stage,
)
from tests.unit.test_ws7_m3_error_propagation import (
    RETRY_SURFACE_DIGEST,
    RETRY_SURFACE_PATH,
    _built_record,
    _error_terminations,
    _m3_error_stage,
    _m3_error_transition,
    _m3_plan,
    _records_of_kind,
    _single,
    _zero_call_spies,
)
from tests.unit.test_wsle_m2_define_publication import (
    _effective_ir,
    full_source,
)
from tests.unit.test_wsle_m3_iteration_and_with import (
    _COLL,
    _foreach_block,
    _m3_payload,
)

# NOTE: chord.ir.validator.ScenaValidationError (the validator-belt carrier) is
# a distinct class from chorais.scena.errors.ScenaValidationError; DARK04's
# validator-belt leg asserts the IR-level carrier.


# ---------------------------------------------------------------------------
# Normative addendum contract constants (NORM01/NORM15/NORM16 — recorded,
# binding on this milestone and on any future DX/RC successor commission)
# ---------------------------------------------------------------------------

ON_ERROR_FINAL_DISPOSITION_ROLE = (
    "on_error is Chord's final governed error-disposition boundary for "
    "eligible unresolved execution errors before terminal failure. The "
    "normative disposition hierarchy is: governance/security precedence, "
    "then (future) nearest eligible lexical catch, then (future) enclosing "
    "lexical handlers, then the existing stage-level on_error transition, "
    "then terminal failure. An authorised ERROR stage may inspect permitted "
    "error metadata, record diagnostic evidence, preserve the original error "
    "identity, produce an authorised fallback result, select an existing "
    "permitted continuation, or terminate gracefully — but it SHALL NOT "
    "retry, restart, restore a snapshot, resume suspended work, substitute a "
    "provider, bypass governance, rewrite historical error evidence, or "
    "convert a failure into success without an explicit authorised "
    "disposition."
)

FUTURE_LOCAL_HANDLER_COEXISTENCE_CONTRACT = (
    "Future try/catch/finally structured exception handling SHALL be a "
    "finer-grained lexical error-handling protocol that COEXISTS with, and "
    "never replaces, the stage-level on_error transition model. A "
    "successfully locally-handled error SHALL not trigger the stage-level "
    "on_error transition; an error unresolved by eligible local handlers "
    "SHALL propagate to the stage boundary where existing on_error "
    "transition selection applies. No-local-handler equivalence is "
    "mandatory: every currently valid Chord file using on_error SHALL "
    "remain valid and retain its accepted execution semantics when "
    "structured exception handling is introduced — no migration to "
    "try/catch/finally SHALL be required."
)

DX_RC_STRUCTURED_EXCEPTION_RESERVATION = (
    "Structured exception handling (try/catch/finally, block-scoped "
    "handlers, nested handler precedence, finalisation rules) remains "
    "RESERVED for a future separately commissioned DX or RC programme. "
    "LE-M4 does not implement, open, or partially pre-stage any part of it: "
    "the reserved-words pin carries no try/catch/finally/throw entries and "
    "the parser rejects those forms loudly. A future DX/RC commission SHALL "
    "demonstrate no-local-handler equivalence, unchanged on_error grammar "
    "acceptance and transition identity, unchanged governance refusal "
    "precedence, equivalent journal/replay evidence, and zero additional "
    "required authoring before any lexical handler ships."
)


# ---------------------------------------------------------------------------
# Shared harness (verbatim from the live-capture probes: every asserted value
# in this module was captured from the actual runtime before encoding).
# ---------------------------------------------------------------------------

PROFILES = """profile chorais@1.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}

assembly Main@1.0.0 {
  profile: "chorais@1.0"
  description: "LE-M4 fixture assembly"
}

chorus > ProbeSuite@1.0.0 {
  assemblies {
    main Main@1.0.0
  }
}
"""


def source(stages: str, entry: str = "Try") -> str:
    """Full Chord source with the conformant metadata entry-stage hint.

    Authored ``entry_stage:`` is silently ignored by chord_to_scena; the
    canonical derive_entry_stage contract resolves the entry through the
    metadata ``entry_stage_id`` hint first (chorais/scena/canonical.py),
    falling back to lexicographic-min root selection otherwise. Without the
    hint, multi-root graphs deterministically but undesirably start at
    ``stage_End``. The hint is authored Chord — no product behaviour changes.
    """
    return (
        PROFILES
        + "scena > ProbeScena@1.0.0 {\n"
        + "  metadata {\n    entry_stage_id: " + entry + "\n  }\n"
        + stages
        + "\n  run {\n    chorus: ProbeSuite@1.0.0\n  }\n}\n"
    )


HANDLED_CONTINUED = source(
    """  stage Try : tool {
    tool greet(value: "x", provider_id: "probe@0.1.0")
    on_error HandleFailure
    goto End
  }
  stage HandleFailure : error {
    let code = error.code
    let note = "handled"
    goto End
  }
  stage End {}
"""
)

HANDLED_TERMINATED = source(
    """  stage Try : tool {
    tool greet(value: "x", provider_id: "probe@0.1.0")
    on_error HandleFailure
  }
  stage HandleFailure : error {
    let note = "handled"
  }
  stage End {}
"""
)

UNHANDLED = source(
    """  stage Try : tool {
    tool greet(value: "x", provider_id: "probe@0.1.0")
  }
  stage End {}
"""
)

REFUSAL_SOURCE = HANDLED_TERMINATED  # refusal is scripted through the invoker code


class FailingInvoker:
    """Scripted failing invoker that records requests (INT17 carriage) and
    attaches the WS-7 original diagnostic identity metadata."""

    def __init__(self, code: str = "runtime.tool.execution_failed") -> None:
        self.requests = []
        self._code = code

    def invoke(self, request, *, context=None, state=None):
        self.requests.append(request)
        return ToolInvocationResult(
            tool_id=request.tool_id,
            status="error",
            payload={},
            error=canonical_error(
                code=self._code,
                message="scripted",
                origin="tool_invoker",
                metadata={"tool_id": request.tool_id, "ws7_original_code": "TOOL-E-42"},
            ),
        )


class PassEvaluator:
    def evaluate(self, predicate_ir, *, context, state, stage_id):
        return {"value": True}


def runtime_context(trace_id: str) -> PersonaRuntimeContext:
    return PersonaRuntimeContext(
        persona_id="Persona@Test",
        correlation_id="corr-1",
        governance_profile_id="gov-default",
        capability_profile=CapabilityProfile(
            tools=("greet",), providers=("probe",), memory_scopes=()
        ),
        provider_registry_ref="providers:v1",
        randomness_seed="seed-1",
        runtime_clock=RuntimeClock(logical_time=0),
        trace_id=trace_id,
        initial_payload={},
        governance_metadata={},
        provider_bindings={},
    )


def run_plan(src: str, trace_id: str, code: str = "runtime.tool.execution_failed"):
    """Full plan-level run through the ordinary governed pathway: canonical
    Scena materialisation → ExecutablePlanBuilder → runtime steps →
    DefaultRuntimeLoop with the existing stage executor and router."""
    canonical = chord_to_scena(src)
    builder = ExecutablePlanBuilder(
        governance_resolver=lambda _: {"stage_policies": {}},
        tool_registry={"greet": {"provider_id": "probe@0.1.0"}},
    )
    plan = builder.build(canonical, runtime_context(trace_id))
    steps = build_runtime_steps_from_plan(
        plan=plan,
        governance=RuntimeGovernanceMetadata(
            governanceId="gov-default",
            governance_schema_version="chorais-governance:1.0.0",
            namespace="tests.wsle.m4",
            policySet="gov-default",
        ),
        persona_id="Persona@Test",
        cluster_id="Cluster@Test",
    )
    invoker = FailingInvoker(code)
    loop = DefaultRuntimeLoop(
        stage_executor=DefaultStageExecutor(invoker, RecordingMemoryAdapter(), PassEvaluator()),
        transition_router=DefaultTransitionRouter(predicate_evaluator=PassEvaluator()),
    )
    result = loop.run(
        context=runtime_context(trace_id),
        plan=plan,
        state=RuntimeState(current_stage_id=plan.entry_stage_id),
        runtime_steps=steps,
    )
    return plan, result, invoker


def journals_for(trace_id: str):
    return journals_for_execution_id(trace_id)


# --- executor-level error-stage harness (per-call unique execution identity) ---

_ES_COUNTER = [0]


def run_error_stage(config, incoming=None, binding_decls=None):
    """Execute a single runtime ERROR stage through the EXISTING
    DefaultStageExecutor._execute_error_stage dispatch (no second executor)."""
    _ES_COUNTER[0] += 1
    trace_id = f"trace-m4-es-{_ES_COUNTER[0]}"
    context = runtime_context(trace_id)
    executor = DefaultStageExecutor(
        RecordingToolInvoker(), RecordingMemoryAdapter(), RecordingPredicateEvaluator()
    )
    payload = dict(config)
    if binding_decls is not None:
        payload["binding_decls"] = binding_decls
    stage = ExecutableStage(stage_id="err-1", stage_kind="error", payload=payload)
    state = RuntimeState(current_stage_id="err-1")
    snapshot = None
    if incoming is not None:
        state.accumulated_outputs["__last_error__"] = incoming
        snapshot = json.dumps(incoming, default=str, sort_keys=True)
    result = executor.execute(
        context,
        ExecutablePlan(
            entry_stage_id="err-1",
            stages_by_id={"err-1": stage},
            transition_graph={"err-1": ()},
            stage_policies={},
            tool_policies={},
        ),
        state,
        "err-1",
    )
    journals = journals_for_execution_id(trace_id)
    after = (
        json.dumps(state.accumulated_outputs.get("__last_error__"), default=str, sort_keys=True)
        if incoming is not None
        else None
    )
    return result, journals, snapshot, after


GOOD_ERROR = {
    "code": "runtime.tool.execution_failed",
    "message": "tool failed",
    "origin": "tool_invoker",
    "severity": "error",
    "metadata": {"ws7_original_code": "TOOL-E-42"},
}

GOOD_ERROR_NO_ORIGINAL = {
    "code": "runtime.tool.execution_failed",
    "message": "tool failed",
    "origin": "tool_invoker",
    "severity": "error",
}


def classified_payload(journals):
    records = _records_of_kind(journals, "error_classified")
    assert len(records) == 1, f"expected one error_classified record, got {len(records)}"
    return dict(records[0].payload)


def journal_signature(trace_id: str):
    """EH12: deterministic ordering-agnostic journal signature."""
    return sorted(
        (
            record.event_kind,
            record.payload.get("canonical_error_code"),
            record.payload.get("handling_disposition"),
            record.stage_id,
        )
        for record in _error_terminations(journals_for(trace_id))
    )


# --- LE-M1/M2/M3 preservation micro-runners (GOLD16) ---


def _m3_micro_run(payload, *, accumulated=None, trace_id="trace-m4-m3"):
    """Executor run of a tool stage carrying an LE-M3 foreach block (the
    accepted M3Harness._run pattern, standalone)."""
    context = PersonaRuntimeContext(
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
        governance_metadata={},
        provider_bindings={},
    )
    executor = DefaultStageExecutor(
        RecordingToolInvoker(), RecordingMemoryAdapter(), RecordingPredicateEvaluator()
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
    result = executor.execute(context, plan, state, "s1")
    return result, state, executor


def _m2_micro_effective_ir():
    return _effective_ir(
        full_source(
            """  stage T : tool {
    define answer = stages.Generate.output.response
    goto End
  }
  stage Generate : tool {
    tool greet(value: "x", provider_id: "probe@0.1.0")
  }
"""
        )
    )


# ---------------------------------------------------------------------------
# GOLD01..GOLD16 — golden acceptance (commission §22)
# ---------------------------------------------------------------------------


class TestM4Golden(unittest.TestCase):
    def test_gold01_authored_error_stage_parses(self):
        """GOLD01 — the authored ERROR stage anchor parses and the handler
        carries stage_type "error" in the AST."""
        parsed = parse_chord_text(HANDLED_TERMINATED)
        scena_decl = next(d for d in parsed["declarations"] if d.get("type") == "scena")
        stages_container = next(b for b in scena_decl["body"] if "stages" in b)
        handler = next(s for s in stages_container["stages"] if s["name"] == "HandleFailure")
        self.assertEqual(handler["stage_type"], "error")
        tool_stage = next(s for s in stages_container["stages"] if s["name"] == "Try")
        self.assertEqual(tool_stage["stage_type"], "tool")

    def test_gold02_file_ir_carries_error_anchor(self):
        """GOLD02 — the ERROR anchor survives into the FileIR with slugged
        stage identities and slug-resolved transitions."""
        _, effective = _effective_ir(HANDLED_TERMINATED)  # builds file_ir internally
        # Rebuild the file IR directly for slug assertions.
        file_ir = IRBuilder().build_file_ir(parse_chord_text(HANDLED_TERMINATED))
        scena_ir = next(iter(file_ir.scenas.values()))
        self.assertEqual(sorted(scena_ir.stages.keys()), ["end__2", "handlefailure__1", "try__0"])
        self.assertEqual(scena_ir.stages["try__0"].stage_type, "tool")
        self.assertEqual(scena_ir.stages["handlefailure__1"].stage_type, "error")
        try_transitions = scena_ir.stages["try__0"].transitions
        # HANDLED_TERMINATED's Try stage carries only the authored on_error
        # transition; the handler terminates the execution, so there is no
        # goto End in this fixture.
        self.assertEqual(
            [(t.kind, t.target_stage) for t in try_transitions],
            [("on_error", "handlefailure__1")],
        )
        # The handler itself introduces no outgoing transitions.
        self.assertEqual(scena_ir.stages["handlefailure__1"].transitions, [])

    def test_gold03_effective_ir_preserves_stage_type(self):
        """GOLD03 — EffectiveIR preserves the ERROR stage type on StageIR
        objects (attribute carriage, not dict degradation)."""
        _, effective = _effective_ir(HANDLED_TERMINATED)
        stages = effective.stages
        self.assertEqual(type(stages["handlefailure__1"]).__name__, "StageIR")
        self.assertEqual(stages["try__0"].stage_type, "tool")
        self.assertEqual(stages["handlefailure__1"].stage_type, "error")
        self.assertEqual(stages["end__2"].stage_type, "custom")

    def test_gold04_canonical_scena_materialises_error_stage(self):
        """GOLD04 — canonical Scena materialises an ERROR stage whose config
        carries the authored binding declarations."""
        canonical = chord_to_scena(HANDLED_TERMINATED)
        self.assertEqual(canonical.entry_stage, "stage_Try")
        handler = next(s for s in canonical.stages if s.id == "stage_HandleFailure")
        self.assertEqual(handler.type, "error")
        self.assertEqual(handler.config["kind"], "error")
        decl_names = [d["name"] for d in handler.config["binding_decls"]]
        self.assertEqual(decl_names, ["note"])

    def test_gold05_plan_error_transition_targets_handler(self):
        """GOLD05 — the ExecutablePlan carries the error-predicate transition
        from the tool stage to the handler stage."""
        plan, _, _ = run_plan(HANDLED_TERMINATED, "trace-m4-g05")
        error_transitions = [
            t for t in plan.transition_graph["stage_Try"] if t.predicate_ir.kind == "error"
        ]
        self.assertEqual(len(error_transitions), 1)
        self.assertEqual(error_transitions[0].to_stage_id, "stage_HandleFailure")

    def test_gold06_error_root_binding_resolves(self):
        """GOLD06 — ``let code = error.code`` resolves through the error root
        and the resolved lexical channel becomes the authorised fallback
        output (Model A' bindings-fallback branch)."""
        result, journals, _, _ = run_error_stage(
            {}, incoming=dict(GOOD_ERROR), binding_decls=[_decl("code", _ref(["error", "code"]))]
        )
        self.assertEqual(result.status, "handled_error")
        self.assertEqual(result.outputs["fallback"], {"code": "runtime.tool.execution_failed"})
        resolved = [
            event
            for event in result.events
            if event["event_kind"] == "binding_resolved"
            and (event.get("metadata") or {}).get("reference") == "error.code"
        ]
        self.assertEqual(len(resolved), 1)
        self.assertEqual(resolved[0]["metadata"]["root"], "error")
        self.assertEqual(resolved[0]["metadata"]["governance_outcome"], "allowed")
        let_resolved = [
            event
            for event in result.events
            if event["event_kind"] == "binding_resolved"
            and (event.get("metadata") or {}).get("provenance") == "lexical_binding"
        ]
        self.assertEqual(len(let_resolved), 1)
        self.assertEqual(let_resolved[0]["metadata"]["binding"], "code")
        self.assertEqual(let_resolved[0]["metadata"]["value"], "runtime.tool.execution_failed")

    def test_gold07_original_diagnostic_identity_preserved(self):
        """GOLD07 — the WS-7 original diagnostic identity carried in the
        invoker error metadata survives into the classified record."""
        result, journals, _, _ = run_error_stage({}, incoming=dict(GOOD_ERROR))
        self.assertEqual(result.status, "handled_error")
        payload = classified_payload(journals)
        self.assertEqual(payload["original_error_code"], "TOOL-E-42")
        self.assertNotIn("original_code_absent_reason", payload)

    def test_gold08_handled_and_continued(self):
        """GOLD08 — handled-and-continued: the handler's goto continues to
        End and the run terminates gracefully with the canonical errors
        preserved (never converted to success)."""
        plan, result, _ = run_plan(HANDLED_CONTINUED, "trace-m4-g08")
        self.assertEqual(result.status, "terminated")
        self.assertEqual(result.final_stage_id, "stage_End")
        self.assertEqual(result.termination_reason, "no_outgoing_transitions")
        self.assertEqual(
            [error["code"] for error in result.canonical_errors],
            ["runtime.tool.execution_failed", "runtime.tool.execution_failed"],
        )

    def test_gold09_handled_and_terminated(self):
        """GOLD09 — handled-and-terminated: the handler without outgoing
        transitions terminates at the handler stage, failed-but-complete."""
        plan, result, _ = run_plan(HANDLED_TERMINATED, "trace-m4-g09")
        self.assertEqual(result.status, "terminated")
        self.assertEqual(result.final_stage_id, "stage_HandleFailure")
        self.assertEqual(result.termination_reason, "no_outgoing_transitions")
        self.assertTrue(result.canonical_errors)

    def test_gold10_unhandled_terminal_failure(self):
        """GOLD10 — unhandled error propagates to the existing terminal error
        boundary with reason unhandled_error."""
        plan, result, _ = run_plan(UNHANDLED, "trace-m4-g10")
        self.assertEqual(result.status, "error")
        self.assertEqual(result.final_stage_id, "stage_Try")
        self.assertEqual(result.termination_reason, "unhandled_error")
        self.assertEqual(
            [error["code"] for error in result.canonical_errors],
            ["runtime.tool.execution_failed"],
        )

    def test_gold11_handled_journal_record_kinds(self):
        """GOLD11 — the handled path journals error_raised,
        transition_selected and error_classified (and no termination record —
        the run terminated through normal no-outgoing-transitions completion)."""
        run_plan(HANDLED_CONTINUED, "trace-m4-g11")
        records = _error_terminations(journals_for("trace-m4-g11"))
        self.assertEqual(
            [record.event_kind for record in records],
            ["error_raised", "transition_selected", "error_classified"],
        )

    def test_gold12_deterministic_transition_selection(self):
        """GOLD12 — with distinct authored priorities the router deterministically
        selects the priority-1 target (authored-order precedence, no ambiguity)."""
        router = DefaultTransitionRouter(predicate_evaluator=RecordingPredicateEvaluator())
        err = canonical_error(
            code="runtime.tool.failed", message="x", origin="tool_invoker", metadata={}
        )
        plan = ExecutablePlan(
            entry_stage_id="s1",
            stages_by_id={
                "s1": ExecutableStage(stage_id="s1", stage_kind="tool", payload={}),
                "h1": ExecutableStage(stage_id="h1", stage_kind="error", payload={}),
                "h2": ExecutableStage(stage_id="h2", stage_kind="error", payload={}),
            },
            transition_graph={
                "s1": (
                    ExecutableTransition(
                        transition_id="s1:e:0", from_stage_id="s1", to_stage_id="h1",
                        predicate_ir=PredicateIR(kind="error"), priority=5,
                    ),
                    ExecutableTransition(
                        transition_id="s1:e:1", from_stage_id="s1", to_stage_id="h2",
                        predicate_ir=PredicateIR(kind="error"), priority=1,
                    ),
                ),
                "h1": (),
                "h2": (),
            },
            stage_policies={},
            tool_policies={},
        )
        step = router.route(
            context=runtime_context("trace-m4-g12"),
            plan=plan,
            state=RuntimeState(current_stage_id="s1"),
            stage_result=StageResult(status="error", errors=[err]),
        )
        self.assertEqual(step.kind, "next_stage")
        self.assertEqual(step.next_stage_id, "h2")
        self.assertEqual(step.routing_metadata["effective_priority"], 1)
        self.assertEqual(step.routing_metadata["selection_reason"], "authored_order_precedence")

    def test_gold13_double_run_determinism(self):
        """GOLD13 — two executions with distinct identities produce identical
        outcomes (no cross-run state, deterministic handling)."""
        _, result_a, _ = run_plan(HANDLED_CONTINUED, "trace-m4-g13a")
        _, result_b, _ = run_plan(HANDLED_CONTINUED, "trace-m4-g13b")
        self.assertEqual(result_a.status, result_b.status)
        self.assertEqual(result_a.final_stage_id, result_b.final_stage_id)
        self.assertEqual(result_a.termination_reason, result_b.termination_reason)
        self.assertEqual(
            [error["code"] for error in result_a.canonical_errors],
            [error["code"] for error in result_b.canonical_errors],
        )
        self.assertEqual(
            result_a.accumulated_outputs["stage_HandleFailure"]["fallback"],
            result_b.accumulated_outputs["stage_HandleFailure"]["fallback"],
        )

    def test_gold14_classified_record_versioned_and_integrity_verified(self):
        """GOLD14 — the classified record carries the handled/admitted
        disposition under the versioned schema with a verified digest."""
        run_plan(HANDLED_CONTINUED, "trace-m4-g14")
        journal = journals_for("trace-m4-g14")[0]
        record = _single(journals_for("trace-m4-g14"), "error_classified")
        payload = dict(record.payload)
        self.assertEqual(payload["handling_disposition"], "handled")
        self.assertEqual(payload["governance_disposition"], "admitted")
        self.assertEqual(payload["schema_version"], WS7_ERROR_TERMINATION_SCHEMA_VERSION)
        self.assertEqual(record.record_version, 1)
        self.assertEqual(record.record_digest, output_digest(payload))
        self.assertTrue(journal.verify_error_termination_integrity(record))

    def test_gold15_recorded_replay_without_reinvocation(self):
        """GOLD15 — reconstruction of the recorded classification makes ZERO
        provider/tool calls and reproduces the recorded payload exactly."""
        run_plan(HANDLED_CONTINUED, "trace-m4-g15")
        journal = journals_for("trace-m4-g15")[0]
        record = _single(journals_for("trace-m4-g15"), "error_classified")
        with _zero_call_spies():
            reconstructed = journal.reconstruct_error_termination(record)
        self.assertEqual(dict(reconstructed), dict(record.payload))
        self.assertEqual(reconstructed["handling_disposition"], "handled")

    def test_gold16_existing_language_preservation_micros(self):
        """GOLD16 — WS-7 legacy error-fallback pattern, D2 lexical binding,
        M1 governance evidence, M2 immutable publication and M3 bounded
        iteration all still execute through the shared runtime."""
        # (1) WS-7 x542a legacy fallback pattern — unchanged behaviour.
        result, journals, _, _ = run_error_stage(
            {
                "recovery_strategy": "fallback",
                "fallback_output_bindings": {
                    "message": {"source": "literal", "value": "retry later"}
                },
            },
            incoming={
                "code": "runtime.tool.failed",
                "message": "tool failed",
                "origin": "tool_invoker",
                "severity": "error",
            },
        )
        self.assertEqual(result.status, "handled_error")
        self.assertEqual(result.outputs["fallback"]["message"], "retry later")
        self.assertIn(
            "error_handled", [event["event_kind"] for event in result.events]
        )

        # (2) D2 immutable lexical binding through the tool-stage executor.
        d2_payload = _m3_payload(
            tool_ids=("greet",),
            invocations=[_inv("greet", {"name": "x"})],
            binding_decls=[_decl("v", _str("hello"))],
        )
        d2_result, _, _ = _m3_micro_run(d2_payload, trace_id="trace-m4-g16-d2")
        self.assertTrue(_binding_evidence(d2_result))

        # (3) M1 governance evidence micro.
        _, m1_journals = m1_run(
            "trace-m4-g16-m1",
            m1_tool_stage({"value": "${inputs.user.name}"}),
            initial_payload=m1_governed_payload(m1_full_policy()),
        )
        self.assertTrue(m1_evidence(m1_journals))

        # (4) M2 immutable publication micro — full source still lowers.
        _, m2_effective = _m2_micro_effective_ir()
        self.assertIn("t__0", m2_effective.stages)

        # (5) M3 bounded foreach micro — two items, two invocations, success.
        m3_payload = _m3_payload(
            foreach_blocks=[
                _foreach_block("item", _COLL, [_inv("greet", {"name": "x"})])
            ],
            tool_ids=("greet",),
        )
        m3_result, _, _ = _m3_micro_run(
            m3_payload,
            accumulated={"src": {"items": [{"title": "T0"}, {"title": "T1"}]}},
            trace_id="trace-m4-g16-m3",
        )
        self.assertEqual(m3_result.status, "success")
        # Live-captured event carriage: the two-item collection resolves once,
        # binds an immutable per-iteration item for ordinals 0 and 1, and
        # invokes the governed tool once per iteration.
        events = m3_result.events
        self.assertEqual(events[0]["event_kind"], "stage_start")
        collection_refs = [
            event
            for event in events
            if event["event_kind"] == "binding_resolved"
            and (event.get("metadata") or {}).get("reference") == "stages.src.items"
        ]
        self.assertEqual(len(collection_refs), 1)
        item_bindings = [
            event
            for event in events
            if event["event_kind"] == "binding_resolved"
            and (event.get("metadata") or {}).get("provenance") == "foreach_item"
        ]
        self.assertEqual(
            [(event["metadata"]["iteration_ordinal"], event["metadata"]["item_identity"])
             for event in item_bindings],
            [(0, "0"), (1, "1")],
        )
        self.assertEqual(
            [event["metadata"]["value"] for event in item_bindings],
            [{"title": "T0"}, {"title": "T1"}],
        )
        tool_invocations = [
            event for event in events if event["event_kind"] == "tool_invocation"
        ]
        self.assertEqual(len(tool_invocations), 2)
        self.assertEqual(events[-1]["event_kind"], "stage_end")
        self.assertEqual(events[-1]["metadata"]["status"], "success")


# ---------------------------------------------------------------------------
# DARK01..DARK20 — dark acceptance (commission §23)
# ---------------------------------------------------------------------------


class TestM4Dark(unittest.TestCase):
    def test_dark01_governance_refusal_not_interceptable(self):
        """DARK01 — a governance-refused error terminates at the tool stage
        with reason policy_violation; the handler is never entered and the
        refusal classification is recorded."""
        plan, result, _ = run_plan(
            REFUSAL_SOURCE, "trace-m4-d01", code="runtime.policy.tool_disallowed"
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(result.final_stage_id, "stage_Try")
        self.assertEqual(result.termination_reason, "policy_violation")
        self.assertEqual(
            [error["code"] for error in result.canonical_errors],
            ["runtime.policy.tool_disallowed"],
        )
        self.assertNotIn("stage_HandleFailure", result.accumulated_outputs)
        records = _error_terminations(journals_for("trace-m4-d01"))
        kinds = [record.event_kind for record in records]
        self.assertIn("error_raised", kinds)
        self.assertIn("termination", kinds)
        self.assertNotIn("error_classified", kinds)
        termination = _single(journals_for("trace-m4-d01"), "termination")
        self.assertEqual(termination.payload["handling_disposition"], "refused")
        self.assertEqual(termination.payload["governance_disposition"], "refused")

    def test_dark02_critical_policy_error_refused_at_executor(self):
        """DARK02 — a critical-severity incoming error is classified
        refused/refused by the existing executor and never handled as success."""
        result, journals, _, _ = run_error_stage(
            {},
            incoming={
                "code": "runtime.tool.failed",
                "message": "critical failure",
                "origin": "tool_invoker",
                "severity": "critical",
            },
        )
        self.assertEqual(result.status, "error")
        payload = classified_payload(journals)
        self.assertEqual(payload["handling_disposition"], "refused")
        self.assertEqual(payload["governance_disposition"], "refused")

    def test_dark03_unknown_error_stage_target_rejected(self):
        """DARK03 — an on_error transition to a non-existent stage fails
        loudly at canonical materialisation."""
        bad = source(
            """  stage Try : tool {
    tool greet(value: "x", provider_id: "probe@0.1.0")
    on_error NoSuchStage
  }
  stage End {}
"""
        )
        with self.assertRaises(ChordIRError) as ctx:
            chord_to_scena(bad)
        self.assertIn("transition references unknown stage", str(ctx.exception))

    def test_dark04_error_stage_body_gates(self):
        """DARK04 — error-stage bodies fail closed on invocations,
        conditionals, foreach blocks and with blocks (builder gate + validator
        belt); a let-only body builds cleanly."""
        # (1) invocation in an error-stage body. chord_to_scena wraps the
        # builder's ValueError into the typed ChordIRError carrier.
        with self.assertRaises(ChordIRError) as ctx:
            chord_to_scena(
                source(
                    """  stage Try : tool {
    tool greet(value: "x", provider_id: "probe@0.1.0")
    on_error HandleFailure
  }
  stage HandleFailure : error {
    tool greet(value: "x", provider_id: "probe@0.1.0")
  }
  stage End {}
"""
                )
            )
        self.assertIn("scena.stage.error_stage_body_disallowed", str(ctx.exception))

        # (2) conditional in an error-stage body. The branch body carries a
        # legal invocation (goto is excluded from branch bodies at grammar
        # level by the pre-existing LANG-D07 contract); the conditional and
        # its invocation are both refused by the builder gate.
        with self.assertRaises(ChordIRError) as ctx:
            chord_to_scena(
                source(
                    """  stage Try : tool {
    tool greet(value: "x", provider_id: "probe@0.1.0")
    on_error HandleFailure
  }
  stage HandleFailure : error {
    if inputs.flag {
      tool greet(value: "x", provider_id: "probe@0.1.0")
    }
  }
  stage End {}
"""
                )
            )
        self.assertIn("scena.stage.error_stage_body_disallowed", str(ctx.exception))

        # (3) foreach block in an error-stage body.
        with self.assertRaises(ChordIRError) as ctx:
            chord_to_scena(
                source(
                    """  stage Try : tool {
    tool greet(value: "x", provider_id: "probe@0.1.0")
    on_error HandleFailure
  }
  stage HandleFailure : error {
    for each item, i in inputs.list {
      let v = item
    }
  }
  stage End {}
"""
                )
            )
        self.assertIn("scena.stage.error_stage_body_disallowed", str(ctx.exception))

        # (4) with block in an error-stage body. The with body carries a
        # legal invocation (with-block bodies admit invocations only —
        # pre-existing accepted M3 grammar); the with block and its
        # invocation are both refused by the builder gate.
        with self.assertRaises(ChordIRError) as ctx:
            chord_to_scena(
                source(
                    """  stage Try : tool {
    tool greet(value: "x", provider_id: "probe@0.1.0")
    on_error HandleFailure
  }
  stage HandleFailure : error {
    with all {
      tool greet(value: "x", provider_id: "probe@0.1.0")
    }
  }
  stage End {}
"""
                )
            )
        self.assertIn("scena.stage.error_stage_body_disallowed", str(ctx.exception))

        # Validator belt: a mutated valid ScenaIR is rejected with exactly one
        # typed issue at the populated field path.
        parsed_ok = parse_chord_text(HANDLED_TERMINATED)
        valid_scena = next(iter(IRBuilder().build_file_ir(parsed_ok).scenas.values()))
        valid_scena.stages["handlefailure__1"].invocations.append(
            InvocationIR(kind="tool", target="extra_work")
        )
        with self.assertRaises(IRScenaValidationError) as ctx:
            IRValidator().validate_scena(valid_scena)
        issues = [(issue.code, issue.path) for issue in ctx.exception.issues]
        self.assertEqual(
            issues, [("scena.stage.error_stage_body_disallowed", "scena.stages[handlefailure__1].invocations")]
        )

        # Let-only bodies build cleanly through the whole pathway.
        canonical = chord_to_scena(HANDLED_TERMINATED)
        self.assertEqual(canonical.entry_stage, "stage_Try")

    def test_dark05_missing_error_context_fails_typed(self):
        """DARK05 — executing an error stage with no incoming error context
        yields the pre-existing typed missing-context classification."""
        result, _, _, _ = run_error_stage({})
        self.assertEqual(result.status, "handled_error")
        self.assertEqual(
            [error["code"] for error in result.errors], ["runtime.stage.missing_error_context"]
        )

    def test_dark06_non_runtime_canonical_code_rejected(self):
        """DARK06 — the error-termination record builder rejects non-runtime
        canonical codes and the taxonomy classifies unknown codes as absent."""
        with self.assertRaises(ValueError) as ctx:
            error_termination_record(
                execution_id="trace-m4-d06",
                stage_id="stage_Try",
                invocation_index=0,
                event_kind="error_raised",
                event_sequence=0,
                canonical_error_code="tool.failed_plain",
                severity="error",
                origin_subsystem="tool",
                origin_execution_scope="tool",
                causal_chain_reference="error-origin:tool:tool.failed_plain:stage_Try",
                original_error_code="TOOL-E-42",
            )
        self.assertIn("runtime.* canonical vocabulary", str(ctx.exception))
        self.assertIsNone(taxonomy_entry_for_code("not.a.real.code"))

    def _assert_parse_error(self, body: str):
        with self.assertRaises(ChordParseError):
            parse_chord_text(
                source(
                    f"""  stage Try : tool {{
    tool greet(value: "x", provider_id: "probe@0.1.0")
    on_error HandleFailure
  }}
  stage HandleFailure : error {{
{body}
  }}
  stage End {{}}
"""
                )
            )

    def test_dark07_try_catch_rejected(self):
        """DARK07 — block-scoped try/catch handler syntax remains rejected
        (reserved for future DX/RC, no lexical-handler implementation)."""
        self._assert_parse_error("    try {\n      let x = 1\n    } catch (e) {\n      let y = 2\n    }")

    def test_dark08_finally_rejected(self):
        """DARK08 — lexical finally blocks remain rejected."""
        self._assert_parse_error("    finally {\n      let x = 1\n    }")

    def test_dark09_catch_clause_rejected(self):
        """DARK09 — a bare catch(e) clause remains rejected."""
        self._assert_parse_error("    catch (e) {\n      let y = 2\n    }")

    def test_dark10_retry_strategy_unsupported(self):
        """DARK10 — recovery_strategy "retry" fails closed at the existing
        executor and the authorised retry surface remains byte-unchanged."""
        result, journals, _, _ = run_error_stage(
            {"recovery_strategy": "retry"}, incoming=dict(GOOD_ERROR)
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(
            [error["code"] for error in result.errors],
            ["runtime.stage.recovery_strategy_unsupported"],
        )
        self.assertFalse(_records_of_kind(journals, "error_classified"))
        self.assertTrue(RETRY_SURFACE_PATH.exists())
        self.assertEqual(
            hashlib.sha256(RETRY_SURFACE_PATH.read_bytes()).hexdigest(),
            RETRY_SURFACE_DIGEST,
        )

    def test_dark11_restart_strategy_unsupported(self):
        """DARK11 — recovery_strategy "restart" fails closed (no restart
        machinery exists; Pause #12)."""
        result, _, _, _ = run_error_stage(
            {"recovery_strategy": "restart"}, incoming=dict(GOOD_ERROR)
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(
            [error["code"] for error in result.errors],
            ["runtime.stage.recovery_strategy_unsupported"],
        )

    def test_dark12_recovery_snapshot_resume_strategies_unsupported(self):
        """DARK12 — recovery, snapshot and resume strategies all fail closed
        at the closed vocabulary gate."""
        for strategy in ("recovery", "snapshot", "resume"):
            result, _, _, _ = run_error_stage(
                {"recovery_strategy": strategy}, incoming=dict(GOOD_ERROR)
            )
            self.assertEqual(result.status, "error", strategy)
            self.assertEqual(
                [error["code"] for error in result.errors],
                ["runtime.stage.recovery_strategy_unsupported"],
                strategy,
            )

    def test_dark13_no_fabricated_classification_on_unhandled(self):
        """DARK13 — an unhandled run records error_raised and termination but
        NEVER an error_classified record (no fabricated evidence)."""
        run_plan(UNHANDLED, "trace-m4-d13")
        records = _error_terminations(journals_for("trace-m4-d13"))
        kinds = [record.event_kind for record in records]
        self.assertIn("error_raised", kinds)
        self.assertIn("termination", kinds)
        self.assertNotIn("error_classified", kinds)
        self.assertNotIn("transition_selected", kinds)

    def test_dark14_incoming_error_evidence_not_mutated(self):
        """DARK14 — the executor does not mutate the incoming error evidence
        and the original diagnostic identity is never overwritten."""
        result, journals, snapshot, after = run_error_stage({}, incoming=dict(GOOD_ERROR))
        self.assertEqual(snapshot, after)
        payload = classified_payload(journals)
        self.assertEqual(payload["original_error_code"], "TOOL-E-42")

    def test_dark15_ambiguous_transition_fails_explicitly(self):
        """DARK15 — two same-priority error transitions terminate explicitly
        with the typed ambiguity classification rather than guessing."""
        router = DefaultTransitionRouter(predicate_evaluator=RecordingPredicateEvaluator())
        err = canonical_error(
            code="runtime.tool.failed", message="x", origin="tool_invoker", metadata={}
        )
        plan = ExecutablePlan(
            entry_stage_id="s1",
            stages_by_id={
                "s1": ExecutableStage(stage_id="s1", stage_kind="tool", payload={}),
                "h1": ExecutableStage(stage_id="h1", stage_kind="error", payload={}),
                "h2": ExecutableStage(stage_id="h2", stage_kind="error", payload={}),
            },
            transition_graph={
                "s1": (
                    ExecutableTransition(
                        transition_id="s1:e:0", from_stage_id="s1", to_stage_id="h1",
                        predicate_ir=PredicateIR(kind="error"), priority=0,
                    ),
                    ExecutableTransition(
                        transition_id="s1:e:1", from_stage_id="s1", to_stage_id="h2",
                        predicate_ir=PredicateIR(kind="error"), priority=0,
                    ),
                ),
                "h1": (),
                "h2": (),
            },
            stage_policies={},
            tool_policies={},
        )
        step = router.route(
            context=runtime_context("trace-m4-d15"),
            plan=plan,
            state=RuntimeState(current_stage_id="s1"),
            stage_result=StageResult(status="error", errors=[err]),
        )
        self.assertEqual(step.kind, "terminate_error")
        self.assertEqual(step.termination_reason, "normal")
        error = step.termination_payload["error"]
        self.assertEqual(error["code"], "runtime.router.termination_error")
        metadata = error["metadata"]
        self.assertEqual(metadata["transition_ids"], ("s1:e:0", "s1:e:1"))
        self.assertEqual(
            metadata["validation_kind"], "ambiguous_error_transition_priority"
        )
        self.assertEqual(metadata["stage_id"], "s1")

    def test_dark16_missing_recorded_evidence_fails_typed(self):
        """DARK16 — reconstruction of never-recorded evidence fails typed; no
        fabricated acceptance (F33 mirror on the M4 record builder)."""
        journal = AcceptedOutputJournal("trace-m4-d16")
        journal.record_error_termination(_built_record("trace-m4-d16"))
        missing = _built_record(
            "trace-m4-d16",
            event_kind="termination",
            termination_kind="terminate_error",
            termination_reason="unhandled_error",
            event_sequence=99,
        )
        with self.assertRaises(ValueError):
            journal.reconstruct_error_termination(missing)

    def test_dark17_tampered_and_conflicting_records_rejected(self):
        """DARK17 — a tampered payload fails write-time digest verification
        (F22 mirror) and a conflicting reconstruction raises
        JournalConflictError (F34 mirror)."""
        # F22: tampered write rejected.
        journal = AcceptedOutputJournal("trace-m4-d17a")
        tampered = _built_record("trace-m4-d17a")
        payload = dict(tampered.payload)
        payload["severity"] = "critical"
        forged = ErrorTerminationRecord(
            execution_id=tampered.execution_id,
            stage_id=tampered.stage_id,
            invocation_index=tampered.invocation_index,
            event_kind=tampered.event_kind,
            event_sequence=tampered.event_sequence,
            record_digest=tampered.record_digest,
            payload=payload,
        )
        with self.assertRaises(ValueError):
            journal.record_error_termination(forged)
        self.assertEqual(journal.error_termination_records(), [])

        # F34: conflicting reconstruction rejected.
        journal = AcceptedOutputJournal("trace-m4-d17b")
        journal.record_error_termination(_built_record("trace-m4-d17b"))
        stored = _single(journal.error_termination_records(), "error_raised") if False else journal.error_termination_records()[0]
        conflicting_payload = dict(dict(stored.payload), severity="critical")
        conflicting = ErrorTerminationRecord(
            execution_id=stored.execution_id,
            stage_id=stored.stage_id,
            invocation_index=stored.invocation_index,
            event_kind=stored.event_kind,
            event_sequence=stored.event_sequence,
            record_digest=output_digest(dict(conflicting_payload)),
            payload=conflicting_payload,
        )
        with self.assertRaises(JournalConflictError):
            journal.reconstruct_error_termination(conflicting)

    def test_dark18_cross_execution_replay_substitution_rejected(self):
        """DARK18 — a record built for execution A cannot be recorded into
        execution B's journal (F24 mirror)."""
        journal_a = AcceptedOutputJournal("trace-m4-d18a")
        journal_a.record_error_termination(_built_record("trace-m4-d18a"))
        journal_b = AcceptedOutputJournal("trace-m4-d18b")
        foreign = journal_a.error_termination_records()[0]
        with self.assertRaises(ValueError):
            journal_b.record_error_termination(foreign)
        self.assertEqual(len(journal_a.error_termination_records()), 1)
        self.assertEqual(journal_b.error_termination_records(), [])

    def test_dark19_zero_provider_tool_reinvocation_during_replay(self):
        """DARK19 — reconstruction makes ZERO provider dispatches and ZERO
        tool invocations (F31 mirror on an M4 handled run)."""
        run_plan(HANDLED_CONTINUED, "trace-m4-d19")
        journal = journals_for("trace-m4-d19")[0]
        record = _single(journals_for("trace-m4-d19"), "error_classified")
        with _zero_call_spies():
            reconstructed = journal.reconstruct_error_termination(record)
        self.assertEqual(dict(reconstructed), dict(record.payload))

    def test_dark20_zero_registry_csp_rediscovery_during_replay(self):
        """DARK20 — reconstruction makes ZERO Registry/CSP rediscovery calls
        (F32 mirror on an M4 handled run)."""
        run_plan(HANDLED_CONTINUED, "trace-m4-d20")
        journal = journals_for("trace-m4-d20")[0]
        record = _single(journals_for("trace-m4-d20"), "error_classified")
        with mock.patch.object(
            DefaultProviderAdapter,
            "resolve_capabilities",
            side_effect=AssertionError("Registry/CSP rediscovery during reconstruction"),
        ):
            reconstructed = journal.reconstruct_error_termination(record)
        self.assertEqual(dict(reconstructed), dict(record.payload))


# ---------------------------------------------------------------------------
# INT01..INT18 — integration acceptance (commission §24)
# ---------------------------------------------------------------------------


class TestM4Integration(unittest.TestCase):
    def test_int01_chord_source_parses(self):
        """INT01 — the authored Chord source parses."""
        parsed = parse_chord_text(HANDLED_CONTINUED)
        self.assertTrue(parsed["declarations"])

    def test_int02_ast_carries_error_anchor_and_transitions(self):
        """INT02 — the AST carries the stage_type anchor and authored
        transitions with authored-name targets."""
        parsed = parse_chord_text(HANDLED_CONTINUED)
        scena_decl = next(d for d in parsed["declarations"] if d.get("type") == "scena")
        stages_container = next(b for b in scena_decl["body"] if "stages" in b)
        stage = next(s for s in stages_container["stages"] if s["name"] == "Try")
        self.assertIn("stage_type", stage)
        self.assertIn("transitions", stage)
        self.assertEqual(
            [(t["kind"], t["target_stage"]) for t in stage["transitions"]],
            [("on_error", "HandleFailure"), ("goto", "End")],
        )

    def test_int03_file_ir_transitions_resolve_to_slugs(self):
        """INT03 — FileIR transitions resolve authored names to slugged
        stage identities."""
        file_ir = IRBuilder().build_file_ir(parse_chord_text(HANDLED_CONTINUED))
        scena_ir = next(iter(file_ir.scenas.values()))
        self.assertEqual(sorted(scena_ir.stages.keys()), ["end__2", "handlefailure__1", "try__0"])
        self.assertEqual(
            [(t.kind, t.target_stage) for t in scena_ir.stages["try__0"].transitions],
            [("on_error", "handlefailure__1"), ("goto", "end__2")],
        )
        self.assertEqual(
            [(t.kind, t.target_stage) for t in scena_ir.stages["handlefailure__1"].transitions],
            [("goto", "end__2")],
        )

    def test_int04_effective_ir_preserves_iteration(self):
        """INT04 — EffectiveIR preserves the ERROR stage type (StageIR)."""
        _, effective = _effective_ir(HANDLED_CONTINUED)
        self.assertEqual(effective.stages["handlefailure__1"].stage_type, "error")
        self.assertEqual(type(effective.stages["handlefailure__1"]).__name__, "StageIR")

    def test_int05_canonical_scena_materialisation(self):
        """INT05 — canonical Scena carries stage_ prefixed ids, ERROR type and
        error/always transition types with authored endpoints and indices."""
        canonical = chord_to_scena(HANDLED_CONTINUED)
        self.assertEqual(canonical.entry_stage, "stage_Try")
        self.assertEqual(
            [(s.id, s.type) for s in canonical.stages],
            [
                ("stage_Try", "tool"),
                ("stage_HandleFailure", "error"),
                ("stage_End", "custom"),
            ],
        )
        transitions = sorted(canonical.transitions, key=lambda t: (t.from_, t.index))
        on_error = next(t for t in transitions if t.metadata.values.get("kind") == "on_error")
        self.assertEqual(on_error.from_, "Try")
        self.assertEqual(on_error.to, "HandleFailure")
        self.assertEqual(on_error.type, "error")
        gotos = [t for t in transitions if t.metadata.values.get("kind") == "goto"]
        self.assertTrue(all(t.type == "always" for t in gotos))
        self.assertEqual([t.index for t in transitions], [0, 1, 2])

    def test_int06_runtime_plan_stage_kinds(self):
        """INT06 — the runtime plan dispatches the ERROR stage through the
        existing stage-kind carriage."""
        plan, _, _ = run_plan(HANDLED_CONTINUED, "trace-m4-i06")
        self.assertEqual(plan.stages_by_id["stage_Try"].stage_kind, "tool")
        self.assertEqual(plan.stages_by_id["stage_HandleFailure"].stage_kind, "error")
        self.assertEqual(plan.stages_by_id["stage_End"].stage_kind, "custom")

    def test_int07_on_error_transition_selects_handler(self):
        """INT07 — the existing ON_ERROR mechanism selects the authored
        handler on an eligible error."""
        plan, result, _ = run_plan(HANDLED_TERMINATED, "trace-m4-i07")
        self.assertEqual(result.final_stage_id, "stage_HandleFailure")

    def test_int08_error_root_binding_resolves_at_plan_level(self):
        """INT08 — error.* binding resolves through the handler and the
        resolved values materialise in the fallback outputs."""
        plan, result, _ = run_plan(HANDLED_CONTINUED, "trace-m4-i08")
        handler_outputs = result.accumulated_outputs["stage_HandleFailure"]
        self.assertEqual(
            sorted(handler_outputs.keys()), ["error", "fallback", "recovery_strategy"]
        )
        self.assertEqual(
            handler_outputs["fallback"],
            {"code": "runtime.tool.execution_failed", "note": "handled"},
        )

    def test_int09_governance_refusal_precedence(self):
        """INT09 — governance refusal precedes handling: the refused error
        terminates at the tool stage and the handler never executes."""
        plan, result, _ = run_plan(
            HANDLED_TERMINATED, "trace-m4-i09", code="runtime.policy.tool_disallowed"
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(result.final_stage_id, "stage_Try")
        self.assertEqual(result.termination_reason, "policy_violation")
        self.assertNotIn("stage_HandleFailure", result.accumulated_outputs)

    def test_int10_canonical_error_taxonomy(self):
        """INT10 — the accepted WS-7 canonical taxonomy classifies the
        scripted codes into their accepted families and categories."""
        tool_entry = taxonomy_entry_for_code("runtime.tool.execution_failed")
        self.assertEqual(tool_entry["family"], "provider_tool")
        self.assertEqual(tool_entry["category"], "tool_invocation")
        policy_entry = taxonomy_entry_for_code("runtime.policy.tool_disallowed")
        self.assertEqual(policy_entry["family"], "governance_admission")
        self.assertEqual(policy_entry["category"], "policy_enforcement")

    def test_int11_original_diagnostic_identity_in_plan_journals(self):
        """INT11 — the original diagnostic identity survives into the
        plan-level error_raised journal record."""
        run_plan(HANDLED_CONTINUED, "trace-m4-i11")
        raised = _single(journals_for("trace-m4-i11"), "error_raised")
        self.assertEqual(raised.payload["original_error_code"], "TOOL-E-42")

    def test_int12_failed_but_complete_termination(self):
        """INT12 — handled-and-terminated is a completed failed execution:
        terminated status with canonical errors preserved."""
        plan, result, _ = run_plan(HANDLED_TERMINATED, "trace-m4-i12")
        self.assertEqual(result.status, "terminated")
        self.assertEqual(result.final_stage_id, "stage_HandleFailure")
        self.assertTrue(result.canonical_errors)

    def test_int13_journal_integrity(self):
        """INT13 — every plan-level record is versioned, digest-verified and
        integrity-checkable under the accepted schema version."""
        run_plan(HANDLED_CONTINUED, "trace-m4-i13")
        journal = journals_for("trace-m4-i13")[0]
        for record in _error_terminations(journals_for("trace-m4-i13")):
            self.assertEqual(record.payload["schema_version"], WS7_ERROR_TERMINATION_SCHEMA_VERSION)
            self.assertEqual(record.record_version, 1)
            self.assertEqual(record.record_digest, output_digest(dict(record.payload)))
            self.assertTrue(journal.verify_error_termination_integrity(record))

    def test_int14_recorded_replay_reconstruction(self):
        """INT14 — recorded replay reconstructs the classified, transition
        and termination dispositions with exact payload equality."""
        run_plan(HANDLED_CONTINUED, "trace-m4-i14a")
        journal = journals_for("trace-m4-i14a")[0]
        classified = _single(journals_for("trace-m4-i14a"), "error_classified")
        reconstructed = journal.reconstruct_error_termination(classified)
        self.assertEqual(dict(reconstructed), dict(classified.payload))
        selected = _single(journals_for("trace-m4-i14a"), "transition_selected")
        reconstructed = journal.reconstruct_error_termination(selected)
        self.assertEqual(dict(reconstructed), dict(selected.payload))
        self.assertEqual(reconstructed["transition_reference"], "stage_Try:stage_HandleFailure:1")

        run_plan(UNHANDLED, "trace-m4-i14b")
        journal_b = journals_for("trace-m4-i14b")[0]
        termination = _single(journals_for("trace-m4-i14b"), "termination")
        reconstructed = journal_b.reconstruct_error_termination(termination)
        self.assertEqual(dict(reconstructed), dict(termination.payload))
        self.assertEqual(reconstructed["termination_kind"], "terminate_error")
        self.assertEqual(reconstructed["termination_reason"], "unhandled_error")

    def test_int15_zero_provider_tool_reinvocation(self):
        """INT15 — reconstruction of M4 evidence makes ZERO provider/tool
        reinvocations (spies fail loudly on any attempt)."""
        run_plan(HANDLED_TERMINATED, "trace-m4-i15")
        journal = journals_for("trace-m4-i15")[0]
        record = _single(journals_for("trace-m4-i15"), "error_classified")
        with _zero_call_spies():
            reconstructed = journal.reconstruct_error_termination(record)
        self.assertEqual(dict(reconstructed), dict(record.payload))

    def test_int16_zero_registry_csp_rediscovery(self):
        """INT16 — reconstruction makes ZERO Registry/CSP rediscovery calls."""
        run_plan(HANDLED_TERMINATED, "trace-m4-i16")
        journal = journals_for("trace-m4-i16")[0]
        record = _single(journals_for("trace-m4-i16"), "error_classified")
        with mock.patch.object(
            DefaultProviderAdapter,
            "resolve_capabilities",
            side_effect=AssertionError("Registry/CSP rediscovery during reconstruction"),
        ):
            reconstructed = journal.reconstruct_error_termination(record)
        self.assertEqual(dict(reconstructed), dict(record.payload))

    def test_int17_sutarti_delegated_execution_compatibility(self):
        """INT17 — the failing tool invocation rides the standard delegated
        ToolInvocationRequest carriage unchanged."""
        plan, result, invoker = run_plan(UNHANDLED, "trace-m4-i17")
        self.assertEqual(len(invoker.requests), 1)
        request = invoker.requests[0]
        self.assertEqual(type(request).__name__, "ToolInvocationRequest")
        self.assertEqual(request.call_kind, "tool")
        self.assertEqual(request.stage_id, "stage_Try")
        self.assertEqual(request.invocation_index, 0)
        self.assertEqual(request.persona_id, "Persona@Test")
        self.assertEqual(request.provider_id, "probe@0.1.0")
        self.assertEqual(request.tool_id, "greet")


# ---------------------------------------------------------------------------
# EH01..EH12 — error-handling acceptance (commission §25)
# ---------------------------------------------------------------------------


class TestM4ErrorHandling(unittest.TestCase):
    def test_eh01_existing_error_executor_reused(self):
        """EH01 — the authored handler executes through the EXISTING
        DefaultStageExecutor._execute_error_stage (spy on the real method)."""
        original = DefaultStageExecutor._execute_error_stage
        with mock.patch.object(
            DefaultStageExecutor, "_execute_error_stage", autospec=True, side_effect=original
        ) as spy:
            run_plan(HANDLED_TERMINATED, "trace-m4-eh01")
        self.assertGreaterEqual(spy.call_count, 1)

    def test_eh02_on_error_transition_semantics_preserved(self):
        """EH02 — the recorded transition selection preserves the existing
        ON_ERROR semantics: reference, effective priority and authored-order
        selection reason."""
        run_plan(HANDLED_CONTINUED, "trace-m4-eh02")
        selected = _single(journals_for("trace-m4-eh02"), "transition_selected")
        payload = dict(selected.payload)
        self.assertEqual(payload["transition_reference"], "stage_Try:stage_HandleFailure:1")
        self.assertEqual(payload["effective_priority"], 1)
        self.assertEqual(payload["selection_reason"], "authored_order_precedence")
        self.assertEqual(payload["origin_subsystem"], "router")

    def test_eh03_governance_refusal_uninterceptable(self):
        """EH03 — governance refusal stays uninterceptable at both the plan
        and executor layers (DARK01 + DARK02)."""
        plan, result, _ = run_plan(
            HANDLED_TERMINATED, "trace-m4-eh03a", code="runtime.policy.tool_disallowed"
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(result.final_stage_id, "stage_Try")
        self.assertNotIn("stage_HandleFailure", result.accumulated_outputs)
        result, journals, _, _ = run_error_stage(
            {},
            incoming={
                "code": "runtime.tool.failed",
                "message": "critical failure",
                "origin": "tool_invoker",
                "severity": "critical",
            },
        )
        self.assertEqual(result.status, "error")
        payload = classified_payload(journals)
        self.assertEqual(payload["handling_disposition"], "refused")
        self.assertEqual(payload["governance_disposition"], "refused")

    def test_eh04_handler_eligibility_preserved(self):
        """EH04 — non-policy eligible errors remain handler-eligible: the
        handled classification is recorded."""
        run_plan(HANDLED_CONTINUED, "trace-m4-eh04")
        payload = classified_payload(journals_for("trace-m4-eh04"))
        self.assertEqual(payload["handling_disposition"], "handled")

    def test_eh05_canonical_error_identity_preserved(self):
        """EH05 — the canonical error code is preserved in the classified
        record."""
        run_plan(HANDLED_CONTINUED, "trace-m4-eh05")
        payload = classified_payload(journals_for("trace-m4-eh05"))
        self.assertEqual(payload["canonical_error_code"], "runtime.tool.execution_failed")

    def test_eh06_original_diagnostic_identity_preserved(self):
        """EH06 — the original diagnostic identity survives at both the
        plan journal layer and the executor classification layer."""
        run_plan(HANDLED_CONTINUED, "trace-m4-eh06a")
        raised = _single(journals_for("trace-m4-eh06a"), "error_raised")
        self.assertEqual(raised.payload["original_error_code"], "TOOL-E-42")
        result, journals, _, _ = run_error_stage({}, incoming=dict(GOOD_ERROR))
        payload = classified_payload(journals)
        self.assertEqual(payload["original_error_code"], "TOOL-E-42")

    def test_eh07_error_binding_visibility_bounded(self):
        """EH07 — handler-visible diagnostics are bounded: the reserved
        __last_error__ channel is refused through the error-root binding path."""
        result, journals, _, _ = run_error_stage(
            {"recovery_strategy": "fallback"},
            incoming=dict(GOOD_ERROR),
            binding_decls=[_decl("x", _ref(["error", "__last_error__"]))],
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(
            [error["code"] for error in result.errors],
            ["runtime.policy.binding_reserved_key"],
        )
        refused = [
            event
            for event in result.events
            if event["event_kind"] == "binding_refused"
            and (event.get("metadata") or {}).get("governance_outcome") == "reserved_key_refused"
            and (event.get("metadata") or {}).get("reference") == "error.__last_error__"
        ]
        self.assertTrue(refused)

    def test_eh08_handled_and_continued_outcome(self):
        """EH08 — handled-and-continued: handler continue transition applies,
        default recovery_strategy stays terminate, overall outcome stays
        failed-but-terminated."""
        plan, result, _ = run_plan(HANDLED_CONTINUED, "trace-m4-eh08")
        handler_outputs = result.accumulated_outputs["stage_HandleFailure"]
        self.assertEqual(handler_outputs["recovery_strategy"], "terminate")
        self.assertEqual(result.status, "terminated")
        self.assertEqual(result.final_stage_id, "stage_End")

    def test_eh09_handled_and_terminated_outcome(self):
        """EH09 — handled-and-terminated: the handler terminates gracefully
        at the handler stage with the canonical errors preserved."""
        plan, result, _ = run_plan(HANDLED_TERMINATED, "trace-m4-eh09")
        handler_outputs = result.accumulated_outputs["stage_HandleFailure"]
        self.assertEqual(handler_outputs["recovery_strategy"], "terminate")
        self.assertEqual(result.status, "terminated")
        self.assertEqual(result.final_stage_id, "stage_HandleFailure")

    def test_eh10_failed_but_complete_outcomes(self):
        """EH10 — failed-but-complete is supported for both the handled
        termination path and the unhandled terminal boundary."""
        plan, result, _ = run_plan(HANDLED_TERMINATED, "trace-m4-eh10a")
        self.assertEqual(result.status, "terminated")
        self.assertTrue(result.canonical_errors)
        plan, result, _ = run_plan(UNHANDLED, "trace-m4-eh10b")
        self.assertEqual(result.status, "error")
        self.assertEqual(result.termination_reason, "unhandled_error")

    def test_eh11_no_automatic_restart_or_recovery(self):
        """EH11 — the recovery_strategy vocabulary stays closed: retry,
        restart, recovery, snapshot and resume all fail typed and the
        authorised retry surface remains byte-unchanged."""
        for strategy in ("retry", "restart", "recovery", "snapshot", "resume"):
            result, _, _, _ = run_error_stage(
                {"recovery_strategy": strategy}, incoming=dict(GOOD_ERROR)
            )
            self.assertEqual(result.status, "error", strategy)
            self.assertEqual(
                [error["code"] for error in result.errors],
                ["runtime.stage.recovery_strategy_unsupported"],
                strategy,
            )
        self.assertEqual(
            hashlib.sha256(RETRY_SURFACE_PATH.read_bytes()).hexdigest(),
            RETRY_SURFACE_DIGEST,
        )

    def test_eh12_journal_evidence_deterministic(self):
        """EH12 — double-run journal evidence is deterministic across distinct
        execution identities."""
        run_plan(HANDLED_CONTINUED, "trace-m4-eh12a")
        run_plan(HANDLED_CONTINUED, "trace-m4-eh12b")
        self.assertEqual(journal_signature("trace-m4-eh12a"), journal_signature("trace-m4-eh12b"))


# ---------------------------------------------------------------------------
# NORM01..NORM16 — normative addendum gates (addendum §13)
# ---------------------------------------------------------------------------


class TestM4Normative(unittest.TestCase):
    def test_norm01_on_error_final_disposition_role_documented(self):
        """NORM01 — on_error's final governed error-disposition boundary role
        is recorded as a binding module contract."""
        self.assertIn("final governed error-disposition boundary", ON_ERROR_FINAL_DISPOSITION_ROLE)
        self.assertIn("before terminal failure", ON_ERROR_FINAL_DISPOSITION_ROLE)
        self.assertIn("SHALL NOT", ON_ERROR_FINAL_DISPOSITION_ROLE)

    def test_norm02_stage_transition_semantics_preserved(self):
        """NORM02 — existing stage-transition semantics preserved (EH02)."""
        run_plan(HANDLED_CONTINUED, "trace-m4-n02")
        selected = _single(journals_for("trace-m4-n02"), "transition_selected")
        payload = dict(selected.payload)
        self.assertEqual(payload["transition_reference"], "stage_Try:stage_HandleFailure:1")
        self.assertEqual(payload["selection_reason"], "authored_order_precedence")

    def test_norm03_governance_refusal_non_interceptable(self):
        """NORM03 — governance refusal remains non-interceptable."""
        plan, result, _ = run_plan(
            HANDLED_TERMINATED, "trace-m4-n03a", code="runtime.policy.tool_disallowed"
        )
        self.assertEqual(result.status, "error")
        self.assertNotIn("stage_HandleFailure", result.accumulated_outputs)
        result, journals, _, _ = run_error_stage(
            {},
            incoming={
                "code": "runtime.tool.failed",
                "message": "critical failure",
                "origin": "tool_invoker",
                "severity": "critical",
            },
        )
        payload = classified_payload(journals)
        self.assertEqual(payload["handling_disposition"], "refused")
        self.assertEqual(payload["governance_disposition"], "refused")

    def test_norm04_existing_error_stage_execution_reused(self):
        """NORM04 — the existing ERROR-stage executor is reused (EH01)."""
        original = DefaultStageExecutor._execute_error_stage
        with mock.patch.object(
            DefaultStageExecutor, "_execute_error_stage", autospec=True, side_effect=original
        ) as spy:
            run_plan(HANDLED_TERMINATED, "trace-m4-n04")
        self.assertGreaterEqual(spy.call_count, 1)

    def test_norm05_handled_and_continued_classification(self):
        """NORM05 — handled-and-continued is classified as handled with the
        run terminated (not successful) at End."""
        run_plan(HANDLED_CONTINUED, "trace-m4-n05")
        payload = classified_payload(journals_for("trace-m4-n05"))
        self.assertEqual(payload["handling_disposition"], "handled")
        _, result, _ = run_plan(HANDLED_CONTINUED, "trace-m4-n05b")
        self.assertEqual(result.status, "terminated")
        self.assertEqual(result.final_stage_id, "stage_End")
        self.assertTrue(result.canonical_errors)

    def test_norm06_handled_and_terminated_classification(self):
        """NORM06 — handled-and-terminated is classified as handled with the
        run terminated at the handler stage."""
        run_plan(HANDLED_TERMINATED, "trace-m4-n06")
        payload = classified_payload(journals_for("trace-m4-n06"))
        self.assertEqual(payload["handling_disposition"], "handled")
        _, result, _ = run_plan(HANDLED_TERMINATED, "trace-m4-n06b")
        self.assertEqual(result.status, "terminated")
        self.assertEqual(result.final_stage_id, "stage_HandleFailure")

    def test_norm07_unhandled_terminal_classification(self):
        """NORM07 — unhandled terminal failure carries the unhandled
        disposition and records NO fabricated classification."""
        run_plan(UNHANDLED, "trace-m4-n07")
        termination = _single(journals_for("trace-m4-n07"), "termination")
        self.assertEqual(termination.payload["handling_disposition"], "unhandled")
        self.assertEqual(termination.payload["termination_kind"], "terminate_error")
        self.assertEqual(termination.payload["termination_reason"], "unhandled_error")
        self.assertFalse(_records_of_kind(journals_for("trace-m4-n07"), "error_classified"))
        _, result, _ = run_plan(UNHANDLED, "trace-m4-n07b")
        self.assertEqual(result.status, "error")
        self.assertEqual(result.termination_reason, "unhandled_error")

    def test_norm08_failed_but_complete_mapping(self):
        """NORM08 — the conceptual COMPLETED_FAILED classification maps onto
        the four accepted evidence surfaces (runtime status, canonical errors,
        preserved classified record, CLI outcome). No new state machine is
        introduced: the CLI surface for the same behaviour is demonstrated by
        the production fixture (NF08/INT18 — TestM4ProductionCli)."""
        plan, result, _ = run_plan(HANDLED_TERMINATED, "trace-m4-n08")
        # Surface 1: runtime result status is a terminated (complete) outcome.
        self.assertEqual(result.status, "terminated")
        # Surface 2: canonical errors preserved — failure is not erased (the
        # tool failure and the raised error both carry the same canonical code
        # on the handled-terminated path, matching GOLD09's live capture).
        self.assertEqual(
            [error["code"] for error in result.canonical_errors],
            ["runtime.tool.execution_failed", "runtime.tool.execution_failed"],
        )
        # Surface 3: the classified record is preserved integrity-checked.
        record = _single(journals_for("trace-m4-n08"), "error_classified")
        self.assertEqual(record.payload["handling_disposition"], "handled")
        self.assertTrue(
            journals_for("trace-m4-n08")[0].verify_error_termination_integrity(record)
        )
        # Surface 4: CLI outcome — see TestM4ProductionCli.test_nf08 (last_error
        # preserved, status terminated, no implicit restart).

    def test_norm09_handler_success_does_not_imply_execution_success(self):
        """NORM09 — a successfully executed ERROR stage never converts overall
        execution failure into success."""
        plan, result, _ = run_plan(HANDLED_TERMINATED, "trace-m4-n09")
        self.assertNotEqual(result.status, "success")
        self.assertTrue(result.canonical_errors)
        handler_outputs = result.accumulated_outputs["stage_HandleFailure"]
        self.assertEqual(handler_outputs["fallback"]["note"], "handled")

    def test_norm10_canonical_and_original_identity_xor(self):
        """NORM10 — canonical and original error identities are preserved,
        with the original-code XOR rule holding in both directions."""
        # Present: original code carried, no absent-reason.
        result, journals, _, _ = run_error_stage({}, incoming=dict(GOOD_ERROR))
        payload = classified_payload(journals)
        self.assertEqual(payload["canonical_error_code"], "runtime.tool.execution_failed")
        self.assertEqual(payload["original_error_code"], "TOOL-E-42")
        self.assertNotIn("original_code_absent_reason", payload)
        # Absent: absent-reason recorded, no original code.
        result, journals, _, _ = run_error_stage({}, incoming=dict(GOOD_ERROR_NO_ORIGINAL))
        payload = classified_payload(journals)
        self.assertEqual(payload["canonical_error_code"], "runtime.tool.execution_failed")
        self.assertNotIn("original_error_code", payload)
        self.assertEqual(payload["original_code_absent_reason"], "no_original_code_available")

    def test_norm11_termination_and_governance_evidence_preserved(self):
        """NORM11 — termination records preserve termination kind, reason and
        governance disposition."""
        run_plan(UNHANDLED, "trace-m4-n11")
        termination = _single(journals_for("trace-m4-n11"), "termination")
        payload = dict(termination.payload)
        self.assertEqual(payload["termination_kind"], "terminate_error")
        self.assertEqual(payload["termination_reason"], "unhandled_error")
        self.assertEqual(payload["governance_disposition"], "admitted")

    def test_norm12_no_implicit_restart_recovery_snapshot(self):
        """NORM12 — no implicit restart, recovery or snapshot: the closed
        strategy vocabulary fails typed for every recovery-adjacent value."""
        for strategy in ("retry", "restart", "recovery", "snapshot", "resume"):
            result, _, _, _ = run_error_stage(
                {"recovery_strategy": strategy}, incoming=dict(GOOD_ERROR)
            )
            self.assertEqual(result.status, "error", strategy)
            self.assertEqual(
                [error["code"] for error in result.errors],
                ["runtime.stage.recovery_strategy_unsupported"],
                strategy,
            )
        self.assertEqual(
            hashlib.sha256(RETRY_SURFACE_PATH.read_bytes()).hexdigest(),
            RETRY_SURFACE_DIGEST,
        )

    def test_norm13_recorded_replay_preserves_failed_outcome(self):
        """NORM13 — recorded replay preserves the failed outcome without
        reinvocation (GOLD15)."""
        run_plan(HANDLED_CONTINUED, "trace-m4-n13")
        journal = journals_for("trace-m4-n13")[0]
        record = _single(journals_for("trace-m4-n13"), "error_classified")
        with _zero_call_spies():
            reconstructed = journal.reconstruct_error_termination(record)
        self.assertEqual(dict(reconstructed), dict(record.payload))
        self.assertEqual(reconstructed["handling_disposition"], "handled")

    def test_norm14_existing_on_error_files_remain_executable(self):
        """NORM14 — existing on_error Chord files parse unchanged and the
        WS-7 legacy executor pattern executes with identical behaviour."""
        parsed = parse_chord_text(HANDLED_CONTINUED)
        scena_decl = next(d for d in parsed["declarations"] if d.get("type") == "scena")
        stages_container = next(b for b in scena_decl["body"] if "stages" in b)
        tool_stage = next(s for s in stages_container["stages"] if s["name"] == "Try")
        self.assertEqual(
            [t["kind"] for t in tool_stage["transitions"]], ["on_error", "goto"]
        )
        result, journals, _, _ = run_error_stage(
            {
                "recovery_strategy": "fallback",
                "fallback_output_bindings": {
                    "message": {"source": "literal", "value": "retry later"}
                },
            },
            incoming={
                "code": "runtime.tool.failed",
                "message": "tool failed",
                "origin": "tool_invoker",
                "severity": "error",
            },
        )
        self.assertEqual(result.status, "handled_error")
        self.assertEqual(result.outputs["fallback"]["message"], "retry later")

    def test_norm15_local_handler_coexistence_contract_recorded(self):
        """NORM15 — the future local-handler coexistence contract is recorded:
        coexist-not-replace plus mandatory no-local-handler equivalence."""
        self.assertIn("never replaces", FUTURE_LOCAL_HANDLER_COEXISTENCE_CONTRACT)
        self.assertIn("No-local-handler equivalence", FUTURE_LOCAL_HANDLER_COEXISTENCE_CONTRACT)
        self.assertIn("no migration", FUTURE_LOCAL_HANDLER_COEXISTENCE_CONTRACT)

    def test_norm16_dx_rc_structured_exception_reservation_recorded(self):
        """NORM16 — structured exception handling remains reserved for a
        future DX/RC commission and is not pre-staged by LE-M4."""
        self.assertIn("RESERVED", DX_RC_STRUCTURED_EXCEPTION_RESERVATION)
        self.assertIn("DX or RC", DX_RC_STRUCTURED_EXCEPTION_RESERVATION)


# ---------------------------------------------------------------------------
# NF01..NF12 — mandatory conformance fixtures (addendum §14)
# ---------------------------------------------------------------------------


class TestM4ConformanceFixtures(unittest.TestCase):
    def test_nf01_existing_on_error_source_parses_unchanged(self):
        """NF01 — an existing on_error source parses unchanged."""
        parsed = parse_chord_text(HANDLED_CONTINUED)
        self.assertTrue(parsed["declarations"])

    def test_nf02_existing_on_error_transition_selection_unchanged(self):
        """NF02 — existing on_error transition selection is unchanged (the
        WS-7 legacy x542a fallback pattern executes identically)."""
        result, journals, _, _ = run_error_stage(
            {
                "recovery_strategy": "fallback",
                "fallback_output_bindings": {
                    "message": {"source": "literal", "value": "retry later"}
                },
            },
            incoming={
                "code": "runtime.tool.failed",
                "message": "tool failed",
                "origin": "tool_invoker",
                "severity": "error",
            },
        )
        self.assertEqual(result.status, "handled_error")
        self.assertEqual(result.outputs["fallback"]["message"], "retry later")
        self.assertIn(
            "error_handled", [event["event_kind"] for event in result.events]
        )

    def test_nf03_authored_error_stage_handles_eligible_failure(self):
        """NF03 — the authored ERROR stage handles an eligible failure through
        the existing executor with a handled/admitted classification."""
        result, journals, _, _ = run_error_stage({}, incoming=dict(GOOD_ERROR))
        self.assertEqual(result.status, "handled_error")
        payload = classified_payload(journals)
        self.assertEqual(payload["handling_disposition"], "handled")
        self.assertEqual(payload["governance_disposition"], "admitted")

    def test_nf04_governance_refusal_bypass_rejected(self):
        """NF04 — a governance refusal cannot be bypassed by the handler."""
        plan, result, _ = run_plan(
            HANDLED_TERMINATED, "trace-m4-nf04", code="runtime.policy.tool_disallowed"
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(result.final_stage_id, "stage_Try")
        self.assertNotIn("stage_HandleFailure", result.accumulated_outputs)

    def test_nf05_handled_and_continued_path(self):
        """NF05 — handled-and-continued path."""
        plan, result, _ = run_plan(HANDLED_CONTINUED, "trace-m4-nf05")
        self.assertEqual(result.status, "terminated")
        self.assertEqual(result.final_stage_id, "stage_End")

    def test_nf06_handled_and_terminated_failed_path(self):
        """NF06 — handled-and-terminated failed path."""
        plan, result, _ = run_plan(HANDLED_TERMINATED, "trace-m4-nf06")
        self.assertEqual(result.status, "terminated")
        self.assertEqual(result.final_stage_id, "stage_HandleFailure")
        self.assertTrue(result.canonical_errors)

    def test_nf07_unhandled_terminal_failure(self):
        """NF07 — unhandled terminal failure."""
        plan, result, _ = run_plan(UNHANDLED, "trace-m4-nf07")
        self.assertEqual(result.status, "error")
        self.assertEqual(result.termination_reason, "unhandled_error")

    def test_nf08_failed_but_complete_cli_outcome(self):
        """NF08 — failed-but-complete CLI outcome (production fixture,
        TestM4ProductionCli)."""
        # Evidenced by TestM4ProductionCli.test_int18_production_cli_error_handling:
        # the CLI child reports status "terminated", final stage stage_End,
        # last_error preserved — a completed failed execution, no restart.
        self.assertTrue(hasattr(TestM4ProductionCli, "test_int18_production_cli_error_handling"))

    def test_nf09_original_error_identity_preserved_after_handling(self):
        """NF09 — the original error identity survives handling."""
        result, journals, _, _ = run_error_stage(
            {}, incoming=dict(GOOD_ERROR), binding_decls=[_decl("code", _ref(["error", "code"]))]
        )
        payload = classified_payload(journals)
        self.assertEqual(payload["original_error_code"], "TOOL-E-42")
        self.assertEqual(payload["canonical_error_code"], "runtime.tool.execution_failed")

    def test_nf10_journal_replay_preserves_terminal_failure(self):
        """NF10 — journal/replay preserves the terminal failure disposition."""
        run_plan(UNHANDLED, "trace-m4-nf10")
        journal = journals_for("trace-m4-nf10")[0]
        termination = _single(journals_for("trace-m4-nf10"), "termination")
        self.assertEqual(termination.payload["termination_kind"], "terminate_error")
        self.assertEqual(termination.payload["termination_reason"], "unhandled_error")
        reconstructed = journal.reconstruct_error_termination(termination)
        self.assertEqual(dict(reconstructed), dict(termination.payload))

    def test_nf11_no_implicit_restart_or_recovery(self):
        """NF11 — no implicit restart/recovery machinery (closed vocabulary +
        retry-surface digest)."""
        for strategy in ("restart", "recovery", "snapshot"):
            result, _, _, _ = run_error_stage(
                {"recovery_strategy": strategy}, incoming=dict(GOOD_ERROR)
            )
            self.assertEqual(
                [error["code"] for error in result.errors],
                ["runtime.stage.recovery_strategy_unsupported"],
                strategy,
            )
        self.assertEqual(
            hashlib.sha256(RETRY_SURFACE_PATH.read_bytes()).hexdigest(),
            RETRY_SURFACE_DIGEST,
        )

    def test_nf12_no_local_handler_compatibility_contract_recorded(self):
        """NF12 — the no-local-handler compatibility contract is recorded and
        the reserved-words pin inventory confirms try/catch/finally/throw are
        NOT reserved (exact quoted-entry check, not substring) while error IS."""
        self.assertIn("No-local-handler equivalence", FUTURE_LOCAL_HANDLER_COEXISTENCE_CONTRACT)
        self.assertIn("no migration", FUTURE_LOCAL_HANDLER_COEXISTENCE_CONTRACT)

        pin = Path("spec/grammar-guards-reserved-words.pin").read_text()
        self.assertNotIn('"try"', pin)
        self.assertNotIn('"catch"', pin)
        self.assertNotIn('"finally"', pin)
        self.assertNotIn('"throw"', pin)
        self.assertIn('"error"', pin)
        self.assertIn('"define"', pin)

        parsed = parse_chord_text(HANDLED_CONTINUED)
        self.assertTrue(parsed["declarations"])


# ---------------------------------------------------------------------------
# INT18/NF08 — production CLI end-to-end error handling (FM-M9)
# ---------------------------------------------------------------------------


class TestM4ProductionCli(unittest.TestCase):
    """INT18/NF08 — an authored ERROR stage handles a real binding failure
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

    def test_int18_production_cli_error_handling(self):
        """INT18/NF08 — an authored tool stage whose binding fails routes
        through its authored on_error transition to an ERROR handler whose
        lexical fallback materialises, and the run completes
        failed-but-complete (terminated, last_error preserved)."""
        fixture_source = self._spa.fixture_source(
            """  stage Try : tool {
    tool greet(value: "${inputs.absent_value}", provider_id: "probe@0.1.0")
    on_error HandleFailure
    goto End
  }
  stage HandleFailure : error {
    let note = "handled"
    goto End
  }
  stage End {}
"""
        ).replace('    example: "ws3a-sp-a"', '    example: "wsle-m4"')
        payload = self._spa._authorised_child({"source": fixture_source})
        self.assertFalse(payload["raised"], payload.get("exception"))
        self.assertEqual(payload["status"], "terminated")
        self.assertEqual(payload["final_stage"], "stage_End")

        # The original binding failure is preserved as the last error — the
        # successful handler never converts the execution into success.
        self.assertEqual(payload["last_error"]["code"], "binding.reference.unresolved_path")

        # The failing tool never spawned a probe subprocess (binding failed
        # before invocation).
        self.assertEqual(payload["observed_subprocess_starts"], [])

        # Handler binding evidence: refusal at the tool stage, lexical
        # resolution at the ERROR stage.
        # CLI binding_events carry {"kind", "metadata"} only; stage_id lives
        # inside metadata, not at the top level.
        refused = [
            event
            for event in payload["binding_events"]
            if event["kind"] == "binding_refused"
            and (event.get("metadata") or {}).get("stage_id") == "stage_Try"
        ]
        self.assertEqual(len(refused), 1)
        resolved = [
            event
            for event in payload["binding_events"]
            if event["kind"] == "binding_resolved"
            and (event.get("metadata") or {}).get("provenance") == "lexical_binding"
            and (event.get("metadata") or {}).get("binding") == "note"
            and (event.get("metadata") or {}).get("stage_id") == "stage_HandleFailure"
        ]
        self.assertEqual(len(resolved), 1)
        self.assertEqual(resolved[0]["metadata"]["value"], "handled")

        # Handler outputs materialise with the fallback channel and default
        # terminate strategy (failed-but-complete, no implicit restart).
        self.assertEqual(sorted(payload["outputs"].keys()), ["stage_HandleFailure"])
        handler_outputs = payload["outputs"]["stage_HandleFailure"]
        self.assertEqual(handler_outputs["fallback"], {"note": "handled"})
        self.assertEqual(handler_outputs["recovery_strategy"], "terminate")
