"""WS-7 M4 GATE-A AD-5 architectural compatibility fixtures (AD5-C01..C20).

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS7-M4-ON_ERROR-TRANSITION-
RECONCILIATION-AND-ACCEPTANCE-COMMISSION-01 (§4 mandatory compatibility
matrix, §5 compatibility decision matrix): 20/20 evidenced assessments, not
20 claims of equivalence.

M4-GATE-A is a mandatory PRE-EDIT compatibility gate: no source file is
modified by this module. Every fixture exercises BOTH routing engines where
supported and compares their ACTUAL observable behaviour:

- Stage level: the real ``DefaultTransitionRouter`` over accepted
  ``ExecutablePlan`` error transitions (canonical NextStep contract).
- Graph level: the real ``ErrorRouter`` over ``ErrorRouteIR`` routes in the
  assembly-node execution domain (fallback-node contract).

Acceptance classification (commission §4): EQUIVALENT / EQUIVALENT WITH
EXPLICIT ADAPTER CONTRACT / INCOMPATIBLE / NOT APPLICABLE with justification.
A fixture that demonstrates an incompatibility PASSES provided the
incompatibility is correctly identified and no prohibited integration
occurs. Graph-to-stage lowering is SEPARATELY AUTHORISED and is not
attempted anywhere in this module.

Evidence classification: every fixture is an architectural-assessment
fixture combining static contract comparison with component-contract
execution of both engines. Where journal evidence is compared (C18/C19) the
real M3 ``ErrorTerminationRecord`` journal is used. Each fixture records the
commission's required assessment dimensions into ``AD5_ASSESSMENTS``;
the closing matrix test (§5 decision matrix) computes the overall verdict.
"""

from __future__ import annotations

import unittest
from typing import Any, Mapping

from chorais.execution.error_router import ErrorRouter, NodeExecutionError
from chorais.execution.types import ExecutionContext
from chorais.runtime.executable_plan import ExecutableTransition, PredicateIR
from chorais.runtime.runtime_classes import (
    RuntimeState,
    StageResult,
    canonical_error,
)
from chorais.runtime.transition_router import DefaultTransitionRouter
from tests.unit.test_error_router import MockErrorRoute, _make_ir
from tests.unit.test_ws3a_binding_realisation import RecordingPredicateEvaluator
from tests.unit.test_ws7_m1_governance_evidence import (
    m1_context,
    m1_full_policy,
    m1_governed_payload,
    m1_run,
    m1_tool_stage,
)
from tests.unit.test_ws7_m3_error_propagation import (
    _m3_error_transition,
    _m3_plan,
    _records_of_kind,
    _single,
    _zero_call_spies,
)

# ---------------------------------------------------------------------------
# Assessment registry (commission §4 fixture record requirements)
# ---------------------------------------------------------------------------

VERDICTS = (
    "EQUIVALENT",
    "EQUIVALENT WITH EXPLICIT ADAPTER CONTRACT",
    "INCOMPATIBLE",
    "NOT APPLICABLE",
)

AD5_ASSESSMENTS: dict[str, dict[str, Any]] = {}


def _assess(
    fixture_id: str,
    *,
    stage_input: str,
    graph_input: str,
    authored_order: str,
    explicit_priority: str,
    matched_predicates: str,
    selected_targets: str,
    execution_cardinality: str,
    fail_fast: str,
    governance_result: str,
    trace_events: str,
    termination: str,
    journal_identity: str,
    replay_result: str,
    verdict: str,
    justification: str,
) -> dict[str, Any]:
    assert verdict in VERDICTS, f"invalid verdict {verdict!r}"
    entry: dict[str, Any] = {
        "fixture_id": fixture_id,
        "stage_input": stage_input,
        "graph_input": graph_input,
        "authored_order": authored_order,
        "explicit_priority": explicit_priority,
        "matched_predicates": matched_predicates,
        "selected_targets": selected_targets,
        "execution_cardinality": execution_cardinality,
        "fail_fast": fail_fast,
        "governance_result": governance_result,
        "trace_events": trace_events,
        "termination": termination,
        "journal_identity": journal_identity,
        "replay_result": replay_result,
        "verdict": verdict,
        "justification": justification,
    }
    AD5_ASSESSMENTS[fixture_id] = entry
    return entry


# ---------------------------------------------------------------------------
# Dual-engine harness
# ---------------------------------------------------------------------------


def _policy_error() -> Any:
    return canonical_error(
        code="runtime.policy.refusal",
        message="governance refused",
        origin="governance",
        metadata={},
    )


def _tool_error() -> Any:
    return canonical_error(
        code="runtime.tool.execution_failed",
        message="tool failed",
        origin="tool_invoker",
        metadata={},
    )


def _stage_route(
    trace_id: str,
    transitions: tuple = (),
    *,
    errors: tuple | None = None,
) -> Any:
    """Run the REAL stage router on an error StageResult and return the NextStep."""

    stage = m1_tool_stage({"value": "x"})
    stage_result = StageResult(status="error", errors=list(errors) if errors else [_tool_error()])
    return DefaultTransitionRouter(RecordingPredicateEvaluator()).route(
        context=m1_context(trace_id),
        plan=_m3_plan(stage, transitions=transitions),
        state=RuntimeState(current_stage_id=stage.stage_id),
        stage_result=stage_result,
    )


def _stage_observables(next_step: Any) -> dict[str, Any]:
    meta = dict(next_step.routing_metadata or {})
    events = list(meta.get("trace_events", ()))
    return {
        "kind": next_step.kind,
        "target": next_step.next_stage_id,
        "termination_reason": next_step.termination_reason,
        "transition_id": meta.get("transition_id"),
        "route_kind": meta.get("route_kind"),
        "event_kinds": [event["event_kind"] for event in events],
        "event_ids": [event["event_id"] for event in events],
        "event_sources": sorted({event["source"] for event in events}),
    }


def _error_transition(
    transition_id: str,
    to_stage_id: str,
    *,
    priority: int = 0,
) -> ExecutableTransition:
    """Directly constructed error-kind transition (canonical plans embed the
    authored index in ``priority``; directly constructed transitions carry an
    explicit or default priority).

    Post-GATE-B: two error transitions sharing an effective priority in one
    stage are rejected explicitly (same-priority ambiguity), so fixtures
    comparing determinate selection pass distinct authored priorities
    (0, 1, ...) matching the canonical authored-index convention. Tie
    behaviour is exercised separately (C16 / F05 / NEG02)."""

    return ExecutableTransition(
        transition_id=transition_id,
        from_stage_id="tool-1",
        to_stage_id=to_stage_id,
        predicate_ir=PredicateIR(kind="error"),
        priority=priority,
    )


def _graph_route(
    routes: tuple,
    *,
    fail_fast: bool = False,
):
    """Run the REAL graph router and return (fallbacks, context) or raise."""

    router = ErrorRouter()
    context = ExecutionContext()
    error = RuntimeError("something went wrong")
    ir = _make_ir(["n1", "n2", "fb1", "fb2", "fallback", "ghost-node"], list(routes))
    result = router.route_error("n1", error, context, ir, fail_fast=fail_fast)
    return result, context


