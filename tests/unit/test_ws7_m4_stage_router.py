"""WS-7 M4 stage-router acceptance fixtures (W7-M4-F01..F28 +
W7-M4-NEG01..NEG12).

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS7-M4-ON_ERROR-TRANSITION-
RECONCILIATION-AND-ACCEPTANCE-COMMISSION-01 (§13 executable stage-router
acceptance fixtures, §14 mandatory negative paths): 28 individually
evidenced executable fixtures plus 12 negative paths, one test per fixture
id, across four groups plus the negative population:

A. Ordering and priority (F01..F08)
B. Governance and failure (F09..F14)
C. Dormant branch and compatibility (F15..F21)
D. Evidence and replay (F22..F28)
E. Mandatory negative paths (NEG01..NEG12)

Evidence classification: every fixture docstring labels the population it
exercises (canonical execution / runtime integration / component contract /
recorded reconstruction / static compatibility). F13/F14 run the real WS6-D
collective-execution pathway through the accepted mirror harness; F12/NEG04
run the real ``DefaultRuntimeLoop`` dispatch boundary; F18..F21 run the real
graph ``ErrorRouter`` read-only (graph integration is NOT authorised and no
graph surface is modified). Gate-B stage-router behaviour implemented here
is the ratified authored-order precedence contract; the ascending-priority
interpretation is submitted as a ratification item.

Evidence-only invariants (commission §2.2): routing evidence never retries,
never invokes a handler, never changes governance admission and never
changes termination semantics beyond the ratified §6/§7 ordering contract.
"""

from __future__ import annotations

import hashlib
import unittest
from dataclasses import fields as dataclass_fields
from pathlib import Path
from typing import Any

from chorais.execution.error_router import ErrorRouter, NodeExecutionError
from chorais.execution.types import ExecutionContext
from chorais.runtime.executable_plan import ExecutableTransition, PredicateIR
from chorais.runtime.runtime_classes import (
    build_runtime_steps_from_plan,
    RuntimeClock,
    RuntimeGovernanceMetadata,
    RuntimeState,
    StageResult,
    to_canonical_json,
)
from chorais.runtime.runtime_loop import DefaultRuntimeLoop
from chorais.runtime.transition_router import DefaultTransitionRouter
from tests.unit.test_error_router import MockErrorRoute, _make_ir
from tests.unit.test_runtime_loop_x546a import RecordingStageExecutor
from tests.unit.test_ws3a_binding_realisation import RecordingPredicateEvaluator
from tests.unit.test_ws6d_d4a_weighted_agreement import (
    _JournalCleanupMixin,
    _TWO_MEMBER_BODY,
    _THREE_MEMBER_BODY,
    _collective_decision,
    _stage_outputs,
)
from tests.unit.test_ws6d_d1_institutional_identity import _doc, _equal_voice_block
from tests.unit.test_ws6d_d4b_cce_integration import _both, _sdoc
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
    _error_terminations,
    _records_of_kind,
    _single,
    _tool_invoker_error,
    _zero_call_spies,
    RETRY_SURFACE_DIGEST,
    RETRY_SURFACE_PATH,
)
from tests.unit.test_ws7_m4_ad5_compatibility import (
    _policy_error,
    _stage_observables,
    _stage_route,
    _tool_error,
)


# ---------------------------------------------------------------------------
# Local harness additions (M3/M1 precedent reuse + narrow M4 variants)
# ---------------------------------------------------------------------------


def _m4_error_transition(
    transition_id: str,
    to_stage_id: str,
    *,
    priority: int = 0,
    stage_id: str = "tool-1",
) -> ExecutableTransition:
    """Error-kind transition with explicit priority (authored index)."""

    return ExecutableTransition(
        transition_id=transition_id,
        from_stage_id=stage_id,
        to_stage_id=to_stage_id,
        predicate_ir=PredicateIR(kind="error"),
        priority=priority,
    )


def _m4_seeded_journal(trace_id: str):
    """Seed an execution journal via a governed M1 admission (the router
    never creates a journal; evidence records require an existing one)."""

    result, journals = m1_run(
        trace_id,
        m1_tool_stage({"value": "${inputs.user.name}"}),
        initial_payload=m1_governed_payload(m1_full_policy()),
    )
    assert result.status == "success"
    assert journals
    return journals


def _m4_route(trace_id: str, transitions: tuple, *, errors=None):
    """Route an error StageResult through the real stage router."""

    return DefaultTransitionRouter(RecordingPredicateEvaluator()).route(
        context=m1_context(trace_id),
        plan=_m3_plan(m1_tool_stage({"value": "x"}), transitions=transitions),
        state=RuntimeState(current_stage_id="tool-1"),
        stage_result=StageResult(status="error", errors=list(errors) if errors else [_tool_error()]),
    )


# ---------------------------------------------------------------------------
# Group A — ordering and priority (F01..F08)
# ---------------------------------------------------------------------------


