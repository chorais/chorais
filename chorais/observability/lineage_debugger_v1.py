from __future__ import annotations

from typing import Any, Mapping

from ._core import (
    LINEAGE_RECORD_ORDER,
    ObservabilityToolV1Base,
    classify_lineage_record_type,
    coerce_mapping,
    coerce_sequence,
    normalize_text,
    record_matches_filters,
    sort_rank,
)


class LineageDebuggerV1(ObservabilityToolV1Base):
    tool_name = "lineage_debugger_v1"
    display_name = "Lineage Debugger v1"

    def analyze(
        self,
        envelope: Mapping[str, Any],
        reference_envelope: Mapping[str, Any] | None = None,
        filters: Mapping[str, Any] | None = None,
    ) -> dict[str, Any]:
        filters = coerce_mapping(filters)
        envelope_data = coerce_mapping(envelope)
        reference_data = coerce_mapping(reference_envelope)
        node_entries = coerce_sequence(envelope_data.get("nodes") or envelope_data.get("lineage_graph", {}).get("nodes") if isinstance(envelope_data.get("lineage_graph"), Mapping) else envelope_data.get("nodes"))
        edge_entries = coerce_sequence(envelope_data.get("edges") or envelope_data.get("lineage_graph", {}).get("edges") if isinstance(envelope_data.get("lineage_graph"), Mapping) else envelope_data.get("edges"))
        normalized_nodes = [normalize_lineage_node(coerce_mapping(entry), index) for index, entry in enumerate(node_entries)]
        normalized_edges = [normalize_lineage_edge(coerce_mapping(entry), index) for index, entry in enumerate(edge_entries)]
        filtered_nodes = [node for node in normalized_nodes if record_matches_filters(node, filters, ("domain", "name", "record_type"))]
        filtered_edges = [edge for edge in normalized_edges if record_matches_filters(edge, filters, ("kind", "source", "target"))]
        graph_rows = build_graph_rows(filtered_nodes, filtered_edges)
        diff_rows = build_lineage_diff_rows(filtered_nodes, filtered_edges, reference_data)
        return {
            "tool": self.tool_name,
            "status": "ok",
            "version": self.version,
            "columns": ("record_type", "id", "domain", "name", "source", "target", "kind"),
            "rows": graph_rows,
            "summary": {
                "node_count": len(filtered_nodes),
                "edge_count": len(filtered_edges),
                "diff_count": len(diff_rows),
            },
            "graph": {
                "nodes": filtered_nodes,
                "edges": filtered_edges,
            },
            "diff": diff_rows,
        }


def normalize_lineage_node(entry: Mapping[str, Any], index: int) -> dict[str, Any]:
    return {
        "record_type": "node",
        "id": normalize_text(entry.get("id", entry.get("node_id", f"node-{index}"))),
        "domain": normalize_text(entry.get("domain", entry.get("surface", "unknown"))).lower(),
        "name": normalize_text(entry.get("name", entry.get("label", entry.get("kind", f"node-{index}")))),
        "kind": normalize_text(entry.get("kind", entry.get("type", "node"))).lower(),
        "source": "",
        "target": "",
        "raw": dict(entry),
    }


def normalize_lineage_edge(entry: Mapping[str, Any], index: int) -> dict[str, Any]:
    return {
        "record_type": "edge",
        "id": normalize_text(entry.get("id", entry.get("edge_id", f"edge-{index}"))),
        "domain": normalize_text(entry.get("domain", "unknown")).lower(),
        "name": normalize_text(entry.get("name", entry.get("label", f"edge-{index}"))),
        "kind": normalize_text(entry.get("kind", entry.get("type", "edge"))).lower(),
        "source": normalize_text(entry.get("source", entry.get("from", ""))),
        "target": normalize_text(entry.get("target", entry.get("to", ""))),
        "raw": dict(entry),
    }


def build_graph_rows(nodes: list[dict[str, Any]], edges: list[dict[str, Any]]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for node in sorted(nodes, key=lambda item: (sort_rank(item["record_type"], LINEAGE_RECORD_ORDER), item["id"].lower(), item["name"].lower())):
        rows.append(
            {
                "record_type": "node",
                "id": node["id"],
                "domain": node["domain"],
                "name": node["name"],
                "source": "",
                "target": "",
                "kind": node["kind"],
            }
        )
    for edge in sorted(edges, key=lambda item: (sort_rank(item["record_type"], LINEAGE_RECORD_ORDER), item["source"].lower(), item["target"].lower(), item["id"].lower())):
        rows.append(
            {
                "record_type": "edge",
                "id": edge["id"],
                "domain": edge["domain"],
                "name": edge["name"],
                "source": edge["source"],
                "target": edge["target"],
                "kind": edge["kind"],
            }
        )
    return rows


def build_lineage_diff_rows(
    nodes: list[dict[str, Any]],
    edges: list[dict[str, Any]],
    reference_data: Mapping[str, Any],
) -> list[dict[str, Any]]:
    reference_nodes = coerce_sequence(reference_data.get("nodes") or reference_data.get("lineage_graph", {}).get("nodes") if isinstance(reference_data.get("lineage_graph"), Mapping) else reference_data.get("nodes"))
    reference_edges = coerce_sequence(reference_data.get("edges") or reference_data.get("lineage_graph", {}).get("edges") if isinstance(reference_data.get("lineage_graph"), Mapping) else reference_data.get("edges"))
    reference_node_ids = {normalize_lineage_node(coerce_mapping(entry), index)["id"] for index, entry in enumerate(reference_nodes)}
    reference_edge_keys = {
        (normalize_lineage_edge(coerce_mapping(entry), index)["source"], normalize_lineage_edge(coerce_mapping(entry), index)["target"])
        for index, entry in enumerate(reference_edges)
    }
    diffs: list[dict[str, Any]] = []
    for node in nodes:
        if node["id"] not in reference_node_ids:
            diffs.append({"record_type": "node", "id": node["id"], "state": "missing_from_reference", "source": "", "target": "", "kind": node["kind"]})
    for edge in edges:
        key = (edge["source"], edge["target"])
        if key not in reference_edge_keys:
            diffs.append({"record_type": "edge", "id": edge["id"], "state": "missing_from_reference", "source": edge["source"], "target": edge["target"], "kind": edge["kind"]})
    return sorted(diffs, key=lambda item: (sort_rank(item["record_type"], LINEAGE_RECORD_ORDER), item["id"].lower(), item["source"].lower(), item["target"].lower()))
