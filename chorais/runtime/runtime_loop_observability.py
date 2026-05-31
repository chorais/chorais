from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Mapping, Protocol

from .runtime_classes import NextStep, PersonaRuntimeContext, RuntimeState, StageResult, to_canonical_dict


@dataclass(frozen=True, slots=True)
class RuntimeObservabilityReport:
    total_stages_executed: int
    total_tool_invocations: int
    total_memory_operations: int
    policy_violations: int
    routing_decisions: int
    termination_reason: str | None
    logical_time_end: int
    diagnostics: dict[str, Any] = field(default_factory=dict)


class RuntimeLoopObserverProtocol(Protocol):
    def on_loop_start(self, context: PersonaRuntimeContext, plan: Any, state: RuntimeState) -> None:
        ...

    def on_stage_start(self, stage_id: str, state: RuntimeState) -> None:
        ...

    def on_stage_end(self, stage_id: str, stage_result: StageResult, state: RuntimeState) -> None:
        ...

    def on_routing_decision(self, stage_id: str, next_step: NextStep, state: RuntimeState) -> None:
        ...

    def on_loop_termination(self, termination_reason: str | None, state: RuntimeState) -> None:
        ...

    def build_report(self, state: RuntimeState) -> RuntimeObservabilityReport:
        ...


@dataclass(slots=True)
class DefaultRuntimeLoopObserver:
    stages_started: int = 0
    stages_ended: int = 0
    total_tool_invocations: int = 0
    total_memory_operations: int = 0
    policy_violations: int = 0
    routing_decisions: int = 0
    termination_reason: str | None = None
    _last_tool_counter: int = 0
    diagnostics: dict[str, Any] = field(default_factory=dict)

    def on_loop_start(self, context: PersonaRuntimeContext, plan: Any, state: RuntimeState) -> None:
        self.stages_started = 0
        self.stages_ended = 0
        self.total_tool_invocations = 0
        self.total_memory_operations = 0
        self.policy_violations = 0
        self.routing_decisions = 0
        self.termination_reason = None
        self._last_tool_counter = int(state.tool_invocation_counter)
        self.diagnostics = {
            "entry_stage_id": getattr(plan, "entry_stage_id", ""),
            "initial_logical_time": int(state.logical_time),
            "stage_status_counts": {},
            "stage_metrics": {},
        }

    def on_stage_start(self, stage_id: str, state: RuntimeState) -> None:
        self.stages_started += 1

    def on_stage_end(self, stage_id: str, stage_result: StageResult, state: RuntimeState) -> None:
        self.stages_ended += 1

        tool_delta = max(0, int(state.tool_invocation_counter) - self._last_tool_counter)
        self._last_tool_counter = int(state.tool_invocation_counter)
        self.total_tool_invocations += tool_delta

        memory_ops = self._count_memory_ops(stage_result.events)
        policy_violations = sum(1 for event in stage_result.events if event.get("event_kind") == "policy_violation")
        self.total_memory_operations += memory_ops
        self.policy_violations += policy_violations

        status = str(stage_result.status)
        status_counts = self.diagnostics.get("stage_status_counts")
        if isinstance(status_counts, Mapping):
            updated = dict(status_counts)
            updated[status] = int(updated.get(status, 0)) + 1
            self.diagnostics["stage_status_counts"] = updated

        stage_metrics = self.diagnostics.get("stage_metrics")
        if isinstance(stage_metrics, Mapping):
            updated_metrics = dict(stage_metrics)
            updated_metrics[stage_id] = {
                "status": status,
                "tool_invocations": tool_delta,
                "memory_operations": memory_ops,
                "policy_violations": policy_violations,
            }
            self.diagnostics["stage_metrics"] = updated_metrics

    def on_routing_decision(self, stage_id: str, next_step: NextStep, state: RuntimeState) -> None:
        self.routing_decisions += 1

    def on_loop_termination(self, termination_reason: str | None, state: RuntimeState) -> None:
        self.termination_reason = termination_reason

    def build_report(self, state: RuntimeState) -> RuntimeObservabilityReport:
        return RuntimeObservabilityReport(
            total_stages_executed=self.stages_ended,
            total_tool_invocations=self.total_tool_invocations,
            total_memory_operations=self.total_memory_operations,
            policy_violations=self.policy_violations,
            routing_decisions=self.routing_decisions,
            termination_reason=self.termination_reason,
            logical_time_end=int(state.logical_time),
            diagnostics=self._canonical_payload(self.diagnostics),
        )

    def _count_memory_ops(self, events: list[dict[str, Any]]) -> int:
        modern = sum(1 for event in events if event.get("event_kind") == "memory_operation_end")
        if modern > 0:
            return modern
        legacy_kinds = {"memory_read", "memory_write", "memory_search", "memory_delete"}
        return sum(1 for event in events if event.get("event_kind") in legacy_kinds)

    def _canonical_payload(self, payload: Mapping[str, Any]) -> dict[str, Any]:
        return to_canonical_dict({"value": payload})["value"]


__all__ = [
    "DefaultRuntimeLoopObserver",
    "RuntimeLoopObserverProtocol",
    "RuntimeObservabilityReport",
]