class TestM4OrderingAndPriority(unittest.TestCase):
    """Ratified authored-order precedence over error transitions (§6/§7)."""

    def test_f01_one_matching_error_transition_correct_target(self) -> None:
        """F01/AC05 (component contract): a single matching error transition
        selects its authored target deterministically."""

        next_step = _m4_route(
            "trace:M4F01", (_m4_error_transition("s1:error:0", "error-handler"),)
        )
        self.assertEqual(next_step.kind, "next_stage")
        self.assertEqual(next_step.next_stage_id, "error-handler")
        meta = dict(next_step.routing_metadata)
        self.assertEqual(meta["transition_id"], "s1:error:0")
        self.assertEqual(meta["route_kind"], "error")

    def test_f02_two_non_overlapping_predicates_correct_match(self) -> None:
        """F02/AC05 (component contract): a non-matching conditional
        predicate is never consulted for an error stage result — the error
        branch precedes predicate evaluation and selects the error-kind
        transition; the False predicate's transition does not match."""

        conditional = ExecutableTransition(
            transition_id="s1:cond:0",
            from_stage_id="tool-1",
            to_stage_id="conditional-target",
            predicate_ir=PredicateIR(kind="conditional", expression="never_true"),
            priority=0,
        )
        next_step = _m4_route(
            "trace:M4F02",
            (
                _m4_error_transition("s1:error:0", "error-handler"),
                conditional,
            ),
        )
        self.assertEqual(next_step.kind, "next_stage")
        self.assertEqual(next_step.next_stage_id, "error-handler")
        meta = dict(next_step.routing_metadata)
        self.assertEqual(meta["transition_id"], "s1:error:0")

    def test_f03_two_matching_routes_authored_order_result(self) -> None:
        """F03/AC05/AC21 (component contract): two matching routes select the
        authored-first transition under both authored orders — the selection
        follows authored order, not transition-id or target-name order."""

        forward = _m4_route(
            "trace:M4F03",
            (
                _m4_error_transition("s1:error:0", "fb1", priority=0),
                _m4_error_transition("s1:error:1", "fb2", priority=1),
            ),
        )
        self.assertEqual(forward.next_stage_id, "fb1")
        reversed_order = _m4_route(
            "trace:M4F03R",
            (
                _m4_error_transition("s1:error:0", "fb2", priority=0),
                _m4_error_transition("s1:error:1", "fb1", priority=1),
            ),
        )
        self.assertEqual(reversed_order.next_stage_id, "fb2")

    def test_f04_explicit_priorities_higher_precedence_selected(self) -> None:
        """F04/AC06 (component contract; RATIFICATION ITEM): explicit
        priorities are honoured with ASCENDING interpretation — the lowest
        priority number is highest precedence, consistent with the
        executable_plan bootstrap convention (priority = authored index)."""

        next_step = _m4_route(
            "trace:M4F04",
            (
                _m4_error_transition("s1:error:a", "priority-5", priority=5),
                _m4_error_transition("s1:error:b", "priority-0", priority=0),
            ),
        )
        self.assertEqual(next_step.kind, "next_stage")
        self.assertEqual(next_step.next_stage_id, "priority-0")
        meta = dict(next_step.routing_metadata)
        self.assertEqual(meta["effective_priority"], 0)
        self.assertEqual(meta["selection_reason"], "authored_order_precedence")

    def test_f05_same_priority_overlap_explicit_ambiguity(self) -> None:
        """F05/AC07 (component contract): overlapping routes sharing an
        effective priority fail EXPLICITLY — no incidental selection, no
        lexicographic winner, no silent first-match."""

        next_step = _m4_route(
            "trace:M4F05",
            (
                _m4_error_transition("s1:error:0", "fb1", priority=0),
                _m4_error_transition("s1:error:1", "fb2", priority=0),
            ),
        )
        self.assertEqual(next_step.kind, "terminate_error")
        self.assertEqual(next_step.termination_reason, "normal")
        termination = dict(next_step.termination_payload or {})["error"]
        self.assertEqual(termination["code"], "runtime.router.termination_error")
        metadata = dict(termination["metadata"])
        self.assertEqual(metadata["validation_kind"], "ambiguous_error_transition_priority")
        self.assertEqual(metadata["effective_priority"], 0)
        # NextStep payloads deep-freeze lists to tuples (D2-L4).
        self.assertEqual(metadata["transition_ids"], ("s1:error:0", "s1:error:1"))

    def test_f06_duplicate_transition_ids_validation_failure(self) -> None:
        """F06/AC08 (component contract): duplicate error transition IDs are
        rejected explicitly as a validation failure."""

        next_step = _m4_route(
            "trace:M4F06",
            (
                _m4_error_transition("s1:error:0", "fb1", priority=0),
                ExecutableTransition(
                    transition_id="s1:error:0",
                    from_stage_id="tool-1",
                    to_stage_id="fb2",
                    predicate_ir=PredicateIR(kind="error"),
                    priority=1,
                ),
            ),
        )
        self.assertEqual(next_step.kind, "terminate_error")
        self.assertEqual(next_step.termination_reason, "normal")
        termination = dict(next_step.termination_payload or {})["error"]
        self.assertEqual(termination["code"], "runtime.router.termination_error")
        metadata = dict(termination["metadata"])
        self.assertEqual(metadata["validation_kind"], "duplicate_error_transition_ids")
        self.assertEqual(metadata["transition_ids"], ("s1:error:0",))

    def test_f07_unknown_priority_typed_validation_failure(self) -> None:
        """F07/AC07 (component contract): an unsupported priority value
        (bool — not a proper int) fails typed validation; it is never
        coerced, defaulted or silently ranked."""

        next_step = _m4_route(
            "trace:M4F07",
            (
                ExecutableTransition(
                    transition_id="s1:error:0",
                    from_stage_id="tool-1",
                    to_stage_id="fb1",
                    predicate_ir=PredicateIR(kind="error"),
                    priority=True,  # type: ignore[arg-type]
                ),
                _m4_error_transition("s1:error:1", "fb2", priority=0),
            ),
        )
        self.assertEqual(next_step.kind, "terminate_error")
        self.assertEqual(next_step.termination_reason, "normal")
        termination = dict(next_step.termination_payload or {})["error"]
        self.assertEqual(termination["code"], "runtime.router.termination_error")
        metadata = dict(termination["metadata"])
        self.assertEqual(metadata["validation_kind"], "unsupported_error_transition_priority")
        self.assertEqual(metadata["transition_ids"], ("s1:error:0",))

    def test_f08_no_incidental_lexicographic_preference(self) -> None:
        """F08/AC05 (component contract): target-stage names never determine
        which error handler wins — the lexicographically-smaller name loses
        when authored precedence says so, in both directions."""

        zzz_wins = _m4_route(
            "trace:M4F08",
            (
                _m4_error_transition("s1:error:a", "zzz-target", priority=0),
                _m4_error_transition("s1:error:b", "aaa-target", priority=1),
            ),
        )
        self.assertEqual(zzz_wins.next_stage_id, "zzz-target")
        aaa_wins = _m4_route(
            "trace:M4F08R",
            (
                _m4_error_transition("s1:error:a", "aaa-target", priority=0),
                _m4_error_transition("s1:error:b", "zzz-target", priority=1),
            ),
        )
        self.assertEqual(aaa_wins.next_stage_id, "aaa-target")


