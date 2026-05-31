from __future__ import annotations

import unittest
from typing import Mapping

from chorais.runtime.executable_plan import ExecutableTransition, PredicateIR, StagePolicy, ToolPolicy
from chorais.runtime.runtime_classes import (
    CapabilityProfile,
    ExecutablePlan,
    ExecutableStage,
    MemoryReadResult,
    MemorySearchResult,
    MemoryWriteResult,
    PersonaRuntimeContext,
    RuntimeClock,
    RuntimeState,
    ToolInvocationResult,
    to_canonical_json,
)
from chorais.runtime.stage_executor import DefaultStageExecutor


class RecordingToolInvoker:
    def __init__(self, responses: dict[str, ToolInvocationResult] | None = None, exceptions: dict[str, Exception] | None = None) -> None:
        self.responses = responses or {}
        self.exceptions = exceptions or {}
        self.requests = []

    def invoke(self, request, *, context=None, state=None):
        self.requests.append(request)
        tool_policy = request.policies.get("tool") if isinstance(request.policies, Mapping) else {}
        if isinstance(tool_policy, Mapping) and tool_policy.get("allowed") is False:
            return ToolInvocationResult(
                tool_id=request.tool_id,
                status="error",
                payload={},
                error={"code": "runtime.policy.tool_disallowed", "message": "tool disallowed", "origin": "tool_invoker"},
            )

        if context is not None:
            provider_allowlist = {str(item) for item in context.governance_metadata.get("provider_allowlist", [])}
            if provider_allowlist and request.provider_id not in provider_allowlist:
                return ToolInvocationResult(
                    tool_id=request.tool_id,
                    status="error",
                    payload={},
                    error={"code": "runtime.policy.provider_disallowed", "message": "provider disallowed", "origin": "provider_adapter"},
                )
            if context.capability_profile.providers and request.provider_id not in context.capability_profile.providers:
                return ToolInvocationResult(
                    tool_id=request.tool_id,
                    status="error",
                    payload={},
                    error={"code": "runtime.policy.provider_disallowed", "message": "provider disallowed", "origin": "provider_adapter"},
                )

        if request.tool_id in self.exceptions:
            raise self.exceptions[request.tool_id]
        return self.responses.get(
            request.tool_id,
            ToolInvocationResult(tool_id=request.tool_id, status="success", payload={"tool_id": request.tool_id}),
        )


class RecordingMemoryAdapter:
    def __init__(self) -> None:
        self.read_calls = []
        self.search_calls = []
        self.write_calls = []
        self.read_exception: Exception | None = None

    def read(self, scope, query, context):
        allowed_scopes = set(context.capability_profile.memory_scopes)
        permissions = set(str(item) for item in context.governance_metadata.get("memory_scope_permissions", []))
        if permissions and scope not in permissions:
            raise PermissionError("memory scope disallowed")
        if allowed_scopes and scope not in allowed_scopes:
            raise PermissionError("memory scope disallowed")
        self.read_calls.append((scope, dict(query), context.persona_id))
        if self.read_exception is not None:
            raise self.read_exception
        return MemoryReadResult(scope=scope, records=({"scope": scope, "query": dict(query)},))

    def write(self, scope, key, value, context):
        self.write_calls.append((scope, key, dict(value), context.persona_id))
        return MemoryWriteResult(scope=scope, key=key, acknowledged=True, metadata={"written": True})

    def search(self, scope, query, context):
        self.search_calls.append((scope, dict(query), context.persona_id))
        return MemorySearchResult(scope=scope, matches=({"scope": scope, "query": dict(query)},))


class RecordingPredicateEvaluator:
    def __init__(self, response: dict | None = None) -> None:
        self.response = response or {"decision": "default-branch"}
        self.calls = []

    def evaluate(self, predicate_ir, *, context, state, stage_id):
        self.calls.append((predicate_ir, context.persona_id, stage_id, state.current_stage_id))
        return dict(self.response)


