from __future__ import annotations

import copy
import unittest

from chorais.runtime.executable_plan import PredicateIR
from chorais.runtime.predicate_evaluator import DefaultPredicateEvaluator
from chorais.runtime.runtime_classes import (
    CapabilityProfile,
    MemoryReadResult,
    MemorySearchResult,
    MemoryWriteResult,
    PersonaRuntimeContext,
    RuntimeClock,
    RuntimeState,
    to_canonical_json,
)


class RecordingMemoryAdapter:
    def __init__(self) -> None:
        self.read_calls = []
        self.raise_on_read = False

    def read(self, scope, query, context):
        self.read_calls.append((scope, dict(query), context.persona_id))
        if self.raise_on_read:
            raise RuntimeError("memory unavailable")
        key = str(query.get("key") or "")
        return MemoryReadResult(scope=scope, records=({"key": key, "value": f"v:{key}"},))

    def write(self, scope, key, value, context):
        return MemoryWriteResult(scope=scope, key=key, acknowledged=True)

    def search(self, scope, query, context):
        return MemorySearchResult(scope=scope)


class TestPredicateEvaluatorX543B(unittest.TestCase):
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
            governance_metadata={"max_stages_executed": 100},
        )

    def _state(self) -> RuntimeState:
        return RuntimeState(
            current_stage_id="stage-1",
            accumulated_outputs={"s1": {"score": 7}},
            stage_locals={"flag": True, "count": 3},
        )

    def _ir(self, node):
        return PredicateIR(kind="conditional", expression=node)

    def test_logical_operators(self) -> None:
        evaluator = DefaultPredicateEvaluator(memory_adapter=RecordingMemoryAdapter())
        context = self._context()
        state = self._state()

        and_result = evaluator.evaluate(
            self._ir({"op": "and", "args": [{"value": True}, {"value": True}]}),
            context=context,
            state=state,
            stage_id="stage-1",
        )
        or_result = evaluator.evaluate(
            self._ir({"op": "or", "args": [{"value": False}, {"value": True}]}),
            context=context,
            state=state,
            stage_id="stage-1",
        )
        not_result = evaluator.evaluate(
            self._ir({"op": "not", "arg": {"value": False}}),
            context=context,
            state=state,
            stage_id="stage-1",
        )

        self.assertTrue(and_result["value"])
        self.assertTrue(or_result["value"])
        self.assertTrue(not_result["value"])

    def test_comparison_operators(self) -> None:
        evaluator = DefaultPredicateEvaluator(memory_adapter=RecordingMemoryAdapter())
        context = self._context()
        state = self._state()

        cases = [
            ({"op": "eq", "left": {"value": 2}, "right": {"value": 2}}, True),
            ({"op": "neq", "left": {"value": 2}, "right": {"value": 3}}, True),
            ({"op": "gt", "left": {"value": 3}, "right": {"value": 2}}, True),
            ({"op": "lt", "left": {"value": 2}, "right": {"value": 3}}, True),
            ({"op": "gte", "left": {"value": 3}, "right": {"value": 3}}, True),
            ({"op": "lte", "left": {"value": 3}, "right": {"value": 3}}, True),
        ]

        for node, expected in cases:
            result = evaluator.evaluate(self._ir(node), context=context, state=state, stage_id="stage-1")
            self.assertEqual(result["value"], expected)

    def test_value_nodes_and_legacy_decision_expression_ir(self) -> None:
        evaluator = DefaultPredicateEvaluator(memory_adapter=RecordingMemoryAdapter())
        context = self._context()
        state = self._state()

        result = evaluator.evaluate(
            self._ir({"op": "eq", "left": {"value": "accept"}, "right": {"value": "accept"}}),
            context=context,
            state=state,
            stage_id="decision-1",
        )

        self.assertTrue(result["value"])
        self.assertEqual(result["details"]["expression_type"], "eq")

    def test_variable_resolution_for_state_and_context(self) -> None:
        evaluator = DefaultPredicateEvaluator(memory_adapter=RecordingMemoryAdapter())
        context = self._context()
        state = self._state()

        stage_locals_result = evaluator.evaluate(
            self._ir({"op": "eq", "left": {"var": "stage_locals.count"}, "right": {"value": 3}}),
            context=context,
            state=state,
            stage_id="stage-1",
        )
        outputs_result = evaluator.evaluate(
            self._ir({"op": "gt", "left": {"var": "accumulated_outputs.s1.score"}, "right": {"value": 5}}),
            context=context,
            state=state,
            stage_id="stage-1",
        )
        context_result = evaluator.evaluate(
            self._ir({"op": "eq", "left": {"var": "context.persona_id"}, "right": {"value": "Persona@Test"}}),
            context=context,
            state=state,
            stage_id="stage-1",
        )
        governance_result = evaluator.evaluate(
            self._ir(
                {
                    "op": "eq",
                    "left": {"var": "context.governance_metadata.max_stages_executed"},
                    "right": {"value": 100},
                }
            ),
            context=context,
            state=state,
            stage_id="stage-1",
        )

        self.assertTrue(stage_locals_result["value"])
        self.assertTrue(outputs_result["value"])
        self.assertTrue(context_result["value"])
        self.assertTrue(governance_result["value"])

    def test_memory_read_uses_adapter(self) -> None:
        memory = RecordingMemoryAdapter()
        evaluator = DefaultPredicateEvaluator(memory_adapter=memory)
        result = evaluator.evaluate(
            self._ir(
                {
                    "op": "eq",
                    "left": {"memory_read": {"scope": "short_term", "key": "foo"}},
                    "right": {"value": "v:foo"},
                }
            ),
            context=self._context(),
            state=self._state(),
            stage_id="stage-1",
        )

        self.assertTrue(result["value"])
        self.assertEqual(memory.read_calls, [("short_term", {"key": "foo"}, "Persona@Test")])

    def test_missing_variable_returns_canonical_error(self) -> None:
        evaluator = DefaultPredicateEvaluator(memory_adapter=RecordingMemoryAdapter())
        result = evaluator.evaluate(
            self._ir({"op": "eq", "left": {"var": "stage_locals.unknown"}, "right": {"value": 1}}),
            context=self._context(),
            state=self._state(),
            stage_id="stage-1",
        )

        self.assertFalse(result["value"])
        self.assertEqual(result["error"]["code"], "runtime.router.predicate_evaluation_error")
        self.assertEqual(result["error"]["origin"], "predicate_evaluator")

    def test_type_mismatch_returns_canonical_error(self) -> None:
        evaluator = DefaultPredicateEvaluator(memory_adapter=RecordingMemoryAdapter())
        result = evaluator.evaluate(
            self._ir({"op": "gt", "left": {"value": "abc"}, "right": {"value": 1}}),
            context=self._context(),
            state=self._state(),
            stage_id="stage-1",
        )

        self.assertFalse(result["value"])
        self.assertEqual(result["error"]["code"], "runtime.router.predicate_evaluation_error")

    def test_memory_errors_are_canonicalized(self) -> None:
        memory = RecordingMemoryAdapter()
        memory.raise_on_read = True
        evaluator = DefaultPredicateEvaluator(memory_adapter=memory)
        result = evaluator.evaluate(
            self._ir({"memory_read": {"scope": "short_term", "key": "x"}}),
            context=self._context(),
            state=self._state(),
            stage_id="stage-1",
        )

        self.assertFalse(result["value"])
        self.assertEqual(result["error"]["code"], "runtime.router.predicate_evaluation_error")

    def test_nested_predicates_and_determinism(self) -> None:
        evaluator = DefaultPredicateEvaluator(memory_adapter=RecordingMemoryAdapter())
        context = self._context()
        state = self._state()
        node = {
            "op": "and",
            "args": [
                {"op": "gt", "left": {"var": "accumulated_outputs.s1.score"}, "right": {"value": 5}},
                {
                    "op": "or",
                    "args": [
                        {"op": "eq", "left": {"var": "context.persona_id"}, "right": {"value": "Persona@Test"}},
                        {"value": False},
                    ],
                },
                {"op": "not", "arg": {"value": False}},
            ],
        }

        state_before = copy.deepcopy(state)
        context_json_before = context.to_canonical_json()

        first = evaluator.evaluate(self._ir(node), context=context, state=state, stage_id="stage-1")
        second = evaluator.evaluate(self._ir(node), context=context, state=state, stage_id="stage-1")

        self.assertTrue(first["value"])
        self.assertEqual(to_canonical_json(first), to_canonical_json(second))
        self.assertEqual(to_canonical_json(state_before), to_canonical_json(state))
        self.assertEqual(context_json_before, context.to_canonical_json())


if __name__ == "__main__":
    unittest.main()
