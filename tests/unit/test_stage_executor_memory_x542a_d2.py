from __future__ import annotations

import unittest

from chorais.runtime.memory_adapter import MemoryDeleteResult, MemoryReadResult, MemorySearchResult, MemoryWriteResult
from chorais.runtime.memory_governance import MemoryGovernanceDecision, MemoryGovernanceSanitizedResponse
from chorais.runtime.runtime_classes import (
    CapabilityProfile,
    ExecutablePlan,
    ExecutableStage,
    PersonaRuntimeContext,
    RuntimeClock,
    RuntimeState,
    to_canonical_json,
)
from chorais.runtime.stage_executor import DefaultStageExecutor


class NoopToolInvoker:
    def invoke(self, request, *, context=None, state=None):
        raise AssertionError("tool invoker should not be called in memory binding tests")


class StaticPredicateEvaluator:
    def evaluate(self, predicate_ir, *, context, state, stage_id):
        return {"ok": True}


class RecordingMemoryAdapter:
    def __init__(self) -> None:
        self.calls: list[tuple[str, str, dict]] = []
        self.read_result = MemoryReadResult(success=True, value={"key": "k1", "secret": "abc"})
        self.write_result = MemoryWriteResult(success=True)
        self.search_result = MemorySearchResult(success=True, results=({"key": "k1"},))
        self.delete_result = MemoryDeleteResult(success=True)

    def read(self, scope, query, *, context):
        self.calls.append(("read", scope, dict(query)))
        return self.read_result

    def write(self, scope, entry, *, context):
        self.calls.append(("write", scope, dict(entry)))
        return self.write_result

    def search(self, scope, query, *, context):
        self.calls.append(("search", scope, dict(query)))
        return self.search_result

    def delete(self, scope, key, *, context):
        self.calls.append(("delete", scope, {"key": key}))
        return self.delete_result


class RecordingMemoryGovernance:
    def __init__(self) -> None:
        self.preflight_calls: list[tuple[str, str, dict]] = []
        self.postflight_calls: list[tuple[str, str, object]] = []
        self.force_block = False
        self.postflight_error = False

    def validate_request(self, operation, scope, payload, *, context, state, stage_id):
        normalized = dict(payload or {})
        self.preflight_calls.append((operation, scope, normalized))
        if self.force_block:
            return MemoryGovernanceDecision(
                allowed=False,
                canonical_errors=(
                    {
                        "severity": "error",
                        "code": "runtime.policy.memory_scope_disallowed",
                        "message": "blocked",
                        "origin": "memory_governance",
                        "metadata": {"stage_id": stage_id, "scope": scope, "operation": operation},
                    },
                ),
                normalized_payload=normalized,
            )
        return MemoryGovernanceDecision(allowed=True, normalized_payload=normalized)

    def sanitize_response(self, operation, scope, response_payload, *, context, stage_id):
        self.postflight_calls.append((operation, scope, response_payload))
        if self.postflight_error:
            return MemoryGovernanceSanitizedResponse(
                output=None,
                canonical_errors=(
                    {
                        "severity": "error",
                        "code": "runtime.policy.sensitive_data_blocked",
                        "message": "blocked",
                        "origin": "memory_governance",
                        "metadata": {"stage_id": stage_id, "scope": scope, "operation": operation},
                    },
                ),
            )
        if operation == "read" and isinstance(response_payload, dict):
            redacted = dict(response_payload)
            if "secret" in redacted:
                redacted["secret"] = "***"
            return MemoryGovernanceSanitizedResponse(output=redacted)
        return MemoryGovernanceSanitizedResponse(output=response_payload)


