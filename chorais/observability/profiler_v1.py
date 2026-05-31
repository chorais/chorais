from __future__ import annotations

from typing import Any, Mapping

from ._core import (
    ObservabilityToolV1Base,
    coerce_mapping,
    coerce_sequence,
    count_by_key,
    normalize_ordered_values,
    normalize_text,
    record_matches_filters,
    sort_rank,
    PROFILE_DOMAIN_ORDER,
)


class ProfilerV1(ObservabilityToolV1Base):
    tool_name = "profiler_v1"
    display_name = "Profiler v1"

    def analyze(
        self,
        envelope: Mapping[str, Any],
        reference_envelope: Mapping[str, Any] | None = None,
        filters: Mapping[str, Any] | None = None,
    ) -> dict[str, Any]:
        del reference_envelope
        filters = coerce_mapping(filters)
        envelope_data = coerce_mapping(envelope)
        raw_entries = coerce_sequence(
            envelope_data.get("spans") or envelope_data.get("samples") or envelope_data.get("steps") or envelope_data.get("records") or envelope_data.get("calls")
        )
        normalized_entries = [normalize_profile_entry(coerce_mapping(entry), index) for index, entry in enumerate(raw_entries)]
        filtered_entries = [
            entry
            for entry in normalized_entries
            if record_matches_filters(entry, filters, ("domain", "kind", "name"))
        ]

        hotspots = aggregate_hotspots(filtered_entries)
        call_graph = build_call_graph(filtered_entries)
        step_aggregation = build_step_aggregation(filtered_entries)
        rows = hotspots
        return {
            "tool": self.tool_name,
            "status": "ok",
            "version": self.version,
            "columns": ("name", "domain", "kind", "cost", "count", "parent"),
            "rows": rows,
            "summary": {
                "entry_count": len(filtered_entries),
                "hotspot_count": len(hotspots),
                "domains": [item["domain"] for item in count_by_key(filtered_entries, "domain")],
            },
            "call_graph": call_graph,
            "step_aggregation": step_aggregation,
        }


def normalize_profile_entry(entry: Mapping[str, Any], index: int) -> dict[str, Any]:
    domain = normalize_text(entry.get("domain", entry.get("surface", entry.get("kind", "unknown")))).lower()
    if domain not in PROFILE_DOMAIN_ORDER:
        domain = domain if domain in {"scena", "evaluator", "runtime", "distributed", "error"} else "unknown"
    cost = entry.get("cost", entry.get("duration", entry.get("weight", entry.get("samples", 0))))
    if isinstance(cost, bool):
        cost = int(cost)
    try:
        normalized_cost = float(cost)
    except (TypeError, ValueError):
        normalized_cost = 0.0
    return {
        "index": int(entry.get("index", entry.get("step_index", index))),
        "name": normalize_text(entry.get("name", entry.get("step", entry.get("call", f"entry-{index}")))),
        "domain": domain,
        "kind": normalize_text(entry.get("kind", entry.get("type", entry.get("step_kind", "step")))).lower(),
        "cost": normalized_cost,
        "count": int(entry.get("count", entry.get("calls", 1))) if not isinstance(entry.get("count", entry.get("calls", 1)), bool) else int(bool(entry.get("count", entry.get("calls", 1)))),
        "parent": normalize_text(entry.get("parent", entry.get("caller", entry.get("parent_name", "")))),
        "children": coerce_sequence(entry.get("children")),
        "raw": dict(entry),
    }


def aggregate_hotspots(entries: list[dict[str, Any]]) -> list[dict[str, Any]]:
    grouped: dict[tuple[str, str, str], dict[str, Any]] = {}
    for entry in entries:
        key = (entry["name"], entry["domain"], entry["kind"])
        bucket = grouped.setdefault(
            key,
            {"name": entry["name"], "domain": entry["domain"], "kind": entry["kind"], "cost": 0.0, "count": 0, "parent": entry["parent"]},
        )
        bucket["cost"] += entry["cost"]
        bucket["count"] += entry["count"]
        if not bucket["parent"] and entry["parent"]:
            bucket["parent"] = entry["parent"]
    ordered = sorted(
        grouped.values(),
        key=lambda item: (-item["cost"], item["name"].lower(), sort_rank(item["domain"], PROFILE_DOMAIN_ORDER), item["kind"].lower()),
    )
    return ordered


def build_call_graph(entries: list[dict[str, Any]]) -> dict[str, Any]:
    nodes: dict[str, dict[str, Any]] = {}
    edges: dict[tuple[str, str], float] = {}
    for entry in entries:
        node = nodes.setdefault(
            entry["name"],
            {"name": entry["name"], "domain": entry["domain"], "kind": entry["kind"], "cost": 0.0, "count": 0},
        )
        node["cost"] += entry["cost"]
        node["count"] += entry["count"]
        if entry["parent"]:
            edge_key = (entry["parent"], entry["name"])
            edges[edge_key] = edges.get(edge_key, 0.0) + entry["cost"]
            nodes.setdefault(
                entry["parent"],
                {"name": entry["parent"], "domain": "unknown", "kind": "call", "cost": 0.0, "count": 0},
            )
    node_rows = sorted(nodes.values(), key=lambda item: (-item["cost"], item["name"].lower()))
    edge_rows = sorted(
        ({"source": source, "target": target, "weight": weight} for (source, target), weight in edges.items()),
        key=lambda item: (item["source"].lower(), item["target"].lower()),
    )
    return {"nodes": node_rows, "edges": edge_rows}


def build_step_aggregation(entries: list[dict[str, Any]]) -> list[dict[str, Any]]:
    grouped: dict[tuple[str, str], dict[str, Any]] = {}
    for entry in entries:
        key = (entry["domain"], entry["kind"])
        bucket = grouped.setdefault(key, {"domain": entry["domain"], "kind": entry["kind"], "cost": 0.0, "count": 0})
        bucket["cost"] += entry["cost"]
        bucket["count"] += entry["count"]
    return sorted(grouped.values(), key=lambda item: (sort_rank(item["domain"], PROFILE_DOMAIN_ORDER), item["kind"].lower()))
