from __future__ import annotations

import unittest
from typing import Mapping

from chorais.runtime.executable_plan import StagePolicy, ToolPolicy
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
)
from chorais.runtime.stage_executor import DefaultStageExecutor


class SequencedToolInvoker:
    def __init__(self, responses: dict[str, list[ToolInvocationResult]] | None = None) -> None:
        self.responses = {key: list(value) for key, value in (responses or {}).items()}
        self.requests = []

    def invoke(self, request, *, context=None, state=None):
        self.requests.append(request)

        stage_policy = request.policies.get("stage") if isinstance(request.policies, Mapping) else {}
        max_tool_calls = stage_policy.get("max_tool_calls") if isinstance(stage_policy, Mapping) else None
        if max_tool_calls is not None and request.invocation_index >= int(max_tool_calls):
            return ToolInvocationResult(
                tool_id=request.tool_id,
                status="error",
                payload={},
                error={"code": "runtime.policy.max_tool_calls_exceeded", "message": "max_tool_calls exceeded", "origin": "tool_invoker"},
            )

        tool_policy = request.policies.get("tool") if isinstance(request.policies, Mapping) else {}
        if isinstance(tool_policy, Mapping) and tool_policy.get("allowed") is False:
            return ToolInvocationResult(
                tool_id=request.tool_id,
                status="error",
                payload={},
                error={"code": "runtime.policy.tool_disallowed", "message": "tool disallowed", "origin": "tool_invoker"},
            )

        if context is not None:
            metadata = context.governance_metadata
            tool_allowlist = {str(item) for item in metadata.get("tool_allowlist", [])}
            tool_denylist = {str(item) for item in metadata.get("tool_denylist", [])}
            if tool_allowlist and request.tool_id not in tool_allowlist:
                return ToolInvocationResult(
                    tool_id=request.tool_id,
                    status="error",
                    payload={},
                    error={"code": "runtime.policy.tool_disallowed", "message": "tool not in allowlist", "origin": "tool_invoker"},
                )
            if request.tool_id in tool_denylist:
                return ToolInvocationResult(
                    tool_id=request.tool_id,
                    status="error",
                    payload={},
                    error={"code": "runtime.policy.tool_disallowed", "message": "tool in denylist", "origin": "tool_invoker"},
                )

            provider_allowlist = {str(item) for item in metadata.get("provider_allowlist", [])}
            if provider_allowlist and request.provider_id not in provider_allowlist:
                return ToolInvocationResult(
                    tool_id=request.tool_id,
                    status="error",
                    payload={},
                    error={"code": "runtime.policy.provider_disallowed", "message": "provider disallowed", "origin": "provider_adapter"},
                )

        queue = self.responses.get(request.tool_id)
        if queue:
            return queue.pop(0)
        return ToolInvocationResult(tool_id=request.tool_id, status="success", payload={"ok": True})


class PolicyMemoryAdapter:
    def read(self, scope, query, context):
        allowed_scopes = set(context.capability_profile.memory_scopes)
        permissions = set(str(item) for item in context.governance_metadata.get("memory_scope_permissions", []))
        if permissions and scope not in permissions:
            raise PermissionError("memory scope disallowed")
        if allowed_scopes and scope not in allowed_scopes:
            raise PermissionError("memory scope disallowed")
        return MemoryReadResult(scope=scope, records=({"scope": scope},))

    def write(self, scope, key, value, context):
        return MemoryWriteResult(scope=scope, key=key, acknowledged=True, metadata={})

    def search(self, scope, query, context):
        return MemorySearchResult(scope=scope, matches=({"scope": scope},))


class StaticPredicateEvaluator:
    def evaluate(self, predicate_ir, *, context, state, stage_id):
        return {"decision": "ok"}


