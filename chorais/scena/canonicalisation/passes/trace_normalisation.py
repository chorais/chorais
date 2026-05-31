"""Trace normalisation pass for X.5.3.3."""

from __future__ import annotations

from datetime import datetime, timezone
import re
from typing import Any

from chorais.scena.canonical import CanonicalTraceEvent
from chorais.scena.canonicalisation.context import CanonicalisationContext
from chorais.scena.canonicalisation.metadata import normalise_metadata
from chorais.scena.canonicalisation.ordering import _trace_key
from chorais.scena.expansion.trace import TraceEvent


_CANONICAL_EVENT_REGISTRY: frozenset[str] = frozenset(
    {
        "stage_started",
        "stage_completed",
        "transition_fired",
        "error_raised",
        "overlay_application",
        "expansion_application",
        "inheritance_application",
        "metadata_resolution",
        "expansion_cycle_detected",
        "unknown_event",
    }
)
# GOVERNANCE-CONTROLLED: event registry and canonical trace shape are compatibility surface.


def _to_snake_case(value: str) -> str:
    """Convert arbitrary event labels to lowercase snake_case."""
    value = value.strip()
    value = re.sub(r"[\s\-\.]+", "_", value)
    value = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", value)
    value = re.sub(r"[^a-zA-Z0-9_]", "", value)
    value = re.sub(r"_+", "_", value)
    return value.lower().strip("_")


def _normalise_event_type(kind: str) -> str:
    """Normalise and validate event type against canonical registry."""
    candidate = _to_snake_case(kind)
    if not candidate:
        return "unknown_event"
    if candidate in _CANONICAL_EVENT_REGISTRY:
        return candidate
    return "unknown_event"


def _parse_timestamp(value: Any) -> datetime | None:
    """Parse supported timestamp representations into an aware UTC datetime."""
    if isinstance(value, datetime):
        if value.tzinfo is None:
            return value.replace(tzinfo=timezone.utc)
        return value.astimezone(timezone.utc)

    if isinstance(value, str):
        text = value.strip()
        if not text:
            return None
        # Accept trailing Z by translating into explicit UTC offset.
        if text.endswith("Z"):
            text = f"{text[:-1]}+00:00"
        try:
            parsed = datetime.fromisoformat(text)
        except ValueError:
            return None
        if parsed.tzinfo is None:
            return parsed.replace(tzinfo=timezone.utc)
        return parsed.astimezone(timezone.utc)

    return None


def _canonicalise_timestamp(raw_event: TraceEvent) -> str:
    """Canonical timestamp format: ISO-8601 UTC, millisecond precision, Z suffix."""
    raw_candidates = (
        raw_event.details.get("timestamp"),
        raw_event.semantic_context.get("timestamp") if raw_event.semantic_context else None,
    )
    dt: datetime | None = None
    for candidate in raw_candidates:
        dt = _parse_timestamp(candidate)
        if dt is not None:
            break

    if dt is None:
        dt = datetime(1970, 1, 1, tzinfo=timezone.utc)

    # Truncate to milliseconds for stable canonical representation.
    ms = (dt.microsecond // 1000) * 1000
    dt = dt.replace(microsecond=ms).astimezone(timezone.utc)
    return dt.strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z"


def _canonical_stage_id(raw_event: TraceEvent, stage_name_to_id: dict[str, str]) -> str:
    """Resolve canonical stage id for a raw trace event.

    Resolution order:
    1. details.target_stage
    2. semantic target path prefix `stages.<name>`
    3. fallback `stage_unknown`
    """
    target_stage = raw_event.details.get("target_stage")
    if isinstance(target_stage, str):
        name = target_stage.strip()
        if name in stage_name_to_id:
            return stage_name_to_id[name]

    if raw_event.target_path.startswith("stages."):
        suffix = raw_event.target_path.split(".", 1)[1]
        stage_name = suffix.split(".", 1)[0]
        if stage_name in stage_name_to_id:
            return stage_name_to_id[stage_name]

    return "stage_unknown"


def _canonical_details(raw_event: TraceEvent) -> dict[str, Any]:
    """Prune non-canonical trace fields and canonicalise details metadata."""
    payload: dict[str, Any] = {}

    # Governed carry-through from TraceEvent fields.
    payload["group"] = raw_event.group
    payload["target_path"] = raw_event.target_path
    payload["ast_path"] = raw_event.ast_path
    payload["origin"] = raw_event.origin
    payload["semantic_context"] = (
        dict(raw_event.semantic_context) if raw_event.semantic_context is not None else None
    )

    # Canonical detail fields from expansion trace subtypes.
    for key in ("overlay_name", "expansion_name", "target_stage", "from_path", "to_path"):
        if key in raw_event.details:
            payload[key] = raw_event.details[key]

    # Preserve user/event-specific details (including timestamp) via shared metadata normaliser.
    for key, value in raw_event.details.items():
        if key not in payload:
            payload[key] = value

    canonical_meta = normalise_metadata(payload)
    return dict(canonical_meta.values) if canonical_meta is not None else {}


class TraceNormalisationPass:
    """Canonical trace normalisation pass (X.5.3.3)."""

    name = "trace_normalisation"

    def run(self, ctx: CanonicalisationContext) -> None:
        """Transform expansion trace events into canonical trace events."""
        stage_name_to_id = {stage.name: stage.id for stage in ctx.canon_stage_index.values()}

        canon_events: list[CanonicalTraceEvent] = []
        for raw_event in ctx.expanded.trace.events:
            stage_id = _canonical_stage_id(raw_event, stage_name_to_id)
            event = _normalise_event_type(raw_event.kind)
            timestamp = _canonicalise_timestamp(raw_event)
            details = _canonical_details(raw_event)

            canon_events.append(
                CanonicalTraceEvent(
                    stage_id=stage_id,
                    event=event,
                    timestamp=timestamp,
                    details=details,
                )
            )

        canon_events.sort(key=_trace_key)
        # Merge any pre-formed canonical events (e.g. metadata decision events from
        # MetadataNormalisationPass, X.5.3.8) rather than replacing the full list.
        pre_formed = list(ctx.canon_trace)
        if pre_formed:
            canon_events.extend(pre_formed)
            canon_events.sort(key=_trace_key)
        ctx.canon_trace = canon_events


__all__ = [
    "TraceNormalisationPass",
    "_normalise_event_type",
    "_canonicalise_timestamp",
    "_canonical_stage_id",
    "_canonical_details",
]
