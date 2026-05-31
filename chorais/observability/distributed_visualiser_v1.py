from __future__ import annotations

from typing import Any, Mapping

from ._core import (
    DISTRIBUTED_LANE_ORDER,
    ObservabilityToolV1Base,
    classify_lane,
    coerce_mapping,
    coerce_sequence,
    normalize_ordered_values,
    normalize_text,
    record_matches_filters,
    sort_rank,
)


class DistributedVisualiserV1(ObservabilityToolV1Base):
    tool_name = "distributed_visualiser_v1"
    display_name = "Distributed Execution Visualiser v1"

    def analyze(
        self,
        envelope: Mapping[str, Any],
        reference_envelope: Mapping[str, Any] | None = None,
        filters: Mapping[str, Any] | None = None,
    ) -> dict[str, Any]:
        filters = coerce_mapping(filters)
        envelope_data = coerce_mapping(envelope)
        reference_data = coerce_mapping(reference_envelope)
        raw_entries = coerce_sequence(envelope_data.get("lanes") or envelope_data.get("events") or envelope_data.get("records"))
        normalized_entries = [normalize_lane_entry(coerce_mapping(entry), index) for index, entry in enumerate(raw_entries)]
        filtered_entries = [
            entry
            for entry in normalized_entries
            if record_matches_filters(entry, filters, ("lane", "kind", "name"))
        ]
        ordered_entries = sorted(
            filtered_entries,
            key=lambda entry: (
                sort_rank(entry["lane"], DISTRIBUTED_LANE_ORDER),
                entry["timestamp_key"],
                entry["index"],
                entry["name"].lower(),
            ),
        )
        lane_timelines = build_lane_timelines(ordered_entries)
        lane_diffs = build_lane_diffs(ordered_entries, reference_data)
        rows = build_lane_summary_rows(ordered_entries, lane_timelines)
        return {
            "tool": self.tool_name,
            "status": "ok",
            "version": self.version,
            "columns": ("lane", "count", "first_timestamp", "last_timestamp", "diff_state"),
            "rows": rows,
            "summary": {
                "lane_count": len(lane_timelines),
                "entry_count": len(ordered_entries),
                "lanes": [lane["lane"] for lane in rows],
            },
            "lane_timelines": lane_timelines,
            "lane_diffs": lane_diffs,
        }


def normalize_lane_entry(entry: Mapping[str, Any], index: int) -> dict[str, Any]:
    lane = classify_lane(entry)
    timestamp = entry.get("timestamp", entry.get("ts", entry.get("time", index)))
    return {
        "lane": lane,
        "timestamp": timestamp,
        "timestamp_key": normalize_timestamp_key(timestamp, index),
        "index": int(entry.get("index", entry.get("event_index", index))),
        "name": normalize_text(entry.get("name", entry.get("kind", entry.get("type", f"event-{index}")))),
        "kind": normalize_text(entry.get("kind", entry.get("type", "event"))).lower(),
        "event_id": normalize_text(entry.get("event_id", entry.get("id", entry.get("event", f"{lane}-{index}")))),
        "message": normalize_text(entry.get("message", entry.get("detail", ""))),
        "raw": dict(entry),
    }


def normalize_timestamp_key(value: Any, fallback_index: int) -> tuple[int, float | str, str]:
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


def build_lane_timelines(entries: list[dict[str, Any]]) -> list[dict[str, Any]]:
    lanes: dict[str, list[dict[str, Any]]] = {lane: [] for lane in DISTRIBUTED_LANE_ORDER}
    lanes.setdefault("unknown", [])
    for entry in entries:
        lanes.setdefault(entry["lane"], []).append(entry)
    rows: list[dict[str, Any]] = []
    ordered_lane_names = [lane for lane in DISTRIBUTED_LANE_ORDER if lane in lanes] + sorted(
        lane for lane in lanes.keys() if lane not in DISTRIBUTED_LANE_ORDER and lane != "unknown"
    )
    if "unknown" in lanes:
        ordered_lane_names.append("unknown")
    for lane in ordered_lane_names:
        items = sorted(lanes.get(lane, []), key=lambda entry: (entry["timestamp_key"], entry["index"], entry["event_id"].lower()))
        if not items:
            continue
        rows.append(
            {
                "lane": lane,
                "count": len(items),
                "events": [
                    {
                        "timestamp": item["timestamp"],
                        "index": item["index"],
                        "event_id": item["event_id"],
                        "kind": item["kind"],
                        "message": item["message"],
                    }
                    for item in items
                ],
            }
        )
    return rows


def build_lane_summary_rows(entries: list[dict[str, Any]], lane_timelines: list[dict[str, Any]]) -> list[dict[str, Any]]:
    first_by_lane: dict[str, Any] = {}
    last_by_lane: dict[str, Any] = {}
    count_by_lane: dict[str, int] = {}
    for lane in lane_timelines:
        lane_name = lane["lane"]
        events = lane["events"]
        count_by_lane[lane_name] = len(events)
        first_by_lane[lane_name] = events[0]["timestamp"]
        last_by_lane[lane_name] = events[-1]["timestamp"]
    rows: list[dict[str, Any]] = []
    for lane_name in [lane["lane"] for lane in lane_timelines]:
        rows.append(
            {
                "lane": lane_name,
                "count": count_by_lane[lane_name],
                "first_timestamp": first_by_lane[lane_name],
                "last_timestamp": last_by_lane[lane_name],
                "diff_state": "available" if entries else "empty",
            }
        )
    return rows


def build_lane_diffs(entries: list[dict[str, Any]], reference_data: Mapping[str, Any]) -> list[dict[str, Any]]:
    reference_entries = coerce_sequence(reference_data.get("lanes") or reference_data.get("events") or reference_data.get("records"))
    if not reference_entries:
        return []
    current_sequences = lane_sequences(entries)
    reference_sequences = lane_sequences([normalize_lane_entry(coerce_mapping(entry), index) for index, entry in enumerate(reference_entries)])
    lane_names = sorted(set(current_sequences.keys()) | set(reference_sequences.keys()), key=lambda lane: sort_rank(lane, DISTRIBUTED_LANE_ORDER))
    diffs: list[dict[str, Any]] = []
    for lane in lane_names:
        current = current_sequences.get(lane, [])
        reference = reference_sequences.get(lane, [])
        diffs.append(
            {
                "lane": lane,
                "current_count": len(current),
                "reference_count": len(reference),
                "delta": len(current) - len(reference),
                "current_events": current,
                "reference_events": reference,
                "status": "match" if current == reference else "diff",
            }
        )
    return diffs


def lane_sequences(entries: list[dict[str, Any]]) -> dict[str, list[str]]:
    sequences: dict[str, list[tuple[tuple[int, float | str, str], int, str]]] = {}
    for entry in entries:
        sequences.setdefault(entry["lane"], []).append((entry["timestamp_key"], entry["index"], entry["event_id"]))
    return {
        lane: [event_id for _, _, event_id in sorted(items, key=lambda item: (item[0], item[1], item[2].lower()))]
        for lane, items in sequences.items()
    }