class TestStageExecutionPoliciesX542B(unittest.TestCase):
    def _context(
        self,
        *,
        tools: tuple[str, ...] = (),
        providers: tuple[str, ...] = (),
        memory_scopes: tuple[str, ...] = (),
        governance_metadata: dict | None = None,
    ) -> PersonaRuntimeContext:
        metadata = {
            "max_stages_executed": 100,
            "max_composite_recursion_depth": 32,
            "tool_allowlist": list(tools),
            "tool_denylist": [],
            "provider_allowlist": list(providers),
            "memory_scope_permissions": list(memory_scopes),
        }
        if governance_metadata:
            metadata.update(governance_metadata)
        return PersonaRuntimeContext(
            persona_id="Persona@Test",
            correlation_id="corr-1",
            governance_profile_id="gov-default",
            capability_profile=CapabilityProfile(
                tools=tools,
                providers=providers,
                memory_scopes=memory_scopes,
            ),
            provider_registry_ref="provider-registry:v1",
            randomness_seed="seed-1",
            runtime_clock=RuntimeClock(logical_time=0),
            trace_id="trace-1",
            governance_metadata=metadata,
        )

    def _plan(
        self,
        *stages: ExecutableStage,
        stage_policies: dict | None = None,
        tool_policies: dict | None = None,
        transition_graph: dict | None = None,
    ) -> ExecutablePlan:
        return ExecutablePlan(
            entry_stage_id=stages[0].stage_id,
            stages_by_id={stage.stage_id: stage for stage in stages},
            transition_graph=transition_graph or {stage.stage_id: () for stage in stages},
            stage_policies=stage_policies or {},
            tool_policies=tool_policies or {},
        )

    def _executor(self, invoker: SequencedToolInvoker | None = None) -> DefaultStageExecutor:
        return DefaultStageExecutor(
            tool_invoker=invoker or SequencedToolInvoker(),
            memory_adapter=PolicyMemoryAdapter(),
            predicate_evaluator=StaticPredicateEvaluator(),
        )

    def test_max_stage_count_uses_governance_metadata(self) -> None:
        stage = ExecutableStage(stage_id="terminal-1", stage_kind="terminal", payload={})
        plan = self._plan(stage)
        state = RuntimeState(current_stage_id="terminal-1")
        context = self._context(governance_metadata={"max_stages_executed": 1})
        executor = self._executor()

        first = executor.execute(context, plan, state, "terminal-1")
        second = executor.execute(context, plan, state, "terminal-1")

        self.assertEqual(first.status, "success")
        self.assertEqual(second.status, "error")
        self.assertEqual(second.errors[0]["code"], "runtime.policy.max_stage_limit_exceeded")
        self.assertIn("policy_violation", [event["event_kind"] for event in second.events])

    def test_retry_reexecutes_non_policy_error_up_to_max_retries(self) -> None:
        invoker = SequencedToolInvoker(
            responses={
                "tool-a": [
                    ToolInvocationResult(
                        tool_id="tool-a",
                        status="error",
                        payload={},
                        error={"code": "runtime.tool.backend_failure", "message": "temporary"},
                    ),
                    ToolInvocationResult(tool_id="tool-a", status="success", payload={"value": 2}),
                ]
            }
        )
        stage = ExecutableStage(
            stage_id="tool-1",
            stage_kind="tool",
            payload={"tool_ids": ["tool-a"], "provider_id": "openai"},
        )
        plan = self._plan(
            stage,
            stage_policies={"tool-1": StagePolicy(stage_id="tool-1", max_retries=1)},
            tool_policies={"tool-a": ToolPolicy(tool_id="tool-a", allowed=True)},
        )
        result = self._executor(invoker).execute(
            self._context(tools=("tool-a",), providers=("openai",)),
            plan,
            RuntimeState(current_stage_id="tool-1"),
            "tool-1",
        )

        self.assertEqual(result.status, "success")
        self.assertEqual(len(invoker.requests), 2)
        self.assertIn("error_handled", [event["event_kind"] for event in result.events])

    def test_policy_errors_are_not_retried(self) -> None:
        invoker = SequencedToolInvoker()
        stage = ExecutableStage(
            stage_id="tool-1",
            stage_kind="tool",
            payload={"tool_ids": ["tool-a"], "provider_id": "openai"},
        )
        plan = self._plan(
            stage,
            stage_policies={"tool-1": StagePolicy(stage_id="tool-1", max_retries=3)},
            tool_policies={"tool-a": ToolPolicy(tool_id="tool-a", allowed=False)},
        )
        result = self._executor(invoker).execute(
            self._context(tools=("tool-a",), providers=("openai",)),
            plan,
            RuntimeState(current_stage_id="tool-1"),
            "tool-1",
        )

        self.assertEqual(result.status, "error")
        self.assertEqual(len(invoker.requests), 1)
        self.assertNotIn("error_handled", [event["event_kind"] for event in result.events])

    def test_circuit_breaker_opens_after_first_failure(self) -> None:
        invoker = SequencedToolInvoker(
            responses={
                "tool-a": [
                    ToolInvocationResult(
                        tool_id="tool-a",
                        status="error",
                        payload={},
                        error={"code": "runtime.tool.backend_failure", "message": "boom"},
                    )
                ]
            }
        )
        stage = ExecutableStage(
            stage_id="tool-1",
            stage_kind="tool",
            payload={"tool_ids": ["tool-a"], "provider_id": "openai"},
        )
        plan = self._plan(
            stage,
            stage_policies={"tool-1": StagePolicy(stage_id="tool-1", circuit_breaker_enabled=True)},
            tool_policies={"tool-a": ToolPolicy(tool_id="tool-a", allowed=True)},
        )
        context = self._context(tools=("tool-a",), providers=("openai",))
        state = RuntimeState(current_stage_id="tool-1")
        executor = self._executor(invoker)

        first = executor.execute(context, plan, state, "tool-1")
        second = executor.execute(context, plan, state, "tool-1")

        self.assertEqual(first.status, "error")
        self.assertEqual(second.status, "error")
        self.assertEqual(second.errors[0]["code"], "runtime.policy.circuit_breaker_open")
        self.assertEqual(len(invoker.requests), 1)

    def test_memory_scope_permissions_enforced(self) -> None:
        stage = ExecutableStage(
            stage_id="terminal-1",
            stage_kind="terminal",
            payload={
                "output_bindings": {
                    "records": {
                        "source": "memory_read",
                        "scope": "repo",
                        "query": {"topic": "music"},
                    }
                }
            },
        )
        result = self._executor().execute(
            self._context(memory_scopes=("session", "repo"), governance_metadata={"memory_scope_permissions": ["session"]}),
            self._plan(stage),
            RuntimeState(current_stage_id="terminal-1"),
            "terminal-1",
        )

        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "runtime.policy.memory_scope_disallowed")

    def test_max_tool_calls_enforced_from_stage_policy(self) -> None:
        stage = ExecutableStage(
            stage_id="tool-1",
            stage_kind="tool",
            payload={"tool_ids": ["tool-a", "tool-b"], "provider_id": "openai"},
        )
        plan = self._plan(
            stage,
            stage_policies={"tool-1": StagePolicy(stage_id="tool-1", max_tool_calls=1)},
            tool_policies={
                "tool-a": ToolPolicy(tool_id="tool-a", allowed=True),
                "tool-b": ToolPolicy(tool_id="tool-b", allowed=True),
            },
        )
        invoker = SequencedToolInvoker()
        result = self._executor(invoker).execute(
            self._context(tools=("tool-a", "tool-b"), providers=("openai",)),
            plan,
            RuntimeState(current_stage_id="tool-1"),
            "tool-1",
        )

        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "runtime.policy.max_tool_calls_exceeded")
        self.assertEqual(len(invoker.requests), 2)

    def test_provider_allowlist_uses_governance_metadata(self) -> None:
        stage = ExecutableStage(
            stage_id="prompt-1",
            stage_kind="prompt",
            payload={"model_provider_id": "anthropic", "model_id": "tool-a", "prompt_template": "hi"},
        )
        plan = self._plan(
            stage,
            tool_policies={"tool-a": ToolPolicy(tool_id="tool-a", allowed=True)},
        )
        result = self._executor().execute(
            self._context(tools=("tool-a",), providers=("openai", "anthropic"), governance_metadata={"provider_allowlist": ["openai"]}),
            plan,
            RuntimeState(current_stage_id="prompt-1"),
            "prompt-1",
        )

        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "runtime.policy.provider_disallowed")

    def test_recursion_limit_still_enforced(self) -> None:
        stage = ExecutableStage(
            stage_id="composite-1",
            stage_kind="composite",
            payload={"sub_stage_ids": ["composite-1"], "propagate_errors": True},
        )
        result = self._executor().execute(
            self._context(governance_metadata={"max_composite_recursion_depth": 1}),
            self._plan(stage),
            RuntimeState(current_stage_id="composite-1"),
            "composite-1",
        )

        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[-1]["code"], "runtime.stage.recursion_limit_exceeded")


if __name__ == "__main__":
    unittest.main()