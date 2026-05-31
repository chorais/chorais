from __future__ import annotations

import unittest

from chorais.runtime.executable_plan import ExecutableTransition, PredicateIR
from chorais.runtime.memory_adapter import DefaultMemoryAdapter, InMemoryBackend
from chorais.runtime.memory_governance import DefaultMemoryGovernanceEnforcer
from chorais.runtime.predicate_evaluator import DefaultPredicateEvaluator
from chorais.runtime.provider_adapter import DefaultProviderAdapter, ProviderWorkspaceProtocol
from chorais.runtime.runtime_classes import (
    build_runtime_steps_from_plan,
    CapabilityProfile,
    ExecutablePlan,
    ExecutableStage,
    PersonaRuntimeContext,
    RuntimeClock,
    RuntimeGovernanceMetadata,
    RuntimeState,
    to_canonical_json,
)
from chorais.runtime.runtime_loop import DefaultRuntimeLoop, RuntimeLoopConfig
from chorais.runtime.stage_executor import DefaultStageExecutor
from chorais.runtime.tool_governance import DefaultToolGovernanceEnforcer
from chorais.runtime.tool_invoker import DefaultToolInvoker
from chorais.runtime.transition_router import DefaultTransitionRouter


class _WorkspaceAdapter(ProviderWorkspaceProtocol):
    def execute_tool(self, *, tool_id, provider_id, arguments, context):
        return {
            "tool_id": tool_id,
            "provider_id": provider_id,
            "arguments": dict(arguments),
            "persona_id": context.persona_id,
        }

    def discover_provider(self, provider_id, *, context):
        return {
            "supported_tools": list(context.capability_profile.tools),
            "supported_models": ["model.default"],
            "supports_streaming": False,
            "supports_structured_output": True,
            "metadata": {"provider_id": provider_id},
        }


