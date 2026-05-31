from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Mapping

from .runtime_classes import RuntimeState, to_canonical_dict


@dataclass(frozen=True, slots=True)
class PredicateDebugInfo:
    predicate_id: str
    input: dict[str, Any]
    output: bool
    diagnostics: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True, slots=True)
class GovernanceDebugInfo:
    layer: str
    decision: dict[str, Any]
    canonical_errors: list[dict[str, Any]] = field(default_factory=list)


@dataclass(frozen=True, slots=True)
class ToolInvocationDebugInfo:
    tool_id: str
    provider_id: str
    arguments_before_redaction: dict[str, Any]
    arguments_after_redaction: dict[str, Any]


@dataclass(frozen=True, slots=True)
class MemoryOperationDebugInfo:
    operation: str
    scope: str
    payload_before_redaction: dict[str, Any]
    payload_after_redaction: dict[str, Any]


@dataclass(frozen=True, slots=True)
class RuntimeLoopDebugSnapshot:
    stage_id: str
    logical_time: int
    state_snapshot: dict[str, Any]
    predicate_evaluations: list[PredicateDebugInfo] = field(default_factory=list)
    governance_decisions: list[GovernanceDebugInfo] = field(default_factory=list)
    tool_invocation_previews: list[ToolInvocationDebugInfo] = field(default_factory=list)
    memory_operation_previews: list[MemoryOperationDebugInfo] = field(default_factory=list)
    routing_decision: dict[str, Any] | None = None


@dataclass(slots=True)
class _MutableStageDebugSnapshot:
    stage_id: str
    logical_time: int
    state_snapshot: dict[str, Any]
    predicate_evaluations: list[PredicateDebugInfo] = field(default_factory=list)
    governance_decisions: list[GovernanceDebugInfo] = field(default_factory=list)
    tool_invocation_previews: list[ToolInvocationDebugInfo] = field(default_factory=list)
    memory_operation_previews: list[MemoryOperationDebugInfo] = field(default_factory=list)
    routing_decision: dict[str, Any] | None = None


@dataclass(slots=True)
class RuntimeLoopDebugCollector:
    enabled: bool = False
    _active_stage: str | None = None
    _by_stage: dict[str, _MutableStageDebugSnapshot] = field(default_factory=dict)
    _snapshots: list[RuntimeLoopDebugSnapshot] = field(default_factory=list)

    def start_stage(self, stage_id: str, logical_time: int, state: RuntimeState) -> None:
        if not self.enabled:
            return
        self._active_stage = stage_id
        self._by_stage[stage_id] = _MutableStageDebugSnapshot(
            stage_id=stage_id,
            logical_time=int(logical_time),
            state_snapshot=self._state_snapshot(state),
        )

    def finish_stage(self, stage_id: str) -> None:
        if not self.enabled:
            return
        stage = self._by_stage.pop(stage_id, None)
        if stage is None:
            return
        self._snapshots.append(
            RuntimeLoopDebugSnapshot(
                stage_id=stage.stage_id,
                logical_time=stage.logical_time,
                state_snapshot=self._canonical(stage.state_snapshot),
                predicate_evaluations=list(stage.predicate_evaluations),
                governance_decisions=list(stage.governance_decisions),
                tool_invocation_previews=list(stage.tool_invocation_previews),
                memory_operation_previews=list(stage.memory_operation_previews),
                routing_decision=self._canonical(stage.routing_decision) if stage.routing_decision is not None else None,
            )
        )
        if self._active_stage == stage_id:
            self._active_stage = None

    def set_routing_decision(self, stage_id: str, payload: Mapping[str, Any] | None) -> None:
        stage = self._stage(stage_id)
        if stage is None:
            return
        stage.routing_decision = self._canonical(dict(payload)) if isinstance(payload, Mapping) else None

    def on_predicate_evaluated(self, payload: Mapping[str, Any]) -> None:
        stage_id = str(payload.get("stage_id") or "")
        stage = self._stage(stage_id)
        if stage is None:
            return
        stage.predicate_evaluations.append(
            PredicateDebugInfo(
                predicate_id=str(payload.get("predicate_id") or ""),
                input=self._canonical(dict(payload.get("input") or {})),
                output=bool(payload.get("output", False)),
                diagnostics=self._canonical(dict(payload.get("diagnostics") or {})),
            )
        )

    def on_governance_decision(self, payload: Mapping[str, Any]) -> None:
        stage_id = str(payload.get("stage_id") or "")
        stage = self._stage(stage_id)
        if stage is None:
            return

        stage.governance_decisions.append(
            GovernanceDebugInfo(
                layer=str(payload.get("layer") or ""),
                decision=self._canonical(dict(payload.get("decision") or {})),
                canonical_errors=[
                    self._canonical(dict(item))
                    for item in payload.get("canonical_errors", [])
                    if isinstance(item, Mapping)
                ],
            )
        )

        tool_preview = payload.get("tool_preview")
        if isinstance(tool_preview, Mapping):
            stage.tool_invocation_previews.append(
                ToolInvocationDebugInfo(
                    tool_id=str(tool_preview.get("tool_id") or ""),
                    provider_id=str(tool_preview.get("provider_id") or ""),
                    arguments_before_redaction=self._canonical(dict(tool_preview.get("before") or {})),
                    arguments_after_redaction=self._canonical(dict(tool_preview.get("after") or {})),
                )
            )

        memory_preview = payload.get("memory_preview")
        if isinstance(memory_preview, Mapping):
            stage.memory_operation_previews.append(
                MemoryOperationDebugInfo(
                    operation=str(memory_preview.get("operation") or ""),
                    scope=str(memory_preview.get("scope") or ""),
                    payload_before_redaction=self._canonical(dict(memory_preview.get("before") or {})),
                    payload_after_redaction=self._canonical(dict(memory_preview.get("after") or {})),
                )
            )

    def snapshots(self) -> list[RuntimeLoopDebugSnapshot]:
        if not self.enabled:
            return []
        return list(self._snapshots)

    def _stage(self, stage_id: str) -> _MutableStageDebugSnapshot | None:
        if not self.enabled:
            return None
        if stage_id and stage_id in self._by_stage:
            return self._by_stage[stage_id]
        if self._active_stage and self._active_stage in self._by_stage:
            return self._by_stage[self._active_stage]
        return None

    def _state_snapshot(self, state: RuntimeState) -> dict[str, Any]:
        snapshot = {
            "current_stage_id": str(state.current_stage_id),
            "logical_time": int(state.logical_time),
            "stage_counter": int(state.stage_counter),
            "tool_invocation_counter": int(state.tool_invocation_counter),
            "recursion_depth": int(state.recursion_depth),
            "terminated": bool(state.terminated),
            "accumulated_output_keys": sorted(str(key) for key in state.accumulated_outputs.keys()),
            "memory_delta_stage_ids": sorted(str(key) for key in state.memory_deltas.keys()),
            "stage_local_keys": sorted(str(key) for key in state.stage_locals.keys()),
        }
        return self._canonical(snapshot)

    def _canonical(self, payload: Any) -> dict[str, Any]:
        if isinstance(payload, Mapping):
            return to_canonical_dict({"value": dict(payload)})["value"]
        return to_canonical_dict({"value": payload})


__all__ = [
    "GovernanceDebugInfo",
    "MemoryOperationDebugInfo",
    "PredicateDebugInfo",
    "RuntimeLoopDebugCollector",
    "RuntimeLoopDebugSnapshot",
    "ToolInvocationDebugInfo",
]