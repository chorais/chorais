"""Expansion determinism and ordering pass for X.5.2.6."""

from __future__ import annotations

from typing import Any, Mapping

from chorais.scena.expansion.context import ExpansionContext
from chorais.scena.expansion.errors import ExpansionError
from chorais.scena.expansion.model import ExpandedMetadata, ExpandedStage, ExpandedTransition
from chorais.scena.expansion.trace import (
    ExpansionApplicationTrace,
    InheritanceTrace,
    OverlayApplicationTrace,
    TraceEvent,
)


def _sort_nested(value: Any) -> Any:
    if isinstance(value, Mapping):
        return {k: _sort_nested(value[k]) for k in sorted(value.keys(), key=lambda i: str(i))}
    if isinstance(value, list):
        return [_sort_nested(item) for item in value]
    if isinstance(value, tuple):
        return [_sort_nested(item) for item in value]
    return value


def _stage_sort_key(stage: ExpandedStage) -> tuple[int, str, str, str]:
    # WU-2 §2.2 (S8): authored source_order is the semantics-bearing key;
    # name/type/path are deterministic tie-breaks only.
    return (stage.source_order, stage.name, stage.type, stage.origin.semantic_path or "")


def _transition_sort_key(transition: ExpandedTransition) -> tuple[int, str, str, str]:
    # WU-2 §2.2 (S8): authored source_order is the semantics-bearing key;
    # (from_, to) and origin path are deterministic tie-breaks only.
    return (transition.source_order, transition.from_, transition.to, transition.origin.semantic_path or "")


def _severity_rank(severity: str) -> int:
    order = {"error": 0, "warning": 1}
    return order.get(severity, 99)


def _error_sort_key(error: ExpansionError) -> tuple[int, str, str, str, str]:
    return (
        _severity_rank(error.severity),
        error.semantic_path or "",
        error.ast_path or "",
        error.code,
        error.message,
    )


def _normalized_details(details: Mapping[str, Any]) -> dict[str, Any]:
    return _sort_nested(dict(details))


def _trace_sort_key(event: TraceEvent) -> tuple[str, str, str]:
    details_str = repr(_normalized_details(event.details))
    return (event.kind, event.target_path, details_str)


def _normalized_trace_event(event: TraceEvent) -> TraceEvent:
    details = _normalized_details(event.details)
    if isinstance(event, OverlayApplicationTrace):
        return OverlayApplicationTrace(
            kind=event.kind,
            target_path=event.target_path,
            details=details,
            overlay_name=event.overlay_name,
            target_stage=event.target_stage,
        )
    if isinstance(event, ExpansionApplicationTrace):
        return ExpansionApplicationTrace(
            kind=event.kind,
            target_path=event.target_path,
            details=details,
            expansion_name=event.expansion_name,
            target_stage=event.target_stage,
        )
    if isinstance(event, InheritanceTrace):
        return InheritanceTrace(
            kind=event.kind,
            target_path=event.target_path,
            details=details,
            from_path=event.from_path,
            to_path=event.to_path,
        )
    return TraceEvent(kind=event.kind, target_path=event.target_path, details=details)


class ExpansionDeterminismPass:
    name = "expansion_determinism"

    def run(self, ctx: ExpansionContext) -> None:
        self._normalize_metadata(ctx)
        self._sort_stages(ctx)
        self._sort_transitions(ctx)
        self._sort_trace(ctx)
        self._sort_errors(ctx)

    def _normalize_metadata(self, ctx: ExpansionContext) -> None:
        if ctx.scena_metadata is not None:
            ctx.scena_metadata = ExpandedMetadata(
                values=_sort_nested(dict(ctx.scena_metadata.values)),
                origin=ctx.scena_metadata.origin,
            )

        for name in sorted(ctx.stage_index.keys()):
            stage = ctx.stage_index[name]
            normalized = ExpandedStage(
                name=stage.name,
                type=stage.type,
                config=dict(stage.config),
                metadata=ExpandedMetadata(
                    values=_sort_nested(dict(stage.metadata.values)),
                    origin=stage.metadata.origin,
                ),
                origin=stage.origin,
                index=stage.index,
                source_order=stage.source_order,
            )
            ctx.set_stage(normalized)

        for key in sorted(ctx.transition_index.keys()):
            transition = ctx.transition_index[key]
            normalized = ExpandedTransition(
                from_=transition.from_,
                to=transition.to,
                condition=transition.condition,
                kind=transition.kind,
                metadata=ExpandedMetadata(
                    values=_sort_nested(dict(transition.metadata.values)),
                    origin=transition.metadata.origin,
                ),
                origin=transition.origin,
                index=transition.index,
                source_order=transition.source_order,
            )
            ctx.set_transition(normalized)

    def _sort_stages(self, ctx: ExpansionContext) -> None:
        sorted_stages = sorted(ctx.stage_index.values(), key=_stage_sort_key)
        updated: dict[str, ExpandedStage] = {}
        for idx, stage in enumerate(sorted_stages):
            updated_stage = ExpandedStage(
                name=stage.name,
                type=stage.type,
                config=dict(stage.config),
                metadata=stage.metadata,
                origin=stage.origin,
                index=idx,
                source_order=stage.source_order,
            )
            updated[updated_stage.name] = updated_stage
        ctx.stage_index = updated

    def _sort_transitions(self, ctx: ExpansionContext) -> None:
        sorted_transitions = sorted(ctx.transition_index.values(), key=_transition_sort_key)
        updated: dict[tuple[str, str], ExpandedTransition] = {}
        for idx, transition in enumerate(sorted_transitions):
            updated_transition = ExpandedTransition(
                from_=transition.from_,
                to=transition.to,
                condition=transition.condition,
                kind=transition.kind,
                metadata=transition.metadata,
                origin=transition.origin,
                index=idx,
                source_order=transition.source_order,
            )
            updated[(updated_transition.from_, updated_transition.to)] = updated_transition
        ctx.transition_index = updated

    def _sort_trace(self, ctx: ExpansionContext) -> None:
        events = [_normalized_trace_event(event) for event in ctx.trace.events]
        ctx.trace = ctx.trace.__class__(events=tuple(sorted(events, key=_trace_sort_key)))

    def _sort_errors(self, ctx: ExpansionContext) -> None:
        ctx.errors = list(sorted(ctx.errors, key=_error_sort_key))


__all__ = ["ExpansionDeterminismPass"]
