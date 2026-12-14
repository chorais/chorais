"""WS3-B conformance tests: participant and join-result binding (C-8b).

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-B-JOIN-RESULT-BINDING-REALISATION-01.

Covers the C8B-01..12 acceptance matrix, the NB-01..10 negative paths and the
WS3-B gates: join-selected eligibility derives exclusively from join evidence;
failed, refused, abandoned and late participants never become selected values;
author-facing participant identities conceal internal runtime keys; consuming
stages resolve ``joins.`` references through the WS3-A resolver; governance
precedes value access; replay reproduces the same selected population.

Component-level only — end-to-end Chord-source consumption is proven via the
System Probe suite (test_ws3b_system_probe_sp_b.py) and fixtures under
tests/fixtures/runtime/ws3b/.
"""

from __future__ import annotations

import threading
import time
import unittest

from chorais.runtime.runtime_classes import (
    CapabilityProfile,
    ExecutablePlan,
    ExecutableStage,
    PersonaRuntimeContext,
    RuntimeClock,
    RuntimeState,
    ToolInvocationResult,
)
from chorais.runtime.stage_executor import DefaultStageExecutor, WS3B_JOIN_RESULTS_KEY


class RecordingMemoryAdapter:
    def read(self, scope, query, context):
        return {"scope": scope}

    def write(self, scope, key, value, context):
        return {"scope": scope, "key": key}

    def search(self, scope, query, context):
        return {"scope": scope}


class RecordingPredicateEvaluator:
    def evaluate(self, predicate_ir, *, context, state, stage_id):
        return {"decision": "default-branch"}


class RecordingToolInvoker:
    def __init__(self, responses=None, handlers=None) -> None:
        self.responses = responses or {}
        self.handlers = handlers or {}
        self.requests = []

    def invoke(self, request, *, context=None, state=None):
        self.requests.append(request)
        handler = self.handlers.get(request.tool_id)
        if handler is not None:
            return handler(request)
        return self.responses.get(
            request.tool_id,
            ToolInvocationResult(tool_id=request.tool_id, status="success", payload={"tool_id": request.tool_id}),
        )


def _ok(tool_id: str, payload: dict) -> ToolInvocationResult:
    return ToolInvocationResult(tool_id=tool_id, status="success", payload=payload)


def _err(tool_id: str, code: str) -> ToolInvocationResult:
    return ToolInvocationResult(
        tool_id=tool_id,
        status="error",
        payload={},
        error={"code": code, "message": code, "origin": "tool_invoker"},
    )