class TestRuntimeLoopDebugX546C(unittest.TestCase):
    def _context(self, *, governance_debug: bool = False) -> PersonaRuntimeContext:
        return PersonaRuntimeContext(
            persona_id="Persona@Debug",
            correlation_id="corr-debug",
            governance_profile_id="gov-debug",
            capability_profile=CapabilityProfile(
                tools=("tool.alpha",),
                providers=("provider.main",),
                memory_scopes=("session", "repo"),
            ),
            provider_registry_ref="providers:v1",
            randomness_seed="seed-debug",
            runtime_clock=RuntimeClock(logical_time=0),
            trace_id="trace-debug",
            governance_metadata={
                "max_stages_executed": 10,
                "tool_allowlist": ["tool.alpha"],
                "provider_allowlist": ["provider.main"],
                "memory_scope_permissions": ["session", "repo"],
                "memory_operation_permissions": {
                    "session": ["read", "write", "search", "delete"],
                    "repo": ["read", "search"],
                },
                "memory_redaction_fields": ["secret"],
                "debug": {"runtime_loop_debug": governance_debug},
            },
        )

    def _plan(self) -> ExecutablePlan:
        s1 = ExecutableStage(
            stage_id="s1",
            stage_kind="tool",
            payload={
                "tool_ids": ["tool.alpha"],
                "provider_id": "provider.main",
                "redaction_metadata": {"secret": "restricted"},
                "input_bindings": {
                    "a_mem_write": {
                        "source": "memory_write",
                        "scope": "session",
                        "key": "k1",
                        "value": {"secret": "very-private", "value": "one"},
                    },
                    "secret": {"source": "literal", "value": "very-private"},
                    "z_mem_read": {
                        "source": "memory_read",
                        "scope": "session",
                        "query": {"key": "k1"},
                    },
                },
            },
        )
        s2 = ExecutableStage(stage_id="s2", stage_kind="terminal", payload={})
        return ExecutablePlan(
            entry_stage_id="s1",
            stages_by_id={"s1": s1, "s2": s2},
            transition_graph={
                "s1": (
                    ExecutableTransition(
                        transition_id="s1:s2:true",
                        from_stage_id="s1",
                        to_stage_id="s2",
                        predicate_ir=PredicateIR(kind="conditional", expression={"value": True}),
                        priority=0,
                    ),
                ),
                "s2": (),
            },
            stage_policies={},
            tool_policies={},
        )

    def _loop(self, *, debug_mode: bool) -> DefaultRuntimeLoop:
        workspace = _WorkspaceAdapter()
        provider_adapter = DefaultProviderAdapter(workspace_adapter=workspace)
        tool_governance = DefaultToolGovernanceEnforcer()
        tool_invoker = DefaultToolInvoker(provider_adapter=provider_adapter, governance_enforcer=tool_governance)

        memory_governance = DefaultMemoryGovernanceEnforcer()
        memory_adapter = DefaultMemoryAdapter(
            backend=InMemoryBackend(data={"session": {}, "repo": {}, "short_term": {}, "long_term": {}, "persona": {}}),
            governance_enforcer=memory_governance,
        )

        predicate = DefaultPredicateEvaluator(memory_adapter=memory_adapter)
        stage_executor = DefaultStageExecutor(
            tool_invoker=tool_invoker,
            memory_adapter=memory_adapter,
            predicate_evaluator=predicate,
            memory_governance=memory_governance,
        )
        router = DefaultTransitionRouter(predicate_evaluator=predicate)
        return DefaultRuntimeLoop(
            stage_executor=stage_executor,
            transition_router=router,
            config=RuntimeLoopConfig(debug_mode=debug_mode),
        )

    def _runtime_steps(self, plan: ExecutablePlan) -> tuple:
        return build_runtime_steps_from_plan(
            plan=plan,
            governance=RuntimeGovernanceMetadata(
                governanceId="gov-debug",
                governance_schema_version="chorais-governance:1.0.0",
                namespace="tests.runtime",
                policySet="gov-debug",
            ),
            persona_id="Persona@Debug",
            cluster_id="Cluster@Debug",
        )

    def test_debug_mode_enabled_produces_snapshots(self) -> None:
        plan = self._plan()
        result = self._loop(debug_mode=True).run(
            context=self._context(),
            plan=plan,
            state=RuntimeState(current_stage_id="s1"),
            runtime_steps=self._runtime_steps(plan),
        )
        self.assertGreaterEqual(len(result.debug_snapshots), 1)

    def test_debug_mode_disabled_produces_no_snapshots(self) -> None:
        plan = self._plan()
        result = self._loop(debug_mode=False).run(
            context=self._context(governance_debug=False),
            plan=plan,
            state=RuntimeState(current_stage_id="s1"),
            runtime_steps=self._runtime_steps(plan),
        )
        self.assertEqual(result.debug_snapshots, [])

    def test_governance_debug_activation_produces_snapshots(self) -> None:
        plan = self._plan()
        result = self._loop(debug_mode=False).run(
            context=self._context(governance_debug=True),
            plan=plan,
            state=RuntimeState(current_stage_id="s1"),
            runtime_steps=self._runtime_steps(plan),
        )
        self.assertGreaterEqual(len(result.debug_snapshots), 1)

    def test_predicate_debug_info_captured(self) -> None:
        plan = self._plan()
        result = self._loop(debug_mode=True).run(
            context=self._context(),
            plan=plan,
            state=RuntimeState(current_stage_id="s1"),
            runtime_steps=self._runtime_steps(plan),
        )
        predicate_entries = [
            item
            for snapshot in result.debug_snapshots
            for item in snapshot.predicate_evaluations
        ]
        self.assertGreaterEqual(len(predicate_entries), 1)
        self.assertTrue(all(entry.predicate_id for entry in predicate_entries))

    def test_governance_decisions_and_previews_captured(self) -> None:
        plan = self._plan()
        result = self._loop(debug_mode=True).run(
            context=self._context(),
            plan=plan,
            state=RuntimeState(current_stage_id="s1"),
            runtime_steps=self._runtime_steps(plan),
        )
        decisions = [
            item
            for snapshot in result.debug_snapshots
            for item in snapshot.governance_decisions
        ]
        tool_previews = [
            item
            for snapshot in result.debug_snapshots
            for item in snapshot.tool_invocation_previews
        ]
        memory_previews = [
            item
            for snapshot in result.debug_snapshots
            for item in snapshot.memory_operation_previews
        ]

        self.assertTrue(any(item.layer == "tool" for item in decisions))
        self.assertTrue(any(item.layer == "memory" for item in decisions))
        self.assertGreaterEqual(len(tool_previews), 1)
        self.assertGreaterEqual(len(memory_previews), 1)

    def test_routing_decision_captured(self) -> None:
        plan = self._plan()
        result = self._loop(debug_mode=True).run(
            context=self._context(),
            plan=plan,
            state=RuntimeState(current_stage_id="s1"),
            runtime_steps=self._runtime_steps(plan),
        )
        stage_one = next(snapshot for snapshot in result.debug_snapshots if snapshot.stage_id == "s1")
        self.assertIsNotNone(stage_one.routing_decision)
        self.assertEqual(stage_one.routing_decision["next_step_kind"], "terminate_success")
        self.assertEqual(stage_one.routing_decision["termination_reason"], "terminal_stage_reached")

    def test_snapshots_are_deterministic(self) -> None:
        plan = self._plan()
        a = self._loop(debug_mode=True).run(
            context=self._context(),
            plan=plan,
            state=RuntimeState(current_stage_id="s1"),
            runtime_steps=self._runtime_steps(plan),
        )
        b = self._loop(debug_mode=True).run(
            context=self._context(),
            plan=plan,
            state=RuntimeState(current_stage_id="s1"),
            runtime_steps=self._runtime_steps(plan),
        )
        self.assertEqual(to_canonical_json(a.debug_snapshots), to_canonical_json(b.debug_snapshots))

    def test_debug_mode_does_not_change_runtime_behavior(self) -> None:
        plan = self._plan()
        debug_result = self._loop(debug_mode=True).run(
            context=self._context(),
            plan=plan,
            state=RuntimeState(current_stage_id="s1"),
            runtime_steps=self._runtime_steps(plan),
        )
        plain_result = self._loop(debug_mode=False).run(
            context=self._context(),
            plan=plan,
            state=RuntimeState(current_stage_id="s1"),
            runtime_steps=self._runtime_steps(plan),
        )

        self.assertEqual(debug_result.status, plain_result.status)
        self.assertEqual(debug_result.final_stage_id, plain_result.final_stage_id)
        self.assertEqual(debug_result.termination_reason, plain_result.termination_reason)
        self.assertEqual(debug_result.canonical_errors, plain_result.canonical_errors)
        self.assertEqual(debug_result.trace, plain_result.trace)

    def test_debug_mode_does_not_add_trace_events(self) -> None:
        plan = self._plan()
        debug_result = self._loop(debug_mode=True).run(
            context=self._context(),
            plan=plan,
            state=RuntimeState(current_stage_id="s1"),
            runtime_steps=self._runtime_steps(plan),
        )
        plain_result = self._loop(debug_mode=False).run(
            context=self._context(),
            plan=plan,
            state=RuntimeState(current_stage_id="s1"),
            runtime_steps=self._runtime_steps(plan),
        )

        self.assertEqual([event["event_kind"] for event in debug_result.trace], [event["event_kind"] for event in plain_result.trace])


if __name__ == "__main__":
    unittest.main()