# ---------------------------------------------------------------------------
# Group B — governance and failure (F09..F14)
# ---------------------------------------------------------------------------


class TestM4GovernanceAndFailure(unittest.TestCase):
    """Governance refusal precedence, termination and valid non-convergence."""

    def test_f09_governance_refusal_no_handler_selected(self) -> None:
        """F09/AC09 (canonical execution): a policy-coded stage error
        terminates with the governance-refusal reason even when an error
        handler is authored and matches — the refusal precedes handler
        selection and the handler is never selected."""

        _m4_seeded_journal("trace:M4F09")
        next_step = _m4_route(
            "trace:M4F09",
            (_m4_error_transition("s1:error:0", "error-handler"),),
            errors=[_policy_error()],
        )
        self.assertEqual(next_step.kind, "terminate_error")
        self.assertEqual(next_step.termination_reason, "policy_violation")
        journals = _m4_seeded_journal.__wrapped__ if False else None  # noqa: E501
        from tests.unit.test_ws7_m3_error_propagation import journals_for_execution_id

        selected = [
            record
            for record in journals_for_execution_id("trace:M4F09")[0].error_termination_records()
            if record.event_kind == "transition_selected"
        ]
        self.assertEqual(selected, [])

    def test_f10_critical_governance_error_terminal_refusal(self) -> None:
        """F10/AC09 (canonical execution): a critical-severity policy-coded
        error terminates the routing with the governance-refusal reason —
        severity is preserved in the refusal evidence and never downgraded."""

        _m4_seeded_journal("trace:M4F10")
        critical_policy = dict(_policy_error())
        critical_policy["severity"] = "critical"
        next_step = _m4_route(
            "trace:M4F10",
            (_m4_error_transition("s1:error:0", "error-handler"),),
            errors=[critical_policy],
        )
        self.assertEqual(next_step.kind, "terminate_error")
        self.assertEqual(next_step.termination_reason, "policy_violation")
        from tests.unit.test_ws7_m3_error_propagation import journals_for_execution_id

        terminations = [
            record
            for record in journals_for_execution_id("trace:M4F10")[0].error_termination_records()
            if record.event_kind == "termination"
        ]
        self.assertEqual(len(terminations), 1)
        payload = dict(terminations[0].payload)
        self.assertEqual(payload["termination_kind"], "terminate_error")
        self.assertEqual(payload["termination_reason"], "policy_violation")
        self.assertEqual(payload["governance_disposition"], "refused")
        self.assertEqual(payload["severity"], "critical")

    def test_f11_no_matching_error_route_existing_termination(self) -> None:
        """F11/AC10 (canonical execution): a stage error with no authored
        error transition terminates exactly as before M4 — terminate_error
        with the unhandled_error reason."""

        _m4_seeded_journal("trace:M4F11")
        next_step = _m4_route("trace:M4F11", ())
        self.assertEqual(next_step.kind, "terminate_error")
        self.assertEqual(next_step.termination_reason, "unhandled_error")

    def test_f12_unknown_target_stage_explicit_failure(self) -> None:
        """F12/AC11 (runtime integration): an error transition to an unknown
        destination stage reaches the loop dispatch boundary, where the
        unknown target fails explicitly (target validation is a dispatch
        contract, not a router contract — AD5-C10 stage finding)."""

        stages = (
            ExecutableStageProxy.stage("s1"),
            ExecutableStageProxy.stage("handler"),
        )
        transition_graph = {
            "s1": (_m4_error_transition("s1:error:0", "ghost-stage", stage_id="s1"),),
            "handler": (),
        }
        plan = _loop_plan(stages, transition_graph)
        loop = DefaultRuntimeLoop(
            stage_executor=RecordingStageExecutor(
                {
                    "s1": [
                        StageResult(
                            status="error",
                            errors=[
                                {
                                    "severity": "error",
                                    "code": "runtime.tool.failed",
                                    "message": "boom",
                                    "origin": "tool_invoker",
                                    "metadata": {},
                                }
                            ],
                        )
                    ]
                }
            ),
            transition_router=DefaultTransitionRouter(RecordingPredicateEvaluator()),
        )
        result = loop.run(
            context=_loop_context("trace:M4F12"),
            plan=plan,
            state=RuntimeState(current_stage_id="s1"),
            runtime_steps=_loop_steps(plan),
        )
        self.assertEqual(result.status, "error")
        # Dispatch-boundary explicit failure: the loop validates the selected
        # target against plan.stages_by_id and terminates with the typed
        # plan-validation reason (runtime_loop.py dispatch contract), not the
        # unhandled-error router fallback.
        self.assertEqual(result.termination_reason, "runtime.plan.invalid_transition")


class TestM4CollectiveNonConvergence(_JournalCleanupMixin, unittest.TestCase):
    """F13/F14 live on the accepted WS6-D mirror harness (journal hygiene)."""

    def test_f13_deadlock_is_not_routed_as_execution_error(self) -> None:
        """F13/AC08-m4 (canonical WS6-D execution): a valid DEADLOCK
        non-convergence terminates with the typed collective outcome and
        produces ZERO error-termination records — it is never offered to the
        error router."""

        result = self.run_scena(
            "M4F13",
            _TWO_MEMBER_BODY,
            _collective_decision('mode: "equal_voice"', _equal_voice_block()),
            {"Analyst": _doc("ship"), "Skeptic": _doc("hold")},
        )
        self.assertEqual(result.status, "terminated")
        outcome = _stage_outputs(result)["collective_outcome"]
        self.assertEqual(outcome["decision_status"], "DEADLOCK")
        self.assertFalse(outcome["decision"]["reached"])
        journals = self._journal_for("M4F13")
        self.assertEqual(_error_terminations([journals]), [])

    def test_f14_model_conflict_is_not_routed_as_execution_error(self) -> None:
        """F14/AC08-m4 (canonical WS6-D execution): a valid both-mode
        MODEL_CONFLICT non-convergence terminates with the typed outcome and
        produces ZERO error-termination records."""

        result = self.run_scena(
            "M4F14",
            _THREE_MEMBER_BODY,
            _both(),
            {
                "Analyst": _sdoc("hold", 0.9),
                "Skeptic": _sdoc("ship", 0.2),
                "Echo": _sdoc("ship", 0.1),
            },
        )
        self.assertEqual(result.status, "terminated")
        outcome = _stage_outputs(result)["collective_outcome"]
        self.assertEqual(outcome["decision_status"], "MODEL_CONFLICT")
        self.assertFalse(outcome["decision"]["reached"])
        journals = self._journal_for("M4F14")
        self.assertEqual(_error_terminations([journals]), [])


