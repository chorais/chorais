from __future__ import annotations

import unittest

from chorais.runtime.executable_plan import ExecutableTransition, PredicateIR
from chorais.runtime.runtime_classes import (
    build_runtime_steps_from_plan,
    CapabilityProfile,
    ExecutablePlan,
    ExecutableStage,
    PersonaRuntimeContext,
    RuntimeClock,
    RuntimeGovernanceMetadata,
    RuntimeState,
    StageResult,
    to_canonical_json,
)
from chorais.runtime.runtime_loop import DefaultRuntimeLoop
from chorais.runtime.runtime_loop_observability import (
    RuntimeLoopObserverProtocol,
    RuntimeObservabilityReport,
)
from chorais.runtime.transition_router import DefaultTransitionRouter


class RecordingPredicateEvaluator:
    def __init__(self, by_expression: dict[str, bool] | None = None) -> None:
        self.by_expression = by_expression or {}

    def evaluate(self, predicate_ir, *, context, state, stage_id):
        expression = str(predicate_ir.expression or "")
        return {"value": bool(self.by_expression.get(expression, False))}


class RecordingStageExecutor:
    def __init__(self, results_by_stage: dict[str, list[StageResult]] | None = None) -> None:
        self.results_by_stage = {key: list(value) for key, value in (results_by_stage or {}).items()}

    def execute(self, context, plan, state, stage_id):
        state.stage_counter += 1
        queue = self.results_by_stage.get(stage_id)
        if queue:
            return queue.pop(0)
        return StageResult(status="success", outputs={"stage": stage_id})


class HookProbeObserver(RuntimeLoopObserverProtocol):
    def __init__(self) -> None:
        self.loop_start = 0
        self.stage_start = 0
        self.stage_end = 0
        self.routing = 0
        self.loop_end = 0
        self.termination_reason = None

    def on_loop_start(self, context, plan, state):
        self.loop_start += 1

    def on_stage_start(self, stage_id, state):
        self.stage_start += 1

    def on_stage_end(self, stage_id, stage_result, state):
        self.stage_end += 1

    def on_routing_decision(self, stage_id, next_step, state):
        self.routing += 1

    def on_loop_termination(self, termination_reason, state):
        self.loop_end += 1
        self.termination_reason = termination_reason

    def build_report(self, state):
        return RuntimeObservabilityReport(
            total_stages_executed=self.stage_end,
            total_tool_invocations=0,
            total_memory_operations=0,
            policy_violations=0,
            routing_decisions=self.routing,
            termination_reason=self.termination_reason,
            logical_time_end=state.logical_time,
            diagnostics={"probe": True},
        )