class TestStageExecutorX542A(unittest.TestCase):
    def _context(
        self,
        *,
        tools: tuple[str, ...] = (),
        providers: tuple[str, ...] = (),
        memory_scopes: tuple[str, ...] = (),
        governance_metadata: dict | None = None,
        provider_bindings: dict | None = None,
    ) -> PersonaRuntimeContext:
        return PersonaRuntimeContext(
            persona_id="Persona@Test",
            correlation_id="corr-1",
            governance_profile_id="gov-default",
            capability_profile=CapabilityProfile(
                tools=tools,
                providers=providers,
                memory_scopes=memory_scopes,
            ),
            provider_registry_ref="providers:v1",
            randomness_seed="seed-1",
            runtime_clock=RuntimeClock(logical_time=0),
            trace_id="trace-1",
            initial_payload={"user": {"name": "Calum"}, "topic": "music"},
            governance_metadata=governance_metadata or {},
            provider_bindings=provider_bindings or {},
        )

    def _plan(
        self,
        *stages: ExecutableStage,
        transition_graph: dict | None = None,
        stage_policies: dict | None = None,
        tool_policies: dict | None = None,
        entry_stage_id: str | None = None,
    ) -> ExecutablePlan:
        stages_by_id = {stage.stage_id: stage for stage in stages}
        graph = transition_graph or {stage.stage_id: () for stage in stages}
        return ExecutablePlan(
            entry_stage_id=entry_stage_id or stages[0].stage_id,
            stages_by_id=stages_by_id,
            transition_graph=graph,
            stage_policies=stage_policies or {},
            tool_policies=tool_policies or {},
        )

    def _state(self, stage_id: str) -> RuntimeState:
        return RuntimeState(current_stage_id=stage_id)

    def test_default_executor_exposes_execute_contract(self) -> None:
        executor = DefaultStageExecutor(
            tool_invoker=RecordingToolInvoker(),
            memory_adapter=RecordingMemoryAdapter(),
            predicate_evaluator=RecordingPredicateEvaluator(),
        )
        self.assertTrue(callable(executor.execute))

    def test_prompt_stage_executes_with_deterministic_trace_and_clears_locals(self) -> None:
        tool_invoker = RecordingToolInvoker(
            responses={
                "gpt-5": ToolInvocationResult(
                    tool_id="gpt-5",
                    status="success",
                    payload={"answer": "Hello Calum"},
                )
            }
        )
        executor = DefaultStageExecutor(tool_invoker, RecordingMemoryAdapter(), RecordingPredicateEvaluator())
        stage = ExecutableStage(
            stage_id="prompt-1",
            stage_kind="prompt",
            payload={
                "model_provider_id": "openai",
                "model_id": "gpt-5",
                "prompt_template": "Hello {name}",
                "input_bindings": {
                    "name": {"source": "initial_payload", "path": "user.name"},
                },
                "redaction_metadata": {"name": "internal"},
            },
        )
        plan = self._plan(
            stage,
            tool_policies={"gpt-5": ToolPolicy(tool_id="gpt-5", allowed=True)},
        )
        state = self._state("prompt-1")
        result = executor.execute(self._context(providers=("openai",)), plan, state, "prompt-1")

        self.assertEqual(result.status, "success")
        self.assertEqual(result.outputs["answer"], "Hello Calum")
        self.assertEqual(result.outputs["rendered_prompt"], "Hello Calum")
        self.assertEqual(state.stage_locals, {})
        self.assertEqual(tool_invoker.requests[0].redaction_metadata["name"], "internal")
        self.assertEqual([event["event_kind"] for event in result.events], ["stage_start", "tool_invocation", "tool_result", "stage_end"])
        self.assertTrue(all(event["source"] in {"stage_executor", "tool_invoker"} for event in result.events))

    def test_tool_stage_executes_tools_sequentially(self) -> None:
        tool_invoker = RecordingToolInvoker(
            responses={
                "tool-a": ToolInvocationResult(tool_id="tool-a", status="success", payload={"ok": 1}),
                "tool-b": ToolInvocationResult(tool_id="tool-b", status="success", payload={"ok": 2}),
            }
        )
        executor = DefaultStageExecutor(tool_invoker, RecordingMemoryAdapter(), RecordingPredicateEvaluator())
        stage = ExecutableStage(
            stage_id="tool-1",
            stage_kind="tool",
            payload={
                "tool_ids": ["tool-a", "tool-b"],
                "sequential_only": True,
                "provider_id": "openai",
                "input_bindings": {
                    "tool-a": {"arg": {"source": "literal", "value": "x"}},
                    "tool-b": {"arg": {"source": "literal", "value": "y"}},
                },
            },
        )
        plan = self._plan(
            stage,
            tool_policies={
                "tool-a": ToolPolicy(tool_id="tool-a", allowed=True),
                "tool-b": ToolPolicy(tool_id="tool-b", allowed=True),
            },
        )
        result = executor.execute(self._context(providers=("openai",)), plan, self._state("tool-1"), "tool-1")

        self.assertEqual(result.status, "success")
        self.assertEqual(result.outputs["tool-a"]["ok"], 1)
        self.assertEqual(result.outputs["tool-b"]["ok"], 2)
        self.assertEqual([request.tool_id for request in tool_invoker.requests], ["tool-a", "tool-b"])

    def test_decision_stage_evaluates_predicate_and_emits_transition_decision(self) -> None:
        predicate = PredicateIR(kind="conditional", expression="x > 0", raw="x > 0")
        transition = ExecutableTransition(
            transition_id="decision-1:terminal-1:0",
            from_stage_id="decision-1",
            to_stage_id="terminal-1",
            predicate_ir=predicate,
            priority=0,
        )
        plan = self._plan(
            ExecutableStage(stage_id="decision-1", stage_kind="decision", payload={"predicate_ref": "decision-1:terminal-1:0", "output_key": "route"}),
            ExecutableStage(stage_id="terminal-1", stage_kind="terminal", payload={}),
            transition_graph={"decision-1": (transition,), "terminal-1": ()},
        )
        evaluator = RecordingPredicateEvaluator({"decision": "accept", "details": {"score": 1}})
        executor = DefaultStageExecutor(RecordingToolInvoker(), RecordingMemoryAdapter(), evaluator)
        result = executor.execute(self._context(), plan, self._state("decision-1"), "decision-1")

        self.assertEqual(result.status, "success")
        self.assertEqual(result.outputs["route"]["decision"], "accept")
        self.assertIn("transition_decision", [event["event_kind"] for event in result.events])
        self.assertEqual(evaluator.calls[0][0].expression, "x > 0")

    def test_composite_stage_executes_substages_in_order(self) -> None:
        tool_invoker = RecordingToolInvoker(
            responses={"gpt-5": ToolInvocationResult(tool_id="gpt-5", status="success", payload={"answer": "ok"})}
        )
        executor = DefaultStageExecutor(tool_invoker, RecordingMemoryAdapter(), RecordingPredicateEvaluator())
        prompt = ExecutableStage(
            stage_id="prompt-1",
            stage_kind="prompt",
            payload={
                "model_provider_id": "openai",
                "model_id": "gpt-5",
                "prompt_template": "Ping {topic}",
                "input_bindings": {"topic": {"source": "initial_payload", "path": "topic"}},
            },
        )
        terminal = ExecutableStage(
            stage_id="terminal-1",
            stage_kind="terminal",
            payload={"output_bindings": {"final": {"source": "accumulated_outputs", "path": "prompt-1.answer"}}},
        )
        composite = ExecutableStage(
            stage_id="composite-1",
            stage_kind="composite",
            payload={"sub_stage_ids": ["prompt-1", "terminal-1"], "propagate_errors": True},
        )
        plan = self._plan(
            composite,
            prompt,
            terminal,
            entry_stage_id="composite-1",
            tool_policies={"gpt-5": ToolPolicy(tool_id="gpt-5", allowed=True)},
        )
        result = executor.execute(self._context(providers=("openai",)), plan, self._state("composite-1"), "composite-1")

        self.assertEqual(result.status, "success")
        self.assertIn("prompt-1", result.outputs)
        self.assertIn("terminal-1", result.outputs)
        self.assertEqual(result.outputs["terminal-1"]["final"], "ok")

    def test_terminal_stage_marks_runtime_terminated(self) -> None:
        executor = DefaultStageExecutor(RecordingToolInvoker(), RecordingMemoryAdapter(), RecordingPredicateEvaluator())
        stage = ExecutableStage(
            stage_id="terminal-1",
            stage_kind="terminal",
            payload={"output_bindings": {"topic": {"source": "initial_payload", "path": "topic"}}},
        )
        state = self._state("terminal-1")
        result = executor.execute(self._context(), self._plan(stage), state, "terminal-1")

        self.assertEqual(result.status, "success")
        self.assertTrue(state.terminated)
        self.assertEqual(result.outputs["topic"], "music")

    def test_error_stage_handles_non_governance_errors(self) -> None:
        executor = DefaultStageExecutor(RecordingToolInvoker(), RecordingMemoryAdapter(), RecordingPredicateEvaluator())
        stage = ExecutableStage(
            stage_id="error-1",
            stage_kind="error",
            payload={"input_error_key": "__last_error__", "recovery_strategy": "fallback", "fallback_output_bindings": {"message": {"source": "literal", "value": "retry later"}}},
        )
        state = self._state("error-1")
        state.accumulated_outputs["__last_error__"] = {
            "severity": "error",
            "code": "runtime.tool.failed",
            "message": "tool failed",
            "origin": "tool_invoker",
            "metadata": {},
        }
        result = executor.execute(self._context(), self._plan(stage), state, "error-1")

        self.assertEqual(result.status, "handled_error")
        self.assertEqual(result.outputs["fallback"]["message"], "retry later")
        self.assertIn("error_handled", [event["event_kind"] for event in result.events])

    def test_error_stage_does_not_mask_governance_violations(self) -> None:
        executor = DefaultStageExecutor(RecordingToolInvoker(), RecordingMemoryAdapter(), RecordingPredicateEvaluator())
        stage = ExecutableStage(
            stage_id="error-1",
            stage_kind="error",
            payload={"input_error_key": "__last_error__", "recovery_strategy": "fallback"},
        )
        state = self._state("error-1")
        state.accumulated_outputs["__last_error__"] = {
            "severity": "critical",
            "code": "runtime.policy.tool_disallowed",
            "message": "blocked",
            "origin": "tool_invoker",
            "metadata": {},
        }
        result = executor.execute(self._context(), self._plan(stage), state, "error-1")

        self.assertEqual(result.status, "error")

    def test_execution_is_deterministic_for_same_inputs(self) -> None:
        tool_invoker_a = RecordingToolInvoker(
            responses={"gpt-5": ToolInvocationResult(tool_id="gpt-5", status="success", payload={"answer": "stable"})}
        )
        tool_invoker_b = RecordingToolInvoker(
            responses={"gpt-5": ToolInvocationResult(tool_id="gpt-5", status="success", payload={"answer": "stable"})}
        )
        stage = ExecutableStage(
            stage_id="prompt-1",
            stage_kind="prompt",
            payload={
                "model_provider_id": "openai",
                "model_id": "gpt-5",
                "prompt_template": "Hello {name}",
                "input_bindings": {"name": {"source": "initial_payload", "path": "user.name"}},
            },
        )
        plan = self._plan(stage, tool_policies={"gpt-5": ToolPolicy(tool_id="gpt-5", allowed=True)})
        result_a = DefaultStageExecutor(tool_invoker_a, RecordingMemoryAdapter(), RecordingPredicateEvaluator()).execute(
            self._context(providers=("openai",)),
            plan,
            self._state("prompt-1"),
            "prompt-1",
        )
        result_b = DefaultStageExecutor(tool_invoker_b, RecordingMemoryAdapter(), RecordingPredicateEvaluator()).execute(
            self._context(providers=("openai",)),
            plan,
            self._state("prompt-1"),
            "prompt-1",
        )

        self.assertEqual(to_canonical_json(result_a), to_canonical_json(result_b))

    def test_memory_operations_group_deltas_by_stage(self) -> None:
        memory_adapter = RecordingMemoryAdapter()
        executor = DefaultStageExecutor(RecordingToolInvoker(), memory_adapter, RecordingPredicateEvaluator())
        stage = ExecutableStage(
            stage_id="tool-1",
            stage_kind="tool",
            payload={
                "tool_ids": ["tool-a"],
                "provider_id": "openai",
                "input_bindings": {
                    "tool-a": {
                        "records": {"source": "memory_read", "scope": "session", "query": {"topic": "music"}},
                        "search": {"source": "memory_search", "scope": "session", "query": {"topic": "music"}},
                        "write": {"source": "memory_write", "scope": "session", "key": "k1", "value": {"saved": True}},
                    }
                },
            },
        )
        plan = self._plan(stage, tool_policies={"tool-a": ToolPolicy(tool_id="tool-a", allowed=True)})
        state = self._state("tool-1")
        result = executor.execute(self._context(providers=("openai",), memory_scopes=("session",)), plan, state, "tool-1")

        self.assertEqual(result.status, "success")
        self.assertIn("tool-1", state.memory_deltas)
        self.assertEqual([delta["kind"] for delta in state.memory_deltas["tool-1"]], ["read", "search", "write"])
        memory_events = [event for event in result.events if event["event_kind"].startswith("memory_")]
        self.assertEqual(len(memory_events), 15)
        self.assertTrue(all(event["source"] == "stage_executor" for event in memory_events))
        self.assertEqual(
            [event["event_kind"] for event in memory_events[:5]],
            [
                "memory_operation_start",
                "memory_governance_preflight",
                "memory_adapter_call",
                "memory_governance_postflight",
                "memory_operation_end",
            ],
        )
        self.assertEqual(len(memory_adapter.read_calls), 1)
        self.assertEqual(len(memory_adapter.search_calls), 1)
        self.assertEqual(len(memory_adapter.write_calls), 1)

    def test_disallowed_tool_produces_canonical_policy_error(self) -> None:
        executor = DefaultStageExecutor(RecordingToolInvoker(), RecordingMemoryAdapter(), RecordingPredicateEvaluator())
        stage = ExecutableStage(
            stage_id="tool-1",
            stage_kind="tool",
            payload={"tool_ids": ["tool-a"], "provider_id": "openai"},
        )
        plan = self._plan(stage, tool_policies={"tool-a": ToolPolicy(tool_id="tool-a", allowed=False)})
        result = executor.execute(self._context(providers=("openai",)), plan, self._state("tool-1"), "tool-1")

        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "runtime.policy.tool_disallowed")
        self.assertIn("policy_violation", [event["event_kind"] for event in result.events])

    def test_disallowed_provider_produces_canonical_policy_error(self) -> None:
        executor = DefaultStageExecutor(RecordingToolInvoker(), RecordingMemoryAdapter(), RecordingPredicateEvaluator())
        stage = ExecutableStage(
            stage_id="prompt-1",
            stage_kind="prompt",
            payload={"model_provider_id": "anthropic", "model_id": "gpt-5", "prompt_template": "x"},
        )
        plan = self._plan(stage, tool_policies={"gpt-5": ToolPolicy(tool_id="gpt-5", allowed=True)})
        result = executor.execute(self._context(providers=("openai",)), plan, self._state("prompt-1"), "prompt-1")

        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "runtime.policy.provider_disallowed")

    def test_disallowed_memory_scope_produces_canonical_policy_error(self) -> None:
        executor = DefaultStageExecutor(RecordingToolInvoker(), RecordingMemoryAdapter(), RecordingPredicateEvaluator())
        stage = ExecutableStage(
            stage_id="terminal-1",
            stage_kind="terminal",
            payload={"output_bindings": {"records": {"source": "memory_read", "scope": "repo", "query": {"topic": "music"}}}},
        )
        result = executor.execute(
            self._context(memory_scopes=("session",), governance_metadata={"memory_scope_permissions": ["session"]}),
            self._plan(stage),
            self._state("terminal-1"),
            "terminal-1",
        )

        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "runtime.policy.memory_scope_disallowed")

    def test_tool_invoker_exception_is_canonicalized(self) -> None:
        executor = DefaultStageExecutor(
            RecordingToolInvoker(exceptions={"gpt-5": RuntimeError("boom")}),
            RecordingMemoryAdapter(),
            RecordingPredicateEvaluator(),
        )
        stage = ExecutableStage(
            stage_id="prompt-1",
            stage_kind="prompt",
            payload={"model_provider_id": "openai", "model_id": "gpt-5", "prompt_template": "hi"},
        )
        plan = self._plan(stage, tool_policies={"gpt-5": ToolPolicy(tool_id="gpt-5", allowed=True)})
        result = executor.execute(self._context(providers=("openai",)), plan, self._state("prompt-1"), "prompt-1")

        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "runtime.stage.unexpected_exception")
        self.assertEqual(result.errors[0]["origin"], "stage_executor")

    def test_composite_recursion_limit_is_enforced(self) -> None:
        executor = DefaultStageExecutor(RecordingToolInvoker(), RecordingMemoryAdapter(), RecordingPredicateEvaluator())
        recursive = ExecutableStage(
            stage_id="composite-1",
            stage_kind="composite",
            payload={"sub_stage_ids": ["composite-1"], "propagate_errors": True},
        )
        plan = self._plan(recursive)
        state = self._state("composite-1")
        result = executor.execute(
            self._context(governance_metadata={"max_composite_recursion_depth": 2}),
            plan,
            state,
            "composite-1",
        )

        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[-1]["code"], "runtime.stage.recursion_limit_exceeded")
        self.assertEqual(state.recursion_depth, 0)

    def test_memory_adapter_exception_is_canonicalized(self) -> None:
        memory_adapter = RecordingMemoryAdapter()
        memory_adapter.read_exception = RuntimeError("memory broke")
        executor = DefaultStageExecutor(RecordingToolInvoker(), memory_adapter, RecordingPredicateEvaluator())
        stage = ExecutableStage(
            stage_id="terminal-1",
            stage_kind="terminal",
            payload={"output_bindings": {"records": {"source": "memory_read", "scope": "session", "query": {"topic": "music"}}}},
        )
        result = executor.execute(self._context(memory_scopes=("session",)), self._plan(stage), self._state("terminal-1"), "terminal-1")

        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["origin"], "memory_adapter")
        self.assertEqual(result.errors[0]["code"], "runtime.memory.read_failed")


if __name__ == "__main__":
    unittest.main()