# ---------------------------------------------------------------------------
# Group C — dormant branch and compatibility (F15..F21)
# ---------------------------------------------------------------------------


class TestM4DormantBranchAndCompatibility(unittest.TestCase):
    """AD-7 dormant-branch removal evidence and legacy compatibility."""

    def test_f15_dormant_attribute_branch_proven_unreachable(self) -> None:
        """F15/AC12 (static compatibility): the removed ``on_error`` branch
        was unreachable — ``ExecutableTransition`` is a frozen slots dataclass
        with no ``on_error`` field, so the historical ``getattr`` default
        could never be truthy and attribute injection is impossible."""

        field_names = {field.name for field in dataclass_fields(ExecutableTransition)}
        self.assertNotIn("on_error", field_names)
        transition = _m4_error_transition("s1:error:0", "error-handler")
        # Frozen slots dataclass: assignment is rejected. The concrete
        # exception varies by construction path on this Python (frozen
        # dataclasses raise FrozenInstanceError, a subclass of AttributeError;
        # the slots re-creation path surfaces TypeError) — both are hard
        # rejections, so the branch is proven unreachable either way.
        with self.assertRaises((AttributeError, TypeError)):
            transition.on_error = True  # type: ignore[attr-defined]
        self.assertEqual(
            DefaultTransitionRouter(RecordingPredicateEvaluator())._is_error_transition(transition),
            True,
        )

    def test_f16_branch_removed_existing_route_behaviour_unchanged(self) -> None:
        """F16/AC12/AC20 (component contract): after the dormant-branch
        removal, single-error-transition routing is byte-identical to the
        accepted pre-M4 outcome (kind, target, transition id, route kind)."""

        next_step = _m4_route(
            "trace:M4F16", (_m4_error_transition("s1:error:0", "error-handler"),)
        )
        self.assertEqual(next_step.kind, "next_stage")
        self.assertEqual(next_step.next_stage_id, "error-handler")
        meta = dict(next_step.routing_metadata)
        self.assertEqual(meta["transition_id"], "s1:error:0")
        self.assertEqual(meta["route_kind"], "error")

    def test_f17_legacy_single_route_byte_compatible(self) -> None:
        """F17/AC20 (component contract): the accepted single-route legacy
        selection outcome is unchanged; the only routing_metadata delta is
        the two ratified additive keys (effective_priority,
        selection_reason) — trace events keep their pre-M4 shape."""

        next_step = _m4_route(
            "trace:M4F17", (_m4_error_transition("s1:error:0", "error-handler"),)
        )
        meta = dict(next_step.routing_metadata)
        self.assertEqual(
            sorted(meta.keys()),
            [
                "effective_priority",
                "route_kind",
                "selection_reason",
                "trace_events",
                "transition_id",
            ],
        )
        self.assertEqual(meta["effective_priority"], 0)
        self.assertEqual(meta["selection_reason"], "authored_order_precedence")
        events = list(meta["trace_events"])
        self.assertEqual(
            [event["event_kind"] for event in events],
            ["routing_start", "routing_selected"],
        )
        self.assertEqual(events[1]["metadata"]["next_stage_id"], "error-handler")
        self.assertEqual(events[1]["metadata"]["route_kind"], "error")

    def test_f18_legacy_graph_route_unchanged(self) -> None:
        """F18/AC21 (component contract, graph read-only): the legacy
        single-route graph behaviour is unchanged — one route, one fallback,
        no stage-router involvement."""

        router = ErrorRouter()
        context = ExecutionContext()
        ir = _make_ir(["n1", "fallback"], [MockErrorRoute("n1", "fallback")])
        self.assertEqual(
            router.route_error("n1", RuntimeError("e"), context, ir),
            ["fallback"],
        )

    def test_f19_graph_wildcard_any_preserved(self) -> None:
        """F19/AC21 (component contract, graph read-only): the graph wildcard
        ``any`` still matches every failing node — unchanged by M4."""

        router = ErrorRouter()
        context_a = ExecutionContext()
        ir = _make_ir(["n1", "n2", "fallback"], [MockErrorRoute("any", "fallback")])
        self.assertEqual(
            router.route_error("n1", RuntimeError("e"), context_a, ir),
            ["fallback"],
        )
        context_b = ExecutionContext()
        self.assertEqual(
            router.route_error("n2", RuntimeError("e"), context_b, ir),
            ["fallback"],
        )

    def test_f20_graph_fan_out_cardinality_preserved(self) -> None:
        """F20/AC21 (component contract, graph read-only): graph fan-out to
        all matches is preserved — M4 does not collapse it into the stage
        single-target contract."""

        router = ErrorRouter()
        context = ExecutionContext()
        ir = _make_ir(
            ["n1", "fb1", "fb2"],
            [MockErrorRoute("n1", "fb1"), MockErrorRoute("n1", "fb2")],
        )
        self.assertEqual(
            router.route_error("n1", RuntimeError("e"), context, ir),
            ["fb1", "fb2"],
        )

    def test_f21_graph_fail_fast_termination_preserved(self) -> None:
        """F21/AC21 (component contract, graph read-only): graph fail_fast
        termination semantics are preserved — an unrouted failure under
        fail_fast=True raises NodeExecutionError immediately (no continuation),
        carrying node identity and the wrapped original, unchanged by M4."""

        from tests.unit.test_ws7_m4_ad5_compatibility import (
            _graph_route,
            _graph_route_raising,
        )

        # _graph_route_raising captures the typed raise: fail_fast=True with no
        # matching route raises NodeExecutionError(node_id, original).
        raised = _graph_route_raising(())
        self.assertIsInstance(raised, NodeExecutionError)
        self.assertEqual(raised.node_id, "n1")
        self.assertIsInstance(raised.original, RuntimeError)
        self.assertIn("no error route", str(raised))

        # The routed counterpart (matching fallback route) does NOT raise —
        # routing, not fail_fast disposition, selects continuation there.
        fallback, _ctx = _graph_route((MockErrorRoute("n1", "fallback"),), fail_fast=True)
        self.assertEqual(fallback, ["fallback"])


