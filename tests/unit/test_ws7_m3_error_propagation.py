"""WS-7 M3 error-propagation and termination-evidence acceptance fixtures
(W7-M3-F01..F36 + W7-M3-NEG01..NEG16).

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS7-M3-ERROR-PROPAGATION-TERMINATION-
AND-EVIDENCE-INTEGRITY-IMPLEMENTATION-COMMISSION-01 (§12 fixture matrix,
§13 mandatory negative-path matrix): 52 individually evidenced executable
fixtures, one test per fixture id, across six groups plus the negative
population:

A. Origin and propagation (F01..F06)
B. Handling and governance (F07..F10)
   Valid non-convergence (F11, F12)
C. Transition and termination (F13..F18)
D. Journal integrity (F19..F26)
E. Reconstruction and replay (F27..F34)
F. Compatibility (F35, F36)
G. Mandatory negative paths (NEG01..NEG16)

Evidence classification: every fixture docstring labels the population it
exercises (canonical execution / runtime integration / journal integration /
component contract / recorded reconstruction / static compatibility). A
component-only test never substitutes for a required canonical-execution
fixture: F01..F10, F13..F18, F27..F31 and F33..F34 run the real
``DefaultStageExecutor`` and ``DefaultTransitionRouter`` surfaces; F11/F12
run the real WS6-D collective-execution pathway through the accepted mirror
harness. Zero-call spies (F31/F32/NEG14/NEG15) prove recorded
reconstruction makes no provider, tool or Registry/CSP call.

Evidence-only (commission §2.2): recording error/termination evidence
retries no operation, invokes no handler, changes no transition selection,
no governance admission and no execution ceiling. Retry behaviour is
preserved and statically pinned (F35/NEG16).
"""

from __future__ import annotations

import hashlib
import unittest
from contextlib import contextmanager
from pathlib import Path
from typing import Any, Mapping
from unittest import mock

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
    ExecutableTransition,
    PredicateIR,
    ToolPolicy,
)
from chorais.runtime.provider_adapter import DefaultProviderAdapter
from chorais.runtime.runtime_classes import (
    RuntimeState,
    StageResult,
    ToolInvocationResult,
    canonical_error,
    to_canonical_json,
)
from chorais.runtime.stage_executor import DefaultStageExecutor
from chorais.runtime.transition_router import DefaultTransitionRouter
from tests.unit.test_ws3a_binding_realisation import (
    RecordingPredicateEvaluator,
    RecordingToolInvoker,
)
from tests.unit.test_ws6d_d1_institutional_identity import _doc, _equal_voice_block
from tests.unit.test_ws6d_d4a_weighted_agreement import (
    _JournalCleanupMixin,
    _TWO_MEMBER_BODY,
    _THREE_MEMBER_BODY,
    _collective_decision,
    _stage_outputs,
)
from tests.unit.test_ws6d_d4b_cce_integration import _both, _sdoc
from tests.unit.test_ws7_m1_governance_evidence import (
    RecordingMemoryAdapterM1,
    m1_context,
    m1_evidence,
    m1_full_policy,
    m1_governed_payload,
    m1_run,
    m1_tool_stage,
)

# Authorized pre-edit digest of the retry surface (no-edit grant evidence;
# commission §9.1 read-only compatibility assessment).
RETRY_SURFACE_DIGEST = "54701378508a34bd314f6227975eae7d562887b7fe97ddf566b11fd5e956c2f6"
RETRY_SURFACE_PATH = Path("chorais/execution/provider/retry_fallback_runtime.py")


# ---------------------------------------------------------------------------
# Local harness additions (M1 precedent reuse + narrow M3 variants)
# ---------------------------------------------------------------------------


def _m3_tool_stage(arguments: dict, *, error_handling: dict | None = None) -> Any:
    """Tool stage mirroring ``m1_tool_stage`` with optional error handling."""

    from chorais.runtime.runtime_classes import ExecutableStage

    payload: dict[str, Any] = {
        "tool_ids": ["echo"],
        "provider_id": "openai",
        "invocations": [{"kind": "tool", "target": "echo", "arguments": arguments}],
    }
    if error_handling is not None:
        payload["error_handling"] = error_handling
    return ExecutableStage(stage_id="tool-1", stage_kind="tool", payload=payload)


def _m3_error_stage(stage_id: str = "err-1", **config: Any) -> Any:
    from chorais.runtime.runtime_classes import ExecutableStage

    return ExecutableStage(stage_id=stage_id, stage_kind="error", payload=dict(config))


def _m3_plan(stage: Any, *, transitions: tuple = (), tool_policies: dict | None = None) -> Any:
    from chorais.runtime.runtime_classes import ExecutablePlan

    return ExecutablePlan(
        entry_stage_id=stage.stage_id,
        stages_by_id={stage.stage_id: stage},
        transition_graph={stage.stage_id: tuple(transitions)},
        stage_policies={},
        tool_policies=tool_policies or {"echo": ToolPolicy(tool_id="echo", allowed=True)},
    )


def _m3_error_transition(
    stage_id: str = "tool-1",
    transition_id: str = "s1:error:0",
    to_stage_id: str = "error-handler",
) -> ExecutableTransition:
    return ExecutableTransition(
        transition_id=transition_id,
        from_stage_id=stage_id,
        to_stage_id=to_stage_id,
        predicate_ir=PredicateIR(kind="error"),
        priority=0,
    )


def _tool_invoker_error(error: Mapping[str, Any]) -> RecordingToolInvoker:
    """Invoker whose single tool returns one upstream error mapping."""

    return RecordingToolInvoker(
        responses={
            "echo": ToolInvocationResult(tool_id="echo", status="error", payload={}, error=dict(error))
        }
    )


class _ThrowingToolInvoker:
    """Invoker whose ``invoke`` raises (execute() generic-exception path)."""

    def __init__(self, exc: BaseException) -> None:
        self._exc = exc
        self.requests: list = []

    def invoke(self, request, *, context=None, state=None):
        self.requests.append(request)
        raise self._exc


def _error_terminations(journals) -> list[ErrorTerminationRecord]:
    return [record for journal in journals for record in journal.error_termination_records()]


def _records_of_kind(journals, kind: str) -> list[ErrorTerminationRecord]:
    return [record for record in _error_terminations(journals) if record.event_kind == kind]


def _single(journals, kind: str) -> ErrorTerminationRecord:
    records = _records_of_kind(journals, kind)
    assert len(records) == 1, f"expected one {kind} record, got {len(records)}"
    return records[0]


def _built_payload(execution_id: str, **overrides: Any) -> dict[str, Any]:
    kwargs: dict[str, Any] = dict(
        execution_id=execution_id,
        stage_id="tool-1",
        invocation_index=0,
        event_kind="error_raised",
        event_sequence=0,
        canonical_error_code="runtime.tool.execution_failed",
        severity="error",
        origin_subsystem="tool",
        origin_execution_scope="tool",
        causal_chain_reference="error-origin:tool:runtime.tool.execution_failed:tool-1",
        original_error_code="TOOL-E-42",
    )
    kwargs.update(overrides)
    return error_termination_record(**kwargs)


def _built_record(execution_id: str, **overrides: Any) -> ErrorTerminationRecord:
    payload = _built_payload(execution_id, **overrides)
    return ErrorTerminationRecord(
        execution_id=execution_id,
        stage_id=payload["stage_id"],
        invocation_index=payload["invocation_index"],
        event_kind=payload["event_kind"],
        event_sequence=payload["event_sequence"],
        record_digest=output_digest(dict(payload)),
        payload=payload,
    )


