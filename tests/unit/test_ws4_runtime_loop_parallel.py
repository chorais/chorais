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
import time
import unittest
from types import SimpleNamespace
from typing import Any, Mapping

from chord.ir.effective_builder import AUTHORED_PERSONA_ARGUMENT_KEY
from chorais.providers.mock_provider import MockProviderAdapter
from chorais.providers.registry import ProviderRegistry
from chorais.runtime.errors import PersonaProviderError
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
from chorais.runtime.persona_executor import PersonaExecutor
from chorais.runtime.runtime_loop import DefaultRuntimeLoop
from chorais.runtime.stage_executor import WS3B_JOIN_RESULTS_KEY, DefaultStageExecutor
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


# -- WS5-B P2-tests (PP-05..PP-09, PP-16) -----------------------------------
#
# Level-S persona participants through the flush-locus WS3-B join-result
# contract (certified-surface disposition §3.2 surfaces 1–3, §6). Helpers
# are duplicated locally per repo convention (no cross-test-module imports
# exist); the harness patterns mirror the WS-4 harness above and the WS5-A
# dispatch harness (``test_ws5a_persona_dispatch.py``).


def _ws5b_persona_context(
    allowlist: list[str] | None = None,
    schema_version: str | None = None,
) -> PersonaRuntimeContext:
    governance_metadata: dict[str, Any] = {"max_stages_executed": 50}
    if allowlist is not None:
        governance_metadata["provider_allowlist"] = list(allowlist)
    return PersonaRuntimeContext(
        persona_id="Persona@Test",
        correlation_id="corr-ws5b-level-s",
        governance_profile_id="gov-default",
        capability_profile=CapabilityProfile(
            tools=(), providers=("mock-a", "mock-b", "mock-c"), memory_scopes=()
        ),
        provider_registry_ref="providers:v1",
        randomness_seed="seed-ws5b",
        runtime_clock=RuntimeClock(logical_time=0),
        trace_id="trace-ws5b",
        governance_metadata=governance_metadata,
        default_governance_schema_version=schema_version,
    )


def _ws5b_runtime_steps(plan: ExecutablePlan) -> tuple:
    return build_runtime_steps_from_plan(
        plan=plan,
        governance=RuntimeGovernanceMetadata(
            governanceId="gov-default",
            governance_schema_version="chorais-governance:1.0.0",
            namespace="tests.ws5b.level_s_persona",
            policySet="gov-default",
        ),
        persona_id="Persona@Test",
        cluster_id="Cluster@Test",
    )


def _ws5b_plan(stages: tuple[ExecutableStage, ...]) -> ExecutablePlan:
    ids = [stage.stage_id for stage in stages]
    graph: dict[str, tuple[ExecutableTransition, ...]] = {}
    for index, stage_id in enumerate(ids):
        if index + 1 < len(ids):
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
        stage_policies={},
        tool_policies={},
    )


def _ws5b_registry(outputs: dict[str, str]) -> ProviderRegistry:
    registry = ProviderRegistry()
    for name, output in outputs.items():
        registry.register(
            name, MockProviderAdapter(default_output=output), identity_version="1.0"
        )
    return registry


def _ws5b_persona_stage(
    stage_id: str,
    provider_id: str,
    name: str,
    version: str = "1.0.0",
    **invocation_extra: Any,
) -> ExecutableStage:
    """A Level-S deferred persona participant carrying authored identity."""
    arguments: dict[str, Any] = {
        AUTHORED_PERSONA_ARGUMENT_KEY: {"name": name, "version": version}
    }
    arguments.update(invocation_extra)
    payload: dict[str, Any] = {
        "execution_parallel": True,
        "invocations": [{"kind": "persona", "arguments": arguments}],
        "model_provider_id": provider_id,
    }
    return ExecutableStage(stage_id=stage_id, stage_kind="persona", payload=payload)


def _ws5b_join(
    stage_id: str,
    wait_for: tuple[str, ...] | None = None,
    parallel_strategy: str | None = None,
    **extra: Any,
) -> ExecutableStage:
    """An aggregate join locus whose prompt body runs after the flush."""
    payload: dict[str, Any] = {
        "model_provider_id": "mock-a",
        "model_id": "join-model",
        "prompt_template": "join",
        "aggregate_mode": True,
    }
    if wait_for is not None:
        payload["wait_for"] = list(wait_for)
    if parallel_strategy is not None:
        payload["parallel_strategy"] = parallel_strategy
    payload.update(extra)
    return ExecutableStage(stage_id=stage_id, stage_kind="prompt", payload=payload)


def _ws5b_stage_executor(persona_executor: Any) -> DefaultStageExecutor:
    return DefaultStageExecutor(
        tool_invoker=RecordingToolInvoker(),
        memory_adapter=RecordingMemoryAdapter(),
        predicate_evaluator=RecordingPredicateEvaluator(),
        persona_executor=persona_executor,
    )


def _ws5b_run(
    plan: ExecutablePlan,
    executor: Any,
    context: PersonaRuntimeContext | None = None,
) -> tuple[Any, RuntimeState]:
    state = RuntimeState(current_stage_id=plan.entry_stage_id)
    loop = DefaultRuntimeLoop(
        stage_executor=executor,
        transition_router=DefaultTransitionRouter(
            predicate_evaluator=RecordingPredicateEvaluator()
        ),
    )
    result = loop.run(
        context=context if context is not None else _ws5b_persona_context(),
        plan=plan,
        state=state,
        runtime_steps=_ws5b_runtime_steps(plan),
    )
    return result, state


def _ws5b_end_event(result: Any, stage_id: str) -> dict[str, Any]:
    return next(
        event
        for event in result.trace
        if event["event_kind"] == "stage_execution_end"
        and event["metadata"].get("stage_id") == stage_id
    )


