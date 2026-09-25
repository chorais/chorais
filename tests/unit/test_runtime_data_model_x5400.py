from __future__ import annotations

import json
import unittest
from pathlib import Path

from chorais.runtime.runtime_classes import (
    CapabilityProfile,
    ExecutablePlan,
    ExecutableStage,
    NextStep,
    PersonaRuntimeContext,
    RUNTIME_TRACE_EVENT_KINDS,
    RuntimeClock,
    RuntimeState,
    ToolInvocationResult,
    Transition,
    to_canonical_json,
)
from chorais.runtime.scena_runtime import ScenaRuntime


class TestRuntimeDataModelX5400(unittest.TestCase):
    def _context(self) -> PersonaRuntimeContext:
        return PersonaRuntimeContext(
            persona_id="Analyst@1.0",
            correlation_id="corr-1",
            governance_profile_id="gov-default",
            initial_payload={"b": 2, "a": 1},
            initial_memory_handles=("mem-a", "mem-b"),
            capability_profile=CapabilityProfile(
                tools=("web.search", "memory.read"),
                providers=("openai",),
                memory_scopes=("session", "repo"),
            ),
            provider_registry_ref="provider-registry:v1",
            randomness_seed="seed-1",
            runtime_clock=RuntimeClock(logical_time=0),
            trace_id="trace-1",
        )

    def _plan(self) -> ExecutablePlan:
        stage = ExecutableStage(
            stage_id="stage-entry",
            stage_kind="persona_stage",
            payload={"model": "gpt-5"},
        )
        transition = Transition(
            from_stage_id="stage-entry",
            to_stage_id="stage-exit",
            transition_id="t-1",
            priority=1,
        )
        return ExecutablePlan(
            entry_stage_id="stage-entry",
            stages_by_id={"stage-entry": stage},
            transition_graph={"stage-entry": (transition,)},
            stage_policies={"stage-entry": {"timeout_ms": 1200}},
            tool_policies={"web.search": {"allow": True}},
        )

    def test_context_payload_is_immutable(self):
        context = self._context()
        with self.assertRaises(TypeError):
            context.initial_payload["x"] = 3

    def test_canonical_serialization_is_deterministic(self):
        left = to_canonical_json({"z": 1, "a": {"c": 1, "b": 2}})
        right = to_canonical_json({"a": {"b": 2, "c": 1}, "z": 1})

        self.assertEqual(left, right)
        self.assertIn('\n  "a": {', left)

    def test_next_step_invariants(self):
        NextStep(kind="next_stage", next_stage_id="stage-2")
        NextStep(kind="terminate_success", termination_payload={"ok": True})

        with self.assertRaises(ValueError):
            NextStep(kind="next_stage", next_stage_id=None)

        with self.assertRaises(ValueError):
            NextStep(kind="terminate_error", next_stage_id="stage-x")

    def test_tool_invocation_result_invariants(self):
        ToolInvocationResult(tool_id="web.search", status="success", payload={"items": []})
        ToolInvocationResult(
            tool_id="web.search",
            status="error",
            payload={},
            error={"code": "TOOL_FAILURE"},
        )

        with self.assertRaises(ValueError):
            ToolInvocationResult(tool_id="web.search", status="success", payload={}, error={"code": "bad"})

        with self.assertRaises(ValueError):
            ToolInvocationResult(tool_id="web.search", status="error", payload={}, error=None)

    def test_scena_runtime_is_concrete_container(self):
        runtime = ScenaRuntime(
            context=self._context(),
            plan=self._plan(),
            state=RuntimeState(current_stage_id="stage-entry"),
            trace=[
                {
                    "event_id": "evt-2",
                    "event_kind": "stage_end",
                    "logical_time": 1,
                    "metadata": {},
                },
                {
                    "event_id": "evt-1",
                    "event_kind": "stage_start",
                    "logical_time": 1,
                    "metadata": {},
                },
            ],
        )

        ordered = runtime.sorted_trace()
        self.assertEqual(ordered[0]["event_id"], "evt-1")

        payload = json.loads(runtime.to_json())
        self.assertIn("context", payload)
        self.assertIn("plan", payload)
        self.assertIn("state", payload)
        self.assertIn("trace", payload)

    def test_trace_schema_enum_matches_runtime_contract(self):
        # Batch L (Gap 5): schema relocated from docs/specs/ to the runtime
        # contract surface (chorais/runtime/) with a docs mirror at
        # docs/spec/runtime/. Resolve from the repo root for cwd stability.
        schema_path = Path(__file__).resolve().parents[2] / "chorais" / "runtime" / "runtime_trace_schema.json"
        schema = json.loads(schema_path.read_text(encoding="utf-8"))

        enum_values = tuple(schema["properties"]["event_kind"]["enum"])
        self.assertEqual(enum_values, RUNTIME_TRACE_EVENT_KINDS)


if __name__ == "__main__":
    unittest.main()