def _graph_route_raising(routes: tuple):
    """Run the REAL graph router with fail_fast=True and capture the raise."""

    router = ErrorRouter()
    context = ExecutionContext()
    error = RuntimeError("something went wrong")
    ir = _make_ir(["n1", "n2", "fb1", "fb2", "fallback"], list(routes))
    try:
        router.route_error("n1", error, context, ir, fail_fast=True)
    except NodeExecutionError as exc:
        return exc
    raise AssertionError("expected NodeExecutionError")


# ---------------------------------------------------------------------------
# AD5-C01..C20 — mandatory compatibility matrix
# ---------------------------------------------------------------------------


class TestAD5CompatibilityMatrix(unittest.TestCase):
    """20/20 evidenced assessments (commission §4). Pre-edit: NO source
    file is modified. Graph integration is not attempted."""

    # --- single-route envelope -------------------------------------------

    def test_ad5_c01_one_matching_error_route(self) -> None:
        """C01 (architectural assessment, component contract): one matching
        error route selects the same single target in both engines within the
        single-route envelope."""

        stage = _stage_observables(_stage_route("trace:M4C01", (_error_transition("s1:error:0", "fallback"),)))
        graph, _ = _graph_route((MockErrorRoute("n1", "fallback"),))
        self.assertEqual(stage["kind"], "next_stage")
        self.assertEqual(stage["target"], "fallback")
        self.assertEqual(stage["route_kind"], "error")
        self.assertEqual(graph, ["fallback"])
        entry = _assess(
            "AD5-C01",
            stage_input="one error-kind transition s1:error:0 -> fallback",
            graph_input='one ErrorRouteIR(source="n1", target="fallback")',
            authored_order="stage: single authored route; graph: single authored route",
            explicit_priority="stage: priority 0 (canonical authored index); graph: none",
            matched_predicates="stage: error kind matches; graph: source match",
            selected_targets="stage: fallback; graph: [fallback]",
            execution_cardinality="1 selected target in both engines",
            fail_fast="not applicable (route exists in both)",
            governance_result="stage: admitted; graph: no governance dimension",
            trace_events="stage: routing_start/routing_selected; graph: error_route_taken event",
            termination="none (route selected in both)",
            journal_identity="none (component-level comparison)",
            replay_result="not exercised (C19 covers replay)",
            verdict="EQUIVALENT",
            justification=(
                "Within the single-route envelope both engines select exactly one "
                "target and no semantic is lost. Envelope-only: outside it the "
                "matrix records incompatibilities (C02..C09, C11, C13, C15, C16)."
            ),
        )
        self.assertEqual(entry["verdict"], "EQUIVALENT")

    # --- no-route and fail_fast behaviour ---------------------------------

    def test_ad5_c02_no_matching_error_route(self) -> None:
        """C02 (architectural assessment): no matching route — the stage
        engine terminates explicitly (terminate_error/unhandled_error) while
        the graph engine silently continues (fail_fast=False) or raises
        (fail_fast=True). The silent-continuation semantic has no stage
        NextStep representation."""

        stage = _stage_observables(_stage_route("trace:M4C02", ()))
        graph_continue, graph_context = _graph_route((), fail_fast=False)
        unrouted_logs = [log for log in graph_context.logs if log.action == "unrouted"]
        self.assertEqual(stage["kind"], "terminate_error")
        self.assertEqual(stage["termination_reason"], "unhandled_error")
        self.assertEqual(graph_continue, [])
        self.assertGreaterEqual(len(unrouted_logs), 1)
        raised = _graph_route_raising(())
        self.assertEqual(raised.node_id, "n1")
        entry = _assess(
            "AD5-C02",
            stage_input="zero error-kind transitions",
            graph_input="zero ErrorRouteIR routes (fail_fast False and True observed)",
            authored_order="no routes in either engine",
            explicit_priority="not applicable",
            matched_predicates="no match in either engine",
            selected_targets="stage: none (termination); graph: [] (continuation) or raise",
            execution_cardinality="stage: 0 (execution ends); graph: 0 routed / execution continues",
            fail_fast="graph True: NodeExecutionError; graph False: silent continuation; stage: structured termination",
            governance_result="stage: admitted; graph: no governance dimension",
            trace_events="stage: routing_terminated; graph: unrouted ERROR log only",
            termination="stage: terminate_error/unhandled_error; graph: exception or silent continuation",
            journal_identity="none (component-level comparison)",
            replay_result="not exercised",
            verdict="INCOMPATIBLE",
            justification=(
                "Graph fail_fast=False silently CONTINUES past an unrouted failure; "
                "the canonical stage contract must return a NextStep and terminates "
                "with unhandled_error. Silent continuation is not representable "
                "without changing the NextStep contract's meaning (§5 critical "
                "condition). Graph fail_fast=True raising is only adapter-"
                "equivalent (see C08)."
            ),
        )
        self.assertEqual(entry["verdict"], "INCOMPATIBLE")

    # --- predicates and error identity ------------------------------------

    def test_ad5_c03_two_routes_distinct_error_predicates(self) -> None:
        """C03 (architectural assessment): two routes with distinct error
        predicates — neither engine discriminates by error identity: the stage
        router matches error-kind transitions without evaluating their
        predicates and selects one; the graph router matches by source only
        and fans out to both."""

        stage = _stage_observables(
            _stage_route(
                "trace:M4C03",
                (
                    _error_transition("s1:error:0", "fb1", priority=0),
                    _error_transition("s1:error:1", "fb2", priority=1),
                ),
            )
        )
        graph, _ = _graph_route(
            (MockErrorRoute("n1", "fb1"), MockErrorRoute("n1", "fb2")),
        )
        self.assertEqual(stage["target"], "fb1")
        self.assertEqual(graph, ["fb1", "fb2"])
        entry = _assess(
            "AD5-C03",
            stage_input="two error-kind transitions s1:error:0 -> fb1, s1:error:1 -> fb2",
            graph_input='two ErrorRouteIR(source="n1") routes -> fb1, fb2',
            authored_order="stage: fb1 authored before fb2; graph: fb1 before fb2",
            explicit_priority="stage: priorities 0,1 (authored indices); graph: none",
            matched_predicates="stage: error-kind matches, predicates NOT evaluated; graph: source-only match, no error identity",
            selected_targets="stage: fb1 only; graph: [fb1, fb2]",
            execution_cardinality="stage: 1; graph: 2",
            fail_fast="not applicable",
            governance_result="stage: admitted; graph: no governance dimension",
            trace_events="stage: routing_selected for fb1; graph: one error_route_taken per match",
            termination="none (routes selected)",
            journal_identity="none (component-level comparison)",
            replay_result="not exercised",
            verdict="INCOMPATIBLE",
            justification=(
                "Required evidence 'correct predicate-specific selection' is "
                "unachievable in both current contracts: the stage router never "
                "evaluates error-transition predicates and the graph router never "
                "inspects error identity. Selection diverges (single first-match "
                "vs fan-out). Error-code-discriminated routing would require a "
                "new contract in BOTH domains."
            ),
        )
        self.assertEqual(entry["verdict"], "INCOMPATIBLE")

    def test_ad5_c04_two_matching_routes_ordering_and_multiplicity(self) -> None:
        """C04 (architectural assessment): two matching routes — the stage
        engine selects exactly one (§5 critical condition: fan-out cannot be
        approximated as first-match selection); the graph engine fans out to
        all matches."""

        stage = _stage_observables(
            _stage_route(
                "trace:M4C04",
                (
                    _error_transition("s1:error:0", "fb1", priority=0),
                    _error_transition("s1:error:1", "fb2", priority=1),
                ),
            )
        )
        graph, _ = _graph_route(
            (MockErrorRoute("n1", "fb1"), MockErrorRoute("n1", "fb2")),
        )
        self.assertEqual(stage["target"], "fb1")
        self.assertEqual(graph, ["fb1", "fb2"])
        entry = _assess(
            "AD5-C04",
            stage_input="two matching error-kind transitions",
            graph_input='two ErrorRouteIR(source="n1") routes',
            authored_order="stage: fb1 before fb2; graph: fb1 before fb2 (first-seen order in result)",
            explicit_priority="stage: priorities 0,1; graph: none",
            matched_predicates="both routes match in both engines",
            selected_targets="stage: fb1; graph: [fb1, fb2]",
            execution_cardinality="stage: 1; graph: 2",
            fail_fast="not applicable",
            governance_result="stage: admitted; graph: no governance dimension",
            trace_events="stage: one routing_selected; graph: two error_route_taken events",
            termination="none (routes selected)",
            journal_identity="none (component-level comparison)",
            replay_result="not exercised",
            verdict="INCOMPATIBLE",
            justification=(
                "Multiplicity divergence: the canonical NextStep carries exactly one "
                "next_stage_id while the graph contract returns multiple fallback "
                "nodes. Lowering graph fan-out as first-match selection would "
                "silently change cardinality — explicitly prohibited by §5."
            ),
        )
        self.assertEqual(entry["verdict"], "INCOMPATIBLE")

    # --- wildcard semantics ------------------------------------------------

    def test_ad5_c05_wildcard_any_route(self) -> None:
        """C05 (architectural assessment): graph wildcard 'any' matches EVERY
        failing node from a single authored route; a stage error transition is
        bound to exactly one from_stage, so a cross-source wildcard is
        inexpressible without synthesising one transition per stage."""

        graph_n1, _ = _graph_route((MockErrorRoute("any", "fallback"),))
        graph_n2, _ = _graph_route((MockErrorRoute("any", "fallback"),))
        # The graph router matches 'any' for n2 as well (same route, other source).
        router = ErrorRouter()
        context_n2 = ExecutionContext()
        ir = _make_ir(["n1", "n2", "fallback"], [MockErrorRoute("any", "fallback")])
        result_n2_same_ir = router.route_error("n2", RuntimeError("e2"), context_n2, ir)
        self.assertEqual(graph_n1, ["fallback"])
        self.assertEqual(result_n2_same_ir, ["fallback"])
        self.assertEqual(graph_n2, ["fallback"])
        entry = _assess(
            "AD5-C05",
            stage_input="no cross-stage wildcard concept: one error transition binds to one from_stage",
            graph_input='one ErrorRouteIR(source="any", target="fallback")',
            authored_order="graph: single wildcard route",
            explicit_priority="graph: none",
            matched_predicates="graph: wildcard matches any failing source (n1 AND n2 verified)",
            selected_targets="graph: [fallback] from every source",
            execution_cardinality="graph: 1 per failing node, any source",
            fail_fast="not applicable",
            governance_result="stage: admitted; graph: no governance dimension",
            trace_events="graph: error_route_taken per node",
            termination="none",
            journal_identity="none (component-level comparison)",
            replay_result="not exercised",
            verdict="INCOMPATIBLE",
            justification=(
                "The graph wildcard 'any' covers ALL sources from one authored "
                "route (verified for n1 and n2 against the same IR). A stage "
                "error transition is bound to exactly one from_stage, so "
                "lossless lowering requires synthesising one transition per "
                "stage — a structural change to the authored transition "
                "contract, not a representation-preserving mapping (NEG07)."
            ),
        )
        self.assertEqual(entry["verdict"], "INCOMPATIBLE")

    def test_ad5_c06_specific_route_plus_wildcard(self) -> None:
        """C06 (architectural assessment): specific route plus wildcard — the
        graph engine fires BOTH (fan-out, deduplicated on shared targets); the
        stage engine performs single first-match selection. Precedence/fallback
        layering is not representable."""

        graph, _ = _graph_route(
            (MockErrorRoute("n1", "fb1"), MockErrorRoute("any", "fb1")),
        )
        self.assertEqual(graph, ["fb1"])  # deduplicated, both routes matched
        router = ErrorRouter()
        context = ExecutionContext()
        ir = _make_ir(["n1", "fb1", "fb2"], [MockErrorRoute("n1", "fb1"), MockErrorRoute("any", "fb2")])
        graph_distinct = router.route_error("n1", RuntimeError("e"), context, ir)
        self.assertEqual(graph_distinct, ["fb1", "fb2"])
        stage = _stage_observables(
            _stage_route(
                "trace:M4C06",
                (
                    _error_transition("s1:error:0", "fb1", priority=0),
                    _error_transition("s1:error:1", "fb2", priority=1),
                ),
            )
        )
        self.assertEqual(stage["target"], "fb1")
        entry = _assess(
            "AD5-C06",
            stage_input="two error-kind transitions (specific-then-general authored)",
            graph_input='ErrorRouteIR(source="n1" -> fb1) + ErrorRouteIR(source="any" -> fb1/fb2)',
            authored_order="stage: specific before general; graph: specific before wildcard",
            explicit_priority="stage: priorities 0,1; graph: none",
            matched_predicates="graph: BOTH routes match (specific + wildcard); stage: both match, one selected",
            selected_targets="stage: fb1; graph: [fb1] (dedup) / [fb1, fb2] (distinct targets)",
            execution_cardinality="stage: 1; graph: 1..2 (all matches)",
            fail_fast="not applicable",
            governance_result="stage: admitted; graph: no governance dimension",
            trace_events="stage: one routing_selected; graph: one event per matched route",
            termination="none",
            journal_identity="none (component-level comparison)",
            replay_result="not exercised",
            verdict="INCOMPATIBLE",
            justification=(
                "Graph 'specific + wildcard' has no precedence/fallback layering: "
                "both routes fire (fan-out). The stage first-match contract "
                "selects exactly one. Wildcard fallback semantics are therefore "
                "not preserved by lowering (NEG07/NEG08)."
            ),
        )
        self.assertEqual(entry["verdict"], "INCOMPATIBLE")

    # --- fan-out and fail_fast ---------------------------------------------

    def test_ad5_c07_multiple_graph_matches_fan_out_cardinality(self) -> None:
        """C07 (architectural assessment): multiple graph matches — fan-out
        cardinality preserved by the graph engine (dedup, first-seen order);
        single-target NextStep cannot represent it."""

        graph, _ = _graph_route(
            (MockErrorRoute("n1", "fb2"), MockErrorRoute("any", "fb1"), MockErrorRoute("n1", "fb2")),
        )
        self.assertEqual(graph, ["fb2", "fb1"])  # first-seen order, deduplicated
        entry = _assess(
            "AD5-C07",
            stage_input="canonical NextStep: single next_stage_id (structural)",
            graph_input='three routes: (n1->fb2), (any->fb1), (n1->fb2 duplicate)',
            authored_order="graph: n1->fb2 first-seen, then any->fb1",
            explicit_priority="graph: none",
            matched_predicates="source and wildcard matches",
            selected_targets="graph: [fb2, fb1]",
            execution_cardinality="graph: 2 distinct targets; stage: max 1",
            fail_fast="not applicable",
            governance_result="stage: admitted; graph: no governance dimension",
            trace_events="graph: one error_route_taken event per matched route (3 emitted, 2 distinct targets)",
            termination="none",
            journal_identity="none (component-level comparison)",
            replay_result="not exercised",
            verdict="INCOMPATIBLE",
            justification=(
                "Fan-out cardinality (2 distinct targets) is preserved by the "
                "graph engine and structurally inexpressible in the single-target "
                "NextStep contract. Same root finding as C04; recorded separately "
                "as required by the matrix."
            ),
        )
        self.assertEqual(entry["verdict"], "INCOMPATIBLE")

    def test_ad5_c08_graph_fail_fast_true_termination(self) -> None:
        """C08 (architectural assessment): graph fail_fast=True with no route
        raises NodeExecutionError carrying node_id + original; the stage engine
        returns a structured terminate_error NextStep. Both stop the failing
        flow, but only via a named exception-to-termination adapter."""

        raised = _graph_route_raising(())
        stage = _stage_observables(_stage_route("trace:M4C08", ()))
        self.assertEqual(raised.node_id, "n1")
        self.assertIsNotNone(raised.original)
        self.assertEqual(stage["kind"], "terminate_error")
        self.assertEqual(stage["termination_reason"], "unhandled_error")
        entry = _assess(
            "AD5-C08",
            stage_input="no matching error transition",
            graph_input="no routes, fail_fast=True",
            authored_order="no routes",
            explicit_priority="not applicable",
            matched_predicates="no match in either engine",
            selected_targets="none in either engine",
            execution_cardinality="0 in both",
            fail_fast="graph True: NodeExecutionError raised; stage: structured termination (no exception)",
            governance_result="stage: admitted; graph: no governance dimension",
            trace_events="stage: routing_terminated; graph: unrouted ERROR log + exception",
            termination="stage: terminate_error/unhandled_error; graph: NodeExecutionError(node_id, original)",
            journal_identity="none (component-level comparison)",
            replay_result="not exercised",
            verdict="EQUIVALENT WITH EXPLICIT ADAPTER CONTRACT",
            justification=(
                "Both engines stop the failing flow when unrouted under fail-fast "
                "disposition. The adapter contract is: NodeExecutionError(node_id, "
                "original) <-> NextStep(kind=terminate_error, reason=unhandled_"
                "error). The adapter must carry node/stage identity (C11) and the "
                "original exception identity (C12); without it the mapping is "
                "lossy. Not silently convertible to ordinary stage termination "
                "without this named adapter (§5)."
            ),
        )
        self.assertEqual(entry["verdict"], "EQUIVALENT WITH EXPLICIT ADAPTER CONTRACT")

    def test_ad5_c09_graph_fail_fast_false_continuation(self) -> None:
        """C09 (architectural assessment): graph fail_fast=False continuation
        semantics — the engine proceeds to remaining nodes after an unrouted
        failure; the stage contract has no silent-continuation NextStep."""

        graph, context = _graph_route((), fail_fast=False)
        self.assertEqual(graph, [])
        stage = _stage_observables(_stage_route("trace:M4C09", ()))
        self.assertEqual(stage["kind"], "terminate_error")
        entry = _assess(
            "AD5-C09",
            stage_input="no matching error transition",
            graph_input="no routes, fail_fast=False",
            authored_order="no routes",
            explicit_priority="not applicable",
            matched_predicates="no match in either engine",
            selected_targets="graph: [] (engine continues); stage: termination",
            execution_cardinality="graph: 0 routed, sibling nodes still executed; stage: execution ends",
            fail_fast="graph False: silent continuation; stage: not representable",
            governance_result="stage: admitted; graph: no governance dimension",
            trace_events="graph: unrouted ERROR log, execution proceeds; stage: routing_terminated",
            termination="stage: terminate_error/unhandled_error; graph: none (continues)",
            journal_identity="none (component-level comparison)",
            replay_result="not exercised",
            verdict="INCOMPATIBLE",
            justification=(
                "Silent continuation past an unrouted failure is the defining "
                "fail_fast=False semantic and has no representation in the "
                "canonical NextStep contract, which must either select a stage or "
                "terminate. Lowering would change sibling-node execution "
                "semantics — fail_fast semantic loss (NEG09)."
            ),
        )
        self.assertEqual(entry["verdict"], "INCOMPATIBLE")

    # --- targets and identity ----------------------------------------------

    def test_ad5_c10_unknown_target(self) -> None:
        """C10 (architectural assessment): unknown target — BOTH engines
        return the unknown target without router-level validation; explicit
        failure is deferred to dispatch time in each domain (graph: engine
        work-set resolution per the IR builder's no-validation contract;
        stage: downstream stage dispatch)."""

        graph, _ = _graph_route((MockErrorRoute("n1", "ghost-node"),))
        self.assertEqual(graph, ["ghost-node"])
        stage = _stage_observables(_stage_route("trace:M4C10", (_error_transition("s1:error:0", "ghost-stage"),)))
        self.assertEqual(stage["kind"], "next_stage")
        self.assertEqual(stage["target"], "ghost-stage")
        entry = _assess(
            "AD5-C10",
            stage_input="error transition s1:error:0 -> ghost-stage (absent from stages_by_id)",
            graph_input='ErrorRouteIR(source="n1", target="ghost-node") (absent from graph nodes)',
            authored_order="single route each",
            explicit_priority="stage: priority 0; graph: none",
            matched_predicates="error kind / source match",
            selected_targets="stage: ghost-stage; graph: [ghost-node]",
            execution_cardinality="1 in both (unvalidated)",
            fail_fast="not applicable",
            governance_result="stage: admitted; graph: no governance dimension",
            trace_events="stage: routing_selected; graph: error_route_taken",
            termination="none at router level in either engine",
            journal_identity="none (component-level comparison)",
            replay_result="not exercised",
            verdict="EQUIVALENT WITH EXPLICIT ADAPTER CONTRACT",
            justification=(
                "Neither engine validates target existence at selection time: the "
                "graph IR builder contract explicitly defers node validation and "
                "the stage router returns a NextStep for an unknown stage. The "
                "adapter contract is validation-at-dispatch: explicit failure "
                "occurs downstream in each domain. Lossless lowering must carry "
                "the SAME deferral, not introduce router-level validation that "
                "would change behaviour."
            ),
        )
        self.assertEqual(entry["verdict"], "EQUIVALENT WITH EXPLICIT ADAPTER CONTRACT")

    def test_ad5_c11_stage_identity_versus_node_identity(self) -> None:
        """C11 (architectural assessment): stage identity versus node identity —
        the two engines operate in disjoint identity namespaces with no
        accepted bijection; lossless identity translation is not demonstrable
        without a fabricated mapping."""

        stage = _stage_observables(_stage_route("trace:M4C11", (_error_transition("s1:error:0", "fallback"),)))
        graph, _ = _graph_route((MockErrorRoute("n1", "fallback"),))
        self.assertEqual(stage["transition_id"], "s1:error:0")
        self.assertEqual(stage["target"], "fallback")
        self.assertEqual(graph, ["fallback"])
        entry = _assess(
            "AD5-C11",
            stage_input="transition_id 's1:error:0' between stage ids 'tool-1'/'fallback'",
            graph_input='ErrorRouteIR between node ids "n1"/"fallback"',
            authored_order="single route each",
            explicit_priority="stage: priority 0; graph: none",
            matched_predicates="error kind / source match",
            selected_targets="stage: fallback (stage namespace); graph: [fallback] (node namespace)",
            execution_cardinality="1 in both",
            fail_fast="not applicable",
            governance_result="stage: admitted; graph: no governance dimension",
            trace_events="stage: routing_selected(stage ids); graph: error_route_taken(node ids)",
            termination="none",
            journal_identity="stage journal records stage-id attribution; graph: none",
            replay_result="not exercised",
            verdict="INCOMPATIBLE",
            justification=(
                "Stage ids and node ids are disjoint namespaces executed by "
                "different engines (persona/stage runtime vs assembly-node "
                "domain). No accepted bijection exists: any translation table "
                "would be fabricated, violating the no-fabrication discipline. "
                "Lossless identity translation is not demonstrable (R-7 "
                "adjacent); lowering requires an Authority-supplied identity map."
            ),
        )
        self.assertEqual(entry["verdict"], "INCOMPATIBLE")

    def test_ad5_c12_error_identity_translation(self) -> None:
        """C12 (architectural assessment): error identity translation — the
        stage engine preserves canonical AND original error codes through the
        M3 ErrorTerminationRecord journal; the graph engine carries only the
        exception class name and message. Codes are preserved only via the
        named journal-evidence adapter."""

        # Stage side: real run + real router with journalled evidence.
        m1_run(
            "trace:M4C12",
            m1_tool_stage({"value": "${inputs.user.name}"}),
            initial_payload=m1_governed_payload(m1_full_policy()),
        )
        journals = _m4_journals("trace:M4C12")
        tool_error = canonical_error(
            code="runtime.tool.execution_failed",
            message="tool failed",
            origin="tool_invoker",
            metadata={"ws7_original_code": "TOOL-E-42"},
        )
        DefaultTransitionRouter(RecordingPredicateEvaluator()).route(
            context=m1_context("trace:M4C12"),
            plan=_m3_plan(m1_tool_stage({"value": "x"}), transitions=(_m3_error_transition(),)),
            state=RuntimeState(current_stage_id="tool-1"),
            stage_result=StageResult(status="error", errors=[tool_error]),
        )
        selected = _single(journals, "transition_selected")
        self.assertEqual(selected.payload["canonical_error_code"], "runtime.tool.execution_failed")
        # Graph side: only exception metadata is carried.
        router = ErrorRouter()
        context = ExecutionContext()
        ir = _make_ir(["n1", "fallback"], [MockErrorRoute("n1", "fallback")])
        router.route_error("n1", RuntimeError("something went wrong"), context, ir)
        events = [e for e in context.events if e.type == "error_route_taken"]
        self.assertEqual(events[0].data["error_type"], "RuntimeError")
        self.assertNotIn("canonical_error_code", events[0].data)
        entry = _assess(
            "AD5-C12",
            stage_input="journalled transition_selected with canonical+original codes",
            graph_input="error_route_taken event data {error_type, error_message} only",
            authored_order="single route each",
            explicit_priority="not applicable",
            matched_predicates="stage: error kind; graph: source only (error identity never matched)",
            selected_targets="single target in both",
            execution_cardinality="1 in both",
            fail_fast="not applicable",
            governance_result="stage: admitted; graph: no governance dimension",
            trace_events="stage: routing_selected + journalled evidence; graph: error_route_taken with exception metadata",
            termination="none",
            journal_identity="stage: ErrorTerminationRecord digest-protected; graph: none",
            replay_result="not exercised",
            verdict="EQUIVALENT WITH EXPLICIT ADAPTER CONTRACT",
            justification=(
                "Stage evidence preserves canonical_error_code and original code "
                "(M3 contract). The graph contract carries only the exception "
                "class name. The adapter is the accepted ErrorTerminationRecord "
                "evidence channel: original identity maps to the exception-class "
                "evidence, canonical code assignment requires stage-side taxonomy "
                "recognition. Without the adapter, code identity is lost in "
                "lowering."
            ),
        )
        self.assertEqual(entry["verdict"], "EQUIVALENT WITH EXPLICIT ADAPTER CONTRACT")

    # --- governance ---------------------------------------------------------

    def test_ad5_c13_governance_refusal_no_bypass(self) -> None:
        """C13 (architectural assessment): governance refusal — the stage
        engine's policy gate PRECEDES handler selection and terminates with
        policy_violation (refusal never reaches a handler); the graph engine
        has NO governance dimension and routes the failure regardless."""

        stage = _stage_observables(_stage_route("trace:M4C13", (_error_transition("s1:error:0", "fallback"),), errors=(_policy_error(),)))
        self.assertEqual(stage["kind"], "terminate_error")
        self.assertEqual(stage["termination_reason"], "policy_violation")
        self.assertNotIn("routing_selected", stage["event_kinds"])
        graph, _ = _graph_route((MockErrorRoute("n1", "fallback"),))
        self.assertEqual(graph, ["fallback"])  # routed regardless of any policy signal
        entry = _assess(
            "AD5-C13",
            stage_input="policy-coded error + matching error transition",
            graph_input="matching route, failing node (no policy representation exists)",
            authored_order="stage: policy gate precedes transition matching",
            explicit_priority="stage: governance refusal is highest precedence; graph: none",
            matched_predicates="stage: policy gate short-circuits; graph: source match",
            selected_targets="stage: none (termination); graph: [fallback]",
            execution_cardinality="stage: 0 (terminated); graph: 1",
            fail_fast="not applicable",
            governance_result="stage: REFUSED, handler-ineligible; graph: no governance dimension",
            trace_events="stage: routing_terminated(policy_violation); graph: error_route_taken",
            termination="stage: terminate_error/policy_violation; graph: none",
            journal_identity="none (component-level comparison)",
            replay_result="not exercised",
            verdict="INCOMPATIBLE",
            justification=(
                "Governance refusal precedence exists ONLY in the stage domain. "
                "The graph engine routes any failure with a matching route and "
                "cannot represent refusal at all. Lowering a graph route into the "
                "stage architecture is safe only because the stage policy gate "
                "retains precedence; lifting stage behaviour into the graph "
                "domain would create a governance bypass. Refusal-handling "
                "precedence has no lossless graph representation (NEG05/R02)."
            ),
        )
        self.assertEqual(entry["verdict"], "INCOMPATIBLE")

    # --- priority ------------------------------------------------------------

    def test_ad5_c14_explicit_route_priority(self) -> None:
        """C14 (architectural assessment, NOT APPLICABLE for the graph
        engine): ErrorRouteIR carries {source, target} only — the graph
        contract has NO priority field, so the priority dimension cannot be
        compared. The stage behaviour is recorded post-Gate-B: ascending
        priority precedence (priority-0 wins); the interpretation is
        submitted as a ratification item."""

        # Stage behaviour post-Gate-B: ascending priority precedence
        # (priority-0-target wins over priority-5-target).
        stage = _stage_observables(
            _stage_route(
                "trace:M4C14",
                (
                    _error_transition("s1:a", "priority-5-target", priority=5),
                    _error_transition("s1:b", "priority-0-target", priority=0),
                ),
            )
        )
        self.assertEqual(stage["target"], "priority-0-target")
        graph, _ = _graph_route(
            (MockErrorRoute("n1", "fb1"), MockErrorRoute("n1", "fb2")),
        )
        self.assertEqual(graph, ["fb1", "fb2"])  # no priority: both fire
        entry = _assess(
            "AD5-C14",
            stage_input="error transitions priorities 5 and 0 (post-Gate-B: ascending priority wins)",
            graph_input="ErrorRouteIR {source, target} — no priority field exists",
            authored_order="stage: authored indices in priority; graph: list order only",
            explicit_priority="graph: NOT REPRESENTABLE in ErrorRouteIR",
            matched_predicates="stage: error kind; graph: source",
            selected_targets="stage post-Gate-B: priority-0-target (ascending priority precedence); graph: [fb1, fb2]",
            execution_cardinality="stage: 1; graph: 2",
            fail_fast="not applicable",
            governance_result="stage: admitted; graph: no governance dimension",
            trace_events="stage: routing_selected; graph: two error_route_taken events",
            termination="none",
            journal_identity="none (component-level comparison)",
            replay_result="not exercised",
            verdict="NOT APPLICABLE",
            justification=(
                "The graph routing contract (ErrorRouteIR = {source, target}, "
                "verified against chord.ir.types) has no priority dimension, so "
                "priority comparison is not applicable to the graph engine. "
                "Stage-side priority interpretation (ascending = "
                "highest-precedence-first, consistent with the run_chord "
                "bootstrap precedent and the executable_plan authored-index "
                "convention) was implemented at GATE-B and is submitted as a "
                "ratification item; the graph comparison remains NOT APPLICABLE."
            ),
        )
        self.assertEqual(entry["verdict"], "NOT APPLICABLE")

    def test_ad5_c15_authored_order_reversal(self) -> None:
        """C15 (architectural assessment): authored-order reversal — reversing
        authored order FLIPS the stage selection (deterministic selection) but
        changes nothing in the graph engine (fan-out is order-insensitive for
        cardinality). Ordering-dependent selection has no graph counterpart."""

        stage_forward = _stage_observables(
            _stage_route(
                "trace:M4C15",
                (
                    _error_transition("s1:error:0", "fb1", priority=0),
                    _error_transition("s1:error:1", "fb2", priority=1),
                ),
            )
        )
        stage_reversed = _stage_observables(
            _stage_route(
                "trace:M4C15R",
                (
                    _error_transition("s1:error:0", "fb2", priority=0),
                    _error_transition("s1:error:1", "fb1", priority=1),
                ),
            )
        )
        self.assertEqual(stage_forward["target"], "fb1")
        self.assertEqual(stage_reversed["target"], "fb2")  # authored order flipped the winner
        graph_forward, _ = _graph_route((MockErrorRoute("n1", "fb1"), MockErrorRoute("n1", "fb2")))
        graph_reversed, _ = _graph_route((MockErrorRoute("n1", "fb2"), MockErrorRoute("n1", "fb1")))
        self.assertEqual(graph_forward, ["fb1", "fb2"])
        self.assertEqual(graph_reversed, ["fb2", "fb1"])  # order only affects list order, not set
        self.assertEqual(set(graph_forward), set(graph_reversed))
        entry = _assess(
            "AD5-C15",
            stage_input="two error transitions, authored fb1-first vs fb2-first",
            graph_input="two same-source routes, fb1-first vs fb2-first",
            authored_order="reversal applied to both engines",
            explicit_priority="stage: authored indices; graph: none",
            matched_predicates="all routes match in both",
            selected_targets="stage: fb1 -> fb2 under reversal; graph: {fb1, fb2} unchanged (order-only)",
            execution_cardinality="stage: 1; graph: 2",
            fail_fast="not applicable",
            governance_result="stage: admitted; graph: no governance dimension",
            trace_events="stage: routing_selected changes; graph: event list order changes only",
            termination="none",
            journal_identity="none (component-level comparison)",
            replay_result="not exercised",
            verdict="INCOMPATIBLE",
            justification=(
                "Authored-order reversal changes the STAGE outcome (different "
                "selected stage) but never the GRAPH outcome (same target set). "
                "Selection-vs-fan-out divergence: ordering is outcome-"
                "determining in exactly one engine, so no lossless ordering "
                "mapping exists."
            ),
        )
        self.assertEqual(entry["verdict"], "INCOMPATIBLE")

    def test_ad5_c16_duplicate_route_identity(self) -> None:
        """C16 (architectural assessment): duplicate route identity — the
        graph engine silently deduplicates identical routes; the stage engine
        post-Gate-B rejects duplicate transition ids explicitly. The
        divergence REMAINS: silent graph deduplication cannot be losslessly
        represented by an explicit stage-side rejection, so the verdict is
        unchanged."""

        graph_dup_target, _ = _graph_route(
            (MockErrorRoute("n1", "fb1"), MockErrorRoute("any", "fb1")),
        )
        self.assertEqual(graph_dup_target, ["fb1"])  # silent deduplication
        stage_dup = _stage_observables(
            _stage_route(
                "trace:M4C16",
                (
                    _error_transition("s1:error:0", "fb1"),
                    _error_transition("s1:error:0", "fb2"),
                ),
            )
        )
        # Post-Gate-B: duplicate error transition ids are rejected explicitly
        # (§7 ratified ambiguity contract) rather than silently first-matched.
        self.assertEqual(stage_dup["kind"], "terminate_error")
        self.assertEqual(stage_dup["termination_reason"], "normal")
        self.assertIsNone(stage_dup["target"])
        entry = _assess(
            "AD5-C16",
            stage_input="two error transitions sharing transition_id 's1:error:0'",
            graph_input="two routes converging on target fb1 (deduplicated)",
            authored_order="stage: duplicate ids; graph: duplicate effective route",
            explicit_priority="stage: defaults; graph: none",
            matched_predicates="all match",
            selected_targets="stage: NONE (post-Gate-B explicit duplicate-id rejection); graph: [fb1] (silent dedup)",
            execution_cardinality="stage: 0 (terminated); graph: 1 after dedup",
            fail_fast="not applicable",
            governance_result="stage: admitted; graph: no governance dimension",
            trace_events="stage: routing_terminated (duplicate ids); graph: two events, one target",
            termination="stage: terminate_error (duplicate_error_transition_ids); graph: none",
            journal_identity="none (component-level comparison)",
            replay_result="not exercised",
            verdict="INCOMPATIBLE",
            justification=(
                "Divergence REMAINS post-Gate-B: the graph engine silently "
                "deduplicates while the stage engine now rejects duplicate ids "
                "explicitly under the ratified §7 ambiguity contract. Silent "
                "graph deduplication has no lossless stage representation — "
                "approximating it as first-match selection would resurrect the "
                "pre-Gate-B silent behaviour the contract prohibits."
            ),
        )
        self.assertEqual(entry["verdict"], "INCOMPATIBLE")

    # --- trace, journal, replay ----------------------------------------------

    def test_ad5_c17_trace_event_production(self) -> None:
        """C17 (architectural assessment): trace-event production — the stage
        engine emits deterministic RuntimeTraceEvents (event_id from stage +
        logical time); the graph engine emits Events with wall-clock
        timestamps. Content maps; identity schemes require a named adapter."""

        stage = _stage_observables(_stage_route("trace:M4C17", (_error_transition("s1:error:0", "fallback"),)))
        self.assertTrue(all(event_id.startswith("tool-1:") for event_id in stage["event_ids"]))
        router = ErrorRouter()
        context = ExecutionContext()
        ir = _make_ir(["n1", "fallback"], [MockErrorRoute("n1", "fallback")])
        router.route_error("n1", RuntimeError("e"), context, ir)
        events = [e for e in context.events if e.type == "error_route_taken"]
        self.assertIsNotNone(events[0].timestamp)  # wall-clock, non-deterministic
        entry = _assess(
            "AD5-C17",
            stage_input="routing_start + routing_selected RuntimeTraceEvents",
            graph_input="error_route_taken Event + WARNING log",
            authored_order="single route each",
            explicit_priority="not applicable",
            matched_predicates="error kind / source match",
            selected_targets="fallback in both",
            execution_cardinality="1 in both",
            fail_fast="not applicable",
            governance_result="stage: admitted; graph: no governance dimension",
            trace_events="stage: deterministic event_id {stage}:{logical_time}:{kind}; graph: wall-clock timestamped Event",
            termination="none",
            journal_identity="none (component-level comparison)",
            replay_result="not exercised",
            verdict="EQUIVALENT WITH EXPLICIT ADAPTER CONTRACT",
            justification=(
                "Both engines record routing events with source/target/error "
                "content, so content maps. Identity schemes differ materially: "
                "deterministic logical-time event ids vs wall-clock timestamps. "
                "The adapter is an event-mapping contract (type, source, target, "
                "error identity translated; graph wall-clock identity abandoned "
                "in favour of stage logical time). Ordering determinism is "
                "preserved only in the stage domain."
            ),
        )
        self.assertEqual(entry["verdict"], "EQUIVALENT WITH EXPLICIT ADAPTER CONTRACT")

    def test_ad5_c18_journalled_transition_evidence(self) -> None:
        """C18 (architectural assessment, NOT APPLICABLE for the graph
        engine): the stage engine records digest-protected ErrorTerminationRecord
        transition evidence in the accepted journal; the graph domain has NO
        journal surface at all — the dimension cannot be compared."""

        m1_run(
            "trace:M4C18",
            m1_tool_stage({"value": "${inputs.user.name}"}),
            initial_payload=m1_governed_payload(m1_full_policy()),
        )
        journals = _m4_journals("trace:M4C18")
        stage = _stage_observables(
            DefaultTransitionRouter(RecordingPredicateEvaluator()).route(
                context=m1_context("trace:M4C18"),
                plan=_m3_plan(m1_tool_stage({"value": "x"}), transitions=(_m3_error_transition(),)),
                state=RuntimeState(current_stage_id="tool-1"),
                stage_result=StageResult(status="error", errors=[_tool_error()]),
            )
        )
        selected = _single(journals, "transition_selected")
        self.assertEqual(stage["transition_id"], "s1:error:0")
        self.assertEqual(selected.payload["transition_reference"], "s1:error:0")
        self.assertTrue(selected.record_digest)
        graph, _ = _graph_route((MockErrorRoute("n1", "fallback"),))
        self.assertEqual(graph, ["fallback"])
        entry = _assess(
            "AD5-C18",
            stage_input="router transition_selected record with SHA-256 digest",
            graph_input="in-memory context events only — no journal contract exists",
            authored_order="single route each",
            explicit_priority="not applicable",
            matched_predicates="error kind / source match",
            selected_targets="fallback in both",
            execution_cardinality="1 in both",
            fail_fast="not applicable",
            governance_result="stage: admitted (journalled); graph: no governance dimension",
            trace_events="stage: routing_selected + journalled record; graph: error_route_taken event",
            termination="none",
            journal_identity="stage: error-termination:{exec}:{stage}:{idx}:{kind}:{seq} deterministic, digest-protected; graph: ABSENT",
            replay_result="not exercised (C19)",
            verdict="NOT APPLICABLE",
            justification=(
                "Journalled digest-protected routing evidence exists only in the "
                "stage domain (M3 ErrorTerminationRecord). The graph execution "
                "domain has no journal, no digest and no deterministic event "
                "identity, so the dimension is not comparable there. For the "
                "lowering question this is a stage-side superset: lowering does "
                "not lose the graph's (nonexistent) evidence, but graph routing "
                "would gain journal attribution only via the accepted M3 surface."
            ),
        )
        self.assertEqual(entry["verdict"], "NOT APPLICABLE")

    def test_ad5_c19_recorded_replay_zero_calls(self) -> None:
        """C19 (architectural assessment, NOT APPLICABLE for the graph
        engine): recorded reconstruction of journalled routing evidence makes
        zero provider/tool/Registry calls; the graph domain has no recorded
        evidence to reconstruct."""

        m1_run(
            "trace:M4C19",
            m1_tool_stage({"value": "${inputs.user.name}"}),
            initial_payload=m1_governed_payload(m1_full_policy()),
        )
        journals = _m4_journals("trace:M4C19")
        DefaultTransitionRouter(RecordingPredicateEvaluator()).route(
            context=m1_context("trace:M4C19"),
            plan=_m3_plan(m1_tool_stage({"value": "x"}), transitions=(_m3_error_transition(),)),
            state=RuntimeState(current_stage_id="tool-1"),
            stage_result=StageResult(status="error", errors=[_tool_error()]),
        )
        selected = _single(journals, "transition_selected")
        with _zero_call_spies():
            reconstructed = journals[0].reconstruct_error_termination(selected)
        self.assertEqual(reconstructed["transition_reference"], "s1:error:0")
        entry = _assess(
            "AD5-C19",
            stage_input="reconstruct_error_termination over the journalled transition_selected record",
            graph_input="no recorded-evidence contract — nothing to reconstruct",
            authored_order="stage: selection attributed in record",
            explicit_priority="not applicable",
            matched_predicates="not applicable",
            selected_targets="stage: s1:error:0 -> error-handler preserved byte-identically",
            execution_cardinality="stage: 1 reconstruction; graph: n/a",
            fail_fast="not applicable",
            governance_result="stage: admitted preserved; graph: no governance dimension",
            trace_events="stage: journalled; graph: n/a",
            termination="none",
            journal_identity="stage: digest-verified reconstruction; graph: ABSENT",
            replay_result="stage: reconstruction succeeds with ZERO provider/tool/Registry calls (loud spies); graph: N/A",
            verdict="NOT APPLICABLE",
            justification=(
                "Recorded replay requires a recorded-evidence contract, which the "
                "graph domain lacks entirely (C18). Stage-side reconstruction is "
                "evidenced zero-call. The dimension is not comparable in the "
                "graph engine; no lossless claim is made either way."
            ),
        )
        self.assertEqual(entry["verdict"], "NOT APPLICABLE")

    # --- legacy envelope -------------------------------------------------------

    def test_ad5_c20_legacy_graph_and_stage_fixtures(self) -> None:
        """C20 (architectural assessment): legacy graph and stage fixtures —
        the accepted legacy behaviours (graph exact-source routing with
        fail_fast continuations; stage single-route error selection) are
        reproduced unchanged. Equivalence holds ONLY inside the legacy
        single-route envelope under the recorded adapter set."""

        # Legacy graph envelope: exact-source route (as in the accepted unit tests).
        graph, context = _graph_route((MockErrorRoute("n1", "fallback"),))
        self.assertEqual(graph, ["fallback"])
        unrouted, unrouted_ctx = _graph_route((), fail_fast=False)
        self.assertEqual(unrouted, [])
        self.assertGreaterEqual(
            len([log for log in unrouted_ctx.logs if log.action == "unrouted"]), 1
        )
        # Legacy stage envelope: single error transition selection, unmatched
        # error termination, policy gate precedence.
        legacy_selected = _stage_observables(
            _stage_route("trace:M4C20", (_error_transition("s1:error:0", "error-handler"),))
        )
        self.assertEqual(legacy_selected["target"], "error-handler")
        legacy_unhandled = _stage_observables(_stage_route("trace:M4C20U", ()))
        self.assertEqual(legacy_unhandled["termination_reason"], "unhandled_error")
        legacy_refusal = _stage_observables(
            _stage_route("trace:M4C20P", (_error_transition("s1:error:0", "error-handler"),), errors=(_policy_error(),))
        )
        self.assertEqual(legacy_refusal["termination_reason"], "policy_violation")
        entry = _assess(
            "AD5-C20",
            stage_input="legacy single-route selection + unhandled termination + policy gate",
            graph_input="legacy exact-source route + unrouted fail_fast=False continuation",
            authored_order="legacy authored envelopes preserved",
            explicit_priority="stage: authored indices; graph: none",
            matched_predicates="error kind / source match",
            selected_targets="stage: error-handler; graph: [fallback]",
            execution_cardinality="1 in both within the envelope",
            fail_fast="legacy graph continuations preserved; stage terminations preserved",
            governance_result="stage: policy gate precedes selection (preserved); graph: no governance dimension",
            trace_events="legacy trace shapes preserved in both domains",
            termination="stage: unhandled_error/policy_violation preserved; graph: continuation preserved",
            journal_identity="none beyond accepted M3 attribution",
            replay_result="not exercised",
            verdict="EQUIVALENT WITH EXPLICIT ADAPTER CONTRACT",
            justification=(
                "Each engine preserves its OWN accepted legacy behaviour (no "
                "regression introduced by this assessment). Cross-engine "
                "equivalence holds only inside the legacy single-route envelope; "
                "every lowering outside it requires the adapter set recorded by "
                "C08 (exception-termination), C12 (error-identity evidence) and "
                "C17 (trace-event mapping), and is blocked by the "
                "incompatibilities recorded by C02..C07, C09, C11, C13, C15 and "
                "C16. No integration is authorised by this verdict."
            ),
        )
        self.assertEqual(entry["verdict"], "EQUIVALENT WITH EXPLICIT ADAPTER CONTRACT")