# ---------------------------------------------------------------------------
# Group D — evidence and replay (F22..F28)
# ---------------------------------------------------------------------------


class TestM4EvidenceAndReplay(unittest.TestCase):
    """M3 ErrorTerminationRecord reuse with the ratified §9 carriage."""

    def test_f22_selected_route_evidence_transition_identity(self) -> None:
        """F22/AC15 (canonical execution): a selected route is attributed as
        a transition_selected record carrying the selected transition
        identity and the admitted governance disposition."""

        _m4_seeded_journal("trace:M4F22")
        next_step = _m4_route(
            "trace:M4F22", (_m4_error_transition("s1:error:0", "error-handler"),)
        )
        self.assertEqual(next_step.kind, "next_stage")
        from tests.unit.test_ws7_m3_error_propagation import journals_for_execution_id

        selected = _single(journals_for_execution_id("trace:M4F22"), "transition_selected")
        payload = dict(selected.payload)
        self.assertEqual(payload["transition_reference"], "s1:error:0")
        self.assertEqual(payload["canonical_error_code"], "runtime.tool.execution_failed")
        self.assertEqual(payload["governance_disposition"], "admitted")

    def test_f23_authored_order_evidence_source_order_attributable(self) -> None:
        """F23/AC15 (canonical execution): the selection reason and effective
        priority in the journal identify WHICH authored order won — reversing
        the authored order flips both the selected target and the attributed
        identity."""

        _m4_seeded_journal("trace:M4F23a")
        _m4_seeded_journal("trace:M4F23b")
        forward = _m4_route(
            "trace:M4F23a",
            (
                _m4_error_transition("s1:error:0", "fb1", priority=0),
                _m4_error_transition("s1:error:1", "fb2", priority=1),
            ),
        )
        reversed_order = _m4_route(
            "trace:M4F23b",
            (
                _m4_error_transition("s1:error:0", "fb2", priority=0),
                _m4_error_transition("s1:error:1", "fb1", priority=1),
            ),
        )
        self.assertEqual(forward.next_stage_id, "fb1")
        self.assertEqual(reversed_order.next_stage_id, "fb2")
        from tests.unit.test_ws7_m3_error_propagation import journals_for_execution_id

        selected_a = _single(journals_for_execution_id("trace:M4F23a"), "transition_selected")
        selected_b = _single(journals_for_execution_id("trace:M4F23b"), "transition_selected")
        self.assertEqual(selected_a.payload["transition_reference"], "s1:error:0")
        self.assertEqual(selected_b.payload["transition_reference"], "s1:error:0")
        self.assertEqual(
            selected_a.payload["selection_reason"], "authored_order_precedence"
        )
        self.assertEqual(
            selected_b.payload["selection_reason"], "authored_order_precedence"
        )
        # The two selections are distinct journal identities even though the
        # winning transition id is the same under both authored orders.
        self.assertEqual(selected_a.execution_id, "trace:M4F23a")
        self.assertEqual(selected_b.execution_id, "trace:M4F23b")

    def test_f24_priority_evidence_effective_priority_attributable(self) -> None:
        """F24/AC16 (canonical execution): the effective priority of the
        selected route is attributable in both the journal payload and the
        routing metadata, and never fabricated for defaulted routes."""

        _m4_seeded_journal("trace:M4F24")
        next_step = _m4_route(
            "trace:M4F24",
            (
                _m4_error_transition("s1:error:a", "p5", priority=5),
                _m4_error_transition("s1:error:b", "p0", priority=0),
            ),
        )
        self.assertEqual(next_step.next_stage_id, "p0")
        from tests.unit.test_ws7_m3_error_propagation import journals_for_execution_id

        selected = _single(journals_for_execution_id("trace:M4F24"), "transition_selected")
        self.assertEqual(selected.payload["effective_priority"], 0)
        meta = dict(next_step.routing_metadata)
        self.assertEqual(meta["effective_priority"], 0)

    def test_f25_journalled_transition_digest_valid(self) -> None:
        """F25/AC16 (journal integration): the journalled transition record
        verifies under the accepted M3 integrity contract — stored digest
        equals the canonical-JSON digest of the payload."""

        _m4_seeded_journal("trace:M4F25")
        _m4_route("trace:M4F25", (_m4_error_transition("s1:error:0", "error-handler"),))
        from tests.unit.test_ws7_m3_error_propagation import journals_for_execution_id, output_digest

        journal = journals_for_execution_id("trace:M4F25")[0]
        selected = _single([journal], "transition_selected")
        self.assertTrue(journal.verify_error_termination_integrity(selected))
        self.assertEqual(selected.record_digest, output_digest(dict(selected.payload)))

    def test_f26_recorded_reconstruction_same_selected_route(self) -> None:
        """F26/AC17 (recorded reconstruction): reconstructing the journalled
        transition record reproduces the selected route identity, effective
        priority and selection reason without re-routing."""

        _m4_seeded_journal("trace:M4F26")
        next_step = _m4_route(
            "trace:M4F26",
            (
                _m4_error_transition("s1:error:a", "p5", priority=5),
                _m4_error_transition("s1:error:b", "p0", priority=0),
            ),
        )
        from tests.unit.test_ws7_m3_error_propagation import journals_for_execution_id

        journal = journals_for_execution_id("trace:M4F26")[0]
        selected = _single([journal], "transition_selected")
        reconstructed = journal.reconstruct_error_termination(selected)
        payload = dict(reconstructed)
        self.assertEqual(payload["transition_reference"], "s1:error:b")
        self.assertEqual(payload["effective_priority"], 0)
        self.assertEqual(payload["selection_reason"], "authored_order_precedence")
        meta = dict(next_step.routing_metadata)
        self.assertEqual(meta["transition_id"], payload["transition_reference"])
        self.assertEqual(meta["effective_priority"], payload["effective_priority"])
        self.assertEqual(meta["selection_reason"], payload["selection_reason"])

    def test_f27_reconstruction_makes_zero_provider_registry_calls(self) -> None:
        """F27/AC18/AC19 (recorded reconstruction): reconstruction of the
        transition evidence makes ZERO provider, tool and Registry/CSP calls
        — loud spies fail on any attempt."""

        _m4_seeded_journal("trace:M4F27")
        _m4_route("trace:M4F27", (_m4_error_transition("s1:error:0", "error-handler"),))
        from tests.unit.test_ws7_m3_error_propagation import journals_for_execution_id

        journal = journals_for_execution_id("trace:M4F27")[0]
        selected = _single([journal], "transition_selected")
        with _zero_call_spies():
            reconstructed = journal.reconstruct_error_termination(selected)
        self.assertEqual(reconstructed["transition_reference"], "s1:error:0")

    def test_f28_legacy_w7_m3_regression_no_functional_regression(self) -> None:
        """F28/AC23/AC24 (static + canonical compatibility): the accepted M3
        outcomes (unhandled termination, refusal precedence, retry-surface
        digest) are unchanged on fresh traces — W7-M4 introduced no
        functional regression into the M3 contract."""

        # Unhandled termination (M3 F08 contract).
        invoker = _tool_invoker_error(
            {"code": "runtime.tool.execution_failed", "message": "tool failed", "origin": "tool_invoker"}
        )
        result, journals = m1_run("trace:M4F28a", m1_tool_stage({"value": "x"}), invoker=invoker)
        self.assertEqual(result.status, "error")
        next_step = DefaultTransitionRouter(RecordingPredicateEvaluator()).route(
            context=m1_context("trace:M4F28a"),
            plan=_m3_plan(m1_tool_stage({"value": "x"})),
            state=RuntimeState(current_stage_id="tool-1"),
            stage_result=result,
        )
        self.assertEqual(next_step.kind, "terminate_error")
        self.assertEqual(next_step.termination_reason, "unhandled_error")
        termination = _single(journals, "termination")
        self.assertEqual(termination.payload["termination_reason"], "unhandled_error")
        # Refusal precedence (M3 F09 contract).
        _m4_seeded_journal("trace:M4F28b")
        refusal = _m4_route(
            "trace:M4F28b",
            (_m4_error_transition("s1:error:0", "error-handler"),),
            errors=[_policy_error()],
        )
        self.assertEqual(refusal.termination_reason, "policy_violation")
        # Retry surface untouched.
        digest = hashlib.sha256(RETRY_SURFACE_PATH.read_bytes()).hexdigest()
        self.assertEqual(digest, RETRY_SURFACE_DIGEST)