def _ws5b_codes(result: Any) -> list[str]:
    return [error["code"] for error in result.canonical_errors]


class _WS5BStubPersonaExecutor:
    """Deterministic PersonaExecutor double for strategy-timing scenarios.

    Mirrors the ``PersonaExecutor.execute(persona_ir, arguments, context)``
    contract the WS5-A dispatch boundary consumes: persona identity from
    ``PersonaIR.name``, per-name timing control for FIRST/ANY completion
    ordering, and stored ``PersonaProviderError`` instances for provider
    failure attribution.
    """

    def __init__(
        self,
        outputs: dict[str, str],
        delays: dict[str, float] | None = None,
        failures: dict[str, Exception] | None = None,
        provider_ids: dict[str, str] | None = None,
    ) -> None:
        self.outputs = outputs
        self.delays = dict(delays or {})
        self.failures = dict(failures or {})
        self.provider_ids = dict(provider_ids or {})
        self.calls: list[str] = []

    def execute(self, persona_ir: Any, arguments: Any, context: Any) -> Any:
        name = str(persona_ir.name)
        self.calls.append(name)
        delay = self.delays.get(name)
        if delay is not None:
            time.sleep(delay)
        failure = self.failures.get(name)
        if failure is not None:
            raise failure
        return SimpleNamespace(
            output=self.outputs[name],
            provider_metadata={"provider_id": self.provider_ids.get(name, "stub")},
        )