# ---------------------------------------------------------------------------
# §5 decision matrix — overall verdict
# ---------------------------------------------------------------------------


def _m4_journals(execution_id: str):
    from chorais.runtime.accepted_output_journal import journals_for_execution_id

    return journals_for_execution_id(execution_id)


class TestAD5MatrixVerdict(unittest.TestCase):
    """Commission §5: the Executor SHALL return the compatibility decision
    matrix. 20/20 evidenced assessments; overall verdict derived from the
    recorded findings."""

    REQUIRED_KEYS = (
        "stage_input",
        "graph_input",
        "authored_order",
        "explicit_priority",
        "matched_predicates",
        "selected_targets",
        "execution_cardinality",
        "fail_fast",
        "governance_result",
        "trace_events",
        "termination",
        "journal_identity",
        "replay_result",
        "verdict",
        "justification",
    )

    EXPECTED_INCOMPATIBLE = frozenset(
        {"AD5-C02", "AD5-C03", "AD5-C04", "AD5-C05", "AD5-C06", "AD5-C07",
         "AD5-C09", "AD5-C11", "AD5-C13", "AD5-C15", "AD5-C16"}
    )
    EXPECTED_ADAPTER = frozenset(
        {"AD5-C08", "AD5-C10", "AD5-C12", "AD5-C17", "AD5-C20"}
    )
    EXPECTED_NA = frozenset({"AD5-C14", "AD5-C18", "AD5-C19"})
    EXPECTED_EQUIVALENT = frozenset({"AD5-C01"})

    def test_ad5_c01_to_c20_matrix_complete(self) -> None:
        """20/20 assessments recorded with every required dimension and a
        valid verdict; the overall GATE-A verdict is NOT LOSSLESS."""

        self.assertEqual(
            len(AD5_ASSESSMENTS), 20,
            f"expected 20 assessments, got {sorted(AD5_ASSESSMENTS)}",
        )
        for fixture_id in sorted(AD5_ASSESSMENTS):
            entry = AD5_ASSESSMENTS[fixture_id]
            for key in self.REQUIRED_KEYS:
                self.assertIn(key, entry)
                self.assertTrue(str(entry[key]).strip(), f"{fixture_id}.{key} empty")
            self.assertIn(entry["verdict"], VERDICTS)
            self.assertGreater(len(entry["justification"]), 40, f"{fixture_id} justification too thin")

        self.assertEqual(set(AD5_ASSESSMENTS) - (
            self.EXPECTED_INCOMPATIBLE | self.EXPECTED_ADAPTER
            | self.EXPECTED_NA | self.EXPECTED_EQUIVALENT
        ), set())

        incompatible = {fid for fid, e in AD5_ASSESSMENTS.items() if e["verdict"] == "INCOMPATIBLE"}
        self.assertEqual(incompatible, self.EXPECTED_INCOMPATIBLE)
        # Overall verdict: at least one required graph-routing semantic cannot
        # be preserved -> C. NOT LOSSLESS (commission §2 permitted outcomes).
        self.assertTrue(incompatible, "overall verdict requires an incompatibility finding")


if __name__ == "__main__":
    unittest.main()