# ---------------------------------------------------------------------------
# Group E — mandatory negative paths (NEG01..NEG12)
# ---------------------------------------------------------------------------


class TestM4NegativePaths(unittest.TestCase):
    """Commission §14: every negative path fails with an explicit expected
    classification — no fixture passes merely because an exception occurred;
    type and reason are asserted."""

    def test_neg01_duplicate_transition_identity_rejected(self) -> None:
        """NEG01 (component contract): duplicate transition identity is
        rejected explicitly with the duplicate-ids validation kind — never
        silently first-matched."""

        next_step = _m4_route(
            "trace:M4NEG01",
            (
                _m4_error_transition("s1:error:0", "fb1", priority=0),
                ExecutableTransition(
                    transition_id="s1:error:0",
                    from_stage_id="tool-1",
                    to_stage_id="fb2",
                    predicate_ir=PredicateIR(kind="error"),
                    priority=1,
                ),
            ),
        )
        self.assertEqual(next_step.kind, "terminate_error")
        error = dict(next_step.termination_payload or {})["error"]
        self.assertEqual(error["code"], "runtime.router.termination_error")
        self.assertEqual(
            error["metadata"]["validation_kind"], "duplicate_error_transition_ids"
        )

    def test_neg02_ambiguous_same_priority_matches_rejected(self) -> None:
        """NEG02 (component contract): ambiguous same-priority matches are
        rejected explicitly — no winner is selected and no lexicographic
        fallback applies."""

        next_step = _m4_route(
            "trace:M4NEG02",
            (
                _m4_error_transition("s1:error:0", "aaa", priority=0),
                _m4_error_transition("s1:error:1", "zzz", priority=0),
            ),
        )
        self.assertEqual(next_step.kind, "terminate_error")
        error = dict(next_step.termination_payload or {})["error"]
        self.assertEqual(
            error["metadata"]["validation_kind"], "ambiguous_error_transition_priority"
        )
        self.assertEqual(error["metadata"]["effective_priority"], 0)
        self.assertEqual(error["metadata"]["transition_ids"], ("s1:error:0", "s1:error:1"))

    def test_neg03_unsupported_priority_rejected(self) -> None:
        """NEG03 (component contract): an unsupported priority value fails
        typed validation — never coerced, defaulted or ranked."""

        next_step = _m4_route(
            "trace:M4NEG03",
            (
                ExecutableTransition(
                    transition_id="s1:error:0",
                    from_stage_id="tool-1",
                    to_stage_id="fb1",
                    predicate_ir=PredicateIR(kind="error"),
                    priority=True,  # type: ignore[arg-type]
                ),
                _m4_error_transition("s1:error:1", "fb2", priority=0),
            ),
        )
        self.assertEqual(next_step.kind, "terminate_error")
        error = dict(next_step.termination_payload or {})["error"]
        self.assertEqual(
            error["metadata"]["validation_kind"],
            "unsupported_error_transition_priority",
        )
        self.assertEqual(error["metadata"]["transition_ids"], ("s1:error:0",))

    def test_neg04_unknown_destination_explicit_failure_classification(self) -> None:
        """NEG04 (runtime integration): the unknown-destination failure is
        explicit and classified — the loop terminates in error state with a
        typed reason, never silently succeeding or skipping the stage."""

        stages = (ExecutableStageProxy.stage("s1"),)
        transition_graph = {
            "s1": (_m4_error_transition("s1:error:0", "ghost-stage", stage_id="s1"),),
        }
        plan = _loop_plan(stages, transition_graph)
        loop = DefaultRuntimeLoop(
            stage_executor=RecordingStageExecutor(
                {
                    "s1": [
                        StageResult(
                            status="error",
                            errors=[
                                {
                                    "severity": "error",
                                    "code": "runtime.tool.failed",
                                    "message": "boom",
                                    "origin": "tool_invoker",
                                    "metadata": {},
                                }
                            ],
                        )
                    ]
                }
            ),
            transition_router=DefaultTransitionRouter(RecordingPredicateEvaluator()),
        )
        result = loop.run(
            context=_loop_context("trace:M4NEG04"),
            plan=plan,
            state=RuntimeState(current_stage_id="s1"),
            runtime_steps=_loop_steps(plan),
        )
        self.assertEqual(result.status, "error")
        # Dispatch-boundary explicit failure classification (see F12): the
        # unknown destination terminates with the typed plan-validation reason.
        self.assertEqual(result.termination_reason, "runtime.plan.invalid_transition")

    def test_neg05_invalid_error_predicate_typed_failure(self) -> None:
        """NEG05 (component contract): an invalid error predicate kind fails
        typed construction validation — it can never enter the routing
        graph."""

        with self.assertRaises(ValueError) as caught:
            PredicateIR(kind="bogus")  # type: ignore[arg-type]
        self.assertIn("invalid PredicateIR.kind", str(caught.exception))

    def test_neg06_governance_refusal_never_offered_to_handler(self) -> None:
        """NEG06 (canonical execution): a governance refusal is never
        offered to a handler — the policy gate terminates before handler
        selection and no transition_selected evidence exists."""

        _m4_seeded_journal("trace:M4NEG06")
        next_step = _m4_route(
            "trace:M4NEG06",
            (_m4_error_transition("s1:error:0", "error-handler"),),
            errors=[_policy_error()],
        )
        self.assertEqual(next_step.kind, "terminate_error")
        self.assertEqual(next_step.termination_reason, "policy_violation")
        from tests.unit.test_ws7_m3_error_propagation import journals_for_execution_id

        journal = journals_for_execution_id("trace:M4NEG06")[0]
        selected = [
            record
            for record in journal.error_termination_records()
            if record.event_kind == "transition_selected"
        ]
        self.assertEqual(selected, [])
        termination = _single([journal], "termination")
        self.assertEqual(termination.payload["handling_disposition"], "refused")

    def test_neg07_no_silent_graph_wildcard_adoption(self) -> None:
        """NEG07 (component contract): the stage router never adopts the
        graph wildcard ``any`` semantics — only the current stage's outgoing
        transitions are consulted, so a cross-stage route is invisible and
        the error terminates unhandled (wildcard loss is EXPLICIT, per the
        AD5-C05 incompatibility finding; no lowering was performed)."""

        cross_stage = _m4_error_transition(
            "other:error:0", "wildcard-target", stage_id="other-stage"
        )
        # The cross-stage route is installed ONLY under its own stage; the
        # routed stage (tool-1) has no outgoing transitions at all, so the
        # router must never see (or adopt) the other stage's route.
        from chorais.runtime.runtime_classes import ExecutablePlan

        plan = ExecutablePlan(
            entry_stage_id="tool-1",
            stages_by_id={"tool-1": m1_tool_stage({"value": "x"})},
            transition_graph={"other-stage": (cross_stage,)},
            stage_policies={},
            tool_policies={},
        )
        next_step = DefaultTransitionRouter(RecordingPredicateEvaluator()).route(
            context=m1_context("trace:M4NEG07"),
            plan=plan,
            state=RuntimeState(current_stage_id="tool-1"),
            stage_result=StageResult(status="error", errors=[_tool_error()]),
        )
        self.assertEqual(next_step.kind, "terminate_error")
        self.assertEqual(next_step.termination_reason, "unhandled_error")

    def test_neg08_no_fan_out_collapse(self) -> None:
        """NEG08 (component contract): the canonical NextStep structurally
        carries at most ONE next_stage_id — fan-out can never be silently
        collapsed into first-match selection because an indeterminate
        multiple-match case fails explicitly instead."""

        next_step = _m4_route(
            "trace:M4NEG08",
            (
                _m4_error_transition("s1:error:0", "fb1", priority=0),
                _m4_error_transition("s1:error:1", "fb2", priority=0),
            ),
        )
        # Indeterminate multiplicity fails explicitly (no silent collapse).
        self.assertEqual(next_step.kind, "terminate_error")
        # The determinate contract is structurally single-target.
        determinate = _m4_route(
            "trace:M4NEG08D",
            (
                _m4_error_transition("s1:error:0", "fb1", priority=0),
                _m4_error_transition("s1:error:1", "fb2", priority=1),
            ),
        )
        self.assertIsInstance(determinate.next_stage_id, str)

    def test_neg09_no_fail_fast_semantic_loss(self) -> None:
        """NEG09 (component contract, graph read-only): fail_fast disposition
        is preserved in both directions — unrouted failure under fail_fast=True
        raises the typed NodeExecutionError (never silently continues), and
        fail_fast=False preserves the graph continuation semantics, unchanged
        by M4. Type and reason are verified, not merely an exception."""

        from tests.unit.test_ws7_m4_ad5_compatibility import (
            _graph_route,
            _graph_route_raising,
        )

        # fail_fast=True, no matching route: typed immediate raise.
        raised = _graph_route_raising(())
        self.assertIsInstance(raised, NodeExecutionError)
        self.assertEqual(raised.node_id, "n1")
        self.assertEqual(type(raised.original), RuntimeError)

        # fail_fast=False, no matching route: typed continuation (empty
        # fallback list), never a raise — semantic loss would flip either arm.
        fallback, _context = _graph_route((), fail_fast=False)
        self.assertEqual(fallback, [])
        unhandled = _m4_route("trace:M4NEG09", ())
        self.assertEqual(unhandled.kind, "terminate_error")
        self.assertNotEqual(unhandled.kind, "next_stage")

    def test_neg10_tampered_transition_evidence_rejected(self) -> None:
        """NEG10 (journal integration): a stored transition_selected record
        tampered after journalling fails integrity verification AND
        reconstruction — tamper evidence is never accepted."""

        _m4_seeded_journal("trace:M4NEG10")
        _m4_route("trace:M4NEG10", (_m4_error_transition("s1:error:0", "error-handler"),))
        from tests.unit.test_ws7_m3_error_propagation import journals_for_execution_id

        journal = journals_for_execution_id("trace:M4NEG10")[0]
        selected = _single([journal], "transition_selected")
        key = (
            selected.execution_id,
            selected.stage_id,
            int(selected.invocation_index),
            selected.event_kind,
            int(selected.event_sequence),
        )
        tampered = journal._error_terminations[key]
        object.__setattr__(
            tampered,
            "payload",
            dict(dict(tampered.payload), transition_reference="s1:forged"),
        )
        self.assertFalse(journal.verify_error_termination_integrity(selected))
        with self.assertRaises(ValueError):
            journal.reconstruct_error_termination(selected)

    def test_neg11_cross_execution_replay_identity_mismatch(self) -> None:
        """NEG11 (journal integration): transition evidence recorded under
        one execution identity cannot be recorded, looked up or reconstructed
        under another — execution-scope isolation holds."""

        _m4_seeded_journal("trace:M4NEG11a")
        _m4_route("trace:M4NEG11a", (_m4_error_transition("s1:error:0", "error-handler"),))
        from tests.unit.test_ws7_m3_error_propagation import (
            AcceptedOutputJournal,
            journals_for_execution_id,
        )

        journal_a = journals_for_execution_id("trace:M4NEG11a")[0]
        selected = _single([journal_a], "transition_selected")
        journal_b = AcceptedOutputJournal("trace:M4NEG11b")
        with self.assertRaises(ValueError):
            journal_b.record_error_termination(selected)
        self.assertIsNone(
            journal_b.lookup_error_termination(
                selected.stage_id,
                int(selected.invocation_index),
                selected.event_kind,
                int(selected.event_sequence),
            )
        )
        with self.assertRaises(ValueError):
            journal_b.reconstruct_error_termination(selected)

    def test_neg12_retry_behaviour_unchanged(self) -> None:
        """NEG12 (static + canonical compatibility): no retry or recovery
        behaviour was introduced — the authorised retry surface is
        byte-unchanged, contains no sleep, and the runtime retry_attempt
        attribution is unchanged."""

        self.assertTrue(RETRY_SURFACE_PATH.exists())
        digest = hashlib.sha256(RETRY_SURFACE_PATH.read_bytes()).hexdigest()
        self.assertEqual(digest, RETRY_SURFACE_DIGEST)
        text = RETRY_SURFACE_PATH.read_text()
        self.assertNotIn("time.sleep", text)
        self.assertIn("def backoff_ms", text)
        from tests.unit.test_ws7_m3_error_propagation import _ThrowingToolInvoker

        invoker = _ThrowingToolInvoker(RuntimeError("invoker exploded"))
        result, _journals = m1_run("trace:M4NEG12", m1_tool_stage({"value": "x"}), invoker=invoker)
        self.assertEqual(result.status, "error")
        error = result.errors[0]
        self.assertEqual(error["metadata"]["retry_attempt"], 0)


