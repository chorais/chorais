"""WS3-A conformance tests: canonical reference resolution (C-8a).

Commission: AUTHORITY-CHORais-MVP-ER-01-WS3-A-BINDING-REALISATION-01.

Covers the C8A-01..10 acceptance matrix, the MVP-GOV1-01 governance gates
(GOV1-01..10, executor-level) and the WS3-A loudness contract: an authored
``${...}``/``{{...}}`` reference resolves to its intended runtime value or
fails explicitly before the dependent operation executes. Component-level
only — end-to-end consumption is proven separately via System Probe
(test_ws3a_system_probe_sp_a.py).
"""

from __future__ import annotations

import unittest
from typing import Mapping

from chorais.runtime.executable_plan import ToolPolicy
from chorais.runtime.runtime_classes import (
    CapabilityProfile,
    ExecutablePlan,
    ExecutableStage,
    PersonaRuntimeContext,
    RuntimeClock,
    RuntimeState,
    ToolInvocationResult,
)
from chorais.runtime.stage_executor import DefaultStageExecutor


class RecordingToolInvoker:
    def __init__(self, responses: dict[str, ToolInvocationResult] | None = None) -> None:
        self.responses = responses or {}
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
        return self.responses.get(
            request.tool_id,
            ToolInvocationResult(tool_id=request.tool_id, status="success", payload={"tool_id": request.tool_id}),
        )


class RecordingMemoryAdapter:
    def read(self, scope, query, context):
        allowed_scopes = set(context.capability_profile.memory_scopes)
        if allowed_scopes and scope not in allowed_scopes:
            raise PermissionError("memory scope disallowed")
        return {"scope": scope}

    def write(self, scope, key, value, context):
        allowed_scopes = set(context.capability_profile.memory_scopes)
        if allowed_scopes and scope not in allowed_scopes:
            raise PermissionError("memory scope disallowed")
        return {"scope": scope, "key": key}

    def search(self, scope, query, context):
        return {"scope": scope}


class RecordingPredicateEvaluator:
    def evaluate(self, predicate_ir, *, context, state, stage_id):
        return {"decision": "default-branch"}


