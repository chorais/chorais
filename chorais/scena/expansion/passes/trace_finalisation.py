"""Trace finalisation pass for X.5.2.7."""

from __future__ import annotations

from typing import Any, Mapping

from chorais.scena.expansion.context import ExpansionContext
from chorais.scena.expansion.trace import TraceEvent, ExpansionTrace

_GROUP_ORDER = {
    "overlay": 0,
    "expansion": 1,
    "inheritance": 2,
    "metadata": 3,
    "cycle": 4,
}

_CANONICAL_KINDS = {
    "overlay_application": "overlay_application",
    "expansion_application": "expansion_application",
    "inheritance_application": "inheritance_application",
    "metadata_resolution": "metadata_resolution",
    "expansion_cycle_detected": "expansion_cycle_detected",
}


def _sort_nested(value: Any) -> Any:
    if isinstance(value, Mapping):
        return {k: _sort_nested(value[k]) for k in sorted(value.keys(), key=lambda i: str(i))}
    if isinstance(value, list):
        return [_sort_nested(item) for item in value]
    if isinstance(value, tuple):
        return [_sort_nested(item) for item in value]
    return value


def _group_for_kind(kind: str) -> str:
    if kind == "overlay_application":
        return "overlay"
    if kind == "expansion_application":
        return "expansion"
    if kind == "inheritance_application":
        return "inheritance"
    if kind == "metadata_resolution":
        return "metadata"
    if kind == "expansion_cycle_detected":
        return "cycle"
    return "metadata"


def _event_details_signature(details: Mapping[str, Any]) -> str:
    return repr(_sort_nested(dict(details)))