class TestWS5BLevelSPersonaJoinStrategies(unittest.TestCase):
    """WS5-B PP-05..PP-09, PP-16: Level-S persona participants through the
    flush-locus WS3-B join-result contract.

    Commission AUTHORITY-CHORAIS-MVP-ER-01-WS5B-OPENING-AND-IMPLEMENTATION-
    COMMISSION-01 §8 (PP matrix) and certified-surface disposition §6:
    persona participants execute through the accepted WS5-A dispatch, the
    existing WS-4 coordinator decides the join, and eligible persona results
    are recorded/consumed through the existing WS3-B ``joins.`` reference
    domain — no second resolver, store or eligibility algorithm.
    """

    def test_pp05_all_strategy_personas_resolve_per_participant(self) -> None:
        # PP-05 (ALL) + PP-02/PP-03 free evidence: both authored personas
        # execute through the WS5-A dispatch with per-participant provider
        # resolution, and the flush-locus record carries both eligible
        # payloads with authored identity and provider metadata intact.
        executor = PersonaExecutor(
            _ws5b_registry({"mock-a": "FROM-CONFIG", "mock-b": "FROM-BINDING"})
        )
        plan = _ws5b_plan(
            (
                _ws5b_persona_stage("stage_Ana", "mock-a", "Ana"),
                _ws5b_persona_stage("stage_Rev", "mock-b", "Rev"),
                _ws5b_join("stage_J"),
            )
        )

        result, state = _ws5b_run(plan, _ws5b_stage_executor(executor))

        self.assertEqual(result.status, "terminated")
        self.assertEqual(_ws5b_codes(result), [])
        for stage_id in ("stage_Ana", "stage_Rev"):
            self.assertEqual(
                _ws5b_end_event(result, stage_id)["metadata"]["status"], "deferred"
            )
        flush = _ws5b_end_event(result, "stage_J")["metadata"]["join_flush"]
        self.assertEqual(flush["deferred_participants"], ["stage_Ana", "stage_Rev"])
        self.assertEqual(flush["join_strategy"], "all")
        self.assertEqual(
            flush["merge_order"], ["stage:stage_Ana", "stage:stage_Rev"]
        )
        self.assertIn("stage:stage_Ana", state.accumulated_outputs)
        self.assertIn("stage:stage_Rev", state.accumulated_outputs)
        record = result.accumulated_outputs[WS3B_JOIN_RESULTS_KEY]["J"]
        self.assertEqual(record["strategy"], "all")
        self.assertEqual(record["eligible_participants"], ["Ana", "Rev"])
        self.assertIsNone(record["winner_pid"])
        selected = record["selected"]
        self.assertEqual(selected["Ana"]["stage:stage_Ana"]["output"], "FROM-CONFIG")
        self.assertEqual(selected["Rev"]["stage:stage_Rev"]["output"], "FROM-BINDING")
        self.assertEqual(
            selected["Ana"]["stage:stage_Ana"]["persona"],
            {"name": "Ana", "version": "1.0.0"},
        )
        self.assertEqual(
            selected["Rev"]["stage:stage_Rev"]["persona"],
            {"name": "Rev", "version": "1.0.0"},
        )
        self.assertIsInstance(
            selected["Ana"]["stage:stage_Ana"]["provider_metadata"], Mapping
        )
        self.assertIsInstance(
            selected["Rev"]["stage:stage_Rev"]["provider_metadata"], Mapping
        )

    def test_pp06_first_strategy_selects_first_completed_persona(self) -> None:
        # PP-06 (FIRST): the accepted first-completion semantics select the
        # instant participant; the slower participant is a post-join straggler
        # that never becomes a selected result value.
        stub = _WS5BStubPersonaExecutor(
            outputs={"Ana": "ANA-FIRST", "Rev": "REV-FIRST"},
            delays={"Rev": 0.05},
            provider_ids={"Ana": "mock-a", "Rev": "mock-b"},
        )
        plan = _ws5b_plan(
            (
                _ws5b_persona_stage("stage_Ana", "mock-a", "Ana"),
                _ws5b_persona_stage("stage_Rev", "mock-b", "Rev"),
                _ws5b_join("stage_J", parallel_strategy="first"),
            )
        )

        result, _ = _ws5b_run(plan, _ws5b_stage_executor(stub))

        self.assertEqual(result.status, "terminated")
        flush = _ws5b_end_event(result, "stage_J")["metadata"]["join_flush"]
        self.assertEqual(flush["join_strategy"], "first")
        statuses = {
            record["key"]: record["terminal_status"] for record in flush["participants"]
        }
        self.assertEqual(
            statuses,
            {"stage:stage_Ana": "succeeded", "stage:stage_Rev": "abandoned"},
        )
        rev_record = next(
            record
            for record in flush["participants"]
            if record["key"] == "stage:stage_Rev"
        )
        self.assertTrue(rev_record["post_join"])
        self.assertEqual(flush["merge_order"], ["stage:stage_Ana"])
        record = result.accumulated_outputs[WS3B_JOIN_RESULTS_KEY]["J"]
        self.assertEqual(record["winner_pid"], "Ana")
        self.assertEqual(record["eligible_participants"], ["Ana"])
        self.assertEqual(
            record["selected"]["Ana"]["stage:stage_Ana"]["output"], "ANA-FIRST"
        )
        self.assertNotIn("Rev", record["selected"])

    def test_pp07_any_strategy_excludes_failed_persona_from_selected(self) -> None:
        # PP-07 (ANY) + failure-attribution posture: the failing persona is
        # attributable as a failed participant and its failure never becomes a
        # selected result value; the eligible winner is the successful one.
        stub = _WS5BStubPersonaExecutor(
            outputs={"Rev": "REV-OK"},
            delays={"Rev": 0.02},
            failures={
                "Ana": PersonaProviderError(
                    "mock-a", "mock-model", "simulated provider failure"
                )
            },
            provider_ids={"Ana": "mock-a", "Rev": "mock-b"},
        )
        plan = _ws5b_plan(
            (
                _ws5b_persona_stage("stage_Ana", "mock-a", "Ana"),
                _ws5b_persona_stage("stage_Rev", "mock-b", "Rev"),
                _ws5b_join("stage_J", parallel_strategy="any"),
            )
        )

        result, _ = _ws5b_run(plan, _ws5b_stage_executor(stub))

        self.assertEqual(result.status, "terminated")
        flush = _ws5b_end_event(result, "stage_J")["metadata"]["join_flush"]
        self.assertEqual(flush["join_strategy"], "any")
        statuses = {
            record["key"]: record["terminal_status"] for record in flush["participants"]
        }
        self.assertEqual(
            statuses, {"stage:stage_Ana": "failed", "stage:stage_Rev": "succeeded"}
        )
        self.assertEqual(flush["merge_order"], ["stage:stage_Rev"])
        record = result.accumulated_outputs[WS3B_JOIN_RESULTS_KEY]["J"]
        self.assertEqual(record["winner_pid"], "Rev")
        self.assertEqual(record["eligible_participants"], ["Rev"])
        self.assertEqual(
            record["selected"]["Rev"]["stage:stage_Rev"]["output"], "REV-OK"
        )
        self.assertNotIn("Ana", record["selected"])

    def test_pp08_quorum_excludes_post_join_success_from_selected(self) -> None:
        # PP-08 (QUORUM): the quorum threshold is respected; the third persona
        # succeeds but arrives after the quorum decision and stays evidence
        # only (post-join), never entering the selected population.
        executor = PersonaExecutor(
            _ws5b_registry({"mock-a": "ANA-Q", "mock-b": "REV-Q", "mock-c": "SAGE-Q"})
        )
        plan = _ws5b_plan(
            (
                _ws5b_persona_stage("stage_Ana", "mock-a", "Ana"),
                _ws5b_persona_stage("stage_Rev", "mock-b", "Rev"),
                _ws5b_persona_stage("stage_Sage", "mock-c", "Sage"),
                _ws5b_join("stage_J", parallel_strategy="quorum_2"),
            )
        )

        result, _ = _ws5b_run(plan, _ws5b_stage_executor(executor))

        self.assertEqual(result.status, "terminated")
        flush = _ws5b_end_event(result, "stage_J")["metadata"]["join_flush"]
        self.assertEqual(flush["join_strategy"], "quorum")
        self.assertEqual(flush["quorum_n"], 2)
        sage_record = next(
            record
            for record in flush["participants"]
            if record["key"] == "stage:stage_Sage"
        )
        # Decision-time straggler: the coordinator records the post-join
        # participant as abandoned regardless of its work outcome, so its
        # success can never leak into the selected population.
        self.assertEqual(sage_record["terminal_status"], "abandoned")
        self.assertTrue(sage_record["post_join"])
        record = result.accumulated_outputs[WS3B_JOIN_RESULTS_KEY]["J"]
        self.assertEqual(record["eligible_participants"], ["Ana", "Rev"])
        self.assertIsNone(record["winner_pid"])
        self.assertEqual(record["selected"]["Ana"]["stage:stage_Ana"]["output"], "ANA-Q")
        self.assertEqual(record["selected"]["Rev"]["stage:stage_Rev"]["output"], "REV-Q")
        self.assertNotIn("Sage", record["selected"])

    def test_pp09_named_join_selects_wait_for_persona_participants(self) -> None:
        # PP-09 (NAMED): wait_for names the required Level-S persona
        # participants; both are eligible and selected, with no winner where
        # the strategy defines none.
        executor = PersonaExecutor(
            _ws5b_registry({"mock-a": "ANA-N", "mock-b": "REV-N"})
        )
        plan = _ws5b_plan(
            (
                _ws5b_persona_stage("stage_Ana", "mock-a", "Ana"),
                _ws5b_persona_stage("stage_Rev", "mock-b", "Rev"),
                _ws5b_join("stage_J", wait_for=("stage_Ana", "stage_Rev")),
            )
        )

        result, _ = _ws5b_run(plan, _ws5b_stage_executor(executor))

        self.assertEqual(result.status, "terminated")
        flush = _ws5b_end_event(result, "stage_J")["metadata"]["join_flush"]
        self.assertEqual(flush["join_strategy"], "named")
        record = result.accumulated_outputs[WS3B_JOIN_RESULTS_KEY]["J"]
        self.assertEqual(record["eligible_participants"], ["Ana", "Rev"])
        self.assertIsNone(record["winner_pid"])
        self.assertEqual(record["selected"]["Ana"]["stage:stage_Ana"]["output"], "ANA-N")
        self.assertEqual(record["selected"]["Rev"]["stage:stage_Rev"]["output"], "REV-N")

    def test_pp16_downstream_consumes_selected_persona_payload(self) -> None:
        # PP-16: a downstream prompt stage consumes the eligible persona
        # result through the existing WS3-B ``joins.`` reference domain. The
        # whole-template marker resolves to the participant's payload dict,
        # carried typed into the model invocation arguments (AD-1 R7).
        executor = PersonaExecutor(
            _ws5b_registry({"mock-a": "FROM-CONFIG", "mock-b": "FROM-BINDING"})
        )
        invoker = RecordingToolInvoker()
        dex = DefaultStageExecutor(
            tool_invoker=invoker,
            memory_adapter=RecordingMemoryAdapter(),
            predicate_evaluator=RecordingPredicateEvaluator(),
            persona_executor=executor,
        )
        plan = _ws5b_plan(
            (
                _ws5b_persona_stage("stage_Ana", "mock-a", "Ana"),
                _ws5b_persona_stage("stage_Rev", "mock-b", "Rev"),
                _ws5b_join("stage_J"),
                ExecutableStage(
                    stage_id="stage_Down",
                    stage_kind="prompt",
                    payload={
                        "model_provider_id": "mock-a",
                        "model_id": "down-model",
                        "prompt_template": "${joins.J.participants.Ana}",
                    },
                ),
            )
        )

        result, _ = _ws5b_run(plan, dex)

        self.assertEqual(result.status, "terminated")
        self.assertEqual(_ws5b_codes(result), [])
        down_request = invoker.requests[-1]
        self.assertEqual(down_request.stage_id, "stage_Down")
        prompt = down_request.arguments["prompt"]
        self.assertEqual(set(prompt), {"stage:stage_Ana"})
        self.assertEqual(prompt["stage:stage_Ana"]["output"], "FROM-CONFIG")
        self.assertEqual(
            prompt["stage:stage_Ana"]["persona"], {"name": "Ana", "version": "1.0.0"}
        )
        self.assertIsInstance(prompt["stage:stage_Ana"]["provider_metadata"], Mapping)

    def test_pp16_unknown_participant_reference_fails_loud(self) -> None:
        # PP-16 negative: a reference to a participant outside the recorded
        # eligible population fails loudly before any provider dispatch (the
        # model invocation is the dependent operation, AD-2).
        executor = PersonaExecutor(
            _ws5b_registry({"mock-a": "FROM-CONFIG", "mock-b": "FROM-BINDING"})
        )
        invoker = RecordingToolInvoker()
        dex = DefaultStageExecutor(
            tool_invoker=invoker,
            memory_adapter=RecordingMemoryAdapter(),
            predicate_evaluator=RecordingPredicateEvaluator(),
            persona_executor=executor,
        )
        plan = _ws5b_plan(
            (
                _ws5b_persona_stage("stage_Ana", "mock-a", "Ana"),
                _ws5b_persona_stage("stage_Rev", "mock-b", "Rev"),
                _ws5b_join("stage_J"),
                ExecutableStage(
                    stage_id="stage_Down",
                    stage_kind="prompt",
                    payload={
                        "model_provider_id": "mock-a",
                        "model_id": "down-model",
                        "prompt_template": "${joins.J.participants.Sage}",
                    },
                ),
            )
        )

        result, _ = _ws5b_run(plan, dex)

        self.assertIn("binding.reference.unknown_participant", _ws5b_codes(result))
        self.assertFalse(
            [request for request in invoker.requests if request.stage_id == "stage_Down"]
        )

    def test_pp16_field_level_colon_reference_fails_loud(self) -> None:
        # PP-16 negative, superseded rationale preserved: the colon-bearing
        # path (``stage:stage_Ana.output``) remains unauthorable because the
        # ``:`` inside the dotted path is unconditionally parsed as a legacy
        # format/filter suffix and refused loudly (PP16-F03 filter-delimiter
        # preservation). The natural field-level form is exercised positively
        # by TestWS5BLevelSParticipantConformance (P3 Outcome B correction).
        executor = PersonaExecutor(
            _ws5b_registry({"mock-a": "FROM-CONFIG", "mock-b": "FROM-BINDING"})
        )
        invoker = RecordingToolInvoker()
        dex = DefaultStageExecutor(
            tool_invoker=invoker,
            memory_adapter=RecordingMemoryAdapter(),
            predicate_evaluator=RecordingPredicateEvaluator(),
            persona_executor=executor,
        )
        plan = _ws5b_plan(
            (
                _ws5b_persona_stage("stage_Ana", "mock-a", "Ana"),
                _ws5b_persona_stage("stage_Rev", "mock-b", "Rev"),
                _ws5b_join("stage_J"),
                ExecutableStage(
                    stage_id="stage_Down",
                    stage_kind="prompt",
                    payload={
                        "model_provider_id": "mock-a",
                        "model_id": "down-model",
                        "prompt_template": (
                            "${joins.J.participants.Ana.stage:stage_Ana.output}"
                        ),
                    },
                ),
            )
        )

        result, _ = _ws5b_run(plan, dex)

        self.assertIn(
            "binding.interpolation.invalid_filter_expression", _ws5b_codes(result)
        )
        self.assertFalse(
            [request for request in invoker.requests if request.stage_id == "stage_Down"]
        )


