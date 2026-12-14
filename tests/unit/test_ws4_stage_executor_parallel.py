"""WS-4 L-FANOUT-I conformance: DefaultStageExecutor parallel-block execution.

Proves that a materialised parallel block stage (``parallel_invocations``)
executes through the canonical stage executor: real concurrency (barrier
proven), governance refusal classification, join semantics, timeout
behaviour, evidence attribution and state isolation. Mirrors the fakes in
``test_stage_executor_x542a.py``.
"""

from __future__ import annotations

import threading
import time
import unittest
from typing import Mapping

from chorais.runtime.executable_plan import StagePolicy, ToolPolicy
from chorais.runtime.runtime_classes import (
    CapabilityProfile,
    ExecutablePlan,
    ExecutableStage,
    PersonaRuntimeContext,
    RuntimeClock,
    RuntimeState,
    ToolInvocationResult,
)
from chorais.runtime.stage_executor import DefaultStageExecutor


class RecordingToolInvoker:
    """Recording invoker mirroring the X542A fake, with per-tool handlers."""

    def __init__(self, responses: dict[str, ToolInvocationResult] | None = None, handlers=None) -> None:
        self.responses = responses or {}
        self.handlers = handlers or {}
        self.requests = []

    def invoke(self, request, *, context=None, state=None):
        self.requests.append(request)
        tool_policy = request.policies.get("tool")
        if isinstance(tool_policy, Mapping) and tool_policy.get("allowed") is False:
            return ToolInvocationResult(
                tool_id=request.tool_id,
                status="error",
                payload={},
                error={"code": "runtime.policy.tool_disallowed", "message": "tool disallowed", "origin": "tool_invoker"},
            )
        handler = self.handlers.get(request.tool_id)
        if handler is not None:
            return handler(request)
        return self.responses.get(
            request.tool_id,
            ToolInvocationResult(tool_id=request.tool_id, status="success", payload={"tool_id": request.tool_id}),
        )


class RecordingMemoryAdapter:
    def read(self, scope, query, context):
        return type("R", (), {"scope": scope, "records": ()})()

    def write(self, scope, key, value, context):
        return type("R", (), {"scope": scope, "key": key, "acknowledged": True})()

    def search(self, scope, query, context):
        return type("R", (), {"scope": scope, "matches": ()})()


class RecordingPredicateEvaluator:
    def evaluate(self, predicate_ir, *, context, state, stage_id):
        return {"decision": "default-branch"}


def _ok(tool_id: str, payload: dict) -> ToolInvocationResult:
    return ToolInvocationResult(tool_id=tool_id, status="success", payload=payload)


def _err(tool_id: str, code: str) -> ToolInvocationResult:
    return ToolInvocationResult(
        tool_id=tool_id, status="error", payload={}, error={"code": code, "message": code, "origin": "tool_invoker"}
    )