@contextmanager
def _zero_call_spies():
    """F31/NEG14/NEG15: fail loudly on any provider/tool/Registry call."""

    with mock.patch(
        "chorais.runtime.provider_runtime.invoke_provider",
        side_effect=AssertionError("provider dispatch during reconstruction"),
    ), mock.patch.object(
        DefaultStageExecutor,
        "_invoke_tool",
        side_effect=AssertionError("tool invocation during reconstruction"),
    ), mock.patch.object(
        DefaultProviderAdapter,
        "resolve_capabilities",
        side_effect=AssertionError("Registry/CSP rediscovery during reconstruction"),
    ), mock.patch.object(
        DefaultProviderAdapter,
        "invoke",
        side_effect=AssertionError("provider dispatch during reconstruction"),
    ):
        yield


# ---------------------------------------------------------------------------
# Group A — origin and propagation (F01..F06)
# ---------------------------------------------------------------------------


class TestM3OriginAndPropagation(unittest.TestCase):
    """Canonical-execution population: provider/tool/binding origins."""

    def test_f01_provider_timeout_original_identity_preserved(self) -> None:
        """F01/AC01/AC03/AC13/AC14 (canonical execution): a provider timeout
        raised through the tool-dispatch boundary is attributed with its
        carriage-supplied originating identity, provider origin and scope,
        admitted governance disposition and deterministic digest."""

        invoker = _tool_invoker_error(
            {
                "code": "runtime.provider.timeout",
                "message": "provider timed out",
                "origin": "provider_adapter",
                "metadata": {
                    "ws7_origin_subsystem": "provider",
                    "ws7_original_code": "X9.TIMEOUT",
                    "ws7_causal_reference": "error-origin:provider:X9.TIMEOUT:echo",
                },
            }
        )
        result, journals = m1_run("trace:M3F01", m1_tool_stage({"value": "x"}), invoker=invoker)
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "runtime.provider.timeout")
        raised = _single(journals, "error_raised")
        self.assertEqual(raised.execution_id, "trace:M3F01")
        self.assertEqual(raised.stage_id, "tool-1")
        self.assertEqual(raised.invocation_index, 0)
        self.assertEqual(raised.event_kind, "error_raised")
        self.assertEqual(raised.event_sequence, 0)
        self.assertEqual(raised.record_version, 1)
        payload = dict(raised.payload)
        self.assertEqual(payload["schema_version"], WS7_ERROR_TERMINATION_SCHEMA_VERSION)
        self.assertEqual(
            payload["event_reference"], "error-termination:trace:M3F01:tool-1:0:error_raised:0"
        )
        self.assertEqual(payload["canonical_error_code"], "runtime.provider.timeout")
        self.assertEqual(payload["original_error_code"], "X9.TIMEOUT")
        self.assertNotIn("original_code_absent_reason", payload)
        self.assertEqual(payload["origin_subsystem"], "provider")
        self.assertEqual(payload["origin_execution_scope"], "provider")
        self.assertEqual(payload["severity"], "error")
        self.assertEqual(payload["governance_disposition"], "admitted")
        self.assertEqual(payload["causal_chain_reference"], "error-origin:provider:X9.TIMEOUT:echo")
        self.assertEqual(raised.record_digest, output_digest(dict(payload)))

    def test_f02_tool_invocation_origin_preserved(self) -> None:
        """F02/AC03 (canonical execution): a tool-origin failure carries tool
        subsystem attribution and scope."""

        invoker = _tool_invoker_error(
            {
                "code": "runtime.tool.execution_failed",
                "message": "tool failed",
                "origin": "tool_invoker",
                "metadata": {
                    "ws7_origin_subsystem": "tool",
                    "ws7_original_code": "TOOL-E-42",
                },
            }
        )
        result, journals = m1_run("trace:M3F02", m1_tool_stage({"value": "x"}), invoker=invoker)
        self.assertEqual(result.status, "error")
        raised = _single(journals, "error_raised")
        payload = dict(raised.payload)
        self.assertEqual(payload["canonical_error_code"], "runtime.tool.execution_failed")
        self.assertEqual(payload["origin_subsystem"], "tool")
        self.assertEqual(payload["origin_execution_scope"], "tool")
        self.assertEqual(payload["original_error_code"], "TOOL-E-42")

    def test_f03_binding_failure_governance_refusal_classification(self) -> None:
        """F03/AC06/AC07 (canonical execution): an authored binding failure
        against a reserved governance key flows to the tool-stage error
        boundary with no carriage, and its policy-coded classification is
        recorded as REFUSED (never handler-eligible through evidence)."""

        stage = _m3_tool_stage(
            {"value": "${stages.prev._policy_state}"},
            error_handling={"on_error": "continue"},
        )
        result, journals = m1_run("trace:M3F03", stage)
        self.assertEqual(result.status, "handled_error")
        # No tool invocation occurred, so no error_raised record exists.
        self.assertEqual(_records_of_kind(journals, "error_raised"), [])
        classified = _single(journals, "error_classified")
        payload = dict(classified.payload)
        self.assertEqual(payload["canonical_error_code"], "runtime.policy.binding_reserved_key")
        self.assertEqual(payload["handling_disposition"], "refused")
        self.assertEqual(payload["governance_disposition"], "refused")
        self.assertEqual(payload["origin_subsystem"], "tool")
        self.assertEqual(payload["origin_execution_scope"], "stage")
        self.assertNotIn("original_error_code", payload)
        self.assertEqual(payload["original_code_absent_reason"], "no_original_code_available")

    def test_f04_x5_original_identity_survives_projection(self) -> None:
        """F04/AC01 (canonical execution): a carried X5 diagnostic identity
        (W7-M2 preservation contract) survives canonical projection into the
        error-termination record's original_error_code dimension."""

        invoker = _tool_invoker_error(
            {
                "code": "runtime.tool.error",
                "message": "validation failure upstream",
                "origin": "provider_adapter",
                "metadata": {
                    "ws7_origin_subsystem": "scena",
                    "ws7_original_code": "X5-VAL-001",
                },
            }
        )
        result, journals = m1_run("trace:M3F04", m1_tool_stage({"value": "x"}), invoker=invoker)
        self.assertEqual(result.status, "error")
        raised = _single(journals, "error_raised")
        payload = dict(raised.payload)
        self.assertEqual(payload["canonical_error_code"], "runtime.tool.error")
        self.assertEqual(payload["original_error_code"], "X5-VAL-001")
        self.assertNotIn("original_code_absent_reason", payload)

    def test_f05_raised_to_classified_causal_chain(self) -> None:
        """F05/AC04 (canonical execution): the classified downstream record's
        causal-chain reference is derived from the originating raised record's
        event identity, so the propagation chain is reconstructable from the
        journal alone (no caller carriage required)."""

        stage = _m3_tool_stage(
            {"value": "x"},
            error_handling={"on_error": "continue"},
        )
        invoker = _tool_invoker_error(
            {"code": "runtime.tool.execution_failed", "message": "tool failed", "origin": "tool_invoker"}
        )
        result, journals = m1_run("trace:M3F05", stage, invoker=invoker)
        self.assertEqual(result.status, "handled_error")
        raised = _single(journals, "error_raised")
        classified = _single(journals, "error_classified")
        self.assertEqual(
            classified.payload["causal_chain_reference"],
            raised.payload["event_reference"],
        )

    def test_f06_unknown_origin_explicit_absence(self) -> None:
        """F06/AC01/AC02 (canonical execution): an upstream error without any
        recognisable code or carriage is classified under the explicit
        runtime.tool.error fallback with an explicit original-code absence
        reason — never a fabricated identity."""

        invoker = _tool_invoker_error({"message": "opaque failure", "origin": "some_adapter"})
        result, journals = m1_run("trace:M3F06", m1_tool_stage({"value": "x"}), invoker=invoker)
        self.assertEqual(result.status, "error")
        raised = _single(journals, "error_raised")
        payload = dict(raised.payload)
        self.assertEqual(payload["canonical_error_code"], "runtime.tool.error")
        self.assertNotIn("original_error_code", payload)
        self.assertEqual(payload["original_code_absent_reason"], "no_original_code_available")