class WS3ABindingRealisationTest(unittest.TestCase):
    """C8A-01..10 + MVP-GOV1-01 executor-level conformance."""

    def _context(
        self,
        *,
        governance_metadata: dict | None = None,
        initial_payload: dict | None = None,
    ) -> PersonaRuntimeContext:
        return PersonaRuntimeContext(
            persona_id="Persona@Test",
            correlation_id="corr-1",
            governance_profile_id="gov-default",
            capability_profile=CapabilityProfile(
                tools=(),
                providers=("openai",),
                memory_scopes=("notes",),
            ),
            provider_registry_ref="providers:v1",
            randomness_seed="seed-1",
            runtime_clock=RuntimeClock(logical_time=0),
            trace_id="trace-1",
            initial_payload=initial_payload if initial_payload is not None else {"user": {"name": "Dave"}, "topic": "music"},
            governance_metadata=governance_metadata or {},
            provider_bindings={},
        )

    def _plan(
        self,
        stage: ExecutableStage,
        tool_policies: dict | None = None,
    ) -> ExecutablePlan:
        return ExecutablePlan(
            entry_stage_id=stage.stage_id,
            stages_by_id={stage.stage_id: stage},
            transition_graph={stage.stage_id: ()},
            stage_policies={},
            tool_policies=tool_policies or {"echo": ToolPolicy(tool_id="echo", allowed=True)},
        )

    def _state(self, stage_id: str = "tool-1", **kwargs) -> RuntimeState:
        return RuntimeState(current_stage_id=stage_id, **kwargs)

    def _tool_stage(self, arguments: dict, input_bindings: dict | None = None) -> ExecutableStage:
        payload: dict = {
            "tool_ids": ["echo"],
            "provider_id": "openai",
            "invocations": [{"kind": "tool", "target": "echo", "arguments": arguments}],
        }
        if input_bindings is not None:
            payload["input_bindings"] = input_bindings
        return ExecutableStage(stage_id="tool-1", stage_kind="tool", payload=payload)

    def _run(self, stage: ExecutableStage, **context_kwargs):
        executor = DefaultStageExecutor(RecordingToolInvoker(), RecordingMemoryAdapter(), RecordingPredicateEvaluator())
        state = self._state(stage.stage_id)
        result = executor.execute(self._context(**context_kwargs), self._plan(stage), state, stage.stage_id)
        return result, state

    # ── C8A matrix ────────────────────────────────────────────────────────

    def test_c8a_01_valid_composition_input_resolves(self) -> None:
        result, _ = self._run(self._tool_stage({"name": "${inputs.user.name}"}))
        self.assertEqual(result.status, "success")
        kinds = [event["event_kind"] for event in result.events]
        self.assertIn("binding_resolved", kinds)

    def test_c8a_02_unknown_reference_fails_before_execution(self) -> None:
        stage = self._tool_stage({"name": "${inputs.user.missing}"})
        executor = DefaultStageExecutor(RecordingToolInvoker(), RecordingMemoryAdapter(), RecordingPredicateEvaluator())
        result = executor.execute(
            self._context(), self._plan(stage), self._state(), "tool-1"
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.reference.unresolved_path")
        self.assertEqual(result.errors[0]["metadata"]["root"], "inputs")
        self.assertEqual(result.errors[0]["metadata"]["governance_outcome"], "allowed")
        kinds = [event["event_kind"] for event in result.events]
        self.assertIn("binding_refused", kinds)

    def test_c8a_03_intentional_literal_preserved_unchanged(self) -> None:
        invoker = RecordingToolInvoker()
        executor = DefaultStageExecutor(invoker, RecordingMemoryAdapter(), RecordingPredicateEvaluator())
        stage = self._tool_stage({"greeting": "Hello, world", "odd": "price is $5 and {x} stays"})
        result = executor.execute(self._context(), self._plan(stage), self._state(), "tool-1")
        self.assertEqual(result.status, "success")
        arguments = invoker.requests[0].arguments
        self.assertEqual(arguments["greeting"], "Hello, world")
        self.assertEqual(arguments["odd"], "price is $5 and {x} stays")

    def test_c8a_04_conflicting_sources_documented_precedence(self) -> None:
        # Recorded precedence: resolved bindings override authored arguments.
        invoker = RecordingToolInvoker()
        executor = DefaultStageExecutor(invoker, RecordingMemoryAdapter(), RecordingPredicateEvaluator())
        stage = self._tool_stage(
            {"topic": "${inputs.topic}"},
            input_bindings={"echo": {"topic": {"source": "literal", "value": "override"}}},
        )
        executor.execute(self._context(), self._plan(stage), self._state(), "tool-1")
        self.assertEqual(invoker.requests[0].arguments["topic"], "override")

    def test_c8a_05_typed_argument_preserved(self) -> None:
        invoker = RecordingToolInvoker()
        executor = DefaultStageExecutor(invoker, RecordingMemoryAdapter(), RecordingPredicateEvaluator())
        stage = self._tool_stage({"count": "${inputs.count}", "opts": {"nested": "${inputs.count}"}})
        executor.execute(
            self._context(initial_payload={"count": 42, "user": {"name": "Dave"}}),
            self._plan(stage),
            self._state(),
            "tool-1",
        )
        arguments = invoker.requests[0].arguments
        self.assertEqual(arguments["count"], 42)
        self.assertIsInstance(arguments["count"], int)
        self.assertEqual(arguments["opts"]["nested"], 42)

    def test_c8a_06_binding_provenance_attributable_and_replayable(self) -> None:
        stage = self._tool_stage({"name": "${inputs.user.name}"})
        result_a, _ = self._run(stage)
        result_b, _ = self._run(stage)
        resolved_a = [event for event in result_a.events if event["event_kind"] == "binding_resolved"]
        self.assertEqual(len(resolved_a), 1)
        metadata = resolved_a[0]["metadata"]
        self.assertEqual(metadata["reference"], "inputs.user.name")
        self.assertEqual(metadata["root"], "inputs")
        self.assertEqual(metadata["origin"], "authored_marker")
        self.assertEqual(metadata["resolved_type"], "str")
        self.assertEqual(metadata["invocation_index"], 0)
        self.assertEqual(metadata["governance_outcome"], "allowed")
        # Replay: identical binding decisions produce identical event ids.
        self.assertEqual(
            [event["event_id"] for event in result_a.events],
            [event["event_id"] for event in result_b.events],
        )

    def test_c8a_07_missing_value_fails_until_optional_authorised(self) -> None:
        result, _ = self._run(self._tool_stage({"name": "${inputs.absent_value}"}))
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.reference.unresolved_path")

    def test_c8a_08_prohibited_reference_refused_by_governance(self) -> None:
        invoker = RecordingToolInvoker()
        executor = DefaultStageExecutor(invoker, RecordingMemoryAdapter(), RecordingPredicateEvaluator())
        stage = self._tool_stage({"name": "${inputs.user.name}"})
        result = executor.execute(
            self._context(governance_metadata={"binding_root_permissions": {"inputs": False}}),
            self._plan(stage),
            self._state(),
            "tool-1",
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "runtime.policy.binding_reference_prohibited")
        self.assertEqual(result.errors[0]["metadata"]["governance_outcome"], "prohibited")
        self.assertEqual(invoker.requests, [])
        kinds = [event["event_kind"] for event in result.events]
        self.assertIn("policy_violation", kinds)

    def test_c8a_09_resolved_value_reaches_provider(self) -> None:
        invoker = RecordingToolInvoker()
        executor = DefaultStageExecutor(invoker, RecordingMemoryAdapter(), RecordingPredicateEvaluator())
        stage = self._tool_stage({"name": "${inputs.user.name}", "topic": "${inputs.topic}"})
        executor.execute(self._context(), self._plan(stage), self._state(), "tool-1")
        arguments = invoker.requests[0].arguments
        self.assertEqual(arguments["name"], "Dave")
        self.assertEqual(arguments["topic"], "music")

    def test_c8a_10_invalid_field_path_actionable_diagnostic(self) -> None:
        result, _ = self._run(self._tool_stage({"email": "${inputs.user.email}"}))
        self.assertEqual(result.status, "error")
        error = result.errors[0]
        self.assertEqual(error["code"], "binding.reference.unresolved_path")
        self.assertIn("inputs.user.email", error["message"])
        self.assertEqual(error["metadata"]["reference"], "inputs.user.email")

    # ── WS3-A resolution contract details ─────────────────────────────────

    # Superseded by WS3-C (commission AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-
    # INTERPOLATOR-REALISATION-01, opening record §3.3): the former
    # ``binding.reference.filter_deferred`` guard is replaced by positive
    # runtime consumption of the legacy colon form — the format segment now
    # parses as an ordered filter chain (same semantics the effective
    # builder applies at compile time). Supersession recorded in WS3-C D3.
    def test_filter_suffix_consumed_by_ws3_c(self) -> None:
        invoker = RecordingToolInvoker()
        executor = DefaultStageExecutor(invoker, RecordingMemoryAdapter(), RecordingPredicateEvaluator())
        stage = self._tool_stage({"name": "${inputs.user.name:upper}"})
        result = executor.execute(
            self._context(initial_payload={"user": {"name": "dave"}}),
            self._plan(stage),
            self._state(),
            "tool-1",
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(invoker.requests[0].arguments["name"], "DAVE")

    def test_unknown_root_fails_with_supported_vocabulary(self) -> None:
        result, _ = self._run(self._tool_stage({"value": "${config.value}"}))
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.reference.unknown_root")
        self.assertIn("inputs", result.errors[0]["message"])
        self.assertIn("stages", result.errors[0]["message"])

    def test_vocabulary_roots_operational_status(self) -> None:
        # WS3-B update (commission §16/WS3-B1): ``joins.`` is now operational,
        # so an unknown join id fails loudly through the WS3-B join contract.
        # WS3-D2 update (memory commission §6): ``memory.`` is now operational
        # through the governed memory-operation pathway; an under-specified
        # reference fails with the required explicit 'memory.<scope>.<key>'
        # form (no default-scope sugar).
        result, _ = self._run(self._tool_stage({"value": "${joins.join1.selected}"}))
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.reference.unknown_join")
        result, _ = self._run(self._tool_stage({"value": "${memory.notes}"}))
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.reference.unresolved_path")
        self.assertIn("memory", result.errors[0]["message"])
        self.assertIn("memory.<scope>.<key>", result.errors[0]["message"])

    def test_error_root_reads_last_error(self) -> None:
        invoker = RecordingToolInvoker()
        executor = DefaultStageExecutor(invoker, RecordingMemoryAdapter(), RecordingPredicateEvaluator())
        stage = self._tool_stage({"detail": "${error.message}"})
        state = self._state()
        state.accumulated_outputs["__last_error__"] = {"message": "boom"}
        executor.execute(self._context(), self._plan(stage), state, "tool-1")
        self.assertEqual(invoker.requests[0].arguments["detail"], "boom")
        # Absent error information is an explicit absence, not an empty value.
        result, _ = self._run(self._tool_stage({"detail": "${error.message}"}))
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.reference.unresolved_path")

    def test_unknown_binding_source_fails_loudly(self) -> None:
        result, _ = self._run(
            self._tool_stage({"x": "literal"}, input_bindings={"echo": {"x": {"source": "mystery_source"}}})
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.source.unknown")
        self.assertEqual(result.errors[0]["metadata"]["source"], "mystery_source")

    def test_stages_root_resolves_accumulated_outputs(self) -> None:
        invoker = RecordingToolInvoker()
        executor = DefaultStageExecutor(invoker, RecordingMemoryAdapter(), RecordingPredicateEvaluator())
        stage = self._tool_stage({"answer": "${stages.prev.answer}", "whole": "${stages.prev}"})
        state = self._state()
        state.accumulated_outputs["prev"] = {"answer": "ok", "extra": 1}
        executor.execute(self._context(), self._plan(stage), state, "tool-1")
        arguments = invoker.requests[0].arguments
        self.assertEqual(arguments["answer"], "ok")
        self.assertEqual(arguments["whole"], {"answer": "ok", "extra": 1})

    def test_prompt_stage_marker_resolution(self) -> None:
        invoker = RecordingToolInvoker()
        executor = DefaultStageExecutor(invoker, RecordingMemoryAdapter(), RecordingPredicateEvaluator())
        stage = ExecutableStage(
            stage_id="prompt-1",
            stage_kind="prompt",
            payload={
                "model_provider_id": "openai",
                "model_id": "gpt-5",
                "prompt_template": "Hello ${inputs.user.name}",
            },
        )
        result = executor.execute(self._context(), self._plan(stage), self._state("prompt-1"), "prompt-1")
        self.assertEqual(result.status, "success")
        self.assertEqual(invoker.requests[0].arguments["prompt"], "Hello Dave")
        self.assertIn(
            "binding_resolved",
            [event["event_kind"] for event in result.events],
        )

    def test_prompt_stage_refusal_prevents_provider_invocation(self) -> None:
        invoker = RecordingToolInvoker()
        executor = DefaultStageExecutor(invoker, RecordingMemoryAdapter(), RecordingPredicateEvaluator())
        stage = ExecutableStage(
            stage_id="prompt-1",
            stage_kind="prompt",
            payload={
                "model_provider_id": "openai",
                "model_id": "gpt-5",
                "prompt_template": "Hello ${inputs.user.missing}",
            },
        )
        result = executor.execute(self._context(), self._plan(stage), self._state("prompt-1"), "prompt-1")
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.reference.unresolved_path")
        self.assertEqual(invoker.requests, [])

    def test_prompt_stage_whole_marker_typed_carriage(self) -> None:
        invoker = RecordingToolInvoker()
        executor = DefaultStageExecutor(invoker, RecordingMemoryAdapter(), RecordingPredicateEvaluator())
        stage = ExecutableStage(
            stage_id="prompt-1",
            stage_kind="prompt",
            payload={
                "model_provider_id": "openai",
                "model_id": "gpt-5",
                "prompt_template": "${inputs.data}",
            },
        )
        executor.execute(
            self._context(initial_payload={"data": {"a": 1}}),
            self._plan(stage),
            self._state("prompt-1"),
            "prompt-1",
        )
        self.assertEqual(invoker.requests[0].arguments["prompt"], {"a": 1})

    # ── MVP-GOV1-01 governance gates (executor level) ─────────────────────

    def test_gov1_03_reserved_keys_not_author_accessible(self) -> None:
        for reference in (
            "${stages.prev._policy_state}",
            "${inputs.__last_error__}",
            "${stages.x.__memory_ops__}",
        ):
            result, _ = self._run(self._tool_stage({"value": reference}))
            self.assertEqual(result.status, "error", reference)
            self.assertEqual(result.errors[0]["code"], "runtime.policy.binding_reserved_key", reference)
            self.assertEqual(result.errors[0]["metadata"]["governance_outcome"], "reserved_key_refused", reference)

    def test_gov1_04_refusal_prevents_dependent_invocation(self) -> None:
        invoker = RecordingToolInvoker()
        executor = DefaultStageExecutor(invoker, RecordingMemoryAdapter(), RecordingPredicateEvaluator())
        stage = self._tool_stage({"name": "${inputs.user.missing}"})
        executor.execute(self._context(), self._plan(stage), self._state(), "tool-1")
        self.assertEqual(invoker.requests, [])

    def test_gov1_05_memory_preflight_remains_authoritative(self) -> None:
        invoker = RecordingToolInvoker()
        executor = DefaultStageExecutor(invoker, RecordingMemoryAdapter(), RecordingPredicateEvaluator())
        stage = self._tool_stage(
            {"x": "literal"},
            input_bindings={"echo": {"x": {"source": "memory_read", "scope": "forbidden", "query": {}}}},
        )
        result = executor.execute(
            self._context(), self._plan(stage), self._state(), "tool-1"
        )
        # Existing memory scope governance refuses; no tool invocation occurs.
        self.assertEqual(result.status, "error")
        self.assertEqual(invoker.requests, [])

    def test_gov1_06_existing_tool_governance_preserved(self) -> None:
        invoker = RecordingToolInvoker()
        executor = DefaultStageExecutor(invoker, RecordingMemoryAdapter(), RecordingPredicateEvaluator())
        stage = self._tool_stage({"name": "${inputs.user.name}"})
        plan = self._plan(stage, tool_policies={"echo": ToolPolicy(tool_id="echo", allowed=False)})
        result = executor.execute(self._context(), plan, self._state(), "tool-1")
        # Marker resolution succeeded, but existing tool governance still refused.
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "runtime.policy.tool_disallowed")
        self.assertIn("binding_resolved", [event["event_kind"] for event in result.events])

    def test_gov1_07_refusal_provenance_attributable(self) -> None:
        result, _ = self._run(self._tool_stage({"name": "${inputs.user.missing}"}))
        refusals = [event for event in result.events if event["event_kind"] == "binding_refused"]
        self.assertEqual(len(refusals), 1)
        metadata = refusals[0]["metadata"]
        self.assertEqual(metadata["reference"], "inputs.user.missing")
        self.assertEqual(metadata["root"], "inputs")
        self.assertEqual(metadata["code"], "binding.reference.unresolved_path")
        self.assertEqual(metadata["invocation_index"], 0)

    def test_gov1_08_malformed_permissions_fail_closed(self) -> None:
        for permissions in ("yes", {"inputs": "true"}):
            result, _ = self._run(
                self._tool_stage({"name": "${inputs.user.name}"}),
                governance_metadata={"binding_root_permissions": permissions},
            )
            self.assertEqual(result.status, "error", permissions)
            self.assertEqual(result.errors[0]["code"], "runtime.policy.binding_reference_prohibited", permissions)
            self.assertEqual(result.errors[0]["metadata"]["governance_outcome"], "malformed_fail_closed", permissions)

    def test_gov1_09_explicit_governance_metadata_is_authoritative(self) -> None:
        # The canonical resolution locus consumes the existing effective
        # governance metadata surface; no competing mechanism is consulted.
        invoker = RecordingToolInvoker()
        executor = DefaultStageExecutor(invoker, RecordingMemoryAdapter(), RecordingPredicateEvaluator())
        stage = self._tool_stage({"name": "${inputs.user.name}"})
        result = executor.execute(
            self._context(governance_metadata={"binding_root_permissions": {"inputs": True}}),
            self._plan(stage),
            self._state(),
            "tool-1",
        )
        self.assertEqual(result.status, "success")
        resolved = [event for event in result.events if event["event_kind"] == "binding_resolved"]
        self.assertEqual(resolved[0]["metadata"]["governance_outcome"], "allowed")

    def test_gov1_10_ungoverned_context_default_open(self) -> None:
        # An ungoverned context (no binding_root_permissions) resolves
        # normally; GOV1-10's broader regression coverage runs in the suite.
        result, _ = self._run(self._tool_stage({"name": "${inputs.user.name}"}))
        self.assertEqual(result.status, "success")


if __name__ == "__main__":
    unittest.main()
