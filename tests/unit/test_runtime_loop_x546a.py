from __future__ import annotations

import unittest
from dataclasses import dataclass
from typing import Any

from chorais.runtime.executable_plan import ExecutableTransition, PredicateIR
from chorais.runtime.memory_adapter import DefaultMemoryAdapter, InMemoryBackend
from chorais.runtime.predicate_evaluator import DefaultPredicateEvaluator
from chorais.runtime.runtime_classes import (
    build_runtime_steps_from_plan,
    CapabilityProfile,
    ExecutablePlan,
    ExecutableStage,
    NextStep,
    PersonaRuntimeContext,
    RuntimeClock,
    RuntimeGovernanceMetadata,
    RuntimeState,
    StageResult,
    ToolInvocationResult,
    to_canonical_json,
)
from chorais.runtime.runtime_loop import DefaultRuntimeLoop
from chorais.runtime.stage_executor import DefaultStageExecutor
from chorais.runtime.transition_router import DefaultTransitionRouter


class RecordingStageExecutor:
    def __init__(self, results_by_stage: dict[str, list[StageResult]] | None = None) -> None:
        self.results_by_stage = {key: list(value) for key, value in (results_by_stage or {}).items()}
        self.calls: list[str] = []

    def execute(self, context, plan, state, stage_id):
        self.calls.append(stage_id)
        state.stage_counter += 1
        queue = self.results_by_stage.get(stage_id)
        if queue:
            return queue.pop(0)
        return StageResult(status="success", outputs={"stage": stage_id}, events=[])


class RecordingToolInvoker:
    def __init__(self) -> None:
        self.calls = []

    def invoke(self, request, *, context=None, state=None):
        self.calls.append((request.tool_id, request.provider_id, dict(request.arguments)))
        return ToolInvocationResult(tool_id=request.tool_id, status="success", payload={"ok": True})


class RecordingPredicateEvaluator:
    def __init__(self, by_expression: dict[str, bool] | None = None) -> None:
        self.by_expression = by_expression or {}

    def evaluate(self, predicate_ir, *, context, state, stage_id):
        expression = str(predicate_ir.expression or "")
        return {"value": bool(self.by_expression.get(expression, False))}


@dataclass(frozen=True, slots=True)
class DecisionTransition:
    transition_id: str
    from_stage_id: str
    to_stage_id: str
    predicate_ir: PredicateIR
    decision_value: str


