"""WS3-D conformance tests: memory root resolution and absence semantics.

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01.

Covers the ABS-01..12 absence-and-filter matrix (commission §12, consuming
RC-WS3C-1) and the MEM subset exercisable at executor level (MEM-01/02/04/05/
06/07/13 plus the (g) scalar-carriage evidence). The ``memory.<scope>.<key>``
root resolves through the governed memory-operation pathway — governance
preflight, adapter invocation, postflight sanitisation — and absence is
classified explicitly:

- ``runtime.memory.not_found`` → missing sentinel: ``default`` consumes it
  with its fallback, ``exists`` reports False, any other filter fails loudly
  with ``binding.interpolation.absent_value``, and a chain-less whole marker
  carriages as typed ``None``.
- ``runtime.policy.*`` refusals and operational failures propagate unchanged
  — a governance refusal can NEVER become a successful default value (§8.4).
- Null, empty-string and empty-collection reads are present values; ``default``
  never replaces them.

Persistence across independent executions (MEM-03/12) is proven separately
via the opt-in SQLite backend; this suite uses the default InMemoryBackend
and the REAL ``DefaultMemoryAdapter`` + ``DefaultMemoryGovernanceEnforcer``
for success paths so every read exercises the governed production pathway.
"""

from __future__ import annotations

import json
import unittest
from typing import Mapping

from chorais.runtime.executable_plan import ToolPolicy
from chorais.runtime.memory_adapter import (
    DefaultMemoryAdapter,
    InMemoryBackend,
    MemoryReadResult,
)
from chorais.runtime.memory_governance import (
    DefaultMemoryGovernanceEnforcer,
    MemoryGovernanceDecision,
    MemoryGovernanceSanitizedResponse,
)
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


# ---------------------------------------------------------------------------
# Recording harness (mirrors the accepted WS3-C / x542a harnesses)
# ---------------------------------------------------------------------------


class RecordingToolInvoker:
    def __init__(self) -> None:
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
        return ToolInvocationResult(tool_id=request.tool_id, status="success", payload={"tool_id": request.tool_id})


class RecordingPredicateEvaluator:
    def evaluate(self, predicate_ir, *, context, state, stage_id):
        return {"decision": "default-branch"}


class CountingMemoryAdapter:
    """Delegating wrapper counting adapter reads (refusal-skip evidence)."""

    def __init__(self, inner) -> None:
        self._inner = inner
        self.read_calls = 0

    def read(self, scope, query, *, context):
        self.read_calls += 1
        return self._inner.read(scope, query, context=context)


class FailingReadMemoryAdapter:
    """Value-capable adapter that always fails operationally (ABS-09b)."""

    def read(self, scope, query, *, context):
        return MemoryReadResult(
            success=False,
            value=None,
            canonical_errors=(
                {
                    "severity": "error",
                    "code": "runtime.memory.backend_unavailable",
                    "message": "backend down",
                    "origin": "memory_adapter",
                    "metadata": {"scope": scope, "operation": "read"},
                },
            ),
        )


class RefusingMemoryGovernance:
    """Preflight force-block harness (mirrors x542a_d2)."""

    def __init__(self) -> None:
        self.preflight_calls: list[tuple[str, str, dict]] = []
        self.force_block = False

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
        return MemoryGovernanceSanitizedResponse(output=response_payload)


# ---------------------------------------------------------------------------
# ABS-01..12 + MEM executor-level conformance
# ---------------------------------------------------------------------------


