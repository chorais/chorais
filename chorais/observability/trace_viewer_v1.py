from __future__ import annotations

from typing import Any, Mapping

from ._core import (
    ObservabilityToolV1Base,
    canonical_json,
    classify_trace_domain,
    coerce_mapping,
    coerce_sequence,
    normalize_ordered_values,
    normalize_text,
    record_matches_filters,
    sort_rank,
    TRACE_DOMAIN_ORDER,
)


class TraceViewerV1(ObservabilityToolV1Base):
    tool_name = "trace_viewer_v1"
    display_name = "Trace Viewer v1"

    def analyze(
        self,
        envelope: Mapping[str, Any],
        reference_envelope: Mapping[str, Any] | None = None,
        filters: Mapping[str, Any] | None = None,
    ) -> dict[str, Any]:
        del reference_envelope
        filters = coerce_mapping(filters)
        envelope_data = coerce_mapping(envelope)
        raw_events = coerce_sequence(envelope_data.get("events") or envelope_data.get("trace_events") or envelope_data.get("records"))
        normalized_events: list[dict[str, Any]] = []
        for index, raw_event in enumerate(raw_events):
            event = coerce_mapping(raw_event)
            domain = classify_trace_domain(event)
            normalized_event = {
                "timestamp": event.get("timestamp", event.get("ts", event.get("time", index))),
                "domain": domain,
                "index": int(event.get("index", event.get("event_index", index))),
                "kind": normalize_text(event.get("kind", event.get("type", event.get("event_kind", "event")))),
                "message": normalize_text(event.get("message", event.get("detail", event.get("summary", "")))),
                "error": bool(event.get("error") or event.get("exception") or event.get("failure")),
                "name": normalize_text(event.get("name", event.get("stage", event.get("step", "")))),
                "raw": event,
            }
            normalized_events.append(normalized_event)

        filtered_events = [
            event
            for event in normalized_events
            if record_matches_filters(
                event,
                filters,
                ("domain", "kind", "name"),
            )
        ]
        ordered_events = sorted(
            filtered_events,
            key=lambda event: (
                sort_rank(event["domain"], TRACE_DOMAIN_ORDER),
                *event_sort_key(event["timestamp"], event["index"]),
                normalize_text(event["name"]).lower(),
            ),
        )

        rows = [
            {
                "position": position,
                "timestamp": event["timestamp"],
                "domain": event["domain"],
                "index": event["index"],
                "kind": event["kind"],
                "name": event["name"],
                "message": event["message"],
                "error": event["error"],
            }
            for position, event in enumerate(ordered_events)
        ]
        groups = group_trace_events(ordered_events)
        inspection = inspect_trace_envelope(envelope_data, ordered_events, groups)
        return {
            "tool": self.tool_name,
            "status": "ok",
            "version": self.version,
            "columns": ("position", "timestamp", "domain", "index", "kind", "name", "message", "error"),
            "rows": rows,
            "summary": {
                "event_count": len(ordered_events),
                "domains": [group["domain"] for group in groups],
                "error_count": sum(1 for event in ordered_events if event["error"]),
            },
            "groups": groups,
            "inspection": inspection,
        }


def event_sort_key(timestamp: Any, index: int) -> tuple[tuple[int, float | str, str], tuple[int, float | str, str]]:
    return (normalize_timestamp(timestamp, index), normalize_timestamp(index, index))


def normalize_timestamp(value: Any, fallback_index: int) -> tuple[int, float | str, str]:
    if value is None:
        return (2, float(fallback_index), normalize_text(fallback_index))
    if isinstance(value, (int, float)):
        return (0, float(value), normalize_text(value))
    text = normalize_text(value).strip()
    if not text:
        return (2, float(fallback_index), normalize_text(fallback_index))
    try:
        return (0, float(text), text)
    except ValueError:
        return (1, text, text)


def group_trace_events(events: list[dict[str, Any]]) -> list[dict[str, Any]]:
    grouped: dict[str, list[dict[str, Any]]] = {domain: [] for domain in TRACE_DOMAIN_ORDER}
    grouped.setdefault("unknown", [])
    for event in events:
        grouped.setdefault(event["domain"], []).append(event)
    groups: list[dict[str, Any]] = []
    for domain in list(TRACE_DOMAIN_ORDER) + sorted(key for key in grouped.keys() if key not in TRACE_DOMAIN_ORDER and key != "unknown"):
        if domain not in grouped:
            continue
        items = grouped[domain]
        if not items:
            continue
        groups.append(
            {
                "domain": domain,
                "count": len(items),
                "indexes": [item["index"] for item in items],
                "messages": [item["message"] for item in items[:3]],
            }
        )
    if grouped.get("unknown"):
        items = grouped["unknown"]
        groups.append(
            {
                "domain": "unknown",
                "count": len(items),
                "indexes": [item["index"] for item in items],
                "messages": [item["message"] for item in items[:3]],
            }
        )
    return groups


def inspect_trace_envelope(
    envelope: Mapping[str, Any],
    events: list[dict[str, Any]],
    groups: list[dict[str, Any]],
) -> dict[str, Any]:
    envelope_keys = sorted(envelope.keys())
    event_keys = sorted({key for event in events for key in event["raw"].keys()}) if events else []
    return {
        "envelope_type": normalize_text(envelope.get("envelope_type", envelope.get("type", "trace"))).lower(),
        "schema_version": normalize_text(envelope.get("schema_version", envelope.get("version", "1.0"))),
        "envelope_keys": envelope_keys,
        "event_keys": event_keys,
        "group_count": len(groups),
        "has_error_events": any(event["error"] for event in events),
        "known_domains": [group["domain"] for group in groups],
        "raw_summary": canonical_json({key: envelope.get(key) for key in envelope_keys[:8]}, pretty=False),
    }