class TestStageExecutorMemoryX542AD2(unittest.TestCase):
    def _context(self, governance_metadata: dict | None = None) -> PersonaRuntimeContext:
        return PersonaRuntimeContext(
            persona_id="Persona@Test",
            correlation_id="corr-1",
            governance_profile_id="gov-default",
            capability_profile=CapabilityProfile(memory_scopes=("session", "short_term")),
            provider_registry_ref="providers:v1",
            randomness_seed="seed-1",
            runtime_clock=RuntimeClock(logical_time=0),
            trace_id="trace-1",
            governance_metadata=governance_metadata or {},
        )

    def _plan(self, stage: ExecutableStage) -> ExecutablePlan:
        return ExecutablePlan(
            entry_stage_id=stage.stage_id,
            stages_by_id={stage.stage_id: stage},
            transition_graph={stage.stage_id: ()},
            stage_policies={},
            tool_policies={},
        )

    def _executor(self, adapter: RecordingMemoryAdapter, governance: RecordingMemoryGovernance) -> DefaultStageExecutor:
        return DefaultStageExecutor(
            tool_invoker=NoopToolInvoker(),
            memory_adapter=adapter,
            predicate_evaluator=StaticPredicateEvaluator(),
            memory_governance=governance,
        )

    def test_read_write_search_delete_success_paths(self) -> None:
        adapter = RecordingMemoryAdapter()
        governance = RecordingMemoryGovernance()
        stage = ExecutableStage(
            stage_id="terminal-1",
            stage_kind="terminal",
            payload={
                "output_bindings": {
                    "delete": {"source": "memory_delete", "scope": "session", "key": "k1"},
                    "read": {"source": "memory_read", "scope": "session", "query": {"key": "k1"}},
                    "search": {"source": "memory_search", "scope": "session", "query": {"key_contains": "k"}},
                    "write": {"source": "memory_write", "scope": "session", "key": "k1", "value": {"saved": True}},
                }
            },
        )
        result = self._executor(adapter, governance).execute(self._context(), self._plan(stage), RuntimeState(current_stage_id="terminal-1"), "terminal-1")

        self.assertEqual(result.status, "success")
        self.assertEqual([call[0] for call in adapter.calls], ["delete", "read", "search", "write"])

    def test_governance_preflight_block_skips_adapter(self) -> None:
        adapter = RecordingMemoryAdapter()
        governance = RecordingMemoryGovernance()
        governance.force_block = True
        stage = ExecutableStage(
            stage_id="terminal-1",
            stage_kind="terminal",
            payload={"output_bindings": {"read": {"source": "memory_read", "scope": "session", "query": {"key": "k1"}}}},
        )
        result = self._executor(adapter, governance).execute(self._context(), self._plan(stage), RuntimeState(current_stage_id="terminal-1"), "terminal-1")

        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "runtime.policy.memory_scope_disallowed")
        self.assertEqual(adapter.calls, [])

    def test_adapter_failure_surfaces_canonical_memory_error(self) -> None:
        adapter = RecordingMemoryAdapter()
        adapter.read_result = MemoryReadResult(
            success=False,
            value=None,
            canonical_errors=(
                {
                    "severity": "error",
                    "code": "runtime.memory.backend_unavailable",
                    "message": "down",
                    "origin": "memory_adapter",
                    "metadata": {"scope": "session", "operation": "read"},
                },
            ),
        )
        governance = RecordingMemoryGovernance()
        stage = ExecutableStage(
            stage_id="terminal-1",
            stage_kind="terminal",
            payload={"output_bindings": {"read": {"source": "memory_read", "scope": "session", "query": {"key": "k1"}}}},
        )
        result = self._executor(adapter, governance).execute(self._context(), self._plan(stage), RuntimeState(current_stage_id="terminal-1"), "terminal-1")

        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "runtime.memory.backend_unavailable")

    def test_postflight_redaction_applied(self) -> None:
        adapter = RecordingMemoryAdapter()
        governance = RecordingMemoryGovernance()
        stage = ExecutableStage(
            stage_id="terminal-1",
            stage_kind="terminal",
            payload={"output_bindings": {"read": {"source": "memory_read", "scope": "session", "query": {"key": "k1"}}}},
        )
        result = self._executor(adapter, governance).execute(self._context(), self._plan(stage), RuntimeState(current_stage_id="terminal-1"), "terminal-1")

        self.assertEqual(result.status, "success")
        self.assertEqual(result.outputs["read"]["records"][0]["secret"], "***")

    def test_stage_executor_does_not_apply_internal_scope_checks(self) -> None:
        adapter = RecordingMemoryAdapter()
        governance = RecordingMemoryGovernance()
        stage = ExecutableStage(
            stage_id="terminal-1",
            stage_kind="terminal",
            payload={"output_bindings": {"read": {"source": "memory_read", "scope": "repo", "query": {"key": "k1"}}}},
        )
        result = self._executor(adapter, governance).execute(
            self._context({"memory_scope_permissions": ["session"]}),
            self._plan(stage),
            RuntimeState(current_stage_id="terminal-1"),
            "terminal-1",
        )

        self.assertEqual(result.status, "success")
        self.assertEqual(governance.preflight_calls[0][1], "repo")

    def test_postflight_failure_surfaces_policy_error(self) -> None:
        adapter = RecordingMemoryAdapter()
        governance = RecordingMemoryGovernance()
        governance.postflight_error = True
        stage = ExecutableStage(
            stage_id="terminal-1",
            stage_kind="terminal",
            payload={"output_bindings": {"read": {"source": "memory_read", "scope": "session", "query": {"key": "k1"}}}},
        )
        result = self._executor(adapter, governance).execute(self._context(), self._plan(stage), RuntimeState(current_stage_id="terminal-1"), "terminal-1")

        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "runtime.policy.sensitive_data_blocked")

    def test_trace_events_are_in_canonical_order(self) -> None:
        adapter = RecordingMemoryAdapter()
        governance = RecordingMemoryGovernance()
        stage = ExecutableStage(
            stage_id="terminal-1",
            stage_kind="terminal",
            payload={"output_bindings": {"read": {"source": "memory_read", "scope": "session", "query": {"key": "k1"}}}},
        )
        result = self._executor(adapter, governance).execute(self._context(), self._plan(stage), RuntimeState(current_stage_id="terminal-1"), "terminal-1")

        memory_event_kinds = [event["event_kind"] for event in result.events if event["event_kind"].startswith("memory_")]
        self.assertEqual(
            memory_event_kinds,
            [
                "memory_operation_start",
                "memory_governance_preflight",
                "memory_adapter_call",
                "memory_governance_postflight",
                "memory_operation_end",
            ],
        )
        self.assertTrue(all(event["source"] == "stage_executor" for event in result.events if event["event_kind"].startswith("memory_")))

    def test_stage_result_is_deterministic(self) -> None:
        stage = ExecutableStage(
            stage_id="terminal-1",
            stage_kind="terminal",
            payload={"output_bindings": {"read": {"source": "memory_read", "scope": "session", "query": {"key": "k1"}}}},
        )

        first = self._executor(RecordingMemoryAdapter(), RecordingMemoryGovernance()).execute(
            self._context(),
            self._plan(stage),
            RuntimeState(current_stage_id="terminal-1"),
            "terminal-1",
        )
        second = self._executor(RecordingMemoryAdapter(), RecordingMemoryGovernance()).execute(
            self._context(),
            self._plan(stage),
            RuntimeState(current_stage_id="terminal-1"),
            "terminal-1",
        )

        self.assertEqual(to_canonical_json(first), to_canonical_json(second))


if __name__ == "__main__":
    unittest.main()