class TraceFinalisationPass:
    name = "trace_finalisation"

    def run(self, ctx: ExpansionContext) -> None:
        normalized: list[TraceEvent] = [self._normalise_event(ctx, event) for event in ctx.trace.events]

        normalized.sort(key=self._trace_sort_key)

        deduped: list[TraceEvent] = []
        seen: set[tuple[str, str, str]] = set()
        for event in normalized:
            sig = (event.kind, event.target_path, _event_details_signature(event.details))
            if sig in seen:
                continue
            seen.add(sig)
            deduped.append(event)

        ctx.trace = ExpansionTrace(events=tuple(deduped))

    def _normalise_event(self, ctx: ExpansionContext, event: TraceEvent) -> TraceEvent:
        canonical_kind = _CANONICAL_KINDS.get(event.kind, "metadata_resolution")
        target_path = self._canonical_target_path(ctx, event.target_path or "scena")
        if canonical_kind == "expansion_cycle_detected" and target_path.startswith("::"):
            target_path = "scena.metadata"
        details = _sort_nested(dict(event.details)) if event.details else {}

        overlay_name = getattr(event, "overlay_name", None)
        expansion_name = getattr(event, "expansion_name", None)
        target_stage = getattr(event, "target_stage", None)
        from_path = getattr(event, "from_path", None)
        to_path = getattr(event, "to_path", None)

        details["overlay_name"] = overlay_name
        details["expansion_name"] = expansion_name
        details["target_stage"] = target_stage
        details["from_path"] = from_path
        details["to_path"] = to_path
        group = _group_for_kind(canonical_kind)
        details["group"] = group

        semantic_context = self._semantic_context_for_target(ctx, target_path)
        details["semantic_context"] = semantic_context

        if canonical_kind == "expansion_application" and isinstance(target_stage, str) and target_stage:
            target_path = f"stages.{target_stage}"
            semantic_context = self._semantic_context_for_target(ctx, target_path)
            details["semantic_context"] = semantic_context

        ast_path = getattr(event, "ast_path", None)
        if ast_path is None and target_path.startswith("stages."):
            stage_name = target_path.split(".", 2)[1]
            stage = ctx.stage_index.get(stage_name)
            if stage is not None:
                ast_path = stage.origin.ast_path
        if ast_path is None and target_path.startswith("transitions."):
            tail = target_path[len("transitions.") :]
            if "->" in tail:
                left, right = tail.split("->", 1)
                transition = ctx.transition_index.get((left, right))
                if transition is not None:
                    ast_path = transition.origin.ast_path

        origin = getattr(event, "origin", None)
        if origin is None:
            if overlay_name:
                origin = str(overlay_name)
            elif expansion_name:
                origin = str(expansion_name)
            elif from_path or to_path:
                origin = "inheritance"

        details["origin"] = origin

        if canonical_kind == "expansion_cycle_detected":
            cycle_paths = details.get("cycle_paths")
            if not isinstance(cycle_paths, list):
                cycle_paths = []
            details["cycle_paths"] = sorted(str(item) for item in cycle_paths)
            details["cycle_kind"] = details.get("kind") if details.get("kind") in ("dependency", "structural") else None

        details = _sort_nested(details)
        return TraceEvent(
            kind=canonical_kind,
            target_path=target_path,
            group=group,
            ast_path=ast_path,
            origin=origin,
            semantic_context=semantic_context,
            details=details,
        )

    def _canonical_target_path(self, ctx: ExpansionContext, target_path: str) -> str:
        if target_path == "scena.metadata":
            return target_path

        if target_path.startswith("stages."):
            stage_name = target_path.split(".", 2)[1] if "." in target_path else target_path[7:]
            has_macro_suffix = ".uses." in target_path or ".expansion" in target_path
            if stage_name in ctx.stage_index and not has_macro_suffix:
                return target_path

        if target_path.startswith("transitions."):
            tail = target_path[len("transitions.") :]
            if "->" in tail:
                left, right = tail.split("->", 1)
                if (left, right) in ctx.transition_index:
                    return target_path

        transition_sources = sorted(
            (
                (transition.origin.semantic_path, transition.from_, transition.to)
                for transition in ctx.transition_index.values()
                if transition.origin.semantic_path
            ),
            key=lambda item: len(str(item[0])),
            reverse=True,
        )
        for source, from_stage, to_stage in transition_sources:
            if target_path.startswith(source):
                suffix = target_path[len(source) :]
                return f"transitions.{from_stage}->{to_stage}{suffix}"

        stage_sources = sorted(
            (
                (stage.origin.semantic_path, stage.name)
                for stage in ctx.stage_index.values()
                if stage.origin.semantic_path
            ),
            key=lambda item: len(str(item[0])),
            reverse=True,
        )
        for source, stage_name in stage_sources:
            if target_path.startswith(source):
                suffix = target_path[len(source) :]
                return f"stages.{stage_name}{suffix}"

        return target_path

    def _semantic_context_for_target(self, ctx: ExpansionContext, target_path: str) -> dict[str, Any]:
        if target_path.startswith("stages."):
            stage_name = target_path.split(".", 2)[1] if "." in target_path else target_path[7:]
            stage = ctx.stage_index.get(stage_name)
            if stage is not None:
                return {
                    "entity": "stage",
                    "name": stage.name,
                    "stage_type": stage.type,
                    "expansions": list(stage.origin.expansions),
                    "overlays": list(stage.origin.overlays),
                    "inherited_from": list(stage.origin.inherited_from),
                    "metadata_keys": sorted(dict(stage.metadata.values).keys()),
                }

        if target_path.startswith("transitions."):
            tail = target_path[len("transitions.") :]
            if "->" in tail:
                left, right = tail.split("->", 1)
                key = (left, right)
                transition = ctx.transition_index.get(key)
                if transition is not None:
                    return {
                        "entity": "transition",
                        "from": transition.from_,
                        "to": transition.to,
                        "expansions": list(transition.origin.expansions),
                        "overlays": list(transition.origin.overlays),
                        "inherited_from": list(transition.origin.inherited_from),
                        "metadata_keys": sorted(dict(transition.metadata.values).keys()),
                    }

        if target_path == "scena.metadata":
            values = dict(ctx.scena_metadata.values) if ctx.scena_metadata else {}
            return {
                "entity": "scena",
                "name": ctx.validated.name,
                "metadata_keys": sorted(values.keys()),
            }

        return {"entity": "unknown", "path": target_path}

    def _trace_sort_key(self, event: TraceEvent) -> tuple[int, str, str, str, str]:
        details = dict(event.details)
        group = str(event.group or details.get("group") or "metadata")
        origin = str(event.origin or "")
        return (
            _GROUP_ORDER.get(group, 99),
            event.target_path,
            event.kind,
            _event_details_signature(details),
            origin,
        )


__all__ = ["TraceFinalisationPass"]
