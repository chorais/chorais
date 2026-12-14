"""WS-4 L-FANOUT-S conformance: DefaultRuntimeLoop Level-S deferred parallel stages.

Proves that Level-S parallel marker stages (``execution_parallel``) buffer as
deferred participants in the canonical runtime loop and are flushed into a
real fan-out/fan-in join at the next join locus: named waits, aggregate
strategies, composition ambiguities, deferral-crossing boundaries, flush
failures, context isolation (forked counters/state), logical-time continuity
of merged participant events and repeat-execution determinism. Mirrors the
harness patterns in ``test_runtime_loop_x546a.py``,
``test_ws4_stage_executor_parallel.py`` and ``test_stage_executor_x542a.py``.
"""

from __future__ import annotations

import threading
import unittest
from typing import Any, Mapping

from chorais.runtime.executable_plan import ExecutableTransition, PredicateIR, ToolPolicy
from chorais.runtime.runtime_classes import (
    CapabilityProfile,
    ExecutablePlan,
    ExecutableStage,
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


class RecordingStageExecutor:
    """Stage executor fake recording call order and per-call fork counters."""

    def __init__(
        self,
        results_by_stage: dict[str, list[StageResult]] | None = None,
        events_by_stage: dict[str, list[dict[str, Any]]] | None = None,
    ) -> None:
        self.results_by_stage = {key: list(value) for key, value in (results_by_stage or {}).items()}
        self.events_by_stage = {key: list(value) for key, value in (events_by_stage or {}).items()}
        self.calls: list[str] = []
        self.seen_counters: list[int] = []

    def execute(self, context, plan, state, stage_id):
        self.calls.append(stage_id)
        self.seen_counters.append(int(state.tool_invocation_counter))
        state.stage_counter += 1
        queue = self.results_by_stage.get(stage_id)
        if queue:
            return queue.pop(0)
        return StageResult(
            status="success",
            outputs={"stage": stage_id},
            events=list(self.events_by_stage.get(stage_id, [])),
        )


class RecordingPredicateEvaluator:
    def evaluate(self, predicate_ir, *, context, state, stage_id):
        return {"value": True}


class RecordingToolInvoker:
    """Tool invoker fake mirroring the WS-4 stage-executor harness."""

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
                error={
                    "code": "runtime.policy.tool_disallowed",
                    "message": "tool disallowed",
                    "origin": "tool_invoker",
                },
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


def _participant_event(stage_id: str) -> dict[str, Any]:
    """A stage-executor-local event as a deferred participant would emit."""
    return {
        "event_id": f"{stage_id}:00000001:tool_invocation",
        "event_kind": "tool_invocation",
        "source": "stage_executor",
        "logical_time": 1,
        "metadata": {"stage_id": stage_id},
    }


class TestRuntimeLoopLevelSParallel(unittest.TestCase):
    # -- harness --------------------------------------------------------------

    def _context(self) -> PersonaRuntimeContext:
        return PersonaRuntimeContext(
            persona_id="Persona@Test",
            correlation_id="corr-ws4-loop",
            governance_profile_id="gov-default",
            capability_profile=CapabilityProfile(tools=(), providers=("openai",), memory_scopes=()),
            provider_registry_ref="providers:v1",
            randomness_seed="seed-1",
            runtime_clock=RuntimeClock(logical_time=0),
            trace_id="trace-ws4-loop",
            governance_metadata={"max_stages_executed": 50},
        )

    def _runtime_steps(self, plan: ExecutablePlan) -> tuple:
        return build_runtime_steps_from_plan(
            plan=plan,
            governance=RuntimeGovernanceMetadata(
                governanceId="gov-default",
                governance_schema_version="chorais-governance:1.0.0",
                namespace="tests.ws4.runtime_loop",
                policySet="gov-default",
            ),
            persona_id="Persona@Test",
            cluster_id="Cluster@Test",
        )

    @staticmethod
    def _marker(stage_id: str, stage_kind: str = "prompt", **extra: Any) -> ExecutableStage:
        payload: dict[str, Any] = {"execution_parallel": True}
        payload.update(extra)
        return ExecutableStage(stage_id=stage_id, stage_kind=stage_kind, payload=payload)

    @staticmethod
    def _join(stage_id: str, wait_for: tuple[str, ...] | None = None, **extra: Any) -> ExecutableStage:
        payload: dict[str, Any] = {"aggregate_mode": True}
        if wait_for is not None:
            payload["wait_for"] = list(wait_for)
        payload.update(extra)
        return ExecutableStage(stage_id=stage_id, stage_kind="prompt", payload=payload)

    @staticmethod
    def _stage(stage_id: str, **extra: Any) -> ExecutableStage:
        return ExecutableStage(stage_id=stage_id, stage_kind="prompt", payload=dict(extra))

    def _plan(
        self,
        stages: tuple[ExecutableStage, ...],
        *,
        stage_policies: dict | None = None,
        tool_policies: dict | None = None,
        transitions: dict[str, tuple[ExecutableTransition, ...]] | None = None,
    ) -> ExecutablePlan:
        ids = [stage.stage_id for stage in stages]
        graph: dict[str, tuple[ExecutableTransition, ...]] = {}
        for index, stage_id in enumerate(ids):
            if transitions is not None and stage_id in transitions:
                graph[stage_id] = transitions[stage_id]
            elif index + 1 < len(ids):
                graph[stage_id] = (
                    ExecutableTransition(
                        transition_id=f"{stage_id}:{ids[index + 1]}:0",
                        from_stage_id=stage_id,
                        to_stage_id=ids[index + 1],
                        predicate_ir=PredicateIR(kind="always"),
                        priority=0,
                    ),
                )
            else:
                graph[stage_id] = ()
        return ExecutablePlan(
            entry_stage_id=ids[0],
            stages_by_id={stage.stage_id: stage for stage in stages},
            transition_graph=graph,
            stage_policies=stage_policies or {},
            tool_policies=tool_policies or {},
        )

    def _run(
        self,
        plan: ExecutablePlan,
        executor: Any,
    ) -> tuple[Any, RuntimeState]:
        state = RuntimeState(current_stage_id=plan.entry_stage_id)
        loop = DefaultRuntimeLoop(
            stage_executor=executor,
            transition_router=DefaultTransitionRouter(predicate_evaluator=RecordingPredicateEvaluator()),
        )
        result = loop.run(
            context=self._context(),
            plan=plan,
            state=state,
            runtime_steps=self._runtime_steps(plan),
        )
        return result, state

    @staticmethod
    def _end_event(result, stage_id: str) -> dict[str, Any]:
        return next(
            event
            for event in result.trace
            if event["event_kind"] == "stage_execution_end" and event["metadata"].get("stage_id") == stage_id
        )

    def _join_flush(self, result, stage_id: str) -> dict[str, Any]:
        return self._end_event(result, stage_id)["metadata"]["join_flush"]

    @staticmethod
    def _codes(result) -> list[str]:
        return [error["code"] for error in result.canonical_errors]

    # -- deferred buffering and join flush ------------------------------------

    def test_deferred_markers_buffer_until_named_join(self) -> None:
        executor = RecordingStageExecutor()
        plan = self._plan(
            (
                self._marker("A"),
                self._marker("B"),
                self._marker("C"),
                self._join("J", wait_for=("A", "B", "C")),
            )
        )

        result, state = self._run(plan, executor)

        self.assertEqual(result.status, "terminated")
        self.assertEqual(executor.calls, ["A", "B", "C", "J"])
        for stage_id in ("A", "B", "C"):
            self.assertEqual(self._end_event(result, stage_id)["metadata"]["status"], "deferred")
        flush = self._join_flush(result, "J")
        self.assertEqual(flush["stage_id"], "J")
        self.assertEqual(flush["deferred_participants"], ["A", "B", "C"])
        self.assertEqual(flush["join_strategy"], "named")
        self.assertIn("stage:A", state.accumulated_outputs)
        self.assertIn("stage:B", state.accumulated_outputs)
        self.assertIn("stage:C", state.accumulated_outputs)

    def test_named_join_requires_named_participant(self) -> None:
        executor = RecordingStageExecutor()
        plan = self._plan((self._marker("A"), self._marker("B"), self._join("J", wait_for=("B",))))

        result, _ = self._run(plan, executor)

        self.assertEqual(result.status, "terminated")
        self.assertEqual(executor.calls, ["A", "B", "J"])
        flush = self._join_flush(result, "J")
        self.assertEqual(flush["join_strategy"], "named")
        self.assertEqual(
            {record["key"]: record["terminal_status"] for record in flush["participants"]},
            {"stage:A": "succeeded", "stage:B": "succeeded"},
        )

    def test_flush_at_first_ordinary_stage_defaults_to_all(self) -> None:
        executor = RecordingStageExecutor()
        plan = self._plan((self._marker("A"), self._stage("J")))

        result, _ = self._run(plan, executor)

        self.assertEqual(result.status, "terminated")
        self.assertEqual(executor.calls, ["A", "J"])
        flush = self._join_flush(result, "J")
        self.assertEqual(flush["join_strategy"], "all")
        self.assertEqual(flush["deferred_participants"], ["A"])

    def test_aggregate_mode_with_authored_all_strategy(self) -> None:
        executor = RecordingStageExecutor()
        plan = self._plan((self._marker("A"), self._marker("B"), self._join("J", parallel_strategy="all")))

        result, state = self._run(plan, executor)

        self.assertEqual(result.status, "terminated")
        self.assertEqual(executor.calls, ["A", "B", "J"])
        flush = self._join_flush(result, "J")
        self.assertEqual(flush["join_strategy"], "all")
        self.assertEqual(flush["deferred_participants"], ["A", "B"])
        self.assertIn("stage:A", state.accumulated_outputs)
        self.assertIn("stage:B", state.accumulated_outputs)

    # -- real-executor fan-out: concurrency and governance --------------------

    def _real_plan(self, *, tool_stages: tuple[str, ...], join_wait_for=None):
        marker_stages = tuple(
            self._marker(
                stage_id,
                stage_kind="tool",
                tool_ids=[tool_id],
                provider_id="openai",
            )
            for stage_id, tool_id in zip(tool_stages, ("tool-a", "tool-b", "tool-c"))
        )
        join_stage = (
            self._join("J", wait_for=join_wait_for)
            if join_wait_for is not None
            else self._join("J")
        )
        join_stage = ExecutableStage(
            stage_id="J",
            stage_kind="prompt",
            payload={
                "model_provider_id": "openai",
                "model_id": "gpt-5",
                "prompt_template": "join",
                **join_stage.payload,
            },
        )
        return self._plan(marker_stages + (join_stage,))

    def test_real_executor_barrier_proven_fanout(self) -> None:
        barrier = threading.Barrier(3, timeout=5.0)

        def blocker(request):
            try:
                barrier.wait()
            except threading.BrokenBarrierError:
                return ToolInvocationResult(
                    tool_id=request.tool_id,
                    status="error",
                    payload={},
                    error={"code": "runtime.tool.barrier_broken", "message": "barrier broken", "origin": "tool_invoker"},
                )
            return ToolInvocationResult(tool_id=request.tool_id, status="success", payload={"ok": True})

        invoker = RecordingToolInvoker(
            handlers={"tool-a": blocker, "tool-b": blocker, "tool-c": blocker},
            responses={"gpt-5": ToolInvocationResult(tool_id="gpt-5", status="success", payload={"answer": "joined"})},
        )
        executor = DefaultStageExecutor(invoker, RecordingMemoryAdapter(), RecordingPredicateEvaluator())
        plan = self._real_plan(tool_stages=("A", "B", "C"))

        result, state = self._run(plan, executor)

        # A sequential dispatch would break the barrier and fail the join.
        self.assertEqual(result.status, "terminated", self._codes(result))
        self.assertTrue(any(request.call_kind == "model" for request in invoker.requests))
        for key in ("stage:A", "stage:B", "stage:C"):
            self.assertIn(key, result.accumulated_outputs)
        flush = self._join_flush(result, "J")
        self.assertEqual(
            {record["key"]: record["terminal_status"] for record in flush["participants"]},
            {"stage:A": "succeeded", "stage:B": "succeeded", "stage:C": "succeeded"},
        )

    def test_real_executor_refused_participant_skips_join_body(self) -> None:
        invoker = RecordingToolInvoker(
            responses={"gpt-5": ToolInvocationResult(tool_id="gpt-5", status="success", payload={"answer": "joined"})},
        )
        executor = DefaultStageExecutor(invoker, RecordingMemoryAdapter(), RecordingPredicateEvaluator())
        plan = self._real_plan(tool_stages=("A",))
        plan = ExecutablePlan(
            entry_stage_id=plan.entry_stage_id,
            stages_by_id=plan.stages_by_id,
            transition_graph=plan.transition_graph,
            stage_policies=plan.stage_policies,
            tool_policies={"tool-a": ToolPolicy(tool_id="tool-a", allowed=False)},
        )

        result, _ = self._run(plan, executor)

        self.assertEqual(result.status, "error")
        self.assertIn("runtime.policy.tool_disallowed", self._codes(result))
        # The join body never executes: the refused participant failed the join.
        self.assertFalse(any(request.call_kind == "model" for request in invoker.requests))
        flush = self._join_flush(result, "J")
        self.assertEqual(
            [record["terminal_status"] for record in flush["participants"] if record["key"] == "stage:A"],
            ["refused"],
        )

    # -- composition rules and boundary behaviour -----------------------------

    def test_marker_and_join_on_same_stage_is_loud_ambiguity(self) -> None:
        executor = RecordingStageExecutor()
        # One stage declaring both the Level-S parallel marker and join
        # semantics is a loud materialisation ambiguity (D3 §6).
        plan = self._plan((self._marker("J", aggregate_mode=True),))

        result, _ = self._run(plan, executor)

        self.assertEqual(executor.calls, [])
        self.assertEqual(result.status, "error")
        self.assertIn("scena.materialisation.ambiguous_join_composition", self._codes(result))

    def test_failed_flush_skips_join_body(self) -> None:
        executor = RecordingStageExecutor(
            results_by_stage={
                "A": [
                    StageResult(
                        status="error",
                        errors=[
                            canonical_error(
                                origin="stage_executor",
                                code="runtime.stage.boom",
                                message="participant failed",
                                metadata={"stage_id": "A"},
                            )
                        ],
                    )
                ]
            }
        )
        plan = self._plan((self._marker("A"), self._stage("J")))

        result, _ = self._run(plan, executor)

        self.assertEqual(executor.calls, ["A"])
        self.assertEqual(result.status, "error")
        self.assertIn("runtime.stage.boom", self._codes(result))
        flush = self._join_flush(result, "J")
        self.assertEqual(flush["deferred_participants"], ["A"])

    def test_deferral_crossing_terminates_loudly(self) -> None:
        executor = RecordingStageExecutor()
        # A is a deferred marker whose only outgoing edge is nothing: the loop
        # terminates directly after buffering the participant.
        plan = self._plan((self._marker("A"),), transitions={"A": ()})

        result, _ = self._run(plan, executor)

        self.assertEqual(executor.calls, [])
        self.assertEqual(result.status, "error")
        self.assertEqual(result.termination_reason, "runtime.join.deferral_crossed_termination")
        boundary_errors = [
            error
            for error in result.canonical_errors
            if error["code"] == "runtime.join.deferral_crossed_termination"
        ]
        self.assertEqual(len(boundary_errors), 1)
        self.assertEqual(boundary_errors[0]["metadata"]["deferred_stage_ids"], ["A"])
        terminated = next(event for event in result.trace if event["event_kind"] == "runtime_loop_terminated")
        self.assertEqual(terminated["metadata"]["termination_reason"], "runtime.join.deferral_crossed_termination")
        self.assertEqual(terminated["metadata"]["status"], "error")

    def test_wait_target_never_deferred_refuses_before_fanout(self) -> None:
        executor = RecordingStageExecutor()
        plan = self._plan((self._marker("A"), self._join("J", wait_for=("B",))))

        result, _ = self._run(plan, executor)

        self.assertEqual(executor.calls, [])
        self.assertEqual(result.status, "error")
        ghost = [error for error in result.canonical_errors if error["code"] == "scena.materialisation.wait_target_not_parallel"]
        self.assertEqual(len(ghost), 1)
        self.assertEqual(ghost[0]["metadata"]["missing_wait_targets"], ["stage:B"])

    def test_wait_for_with_non_named_strategy_is_ambiguous(self) -> None:
        executor = RecordingStageExecutor()
        plan = self._plan((self._marker("A"), self._join("J", wait_for=("A",), parallel_strategy="quorum_1")))

        result, _ = self._run(plan, executor)

        self.assertEqual(executor.calls, [])
        self.assertEqual(result.status, "error")
        self.assertIn("scena.materialisation.ambiguous_join_composition", self._codes(result))

    # -- state continuity ------------------------------------------------------

    def test_merged_events_preserve_logical_time_continuity(self) -> None:
        executor = RecordingStageExecutor(
            events_by_stage={
                "A": [_participant_event("A")],
                "B": [_participant_event("B")],
            }
        )
        plan = self._plan((self._marker("A"), self._marker("B"), self._stage("J")))

        result, state = self._run(plan, executor)

        merged = [event for event in result.trace if event["metadata"].get("participant_key")]
        self.assertEqual(
            [event["metadata"]["participant_key"] for event in merged],
            ["stage:A", "stage:B"],
        )
        times = [event["logical_time"] for event in merged]
        self.assertEqual(times, [times[0], times[0] + 1])
        for event in merged:
            self.assertEqual(
                event["event_id"],
                f"{event['metadata']['stage_id']}:{event['logical_time']:08d}:tool_invocation",
            )
            self.assertEqual(event["metadata"]["participant_logical_time"], 1)
        join_start = next(
            event
            for event in result.trace
            if event["event_kind"] == "stage_execution_start" and event["metadata"].get("stage_id") == "J"
        )
        self.assertEqual(join_start["logical_time"], times[-1] + 1)
        marker_b_end = self._end_event(result, "B")
        self.assertLess(marker_b_end["logical_time"], times[0])
        # The loop keeps advancing past the join ceremony (routing and
        # termination events); continuity means it never rewinds or collides.
        self.assertGreaterEqual(state.logical_time, join_start["logical_time"])
        seen_times = [event["logical_time"] for event in result.trace]
        self.assertEqual(len(seen_times), len(set(seen_times)))

    def test_fork_counters_isolate_and_parent_advances_once(self) -> None:
        executor = RecordingStageExecutor()
        plan = self._plan((self._marker("A"), self._marker("B"), self._stage("J")))

        result, state = self._run(plan, executor)

        # Forked participants see isolated counters 0 and 1; the join body
        # executes against the parent state after the single advance.
        self.assertEqual(executor.seen_counters, [0, 1, 2])
        self.assertEqual(state.tool_invocation_counter, 2)

    def test_repeated_execution_is_deterministic(self) -> None:
        def run_once():
            executor = RecordingStageExecutor()
            plan = self._plan((self._marker("A"), self._marker("B"), self._join("J")))
            result, _ = self._run(plan, executor)
            return result, self._join_flush(result, "J")

        first_result, first_flush = run_once()
        second_result, second_flush = run_once()

        def normalise(flush: dict[str, Any]) -> dict[str, Any]:
            participants = [
                {key: value for key, value in record.items() if key != "completion_order"}
                for record in flush["participants"]
            ]
            stable = {key: flush[key] for key in ("join_strategy", "merge_order", "decision", "deferred_participants", "stage_id")}
            stable["participants"] = participants
            return stable

        self.assertEqual(normalise(first_flush), normalise(second_flush))
        self.assertEqual(first_result.accumulated_outputs, second_result.accumulated_outputs)


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