# ---------------------------------------------------------------------------
# Group B — handling and governance (F07..F10)
# ---------------------------------------------------------------------------


class TestM3HandlingAndGovernance(unittest.TestCase):
    """Handled/unhandled/refused classification at the accepted boundaries."""

    def test_f07_continue_path_handled_classification(self) -> None:
        """F07/AC06 (canonical execution): ``on_error: continue`` classifies
        a non-policy error as handled with admitted governance disposition
        and the accepted ``handled_error`` stage status."""

        stage = _m3_tool_stage({"value": "x"}, error_handling={"on_error": "continue"})
        invoker = _tool_invoker_error(
            {"code": "runtime.tool.execution_failed", "message": "tool failed", "origin": "tool_invoker"}
        )
        result, journals = m1_run("trace:M3F07", stage, invoker=invoker)
        self.assertEqual(result.status, "handled_error")
        classified = _single(journals, "error_classified")
        payload = dict(classified.payload)
        self.assertEqual(payload["handling_disposition"], "handled")
        self.assertEqual(payload["governance_disposition"], "admitted")
        self.assertEqual(payload["canonical_error_code"], "runtime.tool.execution_failed")

    def test_f08_no_matching_handler_unhandled_termination(self) -> None:
        """F08/AC06/AC11/AC12 (canonical execution): the default fail path
        records no stage-side classification; the transition router
        attributes the unhandled termination (terminate_error /
        unhandled_error)."""

        invoker = _tool_invoker_error(
            {"code": "runtime.tool.execution_failed", "message": "tool failed", "origin": "tool_invoker"}
        )
        result, journals = m1_run("trace:M3F08", m1_tool_stage({"value": "x"}), invoker=invoker)
        self.assertEqual(result.status, "error")
        self.assertEqual(_records_of_kind(journals, "error_classified"), [])
        self.assertEqual(len(_records_of_kind(journals, "error_raised")), 1)
        next_step = DefaultTransitionRouter(RecordingPredicateEvaluator()).route(
            context=m1_context("trace:M3F08"),
            plan=_m3_plan(m1_tool_stage({"value": "x"})),
            state=RuntimeState(current_stage_id="tool-1"),
            stage_result=result,
        )
        self.assertEqual(next_step.kind, "terminate_error")
        self.assertEqual(next_step.termination_reason, "unhandled_error")
        termination = _single(journals, "termination")
        payload = dict(termination.payload)
        self.assertEqual(payload["termination_kind"], "terminate_error")
        self.assertEqual(payload["termination_reason"], "unhandled_error")
        self.assertEqual(payload["handling_disposition"], "unhandled")
        self.assertEqual(payload["governance_disposition"], "admitted")

    def test_f09_governance_refusal_no_handler_bypass(self) -> None:
        """F09/AC07 (canonical execution; NEG05 execution complement): a
        policy-coded stage error terminates with the governance-refusal
        reason even when error transitions are authored — the refusal can
        never select a handler."""

        # Seeded with governance admission so the execution journal exists
        # before routing (the router never creates one).
        result, journals = m1_run(
            "trace:M3F09",
            m1_tool_stage({"value": "${inputs.user.name}"}),
            initial_payload=m1_governed_payload(m1_full_policy()),
        )
        self.assertEqual(result.status, "success")
        policy_error = canonical_error(
            code="runtime.policy.governance_blocked",
            message="governance refused",
            origin="governance",
            metadata={},
        )
        next_step = DefaultTransitionRouter(RecordingPredicateEvaluator()).route(
            context=m1_context("trace:M3F09"),
            plan=_m3_plan(m1_tool_stage({"value": "x"}), transitions=(_m3_error_transition(),)),
            state=RuntimeState(current_stage_id="tool-1"),
            stage_result=StageResult(status="error", errors=[policy_error]),
        )
        self.assertEqual(next_step.kind, "terminate_error")
        self.assertEqual(next_step.termination_reason, "policy_violation")
        termination = _single(journals, "termination")
        payload = dict(termination.payload)
        self.assertEqual(payload["termination_kind"], "terminate_error")
        self.assertEqual(payload["termination_reason"], "policy_violation")
        self.assertEqual(payload["handling_disposition"], "refused")
        self.assertEqual(payload["governance_disposition"], "refused")
        self.assertEqual(_records_of_kind(journals, "transition_selected"), [])

    def test_f10_critical_severity_governance_gate(self) -> None:
        """F10/AC07 (canonical execution): a critical-severity incoming error
        at the error stage is governance-refused regardless of its code —
        the gate is byte-identical and the classification is refused."""

        executor = DefaultStageExecutor(
            RecordingToolInvoker(), RecordingMemoryAdapterM1(), RecordingPredicateEvaluator()
        )
        error_stage = _m3_error_stage()
        state = RuntimeState(current_stage_id="err-1")
        state.accumulated_outputs["__last_error__"] = {
            "code": "runtime.tool.failed",
            "message": "critical failure",
            "origin": "tool_invoker",
            "severity": "critical",
        }
        result = executor.execute(
            m1_context("trace:M3F10"), _m3_plan(error_stage), state, "err-1"
        )
        self.assertEqual(result.status, "error")
        journals = journals_for_execution_id("trace:M3F10")
        classified = _single(journals, "error_classified")
        payload = dict(classified.payload)
        self.assertEqual(payload["severity"], "critical")
        self.assertEqual(payload["handling_disposition"], "refused")
        self.assertEqual(payload["governance_disposition"], "refused")


# ---------------------------------------------------------------------------
# Valid non-convergence (F11, F12)
# ---------------------------------------------------------------------------