class WS3BJoinResultBindingTest(unittest.TestCase):
    """C8B-01..12 + NB-01..10 + governance + replay + stage identity."""

    def _context(self, *, governance_metadata: dict | None = None) -> PersonaRuntimeContext:
        return PersonaRuntimeContext(
            persona_id="Persona@Test",
            correlation_id="corr-ws3b",
            governance_profile_id="gov-default",
            capability_profile=CapabilityProfile(tools=(), providers=("openai",), memory_scopes=()),
            provider_registry_ref="providers:v1",
            randomness_seed="seed-1",
            runtime_clock=RuntimeClock(logical_time=0),
            trace_id="trace-ws3b",
            initial_payload={},
            governance_metadata=governance_metadata or {},
            provider_bindings={},
        )

    def _parallel_stage(self, stage_id="stage_Fan", rows=None, **extra) -> ExecutableStage:
        if rows is None:
            rows = [
                {"kind": "tool", "target": "echo-a", "arguments": {"arg": "a"}, "provider_id": "openai"},
                {"kind": "tool", "target": "echo-b", "arguments": {"arg": "b"}, "provider_id": "openai"},
            ]
        payload = {"parallel_invocations": rows}
        payload.update(extra)
        return ExecutableStage(stage_id=stage_id, stage_kind="tool", payload=payload)

    def _tool_stage(self, arguments: dict, stage_id="stage_Consume") -> ExecutableStage:
        payload = {
            "tool_ids": ["greet"],
            "provider_id": "openai",
            "invocations": [{"kind": "tool", "target": "greet", "arguments": arguments}],
        }
        return ExecutableStage(stage_id=stage_id, stage_kind="tool", payload=payload)

    def _executor(self, invoker) -> DefaultStageExecutor:
        return DefaultStageExecutor(invoker, RecordingMemoryAdapter(), RecordingPredicateEvaluator())

    def _run(self, stage, state, invoker, *, governance_metadata=None):
        executor = self._executor(invoker)
        plan = ExecutablePlan(
            entry_stage_id=stage.stage_id,
            stages_by_id={stage.stage_id: stage},
            transition_graph={stage.stage_id: ()},
            stage_policies={},
            tool_policies={},
        )
        return executor.execute(
            self._context(governance_metadata=governance_metadata), plan, state, stage.stage_id
        )

    def _join_record(self, state, join_id="Fan") -> dict:
        return dict(state.accumulated_outputs[WS3B_JOIN_RESULTS_KEY][join_id])

    # ── C8B-01: one participant output is addressable ─────────────────────

    def test_c8b_01_single_participant_output_addressable(self) -> None:
        invoker = RecordingToolInvoker(responses={"solo": _ok("solo", {"output_text": "hello"})})
        state = RuntimeState(current_stage_id="stage_Fan")
        stage = self._parallel_stage(rows=[
            {"kind": "tool", "target": "solo", "arguments": {}, "provider_id": "openai"},
        ])
        result = self._run(stage, state, invoker)
        self.assertEqual(result.status, "success")
        record = self._join_record(state)
        self.assertEqual(record["eligible_participants"], ["solo"])
        self.assertIn("solo", record["selected"])

    # ── C8B-02: two participants keep distinct identities ─────────────────

    def test_c8b_02_two_participants_distinct_identities(self) -> None:
        invoker = RecordingToolInvoker(responses={
            "echo-a": _ok("echo-a", {"output_text": "alpha"}),
            "echo-b": _ok("echo-b", {"output_text": "beta"}),
        })
        state = RuntimeState(current_stage_id="stage_Fan")
        result = self._run(self._parallel_stage(), state, invoker)
        self.assertEqual(result.status, "success")
        record = self._join_record(state)
        self.assertEqual(sorted(record["eligible_participants"]), ["echo-a", "echo-b"])
        # Internal runtime keys never appear in the author-facing population.
        self.assertNotIn("tool:", str(record["selected"]))
        self.assertNotIn("#0", str(record["selected"]))

    # ── C8B-03: ANY join exposes only the eligible selected result ────────

    def test_c8b_03_any_join_only_selected_result_exposed(self) -> None:
        invoker = RecordingToolInvoker(responses={
            "echo-a": _err("echo-a", "tool.failed"),
            "echo-b": _ok("echo-b", {"output_text": "winner"}),
        })
        state = RuntimeState(current_stage_id="stage_Fan")
        result = self._run(self._parallel_stage(parallel_strategy="ANY"), state, invoker)
        self.assertEqual(result.status, "success")
        record = self._join_record(state)
        self.assertEqual(record["eligible_participants"], ["echo-b"])
        self.assertEqual(record["winner_pid"], "echo-b")
        self.assertEqual(list(record["selected"]), ["echo-b"])
        self.assertEqual(record["strategy"], "any")

    # ── C8B-04: QUORUM selected population accessible ─────────────────────

    def test_c8b_04_quorum_selected_population_accessible(self) -> None:
        invoker = RecordingToolInvoker(handlers={
            "echo-a": lambda request: _ok("echo-a", {"output_text": "alpha"}),
            "echo-b": lambda request: _ok("echo-b", {"output_text": "beta"}),
            "slow-c": lambda request: (time.sleep(0.5), _ok("slow-c", {"output_text": "late"}))[1],
        })
        state = RuntimeState(current_stage_id="stage_Fan")
        result = self._run(self._parallel_stage(rows=[
            {"kind": "tool", "target": "echo-a", "arguments": {}, "provider_id": "openai"},
            {"kind": "tool", "target": "echo-b", "arguments": {}, "provider_id": "openai"},
            {"kind": "tool", "target": "slow-c", "arguments": {}, "provider_id": "openai"},
        ], parallel_strategy="QUORUM_2"), state, invoker)
        self.assertEqual(result.status, "success")
        record = self._join_record(state)
        self.assertEqual(record["strategy"], "quorum")
        self.assertEqual(sorted(record["eligible_participants"]), ["echo-a", "echo-b"])
        self.assertNotIn("slow-c", record["selected"])

    # ── C8B-05: failed participant is not treated as success ──────────────

    def test_c8b_05_failed_participant_never_selected(self) -> None:
        invoker = RecordingToolInvoker(responses={
            "echo-a": _err("echo-a", "tool.failed"),
            "echo-b": _ok("echo-b", {"output_text": "fine"}),
        })
        state = RuntimeState(current_stage_id="stage_Fan")
        result = self._run(self._parallel_stage(), state, invoker)
        self.assertEqual(result.status, "error")
        record = self._join_record(state)
        self.assertNotIn("echo-a", record["selected"])
        self.assertNotIn("echo-a", record["eligible_participants"])

    # ── C8B-06: late participant cannot alter completed bindings ──────────

    def test_c8b_06_late_participant_excluded_from_first_join(self) -> None:
        invoker = RecordingToolInvoker(handlers={
            "fast-a": lambda request: _ok("fast-a", {"output_text": "fast"}),
            "slow-b": lambda request: (time.sleep(0.5), _ok("slow-b", {"output_text": "slow"}))[1],
        })
        state = RuntimeState(current_stage_id="stage_Fan")
        result = self._run(self._parallel_stage(rows=[
            {"kind": "tool", "target": "slow-b", "arguments": {}, "provider_id": "openai"},
            {"kind": "tool", "target": "fast-a", "arguments": {}, "provider_id": "openai"},
        ], parallel_strategy="FIRST"), state, invoker)
        self.assertEqual(result.status, "success")
        record = self._join_record(state)
        self.assertEqual(record["winner_pid"], "fast-a")
        self.assertEqual(list(record["selected"]), ["fast-a"])
        self.assertNotIn("slow-b", record["selected"])

    # ── C8B-07: missing participant result fails explicitly ───────────────

    def test_c8b_07_missing_participant_result_explicit_failure(self) -> None:
        state = RuntimeState(current_stage_id="stage_Consume")
        state.accumulated_outputs[WS3B_JOIN_RESULTS_KEY] = {
            "Fan": {
                "join_id": "Fan", "plan_stage_id": "stage_Fan", "strategy": "all",
                "decision_kind": "complete", "stage_status": "success",
                "winner_pid": None, "eligible_participants": ["echo-a"],
                "selected": {"echo-a": {"echo-a": {"output_text": "alpha"}}},
                "evidence": {},
            }
        }
        stage = self._tool_stage({"value": "${joins.Fan.participants.ghost}"})
        result = self._run(stage, state, RecordingToolInvoker())
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.reference.unknown_participant")
        self.assertIn("ghost", result.errors[0]["message"])

    # ── C8B-08: join result passed to a downstream tool ───────────────────

    def test_c8b_08_join_result_consumed_by_downstream_tool(self) -> None:
        invoker = RecordingToolInvoker(responses={
            "echo-a": _ok("echo-a", {"output_text": "alpha-payload"}),
        })
        state = RuntimeState(current_stage_id="stage_Fan")
        self._run(self._parallel_stage(rows=[
            {"kind": "tool", "target": "echo-a", "arguments": {}, "provider_id": "openai"},
        ]), state, invoker)
        consumer_invoker = RecordingToolInvoker()
        consumer = self._tool_stage({
            "greeting": "${joins.Fan.participants.echo-a.echo-a.output_text}",
        })
        result = self._run(consumer, state, consumer_invoker)
        self.assertEqual(result.status, "success")
        self.assertEqual(consumer_invoker.requests[0].arguments["greeting"], "alpha-payload")

    # ── C8B-10: governance refuses prohibited joins root before execution ─

    def test_c8b_10_governance_prohibits_joins_root(self) -> None:
        state = RuntimeState(current_stage_id="stage_Consume")
        stage = self._tool_stage({"value": "${joins.Fan.selected}"})
        result = self._run(
            stage, state, RecordingToolInvoker(),
            governance_metadata={"binding_root_permissions": {"joins": False}},
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "runtime.policy.binding_reference_prohibited")

    def test_c8b_10b_governance_allows_permitted_joins_root(self) -> None:
        state = RuntimeState(current_stage_id="stage_Consume")
        state.accumulated_outputs[WS3B_JOIN_RESULTS_KEY] = {
            "Fan": {
                "join_id": "Fan", "plan_stage_id": "stage_Fan", "strategy": "all",
                "decision_kind": "complete", "stage_status": "success",
                "winner_pid": None, "eligible_participants": ["echo-a"],
                "selected": {"echo-a": {"echo-a": {"output_text": "alpha"}}},
                "evidence": {},
            }
        }
        stage = self._tool_stage({"value": "${joins.Fan.selected}"})
        result = self._run(
            stage, state, RecordingToolInvoker(),
            governance_metadata={"binding_root_permissions": {"joins": True}},
        )
        self.assertEqual(result.status, "success")

    # ── C8B-11: same field from two participants never collides ───────────

    def test_c8b_11_same_field_two_participants_no_collision(self) -> None:
        invoker = RecordingToolInvoker(responses={
            "echo-a": _ok("echo-a", {"output_text": "alpha"}),
            "echo-b": _ok("echo-b", {"output_text": "beta"}),
        })
        state = RuntimeState(current_stage_id="stage_Fan")
        self._run(self._parallel_stage(), state, invoker)
        consumer_invoker = RecordingToolInvoker()
        consumer = self._tool_stage({
            "first": "${joins.Fan.participants.echo-a.echo-a.output_text}",
            "second": "${joins.Fan.participants.echo-b.echo-b.output_text}",
        })
        result = self._run(consumer, state, consumer_invoker)
        self.assertEqual(result.status, "success")
        self.assertEqual(consumer_invoker.requests[0].arguments["first"], "alpha")
        self.assertEqual(consumer_invoker.requests[0].arguments["second"], "beta")

    # ── C8B-12: replay reproduces the selected population ─────────────────

    def test_c8b_12_replay_reproducible(self) -> None:
        invoker = RecordingToolInvoker(responses={
            "echo-a": _ok("echo-a", {"output_text": "alpha"}),
            "echo-b": _ok("echo-b", {"output_text": "beta"}),
        })

        def execute() -> tuple[list, dict]:
            state = RuntimeState(current_stage_id="stage_Fan")
            result = self._run(self._parallel_stage(), state, RecordingToolInvoker(responses=invoker.responses))
            event_ids = [event["event_id"] for event in result.events]
            return event_ids, self._join_record(state)

        ids_1, record_1 = execute()
        ids_2, record_2 = execute()
        self.assertEqual(ids_1, ids_2)
        self.assertEqual(record_1["selected"], record_2["selected"])
        self.assertEqual(record_1["eligible_participants"], record_2["eligible_participants"])

    # ── NB-01/NB-10: unknown join id / unavailable before completion ──────

    def test_nb_01_unknown_join_id_fails_loudly(self) -> None:
        state = RuntimeState(current_stage_id="stage_Consume")
        stage = self._tool_stage({"value": "${joins.nosuchjoin.winner}"})
        result = self._run(stage, state, RecordingToolInvoker())
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.reference.unknown_join")
        self.assertIn("nosuchjoin", result.errors[0]["message"])

    def test_nb_10_join_unavailable_before_parallel_stage_runs(self) -> None:
        # A joins reference in a stage that runs BEFORE its parallel block
        # completes must fail loudly, not silently carry or return empty.
        state = RuntimeState(current_stage_id="stage_Consume")
        stage = self._tool_stage({"value": "${joins.Fan.selected}"})
        result = self._run(stage, state, RecordingToolInvoker())
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.reference.unknown_join")

    # ── NB-02/NB-03/NB-04/NB-05: ineligible participants never exposed ────

    def _first_join_state(self) -> RuntimeState:
        invoker = RecordingToolInvoker(handlers={
            "fast-a": lambda request: _ok("fast-a", {"output_text": "fast"}),
            "slow-b": lambda request: (time.sleep(0.5), _ok("slow-b", {"output_text": "slow"}))[1],
        })
        state = RuntimeState(current_stage_id="stage_Fan")
        self._run(self._parallel_stage(rows=[
            {"kind": "tool", "target": "slow-b", "arguments": {}, "provider_id": "openai"},
            {"kind": "tool", "target": "fast-a", "arguments": {}, "provider_id": "openai"},
        ], parallel_strategy="FIRST"), state, invoker)
        return state

    def test_nb_03_failed_participant_value_requested_is_refused(self) -> None:
        invoker = RecordingToolInvoker(responses={
            "echo-a": _err("echo-a", "tool.failed"),
            "echo-b": _ok("echo-b", {"output_text": "fine"}),
        })
        state = RuntimeState(current_stage_id="stage_Fan")
        self._run(self._parallel_stage(parallel_strategy="ANY"), state, invoker)
        consumer = self._tool_stage({"value": "${joins.Fan.participants.echo-a.echo-a.output_text}"})
        result = self._run(consumer, state, RecordingToolInvoker())
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.reference.unknown_participant")

    def test_nb_05_late_result_requested_never_mutates_selection(self) -> None:
        state = self._first_join_state()
        record_before = dict(self._join_record(state)["selected"])
        consumer = self._tool_stage({"value": "${joins.Fan.participants.slow-b.echo-b.output_text}"})
        result = self._run(consumer, state, RecordingToolInvoker())
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.reference.unknown_participant")
        self.assertEqual(self._join_record(state)["selected"], record_before)

    def test_nb_04_abandoned_participant_not_exposed(self) -> None:
        # QUORUM_2 with a third straggler: the post-join abandoned participant
        # stays evidence-only and is refused at the binding surface.
        invoker = RecordingToolInvoker(handlers={
            "echo-a": lambda request: _ok("echo-a", {"output_text": "alpha"}),
            "echo-b": lambda request: _ok("echo-b", {"output_text": "beta"}),
            "slow-c": lambda request: (time.sleep(0.5), _ok("slow-c", {"output_text": "late"}))[1],
        })
        state = RuntimeState(current_stage_id="stage_Fan")
        self._run(self._parallel_stage(rows=[
            {"kind": "tool", "target": "echo-a", "arguments": {}, "provider_id": "openai"},
            {"kind": "tool", "target": "echo-b", "arguments": {}, "provider_id": "openai"},
            {"kind": "tool", "target": "slow-c", "arguments": {}, "provider_id": "openai"},
        ], parallel_strategy="QUORUM_2"), state, invoker)
        consumer = self._tool_stage({"value": "${joins.Fan.participants.slow-c.output_text}"})
        result = self._run(consumer, state, RecordingToolInvoker())
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.reference.unknown_participant")

    # ── NB-06: unqualified/ambiguous joins references fail loudly ─────────

    def test_nb_06_bare_join_reference_refused(self) -> None:
        state = RuntimeState(current_stage_id="stage_Consume")
        state.accumulated_outputs[WS3B_JOIN_RESULTS_KEY] = {
            "Fan": {
                "join_id": "Fan", "plan_stage_id": "stage_Fan", "strategy": "all",
                "decision_kind": "complete", "stage_status": "success",
                "winner_pid": None, "eligible_participants": [], "selected": {},
                "evidence": {},
            }
        }
        for reference in ("${joins.Fan}", "${joins}"):
            stage = self._tool_stage({"value": reference})
            result = self._run(stage, state, RecordingToolInvoker())
            self.assertEqual(result.status, "error", reference)
            self.assertEqual(result.errors[0]["code"], "binding.reference.unresolved_path", reference)

    def test_nb_06b_unknown_category_refused(self) -> None:
        state = RuntimeState(current_stage_id="stage_Consume")
        state.accumulated_outputs[WS3B_JOIN_RESULTS_KEY] = {
            "Fan": {
                "join_id": "Fan", "plan_stage_id": "stage_Fan", "strategy": "all",
                "decision_kind": "complete", "stage_status": "success",
                "winner_pid": None, "eligible_participants": [], "selected": {},
                "evidence": {},
            }
        }
        stage = self._tool_stage({"value": "${joins.Fan.raw_state}"})
        result = self._run(stage, state, RecordingToolInvoker())
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.reference.unresolved_path")
        self.assertIn("raw_state", result.errors[0]["message"])

    # ── NB-07: reserved runtime keys never author-accessible ──────────────

    def test_nb_07_reserved_key_through_joins_refused(self) -> None:
        state = RuntimeState(current_stage_id="stage_Consume")
        for reference in (
            "${stages.stage_Fan.__ws3b_join_results__.Fan.selected}",
            "${joins.Fan.participants._policy_state}",
        ):
            stage = self._tool_stage({"value": reference})
            result = self._run(stage, state, RecordingToolInvoker())
            self.assertEqual(result.status, "error", reference)
            self.assertEqual(result.errors[0]["code"], "runtime.policy.binding_reserved_key", reference)

    # ── NB-08: malformed governance context fails closed ──────────────────

    def test_nb_08_malformed_binding_permissions_fail_closed(self) -> None:
        state = RuntimeState(current_stage_id="stage_Consume")
        stage = self._tool_stage({"value": "${joins.Fan.selected}"})
        result = self._run(
            stage, state, RecordingToolInvoker(),
            governance_metadata={"binding_root_permissions": {"joins": "yes"}},
        )
        self.assertEqual(result.status, "error")
        self.assertNotEqual(result.errors[0]["code"], "unrelated")
        # Fail closed: the value is NOT resolved despite the malformed gate.
        self.assertIn("binding_root", result.errors[0]["code"] + result.errors[0]["message"])

    # ── winner semantics per strategy ─────────────────────────────────────

    def test_winner_for_all_strategy_records_no_winner(self) -> None:
        state = RuntimeState(current_stage_id="stage_Fan")
        self._run(self._parallel_stage(), state, RecordingToolInvoker())
        consumer = self._tool_stage({"value": "${joins.Fan.winner}"})
        result = self._run(consumer, state, RecordingToolInvoker())
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.reference.unresolved_path")
        self.assertIn("no winning participant", result.errors[0]["message"])

    def test_winner_and_evidence_traversal(self) -> None:
        invoker = RecordingToolInvoker(responses={
            "echo-a": _ok("echo-a", {"output_text": "alpha"}),
            "echo-b": _ok("echo-b", {"output_text": "beta"}),
        })
        state = RuntimeState(current_stage_id="stage_Fan")
        self._run(self._parallel_stage(parallel_strategy="FIRST"), state, invoker)
        consumer_invoker = RecordingToolInvoker()
        consumer = self._tool_stage({
            "who": "${joins.Fan.winner}",
            "strategy": "${joins.Fan.evidence.join_strategy}",
        })
        result = self._run(consumer, state, consumer_invoker)
        self.assertEqual(result.status, "success")
        self.assertEqual(consumer_invoker.requests[0].arguments["who"], "echo-a")
        self.assertEqual(consumer_invoker.requests[0].arguments["strategy"], "first")

    # ── RC-WS3A-1 / C-1: stage identity mapping ───────────────────────────

    def test_stage_identity_authored_ref_maps_to_plan_id(self) -> None:
        invoker = RecordingToolInvoker(responses={"greet": _ok("greet", {"output_text": "hi"})})
        state = RuntimeState(current_stage_id="stage_Echo")
        echo = ExecutableStage(
            stage_id="stage_Echo", stage_kind="tool",
            payload={
                "tool_ids": ["greet"],
                "provider_id": "openai",
                "invocations": [{"kind": "tool", "target": "greet", "arguments": {}}],
            },
        )
        self._run(echo, state, invoker)
        consumer_invoker = RecordingToolInvoker()
        consumer = self._tool_stage({"value": "${stages.Echo.greet.output_text}"})
        result = self._run(consumer, state, consumer_invoker)
        self.assertEqual(result.status, "success")
        self.assertEqual(consumer_invoker.requests[0].arguments["value"], "hi")

    def test_stage_identity_exact_plan_id_form_remains_authoritative(self) -> None:
        invoker = RecordingToolInvoker(responses={"greet": _ok("greet", {"output_text": "hi"})})
        state = RuntimeState(current_stage_id="stage_Echo")
        echo = ExecutableStage(
            stage_id="stage_Echo", stage_kind="tool",
            payload={
                "tool_ids": ["greet"],
                "provider_id": "openai",
                "invocations": [{"kind": "tool", "target": "greet", "arguments": {}}],
            },
        )
        self._run(echo, state, invoker)
        consumer_invoker = RecordingToolInvoker()
        consumer = self._tool_stage({"value": "${stages.stage_Echo.greet.output_text}"})
        result = self._run(consumer, state, consumer_invoker)
        self.assertEqual(result.status, "success")
        self.assertEqual(consumer_invoker.requests[0].arguments["value"], "hi")

    def test_stage_identity_unmapped_authored_id_fails_loudly(self) -> None:
        state = RuntimeState(current_stage_id="stage_Consume")
        consumer = self._tool_stage({"value": "${stages.Never_Ran.output_text}"})
        result = self._run(consumer, state, RecordingToolInvoker())
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.reference.unresolved_path")
        self.assertIn("Never_Ran", result.errors[0]["message"])
        self.assertIn("stage_", result.errors[0]["message"])

    def test_join_identity_plan_id_form_maps_to_authored_join(self) -> None:
        state = RuntimeState(current_stage_id="stage_Consume")
        state.accumulated_outputs[WS3B_JOIN_RESULTS_KEY] = {
            "Fan": {
                "join_id": "Fan", "plan_stage_id": "stage_Fan", "strategy": "all",
                "decision_kind": "complete", "stage_status": "success",
                "winner_pid": None, "eligible_participants": ["echo-a"],
                "selected": {"echo-a": {"echo-a": {"output_text": "alpha"}}},
                "evidence": {},
            }
        }
        consumer = self._tool_stage({"value": "${joins.stage_Fan.participants.echo-a.echo-a.output_text}"})
        result = self._run(consumer, state, RecordingToolInvoker())
        self.assertEqual(result.status, "success")

    # ── provenance: binding_resolved events carry join attribution ────────

    def test_binding_resolved_event_carries_join_provenance(self) -> None:
        invoker = RecordingToolInvoker(responses={
            "echo-a": _ok("echo-a", {"output_text": "alpha"}),
            "echo-b": _ok("echo-b", {"output_text": "beta"}),
        })
        state = RuntimeState(current_stage_id="stage_Fan")
        self._run(self._parallel_stage(parallel_strategy="FIRST"), state, invoker)
        consumer = self._tool_stage({"value": "${joins.Fan.winner}"})
        result = self._run(consumer, state, RecordingToolInvoker())
        resolved = [e for e in result.events if e["event_kind"] == "binding_resolved"]
        self.assertTrue(resolved)
        metadata = resolved[0]["metadata"]
        self.assertEqual(metadata["root"], "joins")
        self.assertEqual(metadata["join_id"], "Fan")
        self.assertEqual(metadata["participant"], "echo-a")
        self.assertEqual(metadata["selection_status"], "winner")

    def test_binding_resolved_event_carries_stage_identity_provenance(self) -> None:
        invoker = RecordingToolInvoker(responses={"greet": _ok("greet", {"output_text": "hi"})})
        state = RuntimeState(current_stage_id="stage_Echo")
        echo = ExecutableStage(
            stage_id="stage_Echo", stage_kind="tool",
            payload={
                "tool_ids": ["greet"],
                "provider_id": "openai",
                "invocations": [{"kind": "tool", "target": "greet", "arguments": {}}],
            },
        )
        self._run(echo, state, invoker)
        consumer = self._tool_stage({"value": "${stages.Echo.greet.output_text}"})
        result = self._run(consumer, state, RecordingToolInvoker())
        resolved = [e for e in result.events if e["event_kind"] == "binding_resolved"]
        self.assertTrue(resolved)
        metadata = resolved[0]["metadata"]
        self.assertEqual(metadata["identity_source"], "authored_stage_mapping")
        self.assertEqual(metadata["authored_stage_ref"], "Echo")
        self.assertEqual(metadata["plan_stage_id"], "stage_Echo")


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