class TestRuntimeLoopX546A(unittest.TestCase):
    def _context(self, governance_metadata: dict | None = None) -> PersonaRuntimeContext:
        return PersonaRuntimeContext(
            persona_id="Persona@Test",
            correlation_id="corr-1",
            governance_profile_id="gov-default",
            capability_profile=CapabilityProfile(tools=("tool-a",), providers=("openai",), memory_scopes=("session",)),
            provider_registry_ref="providers:v1",
            randomness_seed="seed-1",
            runtime_clock=RuntimeClock(logical_time=0),
            trace_id="trace-1",
            governance_metadata=governance_metadata or {"max_stages_executed": 10},
        )

    def _plan(self, stages: tuple[ExecutableStage, ...], transition_graph: dict[str, tuple[Any, ...]]) -> ExecutablePlan:
        return ExecutablePlan(
            entry_stage_id=stages[0].stage_id,
            stages_by_id={stage.stage_id: stage for stage in stages},
            transition_graph=transition_graph,
            stage_policies={},
            tool_policies={},
        )

    def _runtime_steps(self, plan: ExecutablePlan) -> tuple:
        return build_runtime_steps_from_plan(
            plan=plan,
            governance=RuntimeGovernanceMetadata(
                governanceId="gov-default",
                governance_schema_version="chorais-governance:1.0.0",
                namespace="tests.runtime",
                policySet="gov-default",
            ),
            persona_id="Persona@Test",
            cluster_id="Cluster@Test",
        )

    def test_protocol_linear_plan_terminates(self) -> None:
        stages = (
            ExecutableStage(stage_id="s1", stage_kind="prompt", payload={}),
            ExecutableStage(stage_id="s2", stage_kind="prompt", payload={}),
        )
        transition_graph = {
            "s1": (
                ExecutableTransition(
                    transition_id="s1:s2:0",
                    from_stage_id="s1",
                    to_stage_id="s2",
                    predicate_ir=PredicateIR(kind="always"),
                    priority=0,
                ),
            ),
            "s2": (),
        }
        loop = DefaultRuntimeLoop(
            stage_executor=RecordingStageExecutor(),
            transition_router=DefaultTransitionRouter(predicate_evaluator=RecordingPredicateEvaluator()),
        )

        plan = self._plan(stages, transition_graph)
        result = loop.run(
            context=self._context(),
            plan=plan,
            state=RuntimeState(current_stage_id="s1"),
            runtime_steps=self._runtime_steps(plan),
        )

        self.assertEqual(result.status, "terminated")
        self.assertEqual(result.final_stage_id, "s2")
        self.assertEqual(result.termination_reason, "no_outgoing_transitions")

    def test_state_transition_snapshot_carries_predicate_and_priority(self) -> None:
        # WU-6 A5/D2/D5: the executed state advance folds the canonical
        # digest chain over lossless transition records — predicate kind,
        # expression and priority are preserved in the chain records.
        stages = (
            ExecutableStage(stage_id="s1", stage_kind="prompt", payload={}),
            ExecutableStage(stage_id="s2", stage_kind="prompt", payload={}),
            ExecutableStage(stage_id="s3", stage_kind="prompt", payload={}),
        )
        transition_graph = {
            "s1": (
                ExecutableTransition(
                    transition_id="s1:s2:1",
                    from_stage_id="s1",
                    to_stage_id="s2",
                    predicate_ir=PredicateIR(kind="conditional", expression="p_true"),
                    priority=1,
                ),
            ),
            "s2": (
                ExecutableTransition(
                    transition_id="s2:s3:0",
                    from_stage_id="s2",
                    to_stage_id="s3",
                    predicate_ir=PredicateIR(kind="always"),
                    priority=0,
                ),
            ),
            "s3": (),
        }
        loop = DefaultRuntimeLoop(
            stage_executor=RecordingStageExecutor(),
            transition_router=DefaultTransitionRouter(
                predicate_evaluator=RecordingPredicateEvaluator({"p_true": True})
            ),
        )
        plan = self._plan(stages, transition_graph)
        run_kwargs = {
            "context": self._context(),
            "plan": plan,
            "state": RuntimeState(current_stage_id="s1"),
            "runtime_steps": self._runtime_steps(plan),
        }

        result = loop.run(**run_kwargs)

        self.assertEqual(result.status, "terminated")
        snapshot = result.state_transition_snapshot
        self.assertIsNotNone(snapshot)
        self.assertEqual(len(snapshot.records), 2)
        self.assertEqual(snapshot.records[0].predicate_kind, "conditional")
        self.assertEqual(snapshot.records[0].predicate_expression, "p_true")
        self.assertEqual(snapshot.records[0].priority, 1)
        self.assertEqual(snapshot.records[1].predicate_kind, "always")
        self.assertEqual(snapshot.records[1].priority, 0)
        self.assertEqual(snapshot.state["current_stage_id"], "s3")
        self.assertEqual(snapshot.state["stage_counter"], 2)
        self.assertEqual(len(snapshot.transition_digests), 2)
        for digest in snapshot.transition_digests:
            self.assertRegex(digest, r"^[0-9a-f]{64}$")

        # The chain is deterministic across runs and independent of mutable
        # accumulation (the fold binds the loop-entry state snapshot).
        second = DefaultRuntimeLoop(
            stage_executor=RecordingStageExecutor(),
            transition_router=DefaultTransitionRouter(
                predicate_evaluator=RecordingPredicateEvaluator({"p_true": True})
            ),
        ).run(**run_kwargs)
        self.assertEqual(
            second.state_transition_snapshot.transition_digests,
            snapshot.transition_digests,
        )

    def test_predicate_branching_routes_deterministically(self) -> None:
        stages = (
            ExecutableStage(stage_id="s1", stage_kind="prompt", payload={}),
            ExecutableStage(stage_id="s2", stage_kind="prompt", payload={}),
            ExecutableStage(stage_id="s3", stage_kind="prompt", payload={}),
        )
        transition_graph = {
            "s1": (
                ExecutableTransition(
                    transition_id="s1:s3:1",
                    from_stage_id="s1",
                    to_stage_id="s3",
                    predicate_ir=PredicateIR(kind="conditional", expression="p_true"),
                    priority=1,
                ),
                ExecutableTransition(
                    transition_id="s1:s2:0",
                    from_stage_id="s1",
                    to_stage_id="s2",
                    predicate_ir=PredicateIR(kind="conditional", expression="p_false"),
                    priority=0,
                ),
            ),
            "s2": (),
            "s3": (),
        }
        loop = DefaultRuntimeLoop(
            stage_executor=RecordingStageExecutor(),
            transition_router=DefaultTransitionRouter(predicate_evaluator=RecordingPredicateEvaluator({"p_true": True, "p_false": False})),
        )

        plan = self._plan(stages, transition_graph)
        result = loop.run(
            context=self._context(),
            plan=plan,
            state=RuntimeState(current_stage_id="s1"),
            runtime_steps=self._runtime_steps(plan),
        )

        self.assertEqual(result.final_stage_id, "s3")
        self.assertEqual(result.status, "terminated")

    def test_decision_stage_branching(self) -> None:
        stages = (
            ExecutableStage(stage_id="d1", stage_kind="decision", payload={"output_key": "route"}),
            ExecutableStage(stage_id="accept", stage_kind="prompt", payload={}),
            ExecutableStage(stage_id="reject", stage_kind="prompt", payload={}),
        )
        transition_graph = {
            "d1": (
                DecisionTransition(
                    transition_id="d1:accept:0",
                    from_stage_id="d1",
                    to_stage_id="accept",
                    predicate_ir=PredicateIR(kind="conditional", expression="accept"),
                    decision_value="accept",
                ),
                DecisionTransition(
                    transition_id="d1:reject:1",
                    from_stage_id="d1",
                    to_stage_id="reject",
                    predicate_ir=PredicateIR(kind="conditional", expression="reject"),
                    decision_value="reject",
                ),
            ),
            "accept": (),
            "reject": (),
        }
        stage_executor = RecordingStageExecutor(
            {
                "d1": [StageResult(status="success", outputs={"route": "reject"})],
                "reject": [StageResult(status="success", outputs={"done": True})],
            }
        )
        loop = DefaultRuntimeLoop(
            stage_executor=stage_executor,
            transition_router=DefaultTransitionRouter(predicate_evaluator=RecordingPredicateEvaluator()),
        )

        plan = self._plan(stages, transition_graph)
        result = loop.run(
            context=self._context(),
            plan=plan,
            state=RuntimeState(current_stage_id="d1"),
            runtime_steps=self._runtime_steps(plan),
        )

        self.assertEqual(result.final_stage_id, "reject")
        self.assertEqual(stage_executor.calls, ["d1", "reject"])

    def test_error_transition_and_unhandled_error_paths(self) -> None:
        stages = (
            ExecutableStage(stage_id="s1", stage_kind="tool", payload={}),
            ExecutableStage(stage_id="error-stage", stage_kind="error", payload={}),
        )
        transition_graph = {
            "s1": (
                ExecutableTransition(
                    transition_id="s1:error-stage:0",
                    from_stage_id="s1",
                    to_stage_id="error-stage",
                    predicate_ir=PredicateIR(kind="error"),
                    priority=0,
                ),
            ),
            "error-stage": (),
        }
        with_error_transition = DefaultRuntimeLoop(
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
            transition_router=DefaultTransitionRouter(predicate_evaluator=RecordingPredicateEvaluator()),
        )
        handled_plan = self._plan(stages, transition_graph)
        handled = with_error_transition.run(
            context=self._context(),
            plan=handled_plan,
            state=RuntimeState(current_stage_id="s1"),
            runtime_steps=self._runtime_steps(handled_plan),
        )

        self.assertEqual(handled.status, "terminated")
        self.assertEqual(handled.final_stage_id, "error-stage")

        unhandled_plan = self._plan((ExecutableStage(stage_id="s1", stage_kind="tool", payload={}),), {"s1": ()})
        unhandled = DefaultRuntimeLoop(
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
            transition_router=DefaultTransitionRouter(predicate_evaluator=RecordingPredicateEvaluator()),
        ).run(
            context=self._context(),
            plan=unhandled_plan,
            state=RuntimeState(current_stage_id="s1"),
            runtime_steps=self._runtime_steps(unhandled_plan),
        )

        self.assertEqual(unhandled.status, "error")
        self.assertEqual(unhandled.termination_reason, "unhandled_error")

    def test_max_stage_limit_and_recursion_error_termination(self) -> None:
        stages = (ExecutableStage(stage_id="s1", stage_kind="prompt", payload={}),)
        transition_graph = {
            "s1": (
                ExecutableTransition(
                    transition_id="s1:s1:0",
                    from_stage_id="s1",
                    to_stage_id="s1",
                    predicate_ir=PredicateIR(kind="always"),
                    priority=0,
                ),
            )
        }
        limited_plan = self._plan(stages, transition_graph)
        limited = DefaultRuntimeLoop(
            stage_executor=RecordingStageExecutor({"s1": [StageResult(status="success"), StageResult(status="success")]}),
            transition_router=DefaultTransitionRouter(predicate_evaluator=RecordingPredicateEvaluator()),
        ).run(
            context=self._context({"max_stages_executed": 1}),
            plan=limited_plan,
            state=RuntimeState(current_stage_id="s1"),
            runtime_steps=self._runtime_steps(limited_plan),
        )

        self.assertEqual(limited.status, "error")
        self.assertEqual(limited.termination_reason, "max_stage_limit_exceeded")

        recursion_plan = self._plan((ExecutableStage(stage_id="s1", stage_kind="composite", payload={}),), {"s1": ()})
        recursion_error = DefaultRuntimeLoop(
            stage_executor=RecordingStageExecutor(
                {
                    "s1": [
                        StageResult(
                            status="error",
                            errors=[
                                {
                                    "severity": "error",
                                    "code": "runtime.stage.recursion_limit_exceeded",
                                    "message": "depth exceeded",
                                    "origin": "stage_executor",
                                    "metadata": {},
                                }
                            ],
                        )
                    ]
                }
            ),
            transition_router=DefaultTransitionRouter(predicate_evaluator=RecordingPredicateEvaluator()),
        ).run(
            context=self._context(),
            plan=recursion_plan,
            state=RuntimeState(current_stage_id="s1"),
            runtime_steps=self._runtime_steps(recursion_plan),
        )

        self.assertEqual(recursion_error.status, "error")
        self.assertIn("runtime.stage.recursion_limit_exceeded", [error["code"] for error in recursion_error.canonical_errors])

    def test_trace_ordering_and_result_determinism(self) -> None:
        stages = (
            ExecutableStage(stage_id="s1", stage_kind="prompt", payload={}),
            ExecutableStage(stage_id="s2", stage_kind="prompt", payload={}),
        )
        transition_graph = {
            "s1": (
                ExecutableTransition(
                    transition_id="s1:s2:0",
                    from_stage_id="s1",
                    to_stage_id="s2",
                    predicate_ir=PredicateIR(kind="always"),
                    priority=0,
                ),
            ),
            "s2": (),
        }

        loop_a = DefaultRuntimeLoop(
            stage_executor=RecordingStageExecutor(),
            transition_router=DefaultTransitionRouter(predicate_evaluator=RecordingPredicateEvaluator()),
        )
        loop_b = DefaultRuntimeLoop(
            stage_executor=RecordingStageExecutor(),
            transition_router=DefaultTransitionRouter(predicate_evaluator=RecordingPredicateEvaluator()),
        )

        plan = self._plan(stages, transition_graph)
        first = loop_a.run(
            context=self._context(),
            plan=plan,
            state=RuntimeState(current_stage_id="s1"),
            runtime_steps=self._runtime_steps(plan),
        )
        second = loop_b.run(
            context=self._context(),
            plan=plan,
            state=RuntimeState(current_stage_id="s1"),
            runtime_steps=self._runtime_steps(plan),
        )

        logical_times = [event["logical_time"] for event in first.trace]
        self.assertEqual(logical_times, sorted(logical_times))
        self.assertEqual(first.trace[0]["event_kind"], "runtime_loop_start")
        self.assertEqual(first.trace[-1]["event_kind"], "runtime_loop_terminated")
        self.assertEqual(to_canonical_json(first), to_canonical_json(second))

    def test_integration_with_default_stage_executor_and_router(self) -> None:
        invoker = RecordingToolInvoker()
        memory_adapter = DefaultMemoryAdapter(backend=InMemoryBackend())
        executor = DefaultStageExecutor(
            tool_invoker=invoker,
            memory_adapter=memory_adapter,
            predicate_evaluator=DefaultPredicateEvaluator(memory_adapter),
        )
        router = DefaultTransitionRouter(predicate_evaluator=DefaultPredicateEvaluator(memory_adapter))
        loop = DefaultRuntimeLoop(stage_executor=executor, transition_router=router)

        stage = ExecutableStage(
            stage_id="tool-1",
            stage_kind="tool",
            payload={
                "tool_ids": ["tool-a"],
                "provider_id": "openai",
                "input_bindings": {"value": {"source": "literal", "value": "x"}},
            },
        )
        plan = self._plan((stage,), {"tool-1": ()})

        result = loop.run(
            context=self._context(),
            plan=plan,
            state=RuntimeState(current_stage_id="tool-1"),
            runtime_steps=self._runtime_steps(plan),
        )

        self.assertEqual(result.status, "terminated")
        self.assertEqual(result.termination_reason, "no_outgoing_transitions")
        self.assertEqual(len(invoker.calls), 1)


if __name__ == "__main__":
    unittest.main()