class TestM3ValidNonConvergence(_JournalCleanupMixin, unittest.TestCase):
    """Canonical WS6-D collective-execution population (commission §4):
    valid non-convergence is never an execution error and never produces
    error/termination evidence."""

    def _assert_no_error_termination_records(self, scena_id: str) -> None:
        journals = journals_for_execution_id(f"trace:{scena_id}")
        self.assertTrue(journals)
        records = [record for journal in journals for record in journal.error_termination_records()]
        self.assertEqual(records, [])

    def test_f11_deadlock_is_not_an_execution_error(self) -> None:
        """F11/AC08 (canonical execution): a valid DEADLOCK non-convergence
        terminates with the typed collective outcome and produces ZERO
        error-termination records of any kind."""

        result = self.run_scena(
            "M3F11",
            _TWO_MEMBER_BODY,
            _collective_decision('mode: "equal_voice"', _equal_voice_block()),
            {"Analyst": _doc("ship"), "Skeptic": _doc("hold")},
        )
        self.assertEqual(result.status, "terminated")
        outcome = _stage_outputs(result)["collective_outcome"]
        self.assertEqual(outcome["decision_status"], "DEADLOCK")
        self.assertEqual(outcome["reason"]["code"], "equal_voice_tie")
        self.assertFalse(outcome["decision"]["reached"])
        self._assert_no_error_termination_records("M3F11")

    def test_f12_model_conflict_is_not_an_execution_error(self) -> None:
        """F12/AC08 (canonical execution): a valid both-mode MODEL_CONFLICT
        non-convergence terminates with the typed outcome and produces ZERO
        error-termination records of any kind."""

        result = self.run_scena(
            "M3F12",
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
        self._assert_no_error_termination_records("M3F12")


# ---------------------------------------------------------------------------
# Group C — transition and termination (F13..F18)
# ---------------------------------------------------------------------------


class TestM3TransitionAndTermination(unittest.TestCase):
    """Router evidence attribution; selection behaviour unchanged (AC09)."""

    def test_f13_error_transition_selection_attributed(self) -> None:
        """F13/AC09/AC10 (canonical execution): an authored error transition
        is selected by the unchanged first-match rule and attributed as a
        ``transition_selected`` record carrying the selected identity."""

        # Seeded with governance admission so the execution journal exists
        # before routing (the router never creates one).
        result, journals = m1_run(
            "trace:M3F13",
            m1_tool_stage({"value": "${inputs.user.name}"}),
            initial_payload=m1_governed_payload(m1_full_policy()),
        )
        self.assertEqual(result.status, "success")
        tool_error = canonical_error(
            code="runtime.tool.execution_failed",
            message="tool failed",
            origin="tool_invoker",
            metadata={},
        )
        next_step = DefaultTransitionRouter(RecordingPredicateEvaluator()).route(
            context=m1_context("trace:M3F13"),
            plan=_m3_plan(m1_tool_stage({"value": "x"}), transitions=(_m3_error_transition(),)),
            state=RuntimeState(current_stage_id="tool-1"),
            stage_result=StageResult(status="error", errors=[tool_error]),
        )
        self.assertEqual(next_step.kind, "next_stage")
        self.assertEqual(next_step.next_stage_id, "error-handler")
        selected = _single(journals, "transition_selected")
        payload = dict(selected.payload)
        self.assertEqual(payload["transition_reference"], "s1:error:0")
        self.assertEqual(payload["handling_disposition"], "unavailable")
        self.assertEqual(payload["governance_disposition"], "admitted")
        self.assertEqual(payload["canonical_error_code"], "runtime.tool.execution_failed")
        self.assertEqual(_records_of_kind(journals, "termination"), [])

    def test_f14_unhandled_stage_error_termination(self) -> None:
        """F14/AC11/AC12 (canonical execution): a stage error with no
        authored error transition terminates as terminate_error /
        unhandled_error with unhandled handling attribution."""

        # Seeded with governance admission so the execution journal exists
        # before routing (the router never creates one).
        result, journals = m1_run(
            "trace:M3F14",
            m1_tool_stage({"value": "${inputs.user.name}"}),
            initial_payload=m1_governed_payload(m1_full_policy()),
        )
        self.assertEqual(result.status, "success")
        tool_error = canonical_error(
            code="runtime.tool.execution_failed",
            message="tool failed",
            origin="tool_invoker",
            metadata={},
        )
        next_step = DefaultTransitionRouter(RecordingPredicateEvaluator()).route(
            context=m1_context("trace:M3F14"),
            plan=_m3_plan(m1_tool_stage({"value": "x"})),
            state=RuntimeState(current_stage_id="tool-1"),
            stage_result=StageResult(status="error", errors=[tool_error]),
        )
        self.assertEqual(next_step.kind, "terminate_error")
        self.assertEqual(next_step.termination_reason, "unhandled_error")
        termination = _single(journals, "termination")
        payload = dict(termination.payload)
        self.assertEqual(payload["termination_kind"], "terminate_error")
        self.assertEqual(payload["termination_reason"], "unhandled_error")
        self.assertEqual(payload["handling_disposition"], "unhandled")

    def test_f15_tool_stage_fail_path_termination_only(self) -> None:
        """F15/AC11/AC12 (canonical execution): the tool-stage ``fail`` path
        records NO stage-side classification; router termination evidence
        covers the failure with the unhandled reason."""

        invoker = _tool_invoker_error(
            {"code": "runtime.tool.execution_failed", "message": "tool failed", "origin": "tool_invoker"}
        )
        result, journals = m1_run("trace:M3F15", m1_tool_stage({"value": "x"}), invoker=invoker)
        self.assertEqual(result.status, "error")
        self.assertEqual(_records_of_kind(journals, "error_classified"), [])
        self.assertEqual(len(_records_of_kind(journals, "error_raised")), 1)
        next_step = DefaultTransitionRouter(RecordingPredicateEvaluator()).route(
            context=m1_context("trace:M3F15"),
            plan=_m3_plan(m1_tool_stage({"value": "x"})),
            state=RuntimeState(current_stage_id="tool-1"),
            stage_result=result,
        )
        self.assertEqual(next_step.termination_reason, "unhandled_error")
        termination = _single(journals, "termination")
        self.assertEqual(termination.payload["termination_reason"], "unhandled_error")

    def test_f16_provider_error_propagation_and_termination(self) -> None:
        """F16/AC04/AC10/AC11 (canonical execution): a provider-originated
        error propagates raised → router termination, and the termination
        record's causal chain references the originating raised identity."""

        invoker = _tool_invoker_error(
            {
                "code": "runtime.provider.timeout",
                "message": "provider timed out",
                "origin": "provider_adapter",
                "metadata": {"ws7_origin_subsystem": "provider", "ws7_original_code": "X9.TIMEOUT"},
            }
        )
        result, journals = m1_run("trace:M3F16", m1_tool_stage({"value": "x"}), invoker=invoker)
        self.assertEqual(result.status, "error")
        next_step = DefaultTransitionRouter(RecordingPredicateEvaluator()).route(
            context=m1_context("trace:M3F16"),
            plan=_m3_plan(m1_tool_stage({"value": "x"})),
            state=RuntimeState(current_stage_id="tool-1"),
            stage_result=result,
        )
        self.assertEqual(next_step.kind, "terminate_error")
        raised = _single(journals, "error_raised")
        termination = _single(journals, "termination")
        self.assertEqual(
            termination.payload["causal_chain_reference"], raised.payload["event_reference"]
        )
        self.assertEqual(termination.payload["canonical_error_code"], "runtime.provider.timeout")

    def test_f17_governance_refusal_before_dispatch(self) -> None:
        """F17/AC07 (canonical execution): a disallowed tool policy is
        refused at dispatch validation BEFORE invocation — captured-request
        semantics only (capture is an attempt, not a dispatch), refused M1
        governance evidence, and a policy-coded error_raised record."""

        invoker = RecordingToolInvoker()
        result, journals = m1_run(
            "trace:M3F17",
            m1_tool_stage({"value": "x"}),
            invoker=invoker,
            tool_policies={"echo": ToolPolicy(tool_id="echo", allowed=False)},
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "runtime.policy.tool_disallowed")
        # Capture-only: the request was captured but never dispatched; the
        # executor's empty placeholder output is the pre-existing refusal
        # shape (no tool payload is written).
        self.assertEqual(len(invoker.requests), 1)
        self.assertEqual(result.outputs.get("echo"), {})
        evidence = m1_evidence(journals, enforcement_point="dispatch_validation", decision="refused")
        self.assertTrue(evidence)
        raised = _single(journals, "error_raised")
        self.assertEqual(raised.payload["canonical_error_code"], "runtime.policy.tool_disallowed")

    def test_f18_router_evidence_free_byte_compatibility(self) -> None:
        """F18/AC09 (canonical execution + static compatibility): the router
        returns a byte-identical NextStep whether or not the execution's
        journal exists — evidence recording never alters routing output.
        Trace A ran the executor (journal present); trace B did not."""

        stage = m1_tool_stage({"value": "${inputs.user.name}"})
        # Seeded with governance admission so trace A's journal exists
        # before routing (the router never creates one).
        result_a, journals_a = m1_run(
            "trace:M3F18a", stage, initial_payload=m1_governed_payload(m1_full_policy())
        )
        self.assertEqual(result_a.status, "success")
        self.assertTrue(journals_for_execution_id("trace:M3F18a"))
        self.assertEqual(journals_for_execution_id("trace:M3F18b"), [])
        tool_error = canonical_error(
            code="runtime.tool.execution_failed",
            message="tool failed",
            origin="tool_invoker",
            metadata={},
        )
        router = DefaultTransitionRouter(RecordingPredicateEvaluator())
        plan = _m3_plan(stage)
        stage_result = StageResult(status="error", errors=[tool_error])
        step_a = router.route(
            context=m1_context("trace:M3F18a"),
            plan=plan,
            state=RuntimeState(current_stage_id="tool-1"),
            stage_result=stage_result,
        )
        step_b = router.route(
            context=m1_context("trace:M3F18b"),
            plan=plan,
            state=RuntimeState(current_stage_id="tool-1"),
            stage_result=stage_result,
        )
        self.assertEqual(step_a.kind, step_b.kind)
        self.assertEqual(step_a.termination_reason, step_b.termination_reason)
        self.assertEqual(step_a.next_stage_id, step_b.next_stage_id)
        self.assertEqual(
            to_canonical_json(step_a.routing_metadata), to_canonical_json(step_b.routing_metadata)
        )
        # The journal-present execution carries the termination evidence; the
        # journal-absent execution records nothing (never fabricated).
        termination_a = _single(journals_for_execution_id("trace:M3F18a"), "termination")
        self.assertEqual(termination_a.payload["termination_reason"], "unhandled_error")


# ---------------------------------------------------------------------------
# Group D — journal integrity (F19..F26)
# ---------------------------------------------------------------------------


class TestM3JournalIntegrity(unittest.TestCase):
    """Journal-integration population: identity, digest and isolation."""

    def _journal(self, execution_id: str, **overrides: Any) -> AcceptedOutputJournal:
        journal = AcceptedOutputJournal(execution_id)
        journal.record_error_termination(_built_record(execution_id, **overrides))
        return journal

    def test_f19_valid_record_versioned_and_digest_valid(self) -> None:
        """F19/AC13/AC14/AC15 (journal integration): a built record stores
        under the versioned schema with a verified digest and retrievable
        identity tuple."""

        journal = self._journal("trace:M3F19")
        record = journal.lookup_error_termination("tool-1", 0, "error_raised", 0)
        self.assertIsNotNone(record)
        assert record is not None
        self.assertEqual(record.payload["schema_version"], WS7_ERROR_TERMINATION_SCHEMA_VERSION)
        self.assertEqual(record.record_version, 1)
        self.assertEqual(record.record_digest, output_digest(dict(record.payload)))
        self.assertTrue(journal.verify_error_termination_integrity(record))

    def test_f20_duplicate_identical_record_idempotent(self) -> None:
        """F20/AC15 (journal integration): recording an identical record
        twice is an idempotent no-op returning a mutation-isolated copy."""

        journal = self._journal("trace:M3F20")
        duplicate = journal.record_error_termination(_built_record("trace:M3F20"))
        self.assertEqual(len(journal.error_termination_records()), 1)
        self.assertIsNot(duplicate, journal.error_termination_records()[0])
        self.assertTrue(journal.verify_error_termination_integrity(duplicate))

    def test_f21_same_identity_changed_payload_conflict(self) -> None:
        """F21/AC16 (journal integration): the same identity tuple with a
        different payload digest raises ``JournalConflictError`` and the
        original record survives unchanged."""

        journal = self._journal("trace:M3F21")
        conflicting_payload = _built_payload("trace:M3F21", severity="critical")
        conflicting = ErrorTerminationRecord(
            execution_id="trace:M3F21",
            stage_id="tool-1",
            invocation_index=0,
            event_kind="error_raised",
            event_sequence=0,
            record_digest=output_digest(dict(conflicting_payload)),
            payload=conflicting_payload,
        )
        with self.assertRaises(JournalConflictError):
            journal.record_error_termination(conflicting)
        original = journal.lookup_error_termination("tool-1", 0, "error_raised", 0)
        assert original is not None
        self.assertEqual(original.payload["severity"], "error")
        self.assertTrue(journal.verify_error_termination_integrity(original))

    def test_f22_tampered_payload_digest_rejected(self) -> None:
        """F22/AC17 (journal integration): a record whose payload no longer
        hashes to its recorded digest fails write-time verification with an
        explicit typed error."""

        journal = AcceptedOutputJournal("trace:M3F22")
        tampered = _built_record("trace:M3F22")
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

    def test_f23_missing_required_identity_fails(self) -> None:
        """F23/AC14 (journal integration): an empty stage_id fails typed
        validation at construction."""

        with self.assertRaises(ValueError):
            _built_payload("trace:M3F23", stage_id="")

    def test_f24_cross_execution_record_rejected(self) -> None:
        """F24/AC18 (journal integration): a record built for execution A
        cannot be recorded into execution B's journal — execution-scope
        isolation is preserved."""

        journal_a = self._journal("trace:M3F24a")
        journal_b = AcceptedOutputJournal("trace:M3F24b")
        foreign = journal_a.lookup_error_termination("tool-1", 0, "error_raised", 0)
        assert foreign is not None
        with self.assertRaises(ValueError):
            journal_b.record_error_termination(foreign)
        self.assertEqual(len(journal_a.error_termination_records()), 1)
        self.assertEqual(journal_b.error_termination_records(), [])

    def test_f25_multiple_errors_distinct_event_sequences(self) -> None:
        """F25/AC14 (journal integration): multiple errors within one
        invocation carry distinct deterministic event sequences derived from
        the journal's own population — never a global counter."""

        journal = self._journal("trace:M3F25")
        second = _built_record("trace:M3F25", event_sequence=1)
        journal.record_error_termination(second)
        self.assertEqual(journal.error_termination_sequence("tool-1", 0, "error_raised"), 2)
        records = sorted(
            journal.error_termination_records(), key=lambda r: r.event_sequence
        )
        self.assertEqual([record.event_sequence for record in records], [0, 1])
        self.assertEqual(
            records[0].payload["event_reference"],
            "error-termination:trace:M3F25:tool-1:0:error_raised:0",
        )
        self.assertEqual(
            records[1].payload["event_reference"],
            "error-termination:trace:M3F25:tool-1:0:error_raised:1",
        )

    def test_f26_record_read_isolation(self) -> None:
        """F26/AC18 (journal integration): mutating a retrieved record's
        payload leaves the journalled evidence verifiable — reads hand out
        mutation-isolated copies."""

        journal = self._journal("trace:M3F26")
        record = journal.lookup_error_termination("tool-1", 0, "error_raised", 0)
        assert record is not None
        record.payload["canonical_error_code"] = "runtime.tool.tampered"
        self.assertTrue(journal.verify_error_termination_integrity(record))


# ---------------------------------------------------------------------------
# Group E — reconstruction and replay (F27..F34)
# ---------------------------------------------------------------------------


class TestM3Reconstruction(unittest.TestCase):
    """Recorded reconstruction without any execution side effect (AC19..AC21)."""

    def _provider_timeout_run(self, trace_id: str):
        invoker = _tool_invoker_error(
            {
                "code": "runtime.provider.timeout",
                "message": "provider timed out",
                "origin": "provider_adapter",
                "metadata": {"ws7_origin_subsystem": "provider", "ws7_original_code": "X9.TIMEOUT"},
            }
        )
        return m1_run(trace_id, m1_tool_stage({"value": "x"}), invoker=invoker)

    def _route_termination(self, trace_id: str, stage_result: StageResult, *, transitions: tuple = ()):
        return DefaultTransitionRouter(RecordingPredicateEvaluator()).route(
            context=m1_context(trace_id),
            plan=_m3_plan(m1_tool_stage({"value": "x"}), transitions=transitions),
            state=RuntimeState(current_stage_id="tool-1"),
            stage_result=stage_result,
        )

    def test_f27_recorded_error_reconstruction(self) -> None:
        """F27/AC19/AC01/AC02 (recorded reconstruction): the recorded
        error_raised payload reconstructs with the same canonical and
        originating identities."""

        _, journals = self._provider_timeout_run("trace:M3F27")
        raised = _single(journals, "error_raised")
        reconstructed = journals[0].reconstruct_error_termination(raised)
        self.assertEqual(reconstructed["canonical_error_code"], "runtime.provider.timeout")
        self.assertEqual(reconstructed["original_error_code"], "X9.TIMEOUT")
        self.assertEqual(dict(reconstructed), dict(raised.payload))

    def test_f28_recorded_termination_reconstruction(self) -> None:
        """F28/AC19/AC11/AC12 (recorded reconstruction): the recorded router
        termination reconstructs with the same termination kind and reason."""

        # The failing run creates the journal with its raised error; the
        # router then attributes the termination against the same execution.
        invoker_result, journals = self._provider_timeout_run("trace:M3F28")
        self._route_termination("trace:M3F28", invoker_result)
        termination = _single(journals, "termination")
        reconstructed = journals[0].reconstruct_error_termination(termination)
        self.assertEqual(reconstructed["termination_kind"], "terminate_error")
        self.assertEqual(reconstructed["termination_reason"], "unhandled_error")
        self.assertEqual(dict(reconstructed), dict(termination.payload))

    def test_f29_recorded_refused_classification_reconstruction(self) -> None:
        """F29/AC19/AC07 (recorded reconstruction): the error stage's refused
        classification reconstructs with handling and governance refusals
        preserved — the refusal evidence is integrity-protected history."""

        executor = DefaultStageExecutor(
            RecordingToolInvoker(), RecordingMemoryAdapterM1(), RecordingPredicateEvaluator()
        )
        error_stage = _m3_error_stage()
        state = RuntimeState(current_stage_id="err-1")
        state.accumulated_outputs["__last_error__"] = {
            "code": "runtime.tool.failed",
            "message": "critical failure",
            "origin": "tool_invoker",
            "severity": "critical",
        }
        result = executor.execute(
            m1_context("trace:M3F29"), _m3_plan(error_stage), state, "err-1"
        )
        self.assertEqual(result.status, "error")
        journals = journals_for_execution_id("trace:M3F29")
        classified = _single(journals, "error_classified")
        reconstructed = journals[0].reconstruct_error_termination(classified)
        self.assertEqual(reconstructed["handling_disposition"], "refused")
        self.assertEqual(reconstructed["governance_disposition"], "refused")
        self.assertEqual(dict(reconstructed), dict(classified.payload))

    def test_f30_recorded_transition_reconstruction(self) -> None:
        """F30/AC19/AC10 (recorded reconstruction): the recorded
        transition_selected record reconstructs with the same selected
        transition identity."""

        # Seeded with governance admission so the execution journal exists
        # before routing (the router never creates one).
        m1_run(
            "trace:M3F30",
            m1_tool_stage({"value": "${inputs.user.name}"}),
            initial_payload=m1_governed_payload(m1_full_policy()),
        )
        journals = journals_for_execution_id("trace:M3F30")
        tool_error = canonical_error(
            code="runtime.tool.execution_failed",
            message="tool failed",
            origin="tool_invoker",
            metadata={},
        )
        # The authored error transition makes the router select (first-match,
        # unchanged) instead of terminating unhandled.
        self._route_termination(
            "trace:M3F30",
            StageResult(status="error", errors=[tool_error]),
            transitions=(_m3_error_transition(),),
        )
        selected = _single(journals, "transition_selected")
        reconstructed = journals[0].reconstruct_error_termination(selected)
        self.assertEqual(reconstructed["transition_reference"], "s1:error:0")
        self.assertEqual(dict(reconstructed), dict(selected.payload))

    def test_f31_reconstruction_zero_provider_and_tool_calls(self) -> None:
        """F31/AC20 (recorded reconstruction): reconstruction makes ZERO
        provider dispatches and ZERO tool invocations — spies fail loudly on
        any attempt."""

        _, journals = self._provider_timeout_run("trace:M3F31")
        raised = _single(journals, "error_raised")
        with _zero_call_spies():
            reconstructed = journals[0].reconstruct_error_termination(raised)
        self.assertEqual(reconstructed["canonical_error_code"], "runtime.provider.timeout")

    def test_f32_reconstruction_zero_registry_calls(self) -> None:
        """F32/AC21 (recorded reconstruction): reconstruction makes ZERO
        Registry/CSP rediscovery calls."""

        _, journals = self._provider_timeout_run("trace:M3F32")
        raised = _single(journals, "error_raised")
        with mock.patch.object(
            DefaultProviderAdapter,
            "resolve_capabilities",
            side_effect=AssertionError("Registry/CSP rediscovery during reconstruction"),
        ):
            reconstructed = journals[0].reconstruct_error_termination(raised)
        self.assertEqual(reconstructed["canonical_error_code"], "runtime.provider.timeout")

    def test_f33_missing_recorded_evidence_fails_explicitly(self) -> None:
        """F33/AC19 (recorded reconstruction): a lookup for a never-recorded
        identity returns None and reconstruction fails typed — no fabricated
        acceptance."""

        _, journals = self._provider_timeout_run("trace:M3F33")
        journal = journals[0]
        self.assertIsNone(journal.lookup_error_termination("tool-1", 0, "termination", 0))
        missing = _built_record(
            "trace:M3F33", event_kind="termination", termination_kind="terminate_error",
            termination_reason="unhandled_error", event_sequence=99,
        )
        with self.assertRaises(ValueError):
            journal.reconstruct_error_termination(missing)

    def test_f34_conflicting_recorded_evidence_fails_explicitly(self) -> None:
        """F34/AC19 (recorded reconstruction): reconstruction with an
        incoming record whose digest differs from the stored record raises
        ``JournalConflictError``."""

        _, journals = self._provider_timeout_run("trace:M3F34")
        journal = journals[0]
        stored = _single(journals, "error_raised")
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


# ---------------------------------------------------------------------------
# Group F — compatibility (F35, F36)
# ---------------------------------------------------------------------------


class TestM3Compatibility(unittest.TestCase):
    """Retry-surface preservation and M1/M2 coexistence."""

    def test_f35_retry_surface_preserved_with_runtime_evidence(self) -> None:
        """F35/AC22 (static compatibility + canonical execution): the
        authorised retry surface is byte-unchanged (no-edit grant), contains
        no sleep and keeps its backoff computation; the runtime evidence for
        a raised exception carries the unchanged retry_attempt attribution."""

        self.assertTrue(RETRY_SURFACE_PATH.exists())
        digest = hashlib.sha256(RETRY_SURFACE_PATH.read_bytes()).hexdigest()
        self.assertEqual(digest, RETRY_SURFACE_DIGEST)
        text = RETRY_SURFACE_PATH.read_text()
        self.assertNotIn("time.sleep", text)
        self.assertIn("def backoff_ms", text)
        invoker = _ThrowingToolInvoker(RuntimeError("invoker exploded"))
        result, journals = m1_run("trace:M3F35", m1_tool_stage({"value": "x"}), invoker=invoker)
        self.assertEqual(result.status, "error")
        error = result.errors[0]
        self.assertEqual(error["code"], "runtime.stage.unexpected_exception")
        self.assertEqual(error["metadata"]["exception_type"], "RuntimeError")
        self.assertEqual(error["metadata"]["retry_attempt"], 0)
        raised = _single(journals, "error_raised")
        payload = dict(raised.payload)
        self.assertEqual(payload["canonical_error_code"], "runtime.stage.unexpected_exception")
        self.assertEqual(payload["original_error_code"], "RuntimeError")
        self.assertEqual(payload["origin_subsystem"], "stage")
        self.assertEqual(
            payload["causal_chain_reference"],
            "error-origin:stage:runtime.stage.unexpected_exception:RuntimeError",
        )

    def test_f36_m1_evidence_and_m2_taxonomy_coexist(self) -> None:
        """F36/AC23/AC21/AC02 (canonical execution + static compatibility):
        M1 governance evidence, M3 error-termination evidence and the M2
        taxonomy coexist in one journal for the same refusal without any
        contract weakening."""

        invoker = RecordingToolInvoker()
        result, journals = m1_run(
            "trace:M3F36",
            m1_tool_stage({"value": "x"}),
            invoker=invoker,
            tool_policies={"echo": ToolPolicy(tool_id="echo", allowed=False)},
        )
        self.assertEqual(result.status, "error")
        evidence = m1_evidence(journals, enforcement_point="dispatch_validation", decision="refused")
        self.assertTrue(evidence)
        raised = _single(journals, "error_raised")
        self.assertEqual(raised.payload["canonical_error_code"], "runtime.policy.tool_disallowed")
        entry = taxonomy_entry_for_code("runtime.policy.tool_disallowed")
        self.assertIsNotNone(entry)


# ---------------------------------------------------------------------------
# Group G — mandatory negative paths (NEG01..NEG16)
# ---------------------------------------------------------------------------


class TestM3NegativePaths(unittest.TestCase):
    """Commission §13: every negative path fails with an explicit typed
    classification — no fixture passes merely because an exception occurred;
    type and reason are asserted."""

    def test_neg01_missing_original_error_identity(self) -> None:
        """NEG01 (component contract): neither an original code nor an
        explicit absence reason fails typed validation — absence is never
        silently accepted, and the two forms are mutually exclusive."""

        with self.assertRaises(ValueError):
            error_termination_record(
                execution_id="trace:M3NEG01",
                stage_id="tool-1",
                invocation_index=0,
                event_kind="error_raised",
                event_sequence=0,
                canonical_error_code="runtime.tool.execution_failed",
                severity="error",
                origin_subsystem="tool",
                origin_execution_scope="tool",
                causal_chain_reference="error-origin:tool:runtime.tool.execution_failed:tool-1",
            )
        with self.assertRaises(ValueError):
            error_termination_record(
                execution_id="trace:M3NEG01",
                stage_id="tool-1",
                invocation_index=0,
                event_kind="error_raised",
                event_sequence=0,
                canonical_error_code="runtime.tool.execution_failed",
                severity="error",
                origin_subsystem="tool",
                origin_execution_scope="tool",
                causal_chain_reference="error-origin:tool:runtime.tool.execution_failed:tool-1",
                original_error_code="TOOL-E-42",
                original_code_absent_reason="no_original_code_available",
            )

    def test_neg02_unsupported_canonical_error_code(self) -> None:
        """NEG02 (component contract + canonical execution): a non-runtime.*
        canonical code fails typed validation at construction; at execution,
        a legacy-coded upstream error records NO error-termination evidence
        (explicit skip, no fabricated canonical identity) while the stage
        still fails."""

        with self.assertRaises(ValueError):
            _built_payload(
                "trace:M3NEG02",
                canonical_error_code="binding.interpolation.invalid_filter_expression",
            )
        invoker = _tool_invoker_error(
            {"code": "E-LEGACY-42", "message": "legacy diagnostic", "origin": "tool_invoker"}
        )
        result, journals = m1_run("trace:M3NEG02", m1_tool_stage({"value": "x"}), invoker=invoker)
        self.assertEqual(result.status, "error")
        self.assertEqual(_error_terminations(journals), [])

    def test_neg03_invalid_severity(self) -> None:
        """NEG03 (component contract): an unsupported V5 severity fails typed
        validation (no silent downgrade, no invented vocabulary)."""

        with self.assertRaises(ValueError):
            _built_payload("trace:M3NEG03", severity="fatal")

    def test_neg04_missing_causal_reference(self) -> None:
        """NEG04 (component contract): an empty causal-chain reference fails
        typed validation."""

        with self.assertRaises(ValueError):
            _built_payload("trace:M3NEG04", causal_chain_reference="")

    def test_neg05_governance_refusal_never_reaches_handler(self) -> None:
        """NEG05 (canonical execution): a policy-coded incoming error at the
        error stage stays governance-refused — status error, no
        ``error_handled`` event, refused classification."""

        executor = DefaultStageExecutor(
            RecordingToolInvoker(), RecordingMemoryAdapterM1(), RecordingPredicateEvaluator()
        )
        error_stage = _m3_error_stage()
        state = RuntimeState(current_stage_id="err-1")
        state.accumulated_outputs["__last_error__"] = {
            "code": "runtime.policy.tool_disallowed",
            "message": "tool disallowed",
            "origin": "tool_invoker",
            "severity": "error",
        }
        result = executor.execute(
            m1_context("trace:M3NEG05"), _m3_plan(error_stage), state, "err-1"
        )
        self.assertEqual(result.status, "error")
        self.assertFalse(
            [event for event in result.events if event.get("event_kind") == "error_handled"]
        )
        journals = journals_for_execution_id("trace:M3NEG05")
        classified = _single(journals, "error_classified")
        self.assertEqual(classified.payload["handling_disposition"], "refused")
        self.assertEqual(classified.payload["governance_disposition"], "refused")

    def test_neg06_governance_fatal_severity_downgrade_rejected(self) -> None:
        """NEG06 (canonical execution): a critical-severity non-policy error
        cannot be downgraded — the critical gate refuses and the recorded
        severity stays critical."""

        executor = DefaultStageExecutor(
            RecordingToolInvoker(), RecordingMemoryAdapterM1(), RecordingPredicateEvaluator()
        )
        error_stage = _m3_error_stage()
        state = RuntimeState(current_stage_id="err-1")
        state.accumulated_outputs["__last_error__"] = {
            "code": "runtime.tool.failed",
            "message": "critical failure",
            "origin": "tool_invoker",
            "severity": "critical",
        }
        result = executor.execute(
            m1_context("trace:M3NEG06"), _m3_plan(error_stage), state, "err-1"
        )
        self.assertEqual(result.status, "error")
        journals = journals_for_execution_id("trace:M3NEG06")
        classified = _single(journals, "error_classified")
        self.assertEqual(classified.payload["severity"], "critical")
        self.assertEqual(classified.payload["handling_disposition"], "refused")

    def test_neg07_invalid_transition_reference(self) -> None:
        """NEG07 (component contract): a transition_reference on a non-
        transition event fails typed validation."""

        with self.assertRaises(ValueError):
            _built_payload("trace:M3NEG07", transition_reference="s1:error:0")

    def test_neg08_missing_termination_reason(self) -> None:
        """NEG08 (component contract): a termination event without a
        termination reason fails typed validation — reasons are never
        defaulted."""

        with self.assertRaises(ValueError):
            _built_payload(
                "trace:M3NEG08",
                event_kind="termination",
                termination_kind="terminate_error",
            )

    def test_neg09_invalid_record_schema_version(self) -> None:
        """NEG09 (journal integration): a record whose payload carries a
        foreign schema_version fails typed validation before any digest
        check — the schema gate fires first."""

        payload = _built_payload("trace:M3NEG09")
        payload["schema_version"] = "bogus-error-termination:0.0"
        forged = ErrorTerminationRecord(
            execution_id="trace:M3NEG09",
            stage_id=payload["stage_id"],
            invocation_index=payload["invocation_index"],
            event_kind=payload["event_kind"],
            event_sequence=payload["event_sequence"],
            record_digest=output_digest(dict(payload)),
            payload=payload,
        )
        journal = AcceptedOutputJournal("trace:M3NEG09")
        with self.assertRaises(ValueError):
            journal.record_error_termination(forged)
        self.assertEqual(journal.error_termination_records(), [])

    def test_neg10_duplicate_conflicting_record(self) -> None:
        """NEG10 (journal integration): a same-identity conflicting duplicate
        raises ``JournalConflictError`` and never silently overwrites."""

        journal = AcceptedOutputJournal("trace:M3NEG10")
        journal.record_error_termination(_built_record("trace:M3NEG10"))
        conflicting_payload = _built_payload("trace:M3NEG10", origin_subsystem="provider")
        conflicting = ErrorTerminationRecord(
            execution_id="trace:M3NEG10",
            stage_id="tool-1",
            invocation_index=0,
            event_kind="error_raised",
            event_sequence=0,
            record_digest=output_digest(dict(conflicting_payload)),
            payload=conflicting_payload,
        )
        with self.assertRaises(JournalConflictError):
            journal.record_error_termination(conflicting)
        stored = journal.lookup_error_termination("tool-1", 0, "error_raised", 0)
        assert stored is not None
        self.assertEqual(stored.payload["origin_subsystem"], "tool")

    def test_neg11_tampered_stored_digest_rejected(self) -> None:
        """NEG11 (journal integration): a stored record whose payload was
        tampered after journalling fails integrity verification AND
        reconstruction — tamper evidence is never accepted."""

        journal = AcceptedOutputJournal("trace:M3NEG11")
        stored = journal.record_error_termination(_built_record("trace:M3NEG11"))
        key = (
            stored.execution_id,
            stored.stage_id,
            int(stored.invocation_index),
            stored.event_kind,
            int(stored.event_sequence),
        )
        tampered = journal._error_terminations[key]
        object.__setattr__(
            tampered,
            "payload",
            dict(dict(tampered.payload), canonical_error_code="runtime.tool.tampered"),
        )
        self.assertFalse(journal.verify_error_termination_integrity(stored))
        with self.assertRaises(ValueError):
            journal.reconstruct_error_termination(stored)

    def test_neg12_cross_execution_record_reuse_rejected(self) -> None:
        """NEG12 (journal integration): record, lookup and reconstruction
        across execution scopes are all rejected — execution-scope isolation
        holds on every journal operation."""

        journal_a = AcceptedOutputJournal("trace:M3NEG12a")
        journal_b = AcceptedOutputJournal("trace:M3NEG12b")
        record = journal_a.record_error_termination(_built_record("trace:M3NEG12a"))
        with self.assertRaises(ValueError):
            journal_b.record_error_termination(record)
        self.assertIsNone(journal_b.lookup_error_termination("tool-1", 0, "error_raised", 0))
        with self.assertRaises(ValueError):
            journal_b.reconstruct_error_termination(record)

    def test_neg13_missing_journal_record(self) -> None:
        """NEG13 (journal integration): lookup of a never-recorded identity
        returns None and reconstruction fails typed."""

        journal = AcceptedOutputJournal("trace:M3NEG13")
        self.assertIsNone(journal.lookup_error_termination("tool-1", 0, "error_raised", 0))
        with self.assertRaises(ValueError):
            journal.reconstruct_error_termination(_built_record("trace:M3NEG13"))

    def test_neg14_no_provider_call_during_reconstruction(self) -> None:
        """NEG14 (recorded reconstruction): a provider-dispatch attempt
        during reconstruction is impossible — reconstruction is a pure
        journal operation (spies fail loudly on any attempt)."""

        invoker = _tool_invoker_error(
            {
                "code": "runtime.provider.timeout",
                "message": "provider timed out",
                "origin": "provider_adapter",
                "metadata": {"ws7_origin_subsystem": "provider", "ws7_original_code": "X9.TIMEOUT"},
            }
        )
        _, journals = m1_run("trace:M3NEG14", m1_tool_stage({"value": "x"}), invoker=invoker)
        raised = _single(journals, "error_raised")
        with _zero_call_spies():
            reconstructed = journals[0].reconstruct_error_termination(raised)
        self.assertEqual(reconstructed["canonical_error_code"], "runtime.provider.timeout")

    def test_neg15_no_registry_rediscovery_during_reconstruction(self) -> None:
        """NEG15 (recorded reconstruction): a Registry/CSP rediscovery
        attempt during reconstruction is impossible."""

        invoker = _tool_invoker_error(
            {
                "code": "runtime.provider.timeout",
                "message": "provider timed out",
                "origin": "provider_adapter",
                "metadata": {"ws7_origin_subsystem": "provider", "ws7_original_code": "X9.TIMEOUT"},
            }
        )
        _, journals = m1_run("trace:M3NEG15", m1_tool_stage({"value": "x"}), invoker=invoker)
        raised = _single(journals, "error_raised")
        with mock.patch.object(
            DefaultProviderAdapter,
            "resolve_capabilities",
            side_effect=AssertionError("Registry/CSP rediscovery during reconstruction"),
        ):
            reconstructed = journals[0].reconstruct_error_termination(raised)
        self.assertEqual(reconstructed["original_error_code"], "X9.TIMEOUT")

    def test_neg16_retry_attempt_counts_unchanged(self) -> None:
        """NEG16 (static compatibility + canonical execution): the retry
        surface digest is byte-unchanged, contains no sleep and keeps its
        backoff computation; the default stage attempt count stays 0 with
        exactly one raised-error event per attempt."""

        digest = hashlib.sha256(RETRY_SURFACE_PATH.read_bytes()).hexdigest()
        self.assertEqual(digest, RETRY_SURFACE_DIGEST)
        text = RETRY_SURFACE_PATH.read_text()
        self.assertNotIn("time.sleep", text)
        self.assertIn("def backoff_ms", text)
        invoker = _ThrowingToolInvoker(RuntimeError("attempt evidence"))
        result, journals = m1_run("trace:M3NEG16", m1_tool_stage({"value": "x"}), invoker=invoker)
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["metadata"]["retry_attempt"], 0)
        self.assertEqual(len(_records_of_kind(journals, "error_raised")), 1)


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