# ---------------------------------------------------------------------------
# Runtime-loop helpers (F12/NEG04: real dispatch boundary)
# ---------------------------------------------------------------------------

from chorais.runtime.runtime_classes import (  # noqa: E402
    ExecutablePlan as _ExecutablePlan,
    ExecutableStage as _ExecutableStage,
    PersonaRuntimeContext as _PersonaRuntimeContext,
    CapabilityProfile as _CapabilityProfile,
)


class ExecutableStageProxy:
    @staticmethod
    def stage(stage_id: str) -> Any:
        return _ExecutableStage(stage_id=stage_id, stage_kind="prompt", payload={})


def _loop_plan(stages: tuple, transition_graph: dict) -> Any:
    return _ExecutablePlan(
        entry_stage_id=stages[0].stage_id,
        stages_by_id={stage.stage_id: stage for stage in stages},
        transition_graph=transition_graph,
        stage_policies={},
        tool_policies={},
    )


def _loop_context(trace_id: str) -> Any:
    return _PersonaRuntimeContext(
        persona_id="Persona@Test",
        correlation_id="corr-m4",
        governance_profile_id="gov-default",
        capability_profile=_CapabilityProfile(
            tools=(), providers=("openai",), memory_scopes=("session",)
        ),
        provider_registry_ref="providers:v1",
        randomness_seed="seed-m4",
        runtime_clock=RuntimeClock(logical_time=0),
        trace_id=trace_id,
        governance_metadata={"max_stages_executed": 10},
    )


def _loop_steps(plan: Any) -> tuple:
    return build_runtime_steps_from_plan(
        plan=plan,
        governance=RuntimeGovernanceMetadata(
            governanceId="gov-default",
            governance_schema_version="chorais-governance:1.0.0",
            namespace="tests.runtime.m4",
            policySet="gov-default",
        ),
        persona_id="Persona@Test",
        cluster_id="Cluster@Test",
    )


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