class WS3DMemoryAbsenceRealisationTest(unittest.TestCase):
    """Absence semantics and governed memory-root resolution."""

    # ── harness ───────────────────────────────────────────────────────────

    def _context(self, *, governance_metadata: dict | None = None) -> PersonaRuntimeContext:
        return PersonaRuntimeContext(
            persona_id="Persona@Test",
            correlation_id="corr-1",
            governance_profile_id="gov-default",
            capability_profile=CapabilityProfile(
                tools=(),
                providers=("openai",),
                memory_scopes=("session",),
            ),
            provider_registry_ref="providers:v1",
            randomness_seed="seed-1",
            runtime_clock=RuntimeClock(logical_time=0),
            trace_id="trace-1",
            governance_metadata=governance_metadata or {},
        )

    def _backend(self) -> InMemoryBackend:
        return InMemoryBackend()

    def _adapter(self, backend: InMemoryBackend | None = None):
        return DefaultMemoryAdapter(backend if backend is not None else InMemoryBackend())

    def _executor(self, *, invoker=None, adapter=None, governance=None) -> DefaultStageExecutor:
        return DefaultStageExecutor(
            invoker if invoker is not None else RecordingToolInvoker(),
            adapter if adapter is not None else self._adapter(),
            RecordingPredicateEvaluator(),
            governance if governance is not None else DefaultMemoryGovernanceEnforcer(),
        )

    def _tool_stage(self, arguments: dict, stage_id: str = "tool-1") -> ExecutableStage:
        payload: dict = {
            "tool_ids": ["echo"],
            "provider_id": "openai",
            "invocations": [{"kind": "tool", "target": "echo", "arguments": arguments}],
        }
        return ExecutableStage(stage_id=stage_id, stage_kind="tool", payload=payload)

    def _plan(self, stage: ExecutableStage) -> ExecutablePlan:
        return ExecutablePlan(
            entry_stage_id=stage.stage_id,
            stages_by_id={stage.stage_id: stage},
            transition_graph={stage.stage_id: ()},
            stage_policies={},
            tool_policies={"echo": ToolPolicy(tool_id="echo", allowed=True)},
        )

    def _run(
        self,
        arguments: dict,
        *,
        backend: InMemoryBackend | None = None,
        adapter=None,
        governance=None,
        governance_metadata: dict | None = None,
        invoker: RecordingToolInvoker | None = None,
        stage_id: str = "tool-1",
    ):
        invoker = invoker if invoker is not None else RecordingToolInvoker()
        executor = self._executor(
            invoker=invoker,
            adapter=adapter if adapter is not None else self._adapter(backend),
            governance=governance,
        )
        stage = self._tool_stage(arguments, stage_id)
        state = RuntimeState(current_stage_id=stage.stage_id)
        result = executor.execute(
            self._context(governance_metadata=governance_metadata),
            self._plan(stage),
            state,
            stage.stage_id,
        )
        return result, invoker

    def _write(self, key: str, value, *, backend: InMemoryBackend | None = None, governance=None):
        """Write through the governed memory_write binding pathway (MEM-01)."""
        executor = self._executor(adapter=self._adapter(backend), governance=governance)
        stage = ExecutableStage(
            stage_id="terminal-1",
            stage_kind="terminal",
            payload={
                "output_bindings": {
                    "write": {"source": "memory_write", "scope": "session", "key": key, "value": value},
                }
            },
        )
        result = executor.execute(
            self._context(),
            self._plan(stage),
            RuntimeState(current_stage_id="terminal-1"),
            "terminal-1",
        )
        self.assertEqual(result.status, "success", msg=f"memory write failed: {result.errors}")
        return result

    def _seed(self, key: str, value, backend: InMemoryBackend) -> None:
        """Seed a stored value directly (null/empty vectors bypass wrapping)."""
        backend.data["session"][key] = value

    def _resolved_metadata(self, result) -> dict:
        resolved = [e for e in result.events if e["event_kind"] == "binding_resolved"]
        self.assertEqual(len(resolved), 1)
        return resolved[0]["metadata"]

    def _absence_metadata(self, metadata: dict, *, scope: str, key: str, reference: str) -> None:
        self.assertEqual(metadata["absence"], "missing")
        self.assertEqual(metadata["root"], "memory")
        self.assertEqual(metadata["reference"], reference)
        self.assertEqual(metadata["memory_scope"], scope)
        self.assertEqual(metadata["memory_key"], key)
        self.assertEqual(metadata["governance_outcome"], "allowed")

    # ── ABS-01: default on missing → accepted fallback ─────────────────────

    def test_abs_01_default_on_missing_returns_fallback(self) -> None:
        result, invoker = self._run({"greeting": "${memory.session.absent_key | default(\"fallback text\")}"})
        self.assertEqual(result.status, "success")
        self.assertEqual(invoker.requests[0].arguments["greeting"], "fallback text")
        metadata = self._resolved_metadata(result)
        self._absence_metadata(metadata, scope="session", key="absent_key", reference="memory.session.absent_key")
        self.assertEqual(metadata["transformation"]["input_type"], "absent")
        self.assertEqual(metadata["transformation"]["output_type"], "str")

    # ── ABS-02/03/04: present values are never replaced by default ─────────

    def test_abs_02_default_on_present_retains_original(self) -> None:
        backend = self._backend()
        self._write("greeting", "hello", backend=backend)
        result, invoker = self._run(
            {"greeting": "${memory.session.greeting | default(\"fb\")}"}, backend=backend
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(invoker.requests[0].arguments["greeting"], "hello")
        metadata = self._resolved_metadata(result)
        self.assertNotIn("absence", metadata)
        self.assertEqual(metadata["transformation"]["input_type"], "str")
        self.assertEqual(metadata["transformation"]["output_type"], "str")

    def test_abs_03_default_on_null_is_explicit(self) -> None:
        backend = self._backend()
        self._seed("nk", None, backend)
        result, invoker = self._run(
            {"v": "${memory.session.nk | default(\"fb\")}"}, backend=backend
        )
        self.assertEqual(result.status, "success")
        self.assertIsNone(invoker.requests[0].arguments["v"])
        metadata = self._resolved_metadata(result)
        self.assertEqual(metadata["transformation"]["input_type"], "NoneType")
        self.assertEqual(metadata["transformation"]["output_type"], "NoneType")

    def test_abs_04_default_on_empty_retains_empty(self) -> None:
        backend = self._backend()
        self._seed("ek", "", backend)
        result, invoker = self._run(
            {"v": "${memory.session.ek | default(\"fb\")}"}, backend=backend
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(invoker.requests[0].arguments["v"], "")
        metadata = self._resolved_metadata(result)
        self.assertEqual(metadata["transformation"]["input_type"], "str")

    # ── ABS-05/08: refusals propagate, never become default/False ──────────

    def test_abs_05_default_on_governance_refusal_preserves_refusal(self) -> None:
        counting = CountingMemoryAdapter(self._adapter())
        governance = RefusingMemoryGovernance()
        governance.force_block = True
        result, invoker = self._run(
            {"greeting": "${memory.session.absent_key | default(\"fb\")}"},
            adapter=counting,
            governance=governance,
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "runtime.policy.memory_scope_disallowed")
        self.assertEqual(invoker.requests, [])
        self.assertEqual(counting.read_calls, 0)

    def test_abs_05_root_refusal_never_becomes_default(self) -> None:
        result, invoker = self._run(
            {"greeting": "${memory.session.absent_key | default(\"fb\")}"},
            governance_metadata={"binding_root_permissions": {"memory": False}},
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "runtime.policy.binding_reference_prohibited")
        self.assertEqual(result.errors[0]["metadata"]["governance_outcome"], "prohibited")
        self.assertEqual(invoker.requests, [])
        kinds = [e["event_kind"] for e in result.events]
        self.assertIn("policy_violation", kinds)

    def test_abs_08_exists_on_refused_preserves_refusal(self) -> None:
        counting = CountingMemoryAdapter(self._adapter())
        governance = RefusingMemoryGovernance()
        governance.force_block = True
        result, invoker = self._run(
            {"present": "${memory.session.absent_key | exists}"},
            adapter=counting,
            governance=governance,
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "runtime.policy.memory_scope_disallowed")
        self.assertEqual(invoker.requests, [])
        self.assertEqual(counting.read_calls, 0)

    # ── ABS-06/07: exists boolean contract ─────────────────────────────────

    def test_abs_06_exists_on_present_true(self) -> None:
        backend = self._backend()
        self._write("greeting", "hello", backend=backend)
        result, invoker = self._run({"present": "${memory.session.greeting | exists}"}, backend=backend)
        self.assertEqual(result.status, "success")
        self.assertIs(invoker.requests[0].arguments["present"], True)
        metadata = self._resolved_metadata(result)
        self.assertEqual(metadata["transformation"]["output_type"], "bool")

    def test_abs_07_exists_on_missing_false(self) -> None:
        result, invoker = self._run({"present": "${memory.session.absent_key | exists}"})
        self.assertEqual(result.status, "success")
        self.assertIs(invoker.requests[0].arguments["present"], False)
        metadata = self._resolved_metadata(result)
        self._absence_metadata(metadata, scope="session", key="absent_key", reference="memory.session.absent_key")
        self.assertEqual(metadata["transformation"]["input_type"], "absent")
        self.assertEqual(metadata["transformation"]["output_type"], "bool")

    # ── ABS-09: operational failure is not absence ─────────────────────────

    def test_abs_09_unknown_scope_is_failure_not_absence(self) -> None:
        result, invoker = self._run(
            {"v": "${memory.notes.absent_key | default(\"fb\")}"}
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "runtime.memory.unknown_scope")
        self.assertEqual(invoker.requests, [])

    def test_abs_09_backend_failure_is_failure_not_absence(self) -> None:
        result, invoker = self._run(
            {"v": "${memory.session.absent_key | default(\"fb\")}"},
            adapter=FailingReadMemoryAdapter(),
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "runtime.memory.backend_unavailable")
        self.assertEqual(invoker.requests, [])

    # ── ABS-10/11: chains and typed fallbacks over absence ─────────────────

    def test_abs_10_chain_order_after_default(self) -> None:
        result, invoker = self._run(
            {"v": "${memory.session.absent_key | default(\"fallback\") | upper}"}
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(invoker.requests[0].arguments["v"], "FALLBACK")
        metadata = self._resolved_metadata(result)
        self.assertEqual(
            metadata["transformation"]["filters"],
            [{"name": "default", "args": ["fallback"]}, {"name": "upper", "args": []}],
        )
        self.assertEqual(metadata["transformation"]["input_type"], "absent")

    def test_abs_11_typed_numeric_fallback(self) -> None:
        result, invoker = self._run({"v": "${memory.session.absent_key | default(42)}"})
        self.assertEqual(result.status, "success")
        self.assertEqual(invoker.requests[0].arguments["v"], 42)
        self.assertIsInstance(invoker.requests[0].arguments["v"], int)
        metadata = self._resolved_metadata(result)
        self.assertEqual(metadata["transformation"]["output_type"], "int")

    # ── ABS-12: replay-stable absence decisions ────────────────────────────

    def test_abs_12_replay_identical_event_ids(self) -> None:
        result_a, _ = self._run({"v": "${memory.session.absent_key | default(\"fb\")}"})
        result_b, _ = self._run({"v": "${memory.session.absent_key | default(\"fb\")}"})
        self.assertEqual(result_a.status, "success")
        self.assertEqual(
            [e["event_id"] for e in result_a.events],
            [e["event_id"] for e in result_b.events],
        )
        self.assertEqual(self._resolved_metadata(result_a), self._resolved_metadata(result_b))

    # ── Sentinel negative paths (commission §5.4) ──────────────────────────

    def test_missing_whole_marker_typed_none_carriage(self) -> None:
        result, invoker = self._run({"v": "${memory.session.absent_key}"})
        self.assertEqual(result.status, "success")
        self.assertIsNone(invoker.requests[0].arguments["v"])
        metadata = self._resolved_metadata(result)
        self._absence_metadata(metadata, scope="session", key="absent_key", reference="memory.session.absent_key")
        self.assertNotIn("transformation", metadata)

    def test_missing_embedded_marker_fails_loudly(self) -> None:
        result, invoker = self._run({"v": "x ${memory.session.absent_key} y"})
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.interpolation.absent_value")
        self.assertEqual(invoker.requests, [])

    def test_unsupported_filter_on_missing_fails(self) -> None:
        result, invoker = self._run({"v": "${memory.session.absent_key | upper}"})
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.interpolation.absent_value")
        self.assertEqual(result.errors[0]["metadata"]["filter"], "upper")
        self.assertEqual(invoker.requests, [])

    def test_default_arity_failures(self) -> None:
        for marker in ("${memory.session.absent_key | default()}", "${memory.session.absent_key | default(\"a\", \"b\")}"):
            with self.subTest(marker=marker):
                result, invoker = self._run({"v": marker})
                self.assertEqual(result.status, "error")
                self.assertEqual(result.errors[0]["code"], "binding.interpolation.invalid_arguments")
                self.assertEqual(result.errors[0]["metadata"]["filter"], "default")
                self.assertEqual(invoker.requests, [])

    # ── Reference structure and field paths ────────────────────────────────

    def test_short_reference_unresolved_path(self) -> None:
        result, invoker = self._run({"v": "${memory.session}"})
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.reference.unresolved_path")
        self.assertEqual(result.errors[0]["metadata"]["reference"], "memory.session")
        self.assertEqual(invoker.requests, [])

    def test_field_path_miss_fails(self) -> None:
        backend = self._backend()
        self._write("profile", {"name": "calum"}, backend=backend)
        result, invoker = self._run({"v": "${memory.session.profile.organisation}"}, backend=backend)
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.reference.unresolved_path")
        self.assertEqual(invoker.requests, [])

    def test_field_path_hit_preserves_type(self) -> None:
        backend = self._backend()
        self._write("profile", {"name": "calum"}, backend=backend)
        result, invoker = self._run({"v": "${memory.session.profile.name | upper}"}, backend=backend)
        self.assertEqual(result.status, "success")
        self.assertEqual(invoker.requests[0].arguments["v"], "CALUM")
        metadata = self._resolved_metadata(result)
        self.assertEqual(metadata["transformation"]["output_type"], "str")

    # ── MEM subset at executor level ───────────────────────────────────────

    def test_mem_01_02_write_then_read_round_trip(self) -> None:
        backend = self._backend()
        self._write("k1", {"saved": True}, backend=backend)
        result, invoker = self._run({"v": "${memory.session.k1}"}, backend=backend)
        self.assertEqual(result.status, "success")
        self.assertEqual(json.loads(json.dumps(dict(invoker.requests[0].arguments["v"]))), {"saved": True})
        # The marker read executes through the governed memory-operation
        # pathway with canonical trace ordering.
        memory_event_kinds = [e["event_kind"] for e in result.events if e["event_kind"].startswith("memory_")]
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

    def test_mem_06_refusal_skips_adapter(self) -> None:
        counting = CountingMemoryAdapter(self._adapter())
        governance = RefusingMemoryGovernance()
        governance.force_block = True
        result, invoker = self._run(
            {"v": "${memory.session.k1}"},
            adapter=counting,
            governance=governance,
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "runtime.policy.memory_scope_disallowed")
        self.assertEqual(counting.read_calls, 0)
        self.assertEqual(invoker.requests, [])
        kinds = [e["event_kind"] for e in result.events]
        self.assertNotIn("binding_resolved", kinds)

    def test_mem_13_retrieval_without_write_does_not_mutate(self) -> None:
        backend = self._backend()
        result, invoker = self._run({"v": "${memory.session.absent_key}"}, backend=backend)
        self.assertEqual(result.status, "success")
        self.assertIsNone(invoker.requests[0].arguments["v"])
        self.assertEqual(backend.data["session"], {})

    def test_scalar_round_trip_value_mode_and_records(self) -> None:
        """WS3-D (g) evidence: scalar writes round-trip without corruption."""
        backend = self._backend()
        self._write("answer", 42, backend=backend)
        # Value mode: the memory. root carriages the true stored scalar.
        result, invoker = self._run({"v": "${memory.session.answer}"}, backend=backend)
        self.assertEqual(result.status, "success")
        self.assertEqual(invoker.requests[0].arguments["v"], 42)
        self.assertIsInstance(invoker.requests[0].arguments["v"], int)
        # Records mode: the memory_read binding exposes the scalar envelope.
        executor = self._executor(adapter=self._adapter(backend))
        stage = ExecutableStage(
            stage_id="terminal-1",
            stage_kind="terminal",
            payload={
                "output_bindings": {
                    "read": {"source": "memory_read", "scope": "session", "query": {"key": "answer"}},
                }
            },
        )
        binding_result = executor.execute(
            self._context(),
            self._plan(stage),
            RuntimeState(current_stage_id="terminal-1"),
            "terminal-1",
        )
        self.assertEqual(binding_result.status, "success")
        self.assertEqual(binding_result.outputs["read"]["records"], [{"value": 42}])


if __name__ == "__main__":
    unittest.main()