class TestStageExecutorParallelBlock(unittest.TestCase):
    # -- harness ------------------------------------------------------------

    def _context(self) -> PersonaRuntimeContext:
        return PersonaRuntimeContext(
            persona_id="Persona@Test",
            correlation_id="corr-ws4",
            governance_profile_id="gov-default",
            capability_profile=CapabilityProfile(tools=(), providers=("openai",), memory_scopes=()),
            provider_registry_ref="providers:v1",
            randomness_seed="seed-1",
            runtime_clock=RuntimeClock(logical_time=0),
            trace_id="trace-ws4",
            initial_payload={},
            governance_metadata={},
            provider_bindings={},
        )

    def _plan(
        self,
        *stages: ExecutableStage,
        stage_policies: dict | None = None,
        tool_policies: dict | None = None,
    ) -> ExecutablePlan:
        return ExecutablePlan(
            entry_stage_id=stages[0].stage_id,
            stages_by_id={stage.stage_id: stage for stage in stages},
            transition_graph={stage.stage_id: () for stage in stages},
            stage_policies=stage_policies or {},
            tool_policies=tool_policies or {},
        )

    def _state(self, stage_id: str) -> RuntimeState:
        return RuntimeState(current_stage_id=stage_id)

    @staticmethod
    def _parallel_stage(
        stage_id: str = "p1",
        stage_kind: str = "tool",
        rows: list | None = None,
        **extra,
    ) -> ExecutableStage:
        if rows is None:
            rows = [
                {"kind": "tool", "target": "tool-a", "arguments": {"arg": "a"}, "provider_id": "openai"},
                {"kind": "tool", "target": "tool-b", "arguments": {"arg": "b"}, "provider_id": "openai"},
            ]
        payload = {"parallel_invocations": rows}
        payload.update(extra)
        return ExecutableStage(stage_id=stage_id, stage_kind=stage_kind, payload=payload)

    def _execute(self, stage, invoker, *, stage_policies=None, tool_policies=None, state=None):
        executor = DefaultStageExecutor(invoker, RecordingMemoryAdapter(), RecordingPredicateEvaluator())
        plan = self._plan(stage, stage_policies=stage_policies, tool_policies=tool_policies)
        state = state or self._state(stage.stage_id)
        return executor.execute(self._context(), plan, state, stage.stage_id), state

    def _stage_end(self, result) -> dict:
        return next(event for event in result.events if event["event_kind"] == "stage_end")

    def _stage_start_time(self, result) -> int:
        return next(event for event in result.events if event["event_kind"] == "stage_start")["logical_time"]

    # -- concurrency ----------------------------------------------------------

    def test_parallel_block_barrier_proven_concurrency(self) -> None:
        # Both participants must reach the barrier before either returns; a
        # sequential dispatch would break the barrier and fail the join.
        barrier = threading.Barrier(2, timeout=5.0)

        def blocker(request):
            try:
                barrier.wait()
            except threading.BrokenBarrierError:
                return _err(request.tool_id, "runtime.tool.barrier_broken")
            return _ok(request.tool_id, {"ok": True})

        invoker = RecordingToolInvoker(handlers={"tool-a": blocker, "tool-b": blocker})
        result, _ = self._execute(self._parallel_stage(), invoker)
        self.assertEqual(result.status, "success")
        self.assertEqual(result.outputs["tool-a"], {"ok": True})
        self.assertEqual(result.outputs["tool-b"], {"ok": True})
        self.assertEqual(sorted(request.tool_id for request in invoker.requests), ["tool-a", "tool-b"])

    # -- refusal classification and attribution (P4-11 unit mirror) ----------

    def test_refused_participant_fails_join_with_attributable_events(self) -> None:
        invoker = RecordingToolInvoker()
        policies = {
            "tool-a": ToolPolicy(tool_id="tool-a", allowed=True),
            "tool-b": ToolPolicy(tool_id="tool-b", allowed=False),
        }
        result, state = self._execute(self._parallel_stage(), invoker, tool_policies=policies)
        self.assertEqual(result.status, "error")
        codes = [error["code"] for error in result.errors]
        self.assertIn("runtime.policy.tool_disallowed", codes)
        # Refusal attribution survives in the merged trace.
        refused_events = [
            event
            for event in result.events
            if event["metadata"].get("participant_key") == "tool:tool-b#1"
        ]
        self.assertTrue(refused_events, "refused participant events must be preserved")
        # Join evidence on the stage_end event carries the attribution.
        join_evidence = self._stage_end(result)["metadata"]["join_evidence"]
        attribution = [
            tuple(record["attribution_codes"]) for record in join_evidence["participants"]
        ]
        self.assertIn(("runtime.policy.tool_disallowed",), attribution)
        refused_status = [
            record["terminal_status"]
            for record in join_evidence["participants"]
            if record["key"] == "tool:tool-b#1"
        ]
        self.assertEqual(refused_status, ["refused"])
        self.assertEqual(state.stage_locals, {})

    # -- output keying --------------------------------------------------------

    def test_duplicate_target_output_keying(self) -> None:
        row = lambda i: {"kind": "tool", "target": "echo", "arguments": {"arg": f"v{i}"}, "provider_id": "openai"}
        stage = self._parallel_stage(rows=[row(0), row(1)])
        invoker = RecordingToolInvoker()
        result, state = self._execute(stage, invoker)
        self.assertEqual(result.status, "success")
        self.assertEqual(sorted(result.outputs), ["echo#0", "echo#1"])
        # stage_locals are per-stage scratch and are cleared by execute(),
        # matching the sequential tool-stage contract (X542A).
        self.assertEqual(state.stage_locals, {})

    # -- join semantics -------------------------------------------------------

    def test_default_strategy_all_fails_on_participant_failure(self) -> None:
        invoker = RecordingToolInvoker(
            responses={"tool-b": _err("tool-b", "runtime.tool.boom")},
        )
        result, _ = self._execute(self._parallel_stage(), invoker)
        self.assertEqual(result.status, "error")
        codes = [error["code"] for error in result.errors]
        self.assertIn("runtime.tool.boom", codes)
        join_evidence = self._stage_end(result)["metadata"]["join_evidence"]
        self.assertEqual(join_evidence["join_strategy"], "all")

    def test_first_strategy_wins_on_fast_success(self) -> None:
        def slow(request):
            time.sleep(0.3)
            return _err(request.tool_id, "runtime.tool.slow_failure")

        invoker = RecordingToolInvoker(handlers={"tool-b": slow})
        stage = self._parallel_stage(parallel_strategy="FIRST")
        result, _ = self._execute(stage, invoker)
        self.assertEqual(result.status, "success")
        self.assertEqual(result.outputs, {"tool-a": {"tool_id": "tool-a"}})
        join_evidence = self._stage_end(result)["metadata"]["join_evidence"]
        self.assertEqual(join_evidence["join_strategy"], "first")
        self.assertEqual(
            [record["key"] for record in join_evidence["participants"]],
            ["tool:tool-a#0", "tool:tool-b#1"],
        )
        self.assertEqual(join_evidence["decision"]["winner"], "tool:tool-a#0")

    # -- timeouts -------------------------------------------------------------

    def test_timeout_continue_defaults_and_host_clamp_causes_participant_timeout(self) -> None:
        # Authored timeout_ms without a mode defaults to ``continue``; the
        # tighter host ceiling clamps the effective participant deadline.
        def slow(request):
            time.sleep(0.5)
            return _ok(request.tool_id, {"slow": True})

        invoker = RecordingToolInvoker(handlers={"tool-b": slow})
        stage = self._parallel_stage(parallel_strategy="ALL", timeout_ms=20_000)
        result, _ = self._execute(
            stage,
            invoker,
            stage_policies={"p1": StagePolicy(stage_id="p1", timeout_ms=100)},
        )
        self.assertEqual(result.status, "error")
        codes = [error["code"] for error in result.errors]
        self.assertIn("runtime.join.participant_timeout", codes)

    def test_invalid_timeout_mode_fails_loud_before_dispatch(self) -> None:
        stage = self._parallel_stage(timeout_ms=1000, timeout_mode="bogus")
        invoker = RecordingToolInvoker()
        result, _ = self._execute(stage, invoker)
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "runtime.join.invalid_timeout_mode")
        self.assertEqual(invoker.requests, [])

    # -- loud admission mirrors ------------------------------------------------

    def test_impossible_quorum_fails_loud_before_dispatch(self) -> None:
        stage = self._parallel_stage(parallel_strategy="QUORUM_5")
        invoker = RecordingToolInvoker()
        result, _ = self._execute(stage, invoker)
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "scena.materialisation.impossible_quorum")
        self.assertEqual(invoker.requests, [])

    def test_level1_named_fails_loud(self) -> None:
        stage = self._parallel_stage(parallel_strategy="NAMED")
        invoker = RecordingToolInvoker()
        result, _ = self._execute(stage, invoker)
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "runtime.join.named_required_set_unresolvable")
        self.assertEqual(invoker.requests, [])

    def test_unknown_strategy_fails_loud(self) -> None:
        stage = self._parallel_stage(parallel_strategy="WOBBLE")
        invoker = RecordingToolInvoker()
        result, _ = self._execute(stage, invoker)
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "scena.materialisation.unknown_parallel_strategy")
        self.assertEqual(invoker.requests, [])

    def test_legacy_fanout_strategy_fails_loud(self) -> None:
        # 'fanout' appears in the historical fixtures/concurrency/parallel_strategy.chord
        # but is not an accepted runtime strategy; it must be refused explicitly,
        # never silently mapped to ALL.
        stage = self._parallel_stage(parallel_strategy="fanout")
        invoker = RecordingToolInvoker()
        result, _ = self._execute(stage, invoker)
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "scena.materialisation.unknown_parallel_strategy")
        self.assertEqual(invoker.requests, [])

    def test_legacy_race_strategy_fails_loud(self) -> None:
        # 'race' appears in the historical fixtures/concurrency/parallel_strategy.chord
        # but is not an accepted runtime strategy; it must be refused explicitly,
        # never silently mapped to ALL or ANY.
        stage = self._parallel_stage(parallel_strategy="race")
        invoker = RecordingToolInvoker()
        result, _ = self._execute(stage, invoker)
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "scena.materialisation.unknown_parallel_strategy")
        self.assertEqual(invoker.requests, [])

    def test_non_tool_rows_fail_before_dispatch(self) -> None:
        stage = self._parallel_stage(
            rows=[
                {"kind": "tool", "target": "tool-a", "arguments": {}, "provider_id": "openai"},
                {"kind": "prompt", "target": "gpt-5", "arguments": {}, "provider_id": "openai"},
            ]
        )
        invoker = RecordingToolInvoker()
        result, _ = self._execute(stage, invoker)
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "runtime.stage.invocations_unexecuted")
        self.assertEqual(result.errors[0]["metadata"]["invocation_kinds"], ["prompt"])
        self.assertEqual(invoker.requests, [])

    # -- interception ---------------------------------------------------------

    def test_custom_kind_stage_with_parallel_rows_is_intercepted(self) -> None:
        # An unanchored parallel stage with a declarative custom kind would
        # otherwise silently succeed through the declarative walk; the
        # interceptor must route it to the parallel executor instead.
        stage = self._parallel_stage(stage_kind="custom_stage")
        invoker = RecordingToolInvoker()
        result, _ = self._execute(stage, invoker)
        self.assertEqual(result.status, "success")
        self.assertEqual(len(invoker.requests), 2)

    # -- trace continuity -----------------------------------------------------

    def test_logical_time_and_event_ids_are_contiguous_and_unique(self) -> None:
        invoker = RecordingToolInvoker()
        result, state = self._execute(self._parallel_stage(), invoker)
        times = [event["logical_time"] for event in result.events]
        start = self._stage_start_time(result)
        self.assertEqual(times, list(range(start, start + len(times))), "trace logical times must be contiguous")
        ids = [event["event_id"] for event in result.events]
        self.assertEqual(len(ids), len(set(ids)), "trace event ids must be unique")
        self.assertEqual(ids[-1].endswith("stage_end") or "stage_end" in ids[-1], True)
        # Merged participant events carry participant attribution metadata.
        merged = [
            event
            for event in result.events
            if event["metadata"].get("participant_key") in {"tool:tool-a#0", "tool:tool-b#1"}
        ]
        self.assertTrue(merged)
        self.assertTrue(all("participant_logical_time" in event["metadata"] for event in merged))
        self.assertEqual(state.logical_time, times[-1])

    # -- state isolation and restoration ---------------------------------------

    def test_parent_state_restored_and_counters_advanced(self) -> None:
        invoker = RecordingToolInvoker()
        state = self._state("p1")
        state.accumulated_outputs["s0"] = {"earlier": True}
        state.memory_deltas["s0"] = [{"kind": "write", "k": "v"}]
        state.tool_invocation_counter = 7
        result, state = self._execute(self._parallel_stage(), invoker, state=state)
        self.assertEqual(result.status, "success")
        # Parent accumulated state preserved; participant forks never leak back.
        self.assertEqual(state.accumulated_outputs["s0"], {"earlier": True})
        self.assertEqual(state.memory_deltas["s0"], [{"kind": "write", "k": "v"}])
        self.assertEqual(state.tool_invocation_counter, 9)
        self.assertEqual(state.stage_locals, {})

    def test_binding_resolution_overrides_authored_arguments(self) -> None:
        stage = self._parallel_stage(
            rows=[{"kind": "tool", "target": "tool-a", "arguments": {"arg": "authored"}, "provider_id": "openai"}],
            input_bindings={"tool-a": {"arg": {"source": "literal", "value": "resolved"}}},
        )
        invoker = RecordingToolInvoker()
        result, state = self._execute(stage, invoker)
        self.assertEqual(result.status, "success")
        # EBC-1B precedence: resolved bindings override authored arguments.
        self.assertEqual(invoker.requests[0].arguments["arg"], "resolved")
        self.assertEqual(state.stage_locals, {})

    # -- evidence -------------------------------------------------------------

    def test_deterministic_join_evidence_stable_across_runs(self) -> None:
        stage = self._parallel_stage(deterministic=True)
        fingerprints = []
        for _ in range(2):
            result, _ = self._execute(stage, RecordingToolInvoker())
            evidence = self._stage_end(result)["metadata"]["join_evidence"]
            fingerprints.append(
                (
                    evidence["join_strategy"],
                    evidence["merge_order"],
                    evidence["completion_order_observed"] is not None,
                )
            )
        self.assertEqual(fingerprints[0], fingerprints[1])
        self.assertEqual(fingerprints[0][1], ["tool:tool-a#0", "tool:tool-b#1"])


if __name__ == "__main__":
    unittest.main()
