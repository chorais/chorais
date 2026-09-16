from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

from cognition.trace.model import Trace, TraceEntry, TraceModel
from cognition.ui.tui import format_timestamp, heading, render_table


def _load_json(path: Path) -> dict[str, Any]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise ValueError("trace payload must be a JSON object")
    return payload


def _hash_event(event: dict[str, Any]) -> str:
    encoded = json.dumps(event, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def load_trace(trace_ref: str) -> Trace:
    payload = _load_json(Path(trace_ref))
    events = payload.get("events", [])
    if not isinstance(events, list):
        raise ValueError("trace payload field 'events' must be a list")

    execution_id = str(payload.get("execution_id") or "trace-execution")
    model = TraceModel()

    for idx, raw in enumerate(events):
        if not isinstance(raw, dict):
            raise ValueError("trace event must be a JSON object")

        event_index = int(raw.get("event_index", idx))
        stage = str(raw.get("stage") or "unknown_stage")
        subsystem = str(raw.get("subsystem") or "unknown_subsystem")
        event_type = str(raw.get("event_type") or "unknown_event")
        event_payload = raw.get("payload", {})
        if not isinstance(event_payload, dict):
            event_payload = {"value": event_payload}
        event_payload.setdefault("execution_id", execution_id)

        deterministic = str(raw.get("determinism_hash") or _hash_event(raw))
        model.add_entry(
            TraceEntry(
                event_index=event_index,
                stage=stage,
                subsystem=subsystem,
                event_type=event_type,
                payload=event_payload,
                determinism_hash=deterministic,
            )
        )

    traces = model.list_traces()
    if not traces:
        return Trace(execution_id=execution_id, events=(), canonical_hash="")
    return traces[0]


def _filtered_events(
    trace: Trace,
    persona: str,
    subsystem: str,
    stage: str,
) -> list[TraceEntry]:
    events = sorted(trace.events, key=lambda event: event.event_index)
    filtered: list[TraceEntry] = []

    for event in events:
        if subsystem and event.subsystem != subsystem:
            continue
        if stage and event.stage != stage:
            continue
        if persona:
            persona_id = str(event.payload.get("persona_id", ""))
            if persona_id != persona:
                continue
        filtered.append(event)

    return filtered


def _event_time_ms(entry: TraceEntry) -> int:
    logical_time = entry.payload.get("logical_time")
    if isinstance(logical_time, int):
        return logical_time
    return entry.event_index


def render_trace_timeline(
    trace_ref: str,
    persona: str = "",
    subsystem: str = "",
    stage: str = "",
    timeline: bool = True,
    summary: bool = False,
    color: bool = True,
) -> str:
    trace = load_trace(trace_ref)
    events = _filtered_events(trace, persona=persona, subsystem=subsystem, stage=stage)

    sections: list[str] = [heading(f"Trace: {trace.execution_id}", enabled=color)]
    sections.append(f"event_count={len(events)}")

    if timeline:
        lines = [heading("Timeline", enabled=color)]
        for entry in events:
            stamp = format_timestamp(_event_time_ms(entry))
            lines.append(f"[{stamp}] {entry.stage} -> {entry.subsystem}")
        sections.append("\n".join(lines))

    if summary:
        by_subsystem: dict[str, int] = {}
        by_stage: dict[str, int] = {}
        for entry in events:
            by_subsystem[entry.subsystem] = by_subsystem.get(entry.subsystem, 0) + 1
            by_stage[entry.stage] = by_stage.get(entry.stage, 0) + 1

        sections.append(heading("By Subsystem", enabled=color))
        sections.append(
            render_table(
                ["subsystem", "events"],
                [(name, count) for name, count in sorted(by_subsystem.items())],
            )
        )

        sections.append(heading("By Stage", enabled=color))
        sections.append(
            render_table(
                ["stage", "events"],
                [(name, count) for name, count in sorted(by_stage.items())],
            )
        )

    return "\n\n".join(section for section in sections if section)
