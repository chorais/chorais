from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(slots=True)
class IROptimizer:
    telemetry: Any | None = None

    def optimize(self, definition: dict[str, Any]) -> dict[str, Any]:
        optimized = dict(definition)
        optimized["ir_metadata"] = self._compact_mapping(dict(optimized.get("ir_metadata", {})))
        optimized["ir_payload"] = self._compact_mapping(dict(optimized.get("ir_payload", {})))
        optimized["ir_edges"] = self._compact_edges(list(optimized.get("ir_edges", [])))
        optimized["ir_nodes"] = self._prune_nodes(list(optimized.get("ir_nodes", [])), list(optimized.get("ir_edges", [])))
        self._emit_event(optimized)
        return optimized

    def _compact_mapping(self, value: dict[str, Any]) -> dict[str, Any]:
        compact: dict[str, Any] = {}
        for key in sorted(value.keys(), key=lambda item: str(item)):
            item = value[key]
            if isinstance(item, dict):
                nested = self._compact_mapping(item)
                if nested:
                    compact[str(key)] = nested
            elif isinstance(item, list):
                normalized = [x for x in item if x not in (None, "", [], {})]
                if normalized:
                    compact[str(key)] = normalized
            elif item not in (None, "", [], {}):
                compact[str(key)] = item
        return compact

    def _compact_edges(self, edges: list[dict[str, Any]]) -> list[dict[str, Any]]:
        compacted: list[dict[str, Any]] = []
        seen: set[tuple[str, str, str]] = set()
        for edge in edges:
            if not isinstance(edge, dict):
                continue
            source = str(edge.get("source", "")).strip()
            transition = str(edge.get("transition", "")).strip()
            target = str(edge.get("target", "")).strip()
            if not source or not transition or not target or source == target:
                continue
            key = (source, transition, target)
            if key in seen:
                continue
            seen.add(key)
            compacted.append({"source": source, "transition": transition, "target": target})
        return sorted(compacted, key=lambda edge: (edge["source"], edge["transition"], edge["target"]))

    def _prune_nodes(self, nodes: list[dict[str, Any]], edges: list[dict[str, Any]]) -> list[dict[str, Any]]:
        referenced: set[str] = set()
        for edge in edges:
            if isinstance(edge, dict):
                referenced.add(str(edge.get("source", "")).strip())
                referenced.add(str(edge.get("target", "")).strip())
        pruned = []
        for node in nodes:
            if not isinstance(node, dict):
                continue
            node_id = str(node.get("node_id", "")).strip()
            node_type = str(node.get("node_type", "")).strip()
            if node_type in {"start", "end"} or node_id in referenced:
                pruned.append(node)
        return sorted(pruned, key=lambda node: (str(node.get("node_id", "")), str(node.get("node_type", ""))))

    def _emit_event(self, optimized: dict[str, Any]) -> None:
        if self.telemetry is None:
            return
        self.telemetry.emit_ir_event(
            message="ir optimization applied",
            operation="ir_optimize",
            logical_time=0,
            metadata={
                "ir_id": str(optimized.get("ir_id", "")),
                "node_count": len(optimized.get("ir_nodes", [])),
                "edge_count": len(optimized.get("ir_edges", [])),
                "visibility": {"mode": "public", "exported": True},
            },
        )


__all__ = ["IROptimizer"]
