from __future__ import annotations

import unittest
from dataclasses import dataclass

from chorais.runtime.executable_plan import ExecutableTransition, PredicateIR
from chorais.runtime.runtime_classes import (
    CapabilityProfile,
    ExecutablePlan,
    ExecutableStage,
    PersonaRuntimeContext,
    RuntimeClock,
    RuntimeState,
    StageResult,
    to_canonical_json,
)
from chorais.runtime.transition_router import DefaultTransitionRouter


class RecordingPredicateEvaluator:
    def __init__(self, values_by_expression: dict[str, bool] | None = None) -> None:
        self.values_by_expression = values_by_expression or {}
        self.calls = []

    def evaluate(self, predicate_ir, *, context, state, stage_id):
        expression = str(predicate_ir.expression or "")
        self.calls.append((stage_id, expression))
        return {"value": bool(self.values_by_expression.get(expression, False))}


@dataclass(frozen=True, slots=True)
class DecisionTransition:
    transition_id: str
    from_stage_id: str
    to_stage_id: str
    predicate_ir: PredicateIR
    decision_value: str


class TestTransitionRouterX543A(unittest.TestCase):
    def _context(self) -> PersonaRuntimeContext:
        return PersonaRuntimeContext(
            persona_id="Persona@Test",
            correlation_id="corr-1",
            governance_profile_id="gov-default",
            capability_profile=CapabilityProfile(),
            provider_registry_ref="providers:v1",
            randomness_seed="seed-1",
            runtime_clock=RuntimeClock(logical_time=0),
            trace_id="trace-1",
        )

    def _state(self, stage_id: str, logical_time: int = 0) -> RuntimeState:
        return RuntimeState(current_stage_id=stage_id, logical_time=logical_time)

    def _plan(
        self,
        *stages: ExecutableStage,
        transition_graph: dict[str, tuple] | None = None,
        entry_stage_id: str | None = None,
    ) -> ExecutablePlan:
        graph = transition_graph or {stage.stage_id: () for stage in stages}
        return ExecutablePlan(
            entry_stage_id=entry_stage_id or stages[0].stage_id,
            stages_by_id={stage.stage_id: stage for stage in stages},
            transition_graph=graph,
            stage_policies={},
            tool_policies={},
        )

    def test_unconditional_routing_selects_next_stage(self) -> None:
        transition = ExecutableTransition(
            transition_id="s1:s2:0",
            from_stage_id="s1",
            to_stage_id="s2",
            predicate_ir=PredicateIR(kind="always"),
            priority=0,
        )
        plan = self._plan(
            ExecutableStage(stage_id="s1", stage_kind="prompt", payload={}),
            ExecutableStage(stage_id="s2", stage_kind="prompt", payload={}),
            transition_graph={"s1": (transition,), "s2": ()},
        )
        router = DefaultTransitionRouter(predicate_evaluator=RecordingPredicateEvaluator())

        result = router.route(
            context=self._context(),
            plan=plan,
            state=self._state("s1"),
            stage_result=StageResult(status="success", outputs={}),
        )

        self.assertEqual(result.kind, "next_stage")
        self.assertEqual(result.next_stage_id, "s2")
        self.assertEqual(result.routing_metadata["route_kind"], "unconditional")
        self.assertEqual(result.routing_metadata["transition_id"], "s1:s2:0")

    def test_predicate_routing_uses_value_and_tiebreaks_by_transition_id(self) -> None:
        transitions = (
            ExecutableTransition(
                transition_id="s1:s3:1",
                from_stage_id="s1",
                to_stage_id="s3",
                predicate_ir=PredicateIR(kind="conditional", expression="p1"),
                priority=1,
            ),
            ExecutableTransition(
                transition_id="s1:s2:0",
                from_stage_id="s1",
                to_stage_id="s2",
                predicate_ir=PredicateIR(kind="conditional", expression="p2"),
                priority=0,
            ),
        )
        plan = self._plan(
            ExecutableStage(stage_id="s1", stage_kind="prompt", payload={}),
            ExecutableStage(stage_id="s2", stage_kind="prompt", payload={}),
            ExecutableStage(stage_id="s3", stage_kind="prompt", payload={}),
            transition_graph={"s1": transitions, "s2": (), "s3": ()},
        )
        evaluator = RecordingPredicateEvaluator(values_by_expression={"p1": True, "p2": True})
        router = DefaultTransitionRouter(predicate_evaluator=evaluator)

        result = router.route(
            context=self._context(),
            plan=plan,
            state=self._state("s1"),
            stage_result=StageResult(status="success", outputs={}),
        )

        self.assertEqual(result.kind, "next_stage")
        self.assertEqual(result.next_stage_id, "s2")
        kinds = [event["event_kind"] for event in result.routing_metadata["trace_events"]]
        self.assertIn("predicate_evaluated", kinds)

    def test_decision_routing_matches_decision_value(self) -> None:
        transitions = (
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
        )
        plan = self._plan(
            ExecutableStage(stage_id="d1", stage_kind="decision", payload={"output_key": "route"}),
            ExecutableStage(stage_id="accept", stage_kind="prompt", payload={}),
            ExecutableStage(stage_id="reject", stage_kind="prompt", payload={}),
            transition_graph={"d1": transitions, "accept": (), "reject": ()},
        )
        router = DefaultTransitionRouter(predicate_evaluator=RecordingPredicateEvaluator())

        result = router.route(
            context=self._context(),
            plan=plan,
            state=self._state("d1"),
            stage_result=StageResult(status="success", outputs={"route": "accept"}),
        )

        self.assertEqual(result.kind, "next_stage")
        self.assertEqual(result.next_stage_id, "accept")
        kinds = [event["event_kind"] for event in result.routing_metadata["trace_events"]]
        self.assertIn("decision_evaluated", kinds)

    def test_error_routing_has_priority(self) -> None:
        transitions = (
            ExecutableTransition(
                transition_id="s1:error:0",
                from_stage_id="s1",
                to_stage_id="error-stage",
                predicate_ir=PredicateIR(kind="error"),
                priority=0,
            ),
            ExecutableTransition(
                transition_id="s1:s2:1",
                from_stage_id="s1",
                to_stage_id="s2",
                predicate_ir=PredicateIR(kind="always"),
                priority=1,
            ),
        )
        plan = self._plan(
            ExecutableStage(stage_id="s1", stage_kind="tool", payload={}),
            ExecutableStage(stage_id="error-stage", stage_kind="error", payload={}),
            ExecutableStage(stage_id="s2", stage_kind="prompt", payload={}),
            transition_graph={"s1": transitions, "error-stage": (), "s2": ()},
        )
        router = DefaultTransitionRouter(predicate_evaluator=RecordingPredicateEvaluator())

        result = router.route(
            context=self._context(),
            plan=plan,
            state=self._state("s1"),
            stage_result=StageResult(
                status="error",
                errors=[
                    {
                        "severity": "error",
                        "code": "runtime.tool.failed",
                        "message": "failed",
                        "origin": "tool_invoker",
                        "metadata": {},
                    }
                ],
            ),
        )

        self.assertEqual(result.kind, "next_stage")
        self.assertEqual(result.next_stage_id, "error-stage")

    def test_no_outgoing_transitions_terminates_normally(self) -> None:
        plan = self._plan(ExecutableStage(stage_id="s1", stage_kind="prompt", payload={}))
        router = DefaultTransitionRouter(predicate_evaluator=RecordingPredicateEvaluator())

        result = router.route(
            context=self._context(),
            plan=plan,
            state=self._state("s1"),
            stage_result=StageResult(status="success"),
        )

        self.assertEqual(result.kind, "terminate_success")
        self.assertEqual(result.termination_reason, "no_outgoing_transitions")

    def test_ambiguous_unconditional_transitions_terminate_with_error(self) -> None:
        transitions = (
            ExecutableTransition(
                transition_id="s1:s2:0",
                from_stage_id="s1",
                to_stage_id="s2",
                predicate_ir=PredicateIR(kind="always"),
                priority=0,
            ),
            ExecutableTransition(
                transition_id="s1:s3:1",
                from_stage_id="s1",
                to_stage_id="s3",
                predicate_ir=PredicateIR(kind="always"),
                priority=1,
            ),
        )
        plan = self._plan(
            ExecutableStage(stage_id="s1", stage_kind="prompt", payload={}),
            ExecutableStage(stage_id="s2", stage_kind="prompt", payload={}),
            ExecutableStage(stage_id="s3", stage_kind="prompt", payload={}),
            transition_graph={"s1": transitions, "s2": (), "s3": ()},
        )
        router = DefaultTransitionRouter(predicate_evaluator=RecordingPredicateEvaluator())

        result = router.route(
            context=self._context(),
            plan=plan,
            state=self._state("s1"),
            stage_result=StageResult(status="success"),
        )

        self.assertEqual(result.kind, "terminate_error")
        self.assertEqual(
            result.termination_payload["error"]["code"],
            "runtime.router.ambiguous_unconditional_transitions",
        )

    def test_no_matching_decision_branch_returns_canonical_error(self) -> None:
        transitions = (
            DecisionTransition(
                transition_id="d1:accept:0",
                from_stage_id="d1",
                to_stage_id="accept",
                predicate_ir=PredicateIR(kind="conditional", expression="accept"),
                decision_value="accept",
            ),
        )
        plan = self._plan(
            ExecutableStage(stage_id="d1", stage_kind="decision", payload={"output_key": "route"}),
            ExecutableStage(stage_id="accept", stage_kind="prompt", payload={}),
            transition_graph={"d1": transitions, "accept": ()},
        )
        router = DefaultTransitionRouter(predicate_evaluator=RecordingPredicateEvaluator())

        result = router.route(
            context=self._context(),
            plan=plan,
            state=self._state("d1"),
            stage_result=StageResult(status="success", outputs={"route": "reject"}),
        )

        self.assertEqual(result.kind, "terminate_error")
        self.assertEqual(
            result.termination_payload["error"]["code"],
            "runtime.router.no_matching_decision_branch",
        )

    def test_terminal_stage_selection_terminates(self) -> None:
        transition = ExecutableTransition(
            transition_id="s1:t1:0",
            from_stage_id="s1",
            to_stage_id="t1",
            predicate_ir=PredicateIR(kind="always"),
            priority=0,
        )
        plan = self._plan(
            ExecutableStage(stage_id="s1", stage_kind="prompt", payload={}),
            ExecutableStage(stage_id="t1", stage_kind="terminal", payload={}),
            transition_graph={"s1": (transition,), "t1": ()},
        )
        router = DefaultTransitionRouter(predicate_evaluator=RecordingPredicateEvaluator())

        result = router.route(
            context=self._context(),
            plan=plan,
            state=self._state("s1"),
            stage_result=StageResult(status="success"),
        )

        self.assertEqual(result.kind, "terminate_success")
        self.assertEqual(result.termination_reason, "terminal_stage_reached")

    def test_policy_violation_terminates_immediately(self) -> None:
        plan = self._plan(ExecutableStage(stage_id="s1", stage_kind="prompt", payload={}))
        router = DefaultTransitionRouter(predicate_evaluator=RecordingPredicateEvaluator())

        result = router.route(
            context=self._context(),
            plan=plan,
            state=self._state("s1"),
            stage_result=StageResult(
                status="error",
                errors=[
                    {
                        "severity": "error",
                        "code": "runtime.policy.max_stage_limit_exceeded",
                        "message": "blocked",
                        "origin": "stage_executor",
                        "metadata": {},
                    }
                ],
            ),
        )

        self.assertEqual(result.kind, "terminate_error")
        self.assertEqual(result.termination_reason, "policy_violation")

    def test_routing_trace_events_are_deterministic_and_router_sourced(self) -> None:
        transition = ExecutableTransition(
            transition_id="s1:s2:0",
            from_stage_id="s1",
            to_stage_id="s2",
            predicate_ir=PredicateIR(kind="always"),
            priority=0,
        )
        plan = self._plan(
            ExecutableStage(stage_id="s1", stage_kind="prompt", payload={}),
            ExecutableStage(stage_id="s2", stage_kind="prompt", payload={}),
            transition_graph={"s1": (transition,), "s2": ()},
        )
        router = DefaultTransitionRouter(predicate_evaluator=RecordingPredicateEvaluator())

        result_a = router.route(
            context=self._context(),
            plan=plan,
            state=self._state("s1", logical_time=7),
            stage_result=StageResult(status="success"),
        )
        result_b = router.route(
            context=self._context(),
            plan=plan,
            state=self._state("s1", logical_time=7),
            stage_result=StageResult(status="success"),
        )

        events = result_a.routing_metadata["trace_events"]
        self.assertTrue(all(event["source"] == "router" for event in events))
        self.assertEqual(to_canonical_json(result_a), to_canonical_json(result_b))


if __name__ == "__main__":
    unittest.main()
