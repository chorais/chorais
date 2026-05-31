from __future__ import annotations

from typing import Any, Mapping

from ._core import (
    ObservabilityToolV1Base,
    canonical_json,
    classify_trace_domain,
    coerce_mapping,
    coerce_sequence,
    error_result,
    missing_required_fields,
    normalize_text,
    record_matches_filters,
    TRACE_REQUIRED_ENVELOPE_FIELDS,
    TRACE_REQUIRED_EVENT_FIELDS,
    TRACE_DOMAIN_ORDER,
    normalize_timestamp,
    sort_rank,
    validate_trace_envelope_required_fields,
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
        view = normalize_text(filters.get("view", "timeline")).strip().lower() or "timeline"
        if view not in {"timeline", "stream", "inspect", "filter"}:
            return error_result(
                self.tool_name,
                message=f"Unsupported trace view '{view}'.",
                details={
                    "error_code": "chorais.observability.invalid_trace_view",
                    "view": view,
                },
            )
        envelope_data = coerce_mapping(envelope)
        envelope_missing = validate_trace_envelope_required_fields(envelope_data)
        if envelope_missing:
            details: dict[str, Any] = {
                "error_code": "chorais.observability.trace.missing_required_envelope_fields",
                "missing_fields": sorted(envelope_missing),
                "required_fields": list(TRACE_REQUIRED_ENVELOPE_FIELDS),
            }
            if "envelope_type" in envelope_missing and "envelope_type" in envelope_data:
                details["invalid_envelope_type"] = normalize_text(envelope_data.get("envelope_type"))
            return error_result(
                self.tool_name,
                message="Trace envelope is missing or has invalid required fields.",
                details=details,
            )
        raw_events = coerce_sequence(
            envelope_data.get("events")
            or envelope_data.get("trace_events")
            or envelope_data.get("records")
        )
        normalized_events: list[dict[str, Any]] = []
        for index, raw_event in enumerate(raw_events):
            event = coerce_mapping(raw_event)
            missing = missing_required_fields(event, TRACE_REQUIRED_EVENT_FIELDS)
            if missing:
                return error_result(
                    self.tool_name,
                    message="Trace event is missing required fields.",
                    details={
                        "error_code": "chorais.observability.trace.missing_required_fields",
                        "event_index": index,
                        "missing_fields": sorted(missing),
                        "required_fields": list(TRACE_REQUIRED_EVENT_FIELDS),
                    },
                )
            domain = classify_trace_domain(event)
            normalized_event = {
                "timestamp": event.get("timestamp"),
                "timestamp_key": normalize_timestamp(event.get("timestamp"), index),
                "domain": domain,
                "index": int(event.get("index")),
                "kind": normalize_text(event.get("kind")),
                "message": normalize_text(event.get("message")),
                "error": bool(event.get("error") or event.get("exception") or event.get("failure")),
                "name": normalize_text(event.get("name", event.get("stage", event.get("step", "")))),
                "stage_id": normalize_text(event.get("stage_id", event.get("stage", ""))),
                "source_identity": normalize_text(event.get("source_identity", event.get("source", ""))),
                "severity": normalize_text(event.get("severity", "")).lower(),
                "lane": normalize_text(event.get("lane_marker", event.get("lane", ""))).lower(),
                "metadata": coerce_mapping(event.get("metadata")),
                "raw": event,
            }
            normalized_events.append(normalized_event)

        filtered_events = [
            event
            for event in normalized_events
            if record_matches_filters(
                event,
                filters,
                (
                    "domain",
                    "kind",
                    "name",
                    "stage_id",
                    "source_identity",
                    "severity",
                    "lane",
                ),
            )
            and metadata_filter_matches(event, filters)
        ]
        ordered_events = sorted(
            filtered_events,
            key=lambda event: (
                event["timestamp_key"],
                sort_rank(event["domain"], TRACE_DOMAIN_ORDER),
                event["index"],
            ),
        )

        timeline_rows = [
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
        stream_rows = [
            {
                "position": position,
                "index": event["index"],
                "kind": event["kind"],
                "stage_id": event["stage_id"],
                "source_identity": event["source_identity"],
                "severity": event["severity"],
                "lane": event["lane"],
                "message": event["message"],
            }
            for position, event in enumerate(ordered_events)
        ]
        groups = group_trace_events(ordered_events)
        inspection = inspect_trace_envelope(envelope_data, ordered_events, groups)
        inspection_rows = [
            {"field": "envelope_type", "value": inspection["envelope_type"]},
            {"field": "schema_version", "value": inspection["schema_version"]},
            {"field": "group_count", "value": inspection["group_count"]},
            {"field": "has_error_events", "value": inspection["has_error_events"]},
            {"field": "known_domains", "value": inspection["known_domains"]},
            {"field": "envelope_keys", "value": inspection["envelope_keys"]},
            {"field": "event_keys", "value": inspection["event_keys"]},
            {"field": "raw_summary", "value": inspection["raw_summary"]},
        ]

        columns = ("position", "timestamp", "domain", "index", "kind", "name", "message", "error")
        rows: list[dict[str, Any]] = timeline_rows
        if view == "stream":
            columns = (
                "position",
                "index",
                "kind",
                "stage_id",
                "source_identity",
                "severity",
                "lane",
                "message",
            )
            rows = stream_rows
        elif view == "inspect":
            columns = ("field", "value")
            rows = inspection_rows
        elif view == "filter":
            columns = (
                "position",
                "timestamp",
                "domain",
                "index",
                "kind",
                "stage_id",
                "source_identity",
                "severity",
                "lane",
                "message",
                "error",
            )
            rows = [
                {
                    "position": position,
                    "timestamp": event["timestamp"],
                    "domain": event["domain"],
                    "index": event["index"],
                    "kind": event["kind"],
                    "stage_id": event["stage_id"],
                    "source_identity": event["source_identity"],
                    "severity": event["severity"],
                    "lane": event["lane"],
                    "message": event["message"],
                    "error": event["error"],
                }
                for position, event in enumerate(ordered_events)
            ]

        return {
            "tool": self.tool_name,
            "status": "ok",
            "version": self.version,
            "view": view,
            "columns": columns,
            "rows": rows,
            "summary": {
                "event_count": len(ordered_events),
                "domains": [group["domain"] for group in groups],
                "error_count": sum(1 for event in ordered_events if event["error"]),
            },
            "groups": groups,
            "inspection": inspection,
        }


def metadata_filter_matches(event: Mapping[str, Any], filters: Mapping[str, Any]) -> bool:
    metadata_path = normalize_text(filters.get("metadata_path")).strip()
    metadata_value = normalize_text(filters.get("metadata_value")).strip()
    if not metadata_path and not metadata_value:
        return True
    metadata = coerce_mapping(event.get("metadata"))
    if metadata_path:
        current: Any = metadata
        for part in metadata_path.split("."):
            key = normalize_text(part).strip()
            if not key or not isinstance(current, Mapping) or key not in current:
                return False
            current = current[key]
    else:
        current = metadata
    if metadata_value:
        return normalize_text(current).strip().lower() == metadata_value.lower()
    return True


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