# -- WS5-B P3-tests (PP-01..PP-15/19/20, PP16-F) -----------------------------
#
# Participant conformance per AUTHORITY-CHORAIS-MVP-ER-01-WS5B-P3-CONFORMANCE-
# AND-PP16-CORRECTIVE-DIRECTION-01 §3: dispatch attribution, governance
# refusal classification (§4), timeout/cancellation/late-result integrity,
# join-evidence attribution, loud unsupported configurations and the PP-16
# Outcome B field-level reference correction (§7). Existing WS-4 behaviour
# (PP-20) is regression-protected by TestRuntimeLoopLevelSParallel above.


class TestWS5BLevelSParticipantConformance(unittest.TestCase):
    """WS5-B P3 participant conformance (PP-01..04, PP-10..15, PP-19, PP-16-F).

    Every scenario runs Level-S persona participants through the accepted
    WS5-A dispatch, the unchanged WS-4 coordinator and the existing WS3-B
    join-result contract. PP-20 (no WS-4 regression) is demonstrated by the
    untouched WS-4 suite in this module running green against the same
    modified runtime surfaces.
    """

    _GOVERNED_SCHEMA_VERSION = "chorais-governance:1.0.0"

    # -- dispatch and identity -------------------------------------------------

    def test_pp01_both_personas_dispatch_through_persona_executor(self) -> None:
        # PP-01: two parallel personas are both dispatched through the
        # existing PersonaExecutor contract at the flush locus; neither takes
        # a second execution mechanism.
        stub = _WS5BStubPersonaExecutor(
            outputs={"Ana": "ANA-P1", "Rev": "REV-P1"},
            delays={"Rev": 0.02},
        )
        plan = _ws5b_plan(
            (
                _ws5b_persona_stage("stage_Ana", "mock-a", "Ana"),
                _ws5b_persona_stage("stage_Rev", "mock-b", "Rev"),
                _ws5b_join("stage_J"),
            )
        )

        result, _ = _ws5b_run(plan, _ws5b_stage_executor(stub))

        self.assertEqual(result.status, "terminated", _ws5b_codes(result))
        self.assertEqual(stub.calls, ["Ana", "Rev"])
        for stage_id in ("stage_Ana", "stage_Rev"):
            self.assertEqual(
                _ws5b_end_event(result, stage_id)["metadata"]["status"], "deferred"
            )
        flush = _ws5b_end_event(result, "stage_J")["metadata"]["join_flush"]
        self.assertEqual(
            {record["key"]: record["terminal_status"] for record in flush["participants"]},
            {"stage:stage_Ana": "succeeded", "stage:stage_Rev": "succeeded"},
        )

    def test_pp02_authored_identity_and_version_preserved(self) -> None:
        # PP-02: authored persona name and version survive lowering, deferral
        # and dispatch; the recorded selected payload carries them intact —
        # no synthetic replacement identity.
        executor = PersonaExecutor(
            _ws5b_registry({"mock-a": "ANA-ID", "mock-b": "REV-ID"})
        )
        plan = _ws5b_plan(
            (
                _ws5b_persona_stage("stage_Ana", "mock-a", "Ana", version="2.1.3"),
                _ws5b_persona_stage("stage_Rev", "mock-b", "Rev", version="0.9.0"),
                _ws5b_join("stage_J"),
            )
        )

        result, _ = _ws5b_run(plan, _ws5b_stage_executor(executor))

        self.assertEqual(result.status, "terminated", _ws5b_codes(result))
        record = result.accumulated_outputs[WS3B_JOIN_RESULTS_KEY]["J"]
        self.assertEqual(
            record["selected"]["Ana"]["stage:stage_Ana"]["persona"],
            {"name": "Ana", "version": "2.1.3"},
        )
        self.assertEqual(
            record["selected"]["Rev"]["stage:stage_Rev"]["persona"],
            {"name": "Rev", "version": "0.9.0"},
        )

    def test_pp03_provider_resolution_per_participant(self) -> None:
        # PP-03: each participant resolves its OWN authored provider. The
        # distinct outputs prove the per-participant resolution (mock-a's
        # adapter answers Ana, mock-b's answers Rev); the recorded
        # provider_metadata carries the accepted adapter identity. The
        # resolved provider registry id is attributable through the dispatch
        # error metadata (asserted in the governed-refusal test below), per
        # the accepted WS5-A provider_metadata contract (PA-12).
        executor = PersonaExecutor(
            _ws5b_registry({"mock-a": "ANA-PROV", "mock-b": "REV-PROV"})
        )
        plan = _ws5b_plan(
            (
                _ws5b_persona_stage("stage_Ana", "mock-a", "Ana"),
                _ws5b_persona_stage("stage_Rev", "mock-b", "Rev"),
                _ws5b_join("stage_J"),
            )
        )

        result, _ = _ws5b_run(plan, _ws5b_stage_executor(executor))

        self.assertEqual(result.status, "terminated", _ws5b_codes(result))
        record = result.accumulated_outputs[WS3B_JOIN_RESULTS_KEY]["J"]
        self.assertEqual(
            record["selected"]["Ana"]["stage:stage_Ana"]["output"], "ANA-PROV"
        )
        self.assertEqual(
            record["selected"]["Rev"]["stage:stage_Rev"]["output"], "REV-PROV"
        )
        self.assertEqual(
            record["selected"]["Ana"]["stage:stage_Ana"]["provider_metadata"]["provider"],
            "mock",
        )
        self.assertIn(
            "model",
            record["selected"]["Ana"]["stage:stage_Ana"]["provider_metadata"],
        )

    # -- governance admission and refusal classification -----------------------

    def test_pp04_pp11_governed_refusal_classified_and_excluded(self) -> None:
        # PP-04 + PP-11: governed admission is evaluated independently per
        # participant — the disallowed persona is refused with X9.E002 before
        # provider execution while the allowlisted persona executes. After the
        # P3 refusal-classification correction (disposition §4.2/§4.3) the
        # refused participant's terminal status is ``refused`` (not ``failed``),
        # and it never enters the eligible selected population under ANY.
        context = _ws5b_persona_context(
            allowlist=["mock-b"], schema_version=self._GOVERNED_SCHEMA_VERSION
        )
        executor = PersonaExecutor(
            _ws5b_registry({"mock-b": "REV-GOV"})
        )
        plan = _ws5b_plan(
            (
                _ws5b_persona_stage("stage_Ana", "mock-a", "Ana"),
                _ws5b_persona_stage("stage_Rev", "mock-b", "Rev"),
                _ws5b_join("stage_J", parallel_strategy="any"),
            )
        )

        result, _ = _ws5b_run(plan, _ws5b_stage_executor(executor), context=context)

        self.assertEqual(result.status, "terminated", _ws5b_codes(result))
        flush = _ws5b_end_event(result, "stage_J")["metadata"]["join_flush"]
        statuses = {
            record["key"]: record["terminal_status"] for record in flush["participants"]
        }
        self.assertEqual(
            statuses, {"stage:stage_Ana": "refused", "stage:stage_Rev": "succeeded"}
        )
        ana_record = next(
            record
            for record in flush["participants"]
            if record["key"] == "stage:stage_Ana"
        )
        self.assertIn(
            "runtime.stage.persona_execution_failed", ana_record["attribution_codes"]
        )
        refusals = [
            error
            for error in result.canonical_errors
            if isinstance(error.get("metadata"), Mapping)
            and error["metadata"].get("admission_code") == "X9.E002"
        ]
        self.assertTrue(refusals)
        self.assertTrue(refusals[0]["metadata"]["refused_before_provider_execution"])
        # The actual resolved provider identity is attributable on the
        # refusal (disposition §4.2 investigation point 2).
        self.assertEqual(refusals[0]["metadata"].get("provider"), "mock-a")
        record = result.accumulated_outputs[WS3B_JOIN_RESULTS_KEY]["J"]
        self.assertEqual(record["winner_pid"], "Rev")
        self.assertEqual(record["eligible_participants"], ["Rev"])
        self.assertEqual(
            record["selected"]["Rev"]["stage:stage_Rev"]["output"], "REV-GOV"
        )
        self.assertNotIn("Ana", record["selected"])
        self.assertEqual(flush["merge_order"], ["stage:stage_Rev"])

    def test_pp10_participant_failure_attributable(self) -> None:
        # PP-10: a provider failure is attributable to its participant — the
        # failure is terminal, its error code rides in the participant's
        # attribution evidence, and it never becomes a selected result value.
        stub = _WS5BStubPersonaExecutor(
            outputs={"Rev": "REV-FAIL"},
            delays={"Rev": 0.02},
            failures={
                "Ana": PersonaProviderError(
                    "mock-a", "mock-model", "simulated provider failure"
                )
            },
            provider_ids={"Ana": "mock-a", "Rev": "mock-b"},
        )
        plan = _ws5b_plan(
            (
                _ws5b_persona_stage("stage_Ana", "mock-a", "Ana"),
                _ws5b_persona_stage("stage_Rev", "mock-b", "Rev"),
                _ws5b_join("stage_J", parallel_strategy="any"),
            )
        )

        result, _ = _ws5b_run(plan, _ws5b_stage_executor(stub))

        self.assertEqual(result.status, "terminated", _ws5b_codes(result))
        flush = _ws5b_end_event(result, "stage_J")["metadata"]["join_flush"]
        ana_record = next(
            record
            for record in flush["participants"]
            if record["key"] == "stage:stage_Ana"
        )
        self.assertEqual(ana_record["terminal_status"], "failed")
        self.assertIn(
            "runtime.stage.persona_execution_failed", ana_record["attribution_codes"]
        )
        record = result.accumulated_outputs[WS3B_JOIN_RESULTS_KEY]["J"]
        self.assertEqual(record["winner_pid"], "Rev")
        self.assertNotIn("Ana", record["selected"])

    # -- timeout, cancellation and late results --------------------------------

    def test_pp12_timeout_continue_fails_join_loudly(self) -> None:
        # PP-12 (continue): a participant exceeding its per-participant
        # deadline is marked ``timeout``; under ALL the join fails loudly and
        # the timed-out participant never enters a selected population.
        stub = _WS5BStubPersonaExecutor(
            outputs={"Ana": "ANA-FAST", "Rev": "REV-SLOW"},
            delays={"Rev": 0.15},
            provider_ids={"Ana": "mock-a", "Rev": "mock-b"},
        )
        plan = _ws5b_plan(
            (
                _ws5b_persona_stage("stage_Ana", "mock-a", "Ana"),
                _ws5b_persona_stage("stage_Rev", "mock-b", "Rev"),
                _ws5b_join("stage_J", timeout_mode="continue", timeout_ms=50),
            )
        )

        result, _ = _ws5b_run(plan, _ws5b_stage_executor(stub))

        self.assertEqual(result.status, "error")
        self.assertIn("runtime.join.participant_timeout", _ws5b_codes(result))
        flush = _ws5b_end_event(result, "stage_J")["metadata"]["join_flush"]
        statuses = {
            record["key"]: record["terminal_status"] for record in flush["participants"]
        }
        self.assertEqual(
            statuses, {"stage:stage_Ana": "succeeded", "stage:stage_Rev": "timeout"}
        )
        record = result.accumulated_outputs.get(WS3B_JOIN_RESULTS_KEY, {}).get("J")
        self.assertIsNotNone(record)
        self.assertNotIn("Rev", record["selected"])

    def test_pp12_timeout_partial_completes_with_warning_and_excludes_straggler(
        self,
    ) -> None:
        # PP-12 (partial): an unfinished participant at the scope deadline is
        # excluded, the join completes on the successful subset with the
        # accepted warning-severity ``timeout_partial`` marker, and the
        # straggler stays evidence-only (never a selected value).
        stub = _WS5BStubPersonaExecutor(
            outputs={"Ana": "ANA-PART", "Rev": "REV-PART"},
            delays={"Rev": 0.3},
            provider_ids={"Ana": "mock-a", "Rev": "mock-b"},
        )
        plan = _ws5b_plan(
            (
                _ws5b_persona_stage("stage_Ana", "mock-a", "Ana"),
                _ws5b_persona_stage("stage_Rev", "mock-b", "Rev"),
                _ws5b_join(
                    "stage_J", timeout_mode="partial", timeout_ms=100
                ),
            )
        )

        result, _ = _ws5b_run(plan, _ws5b_stage_executor(stub))

        self.assertEqual(result.status, "terminated", _ws5b_codes(result))
        self.assertIn("runtime.join.timeout_partial", _ws5b_codes(result))
        flush = _ws5b_end_event(result, "stage_J")["metadata"]["join_flush"]
        self.assertEqual(
            {"timeout_partial": True}, flush["decision"]["metadata"]
        )
        rev_record = next(
            record
            for record in flush["participants"]
            if record["key"] == "stage:stage_Rev"
        )
        self.assertEqual(rev_record["terminal_status"], "abandoned")
        record = result.accumulated_outputs[WS3B_JOIN_RESULTS_KEY]["J"]
        self.assertEqual(record["eligible_participants"], ["Ana"])
        self.assertEqual(
            record["selected"]["Ana"]["stage:stage_Ana"]["output"], "ANA-PART"
        )
        self.assertNotIn("Rev", record["selected"])

    def test_pp13_first_cancelled_straggler_output_never_published(self) -> None:
        # PP-13 (FIRST cancellation): the post-join straggler is cancelled
        # (abandoned); its cancelled key is attributable and its output never
        # reaches the parent accumulation or a selected population.
        stub = _WS5BStubPersonaExecutor(
            outputs={"Ana": "ANA-CANCEL", "Rev": "REV-CANCEL"},
            delays={"Rev": 0.05},
            provider_ids={"Ana": "mock-a", "Rev": "mock-b"},
        )
        plan = _ws5b_plan(
            (
                _ws5b_persona_stage("stage_Ana", "mock-a", "Ana"),
                _ws5b_persona_stage("stage_Rev", "mock-b", "Rev"),
                _ws5b_join("stage_J", parallel_strategy="first"),
            )
        )

        result, state = _ws5b_run(plan, _ws5b_stage_executor(stub))

        self.assertEqual(result.status, "terminated", _ws5b_codes(result))
        flush = _ws5b_end_event(result, "stage_J")["metadata"]["join_flush"]
        self.assertIn("stage:stage_Rev", flush["cancelled_keys"])
        self.assertNotIn("stage:stage_Rev", state.accumulated_outputs)
        record = result.accumulated_outputs[WS3B_JOIN_RESULTS_KEY]["J"]
        self.assertEqual(record["winner_pid"], "Ana")
        self.assertNotIn("Rev", record["selected"])

    def test_pp14_late_result_excluded_from_selected(self) -> None:
        # PP-14 (late): a participant that SUCCEEDS after the join decision
        # remains excluded — success after the decision boundary never leaks
        # into the selected result population (ANY).
        stub = _WS5BStubPersonaExecutor(
            outputs={"Ana": "ANA-EARLY", "Rev": "REV-LATE"},
            delays={"Rev": 0.05},
            provider_ids={"Ana": "mock-a", "Rev": "mock-b"},
        )
        plan = _ws5b_plan(
            (
                _ws5b_persona_stage("stage_Ana", "mock-a", "Ana"),
                _ws5b_persona_stage("stage_Rev", "mock-b", "Rev"),
                _ws5b_join("stage_J", parallel_strategy="any"),
            )
        )

        result, _ = _ws5b_run(plan, _ws5b_stage_executor(stub))

        self.assertEqual(result.status, "terminated", _ws5b_codes(result))
        flush = _ws5b_end_event(result, "stage_J")["metadata"]["join_flush"]
        rev_record = next(
            record
            for record in flush["participants"]
            if record["key"] == "stage:stage_Rev"
        )
        self.assertEqual(rev_record["terminal_status"], "abandoned")
        self.assertTrue(rev_record["post_join"])
        record = result.accumulated_outputs[WS3B_JOIN_RESULTS_KEY]["J"]
        self.assertEqual(record["winner_pid"], "Ana")
        self.assertNotIn("Rev", record["selected"])

    # -- join evidence ---------------------------------------------------------

    def test_pp15_join_evidence_preserves_selection_attribution(self) -> None:
        # PP-15: the flush evidence carries merge order, the join decision,
        # per-participant completion order and post-join attribution, so the
        # selection is reconstructible from the evidence alone.
        executor = PersonaExecutor(
            _ws5b_registry({"mock-a": "ANA-EV", "mock-b": "REV-EV"})
        )
        plan = _ws5b_plan(
            (
                _ws5b_persona_stage("stage_Ana", "mock-a", "Ana"),
                _ws5b_persona_stage("stage_Rev", "mock-b", "Rev"),
                _ws5b_join("stage_J"),
            )
        )

        result, _ = _ws5b_run(plan, _ws5b_stage_executor(executor))

        self.assertEqual(result.status, "terminated", _ws5b_codes(result))
        flush = _ws5b_end_event(result, "stage_J")["metadata"]["join_flush"]
        self.assertEqual(
            flush["merge_order"], ["stage:stage_Ana", "stage:stage_Rev"]
        )
        self.assertEqual(flush["decision"]["kind"], "complete")
        self.assertEqual(flush["decision"]["stage_status"], "success")
        completion = {
            record["key"]: record["completion_order"] for record in flush["participants"]
        }
        self.assertEqual(
            sorted(completion.values()), [1, 2]
        )
        for record in flush["participants"]:
            self.assertFalse(record["post_join"])
            self.assertFalse(record["drain_expired"])
            self.assertEqual(record["attribution_codes"], [])
        record = result.accumulated_outputs[WS3B_JOIN_RESULTS_KEY]["J"]
        self.assertEqual(record["eligible_participants"], ["Ana", "Rev"])

    # -- unsupported configurations -------------------------------------------

    def test_pp19_persona_row_without_carriage_fails_loud(self) -> None:
        # PP-19(a): a Level-S persona row whose invocation arguments carry no
        # authored persona carriage fails loudly at dispatch — never silently
        # executed or silently dropped.
        stub = _WS5BStubPersonaExecutor(outputs={"Ana": "ANA-NC"})
        uncarried_payload: dict[str, Any] = {
            "execution_parallel": True,
            "invocations": [{"kind": "persona", "arguments": {}}],
            "model_provider_id": "mock-a",
        }
        plan = _ws5b_plan(
            (
                ExecutableStage(
                    stage_id="stage_Ana", stage_kind="persona", payload=uncarried_payload
                ),
                _ws5b_join("stage_J"),
            )
        )

        result, _ = _ws5b_run(plan, _ws5b_stage_executor(stub))

        self.assertEqual(result.status, "error")
        self.assertIn("runtime.stage.authored_persona_missing", _ws5b_codes(result))
        self.assertEqual(stub.calls, [])

    def test_pp19_aggregate_named_without_wait_for_refused_before_execution(
        self,
    ) -> None:
        # PP-19(b): an aggregate join declaring NAMED with no authored
        # required-participant set is refused before ANY participant executes
        # (C-7a loud posture).
        stub = _WS5BStubPersonaExecutor(outputs={"Ana": "ANA-NAMED"})
        plan = _ws5b_plan(
            (
                _ws5b_persona_stage("stage_Ana", "mock-a", "Ana"),
                _ws5b_join("stage_J", parallel_strategy="named"),
            )
        )

        result, _ = _ws5b_run(plan, _ws5b_stage_executor(stub))

        self.assertEqual(result.status, "error")
        self.assertIn(
            "runtime.join.aggregate_named_strategy_unsupported", _ws5b_codes(result)
        )
        self.assertEqual(stub.calls, [])

    # -- PP-16 Outcome B: field-level participant-result references ------------

    def test_pp16f02_field_level_output_reference_resolves(self) -> None:
        # PP16-F02 (Outcome B, disposition §7): the natural dotted form
        # addresses a supported field of the participant payload directly —
        # no internal runtime identity dialect (``stage:<sid>``) is required
        # (PP16-F06), and resolution reuses the SAME existing WS3-B resolver
        # via the single-entry-wrapper projection (PP16-F07).
        executor = PersonaExecutor(
            _ws5b_registry({"mock-a": "FROM-CONFIG", "mock-b": "FROM-BINDING"})
        )
        invoker = RecordingToolInvoker()
        dex = DefaultStageExecutor(
            tool_invoker=invoker,
            memory_adapter=RecordingMemoryAdapter(),
            predicate_evaluator=RecordingPredicateEvaluator(),
            persona_executor=executor,
        )
        plan = _ws5b_plan(
            (
                _ws5b_persona_stage("stage_Ana", "mock-a", "Ana"),
                _ws5b_persona_stage("stage_Rev", "mock-b", "Rev"),
                _ws5b_join("stage_J"),
                ExecutableStage(
                    stage_id="stage_Down",
                    stage_kind="prompt",
                    payload={
                        "model_provider_id": "mock-a",
                        "model_id": "down-model",
                        "prompt_template": "${joins.J.participants.Ana.output}",
                    },
                ),
            )
        )

        result, _ = _ws5b_run(plan, dex)

        self.assertEqual(result.status, "terminated", _ws5b_codes(result))
        self.assertEqual(_ws5b_codes(result), [])
        down_request = invoker.requests[-1]
        self.assertEqual(down_request.stage_id, "stage_Down")
        self.assertEqual(down_request.arguments["prompt"], "FROM-CONFIG")

    def test_pp16f05_missing_field_fails_loud(self) -> None:
        # PP16-F05: a field outside the participant payload fails explicitly
        # and attributably before any dependent provider dispatch.
        executor = PersonaExecutor(
            _ws5b_registry({"mock-a": "FROM-CONFIG", "mock-b": "FROM-BINDING"})
        )
        invoker = RecordingToolInvoker()
        dex = DefaultStageExecutor(
            tool_invoker=invoker,
            memory_adapter=RecordingMemoryAdapter(),
            predicate_evaluator=RecordingPredicateEvaluator(),
            persona_executor=executor,
        )
        plan = _ws5b_plan(
            (
                _ws5b_persona_stage("stage_Ana", "mock-a", "Ana"),
                _ws5b_persona_stage("stage_Rev", "mock-b", "Rev"),
                _ws5b_join("stage_J"),
                ExecutableStage(
                    stage_id="stage_Down",
                    stage_kind="prompt",
                    payload={
                        "model_provider_id": "mock-a",
                        "model_id": "down-model",
                        "prompt_template": "${joins.J.participants.Ana.absent_field}",
                    },
                ),
            )
        )

        result, _ = _ws5b_run(plan, dex)

        self.assertIn("binding.reference.unresolved_path", _ws5b_codes(result))
        self.assertFalse(
            [request for request in invoker.requests if request.stage_id == "stage_Down"]
        )


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