class TestRuntimeLoopObservabilityX546B(unittest.TestCase):
    def _context(self, metadata: dict | None = None) -> PersonaRuntimeContext:
        return PersonaRuntimeContext(
            persona_id="Persona@Test",
            correlation_id="corr-1",
            governance_profile_id="gov-default",
            capability_profile=CapabilityProfile(),
            provider_registry_ref="providers:v1",
            randomness_seed="seed-1",
            runtime_clock=RuntimeClock(logical_time=0),
            trace_id="trace-1",
            governance_metadata=metadata or {"max_stages_executed": 10},
        )

    def _plan(self, *stages: ExecutableStage, transition_graph: dict[str, tuple] | None = None) -> ExecutablePlan:
        graph = transition_graph or {stage.stage_id: () for stage in stages}
        return ExecutablePlan(
            entry_stage_id=stages[0].stage_id,
            stages_by_id={stage.stage_id: stage for stage in stages},
            transition_graph=graph,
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

    def test_observer_hooks_are_called(self) -> None:
        probe = HookProbeObserver()
        s1 = ExecutableStage(stage_id="s1", stage_kind="prompt", payload={})
        s2 = ExecutableStage(stage_id="s2", stage_kind="prompt", payload={})
        transition = ExecutableTransition(
            transition_id="s1:s2:0",
            from_stage_id="s1",
            to_stage_id="s2",
            predicate_ir=PredicateIR(kind="always"),
            priority=0,
        )
        loop = DefaultRuntimeLoop(
            stage_executor=RecordingStageExecutor(),
            transition_router=DefaultTransitionRouter(predicate_evaluator=RecordingPredicateEvaluator()),
            observer=probe,
        )

        plan = self._plan(s1, s2, transition_graph={"s1": (transition,), "s2": ()})
        result = loop.run(
            context=self._context(),
            plan=plan,
            state=RuntimeState(current_stage_id="s1"),
            runtime_steps=self._runtime_steps(plan),
        )

        self.assertEqual(result.status, "terminated")
        self.assertEqual(probe.loop_start, 1)
        self.assertEqual(probe.stage_start, 2)
        self.assertEqual(probe.stage_end, 2)
        self.assertEqual(probe.routing, 2)
        self.assertEqual(probe.loop_end, 1)

    def test_report_counters_linear(self) -> None:
        s1 = ExecutableStage(stage_id="s1", stage_kind="prompt", payload={})
        s2 = ExecutableStage(stage_id="s2", stage_kind="prompt", payload={})
        transition = ExecutableTransition(
            transition_id="s1:s2:0",
            from_stage_id="s1",
            to_stage_id="s2",
            predicate_ir=PredicateIR(kind="always"),
            priority=0,
        )
        stage_results = {
            "s1": [
                StageResult(
                    status="success",
                    events=[
                        {
                            "event_id": "s1:1:tool_invocation",
                            "event_kind": "tool_invocation",
                            "source": "tool_invoker",
                            "logical_time": 1,
                            "metadata": {},
                        },
                        {
                            "event_id": "s1:2:memory_operation_end",
                            "event_kind": "memory_operation_end",
                            "source": "stage_executor",
                            "logical_time": 2,
                            "metadata": {},
                        },
                    ],
                )
            ],
            "s2": [StageResult(status="success")],
        }
        loop = DefaultRuntimeLoop(
            stage_executor=RecordingStageExecutor(stage_results),
            transition_router=DefaultTransitionRouter(predicate_evaluator=RecordingPredicateEvaluator()),
        )

        plan = self._plan(s1, s2, transition_graph={"s1": (transition,), "s2": ()})
        result = loop.run(
            context=self._context(),
            plan=plan,
            state=RuntimeState(current_stage_id="s1"),
            runtime_steps=self._runtime_steps(plan),
        )

        report = result.observability_report
        self.assertEqual(report.total_stages_executed, 2)
        self.assertEqual(report.total_tool_invocations, 0)
        self.assertEqual(report.total_memory_operations, 1)
        self.assertEqual(report.routing_decisions, 2)
        self.assertEqual(report.termination_reason, "no_outgoing_transitions")

    def test_branching_and_error_path_metrics(self) -> None:
        s1 = ExecutableStage(stage_id="s1", stage_kind="tool", payload={})
        error_stage = ExecutableStage(stage_id="error-stage", stage_kind="error", payload={})
        transition = ExecutableTransition(
            transition_id="s1:error-stage:0",
            from_stage_id="s1",
            to_stage_id="error-stage",
            predicate_ir=PredicateIR(kind="error"),
            priority=0,
        )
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
                            events=[
                                {
                                    "event_id": "s1:3:policy_violation",
                                    "event_kind": "policy_violation",
                                    "source": "tool_invoker",
                                    "logical_time": 3,
                                    "metadata": {},
                                }
                            ],
                        )
                    ]
                }
            ),
            transition_router=DefaultTransitionRouter(predicate_evaluator=RecordingPredicateEvaluator()),
        )

        plan = self._plan(s1, error_stage, transition_graph={"s1": (transition,), "error-stage": ()})
        result = loop.run(
            context=self._context(),
            plan=plan,
            state=RuntimeState(current_stage_id="s1"),
            runtime_steps=self._runtime_steps(plan),
        )

        report = result.observability_report
        self.assertEqual(result.final_stage_id, "error-stage")
        self.assertEqual(report.policy_violations, 1)
        self.assertEqual(report.routing_decisions, 2)

    def test_termination_reason_propagates(self) -> None:
        s1 = ExecutableStage(stage_id="s1", stage_kind="prompt", payload={})
        loop = DefaultRuntimeLoop(
            stage_executor=RecordingStageExecutor({"s1": [StageResult(status="success"), StageResult(status="success")]}),
            transition_router=DefaultTransitionRouter(predicate_evaluator=RecordingPredicateEvaluator()),
        )
        plan = self._plan(
            s1,
            transition_graph={
                "s1": (
                    ExecutableTransition(
                        transition_id="s1:s1:0",
                        from_stage_id="s1",
                        to_stage_id="s1",
                        predicate_ir=PredicateIR(kind="always"),
                        priority=0,
                    ),
                )
            },
        )
        result = loop.run(
            context=self._context({"max_stages_executed": 1}),
            plan=plan,
            state=RuntimeState(current_stage_id="s1"),
            runtime_steps=self._runtime_steps(plan),
        )

        self.assertEqual(result.termination_reason, "max_stage_limit_exceeded")
        self.assertEqual(result.observability_report.termination_reason, "max_stage_limit_exceeded")

    def test_observability_report_is_deterministic(self) -> None:
        s1 = ExecutableStage(stage_id="s1", stage_kind="prompt", payload={})
        loop_a = DefaultRuntimeLoop(
            stage_executor=RecordingStageExecutor(),
            transition_router=DefaultTransitionRouter(predicate_evaluator=RecordingPredicateEvaluator()),
        )
        loop_b = DefaultRuntimeLoop(
            stage_executor=RecordingStageExecutor(),
            transition_router=DefaultTransitionRouter(predicate_evaluator=RecordingPredicateEvaluator()),
        )

        plan = self._plan(s1)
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

        self.assertEqual(to_canonical_json(first.observability_report), to_canonical_json(second.observability_report))

    def test_observability_trace_events_emitted(self) -> None:
        s1 = ExecutableStage(stage_id="s1", stage_kind="prompt", payload={})
        plan = self._plan(s1)
        result = DefaultRuntimeLoop(
            stage_executor=RecordingStageExecutor(),
            transition_router=DefaultTransitionRouter(predicate_evaluator=RecordingPredicateEvaluator()),
        ).run(
            context=self._context(),
            plan=plan,
            state=RuntimeState(current_stage_id="s1"),
            runtime_steps=self._runtime_steps(plan),
        )

        kinds = [event["event_kind"] for event in result.trace]
        self.assertIn("runtime_loop_observability_start", kinds)
        self.assertIn("stage_observability_start", kinds)
        self.assertIn("stage_observability_end", kinds)
        self.assertIn("routing_observability", kinds)
        self.assertIn("runtime_loop_observability_end", kinds)
        self.assertTrue(all(event["source"] == "runtime_loop" for event in result.trace if "observability" in event["event_kind"]))


if __name__ == "__main__":
    unittest.main()
