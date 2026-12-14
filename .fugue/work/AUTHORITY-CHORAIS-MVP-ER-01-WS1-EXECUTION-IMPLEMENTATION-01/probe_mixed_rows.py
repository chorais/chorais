"""Probe: tool-stage mixed-row loud fix (3b-companion, I-7).

Verifies, against `chorais.runtime.stage_executor.DefaultStageExecutor`:

A. tool-anchored stage holding ONLY non-tool invocation rows (with tool_ids)
   fails loudly — previously the empty fallback executed the synthetic
   tool_ids while authored persona rows silently vanished.
B. same without tool_ids fails loudly — previously silent success with
   zero execution (empty fallback, empty tool_ids).
C. tool-anchored stage holding tool rows still executes them (recording
   invoker is called, mixed loud check does not over-fire).
D. tool_ids-only config (pre-carriage contract) still executes.
"""

from __future__ import annotations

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
    def __init__(self) -> None:
        self.calls: list[tuple[str, dict]] = []

    def invoke(self, request, *, context=None, state=None):
        self.calls.append((request.tool_id, dict(request.arguments)))
        return ToolInvocationResult(tool_id=request.tool_id, status="success", payload={"ok": True})


def _context() -> PersonaRuntimeContext:
    return PersonaRuntimeContext(
        persona_id="Persona@Test",
        correlation_id="corr-1",
        governance_profile_id="gov-default",
        capability_profile=CapabilityProfile(tools=("t1",), providers=("openai",), memory_scopes=("session",)),
        provider_registry_ref="providers:v1",
        randomness_seed="seed-1",
        runtime_clock=RuntimeClock(logical_time=0),
        trace_id="trace-1",
        governance_metadata={"max_stages_executed": 10},
    )


def _plan(stage: ExecutableStage) -> ExecutablePlan:
    return ExecutablePlan(
        entry_stage_id=stage.stage_id,
        stages_by_id={stage.stage_id: stage},
        transition_graph={stage.stage_id: ()},
        stage_policies={},
        tool_policies={},
    )


def _run(payload: dict) -> tuple:
    invoker = RecordingToolInvoker()
    executor = DefaultStageExecutor(
        tool_invoker=invoker,
        memory_adapter=None,
        predicate_evaluator=None,
    )
    stage = ExecutableStage(stage_id="stage_T", stage_kind="tool", payload=payload)
    result = executor.execute(_context(), _plan(stage), RuntimeState(current_stage_id="stage_T"), "stage_T")
    return result, invoker


def _errors_of(result):
    return [getattr(e, "code", e.get("code") if isinstance(e, dict) else "?") for e in (result.errors or ())]


# A: only non-tool rows, tool_ids present
result, invoker = _run({"tool_ids": ("t1",), "invocations": [{"kind": "persona", "target": "Persona@X"}]})
assert result.status == "error", f"A status={result.status}"
codes = _errors_of(result)
assert "runtime.stage.invocations_unexecuted" in codes, f"A codes={codes}"
assert invoker.calls == [], f"A invoker called: {invoker.calls}"
msg = result.errors[0]["message"] if isinstance(result.errors[0], dict) else result.errors[0].message
assert "persona" in msg, msg
print("A PASS: non-tool-only rows (with tool_ids) fail loudly before execution")

# B: only non-tool rows, no tool_ids — previously silent success
result, invoker = _run({"invocations": [{"kind": "cluster", "target": "Cluster@X"}]})
assert result.status == "error", f"B status={result.status}"
assert "runtime.stage.invocations_unexecuted" in _errors_of(result), f"B codes={_errors_of(result)}"
assert invoker.calls == []
print("B PASS: non-tool-only rows (no tool_ids) fail loudly — silent-success gap closed")

# C: tool rows still execute through the recording invoker
result, invoker = _run({"tool_ids": ("t1",), "invocations": [{"kind": "tool", "target": "t1", "arguments": {"q": 1}}]})
assert result.status == "success", f"C status={result.status} errors={result.errors}"
assert invoker.calls == [("t1", {"q": 1})], f"C invoker calls={invoker.calls}"
print("C PASS: tool rows execute normally")

# D: pre-carriage tool_ids-only contract still executes
result, invoker = _run({"tool_ids": ("t1",)})
assert result.status == "success", f"D status={result.status} errors={result.errors}"
assert invoker.calls == [("t1", {})]
print("D PASS: synthetic tool_ids-only contract preserved")

print("MIXED-ROW PROBE: ALL PASS")
