from __future__ import annotations

from collections import deque
from dataclasses import dataclass
from typing import Any


@dataclass(slots=True)
class IRRewriteRules:
    telemetry: Any | None = None

    def rewrite(self, definition: dict[str, Any]) -> dict[str, Any]:
        rewritten = dict(definition)
        rewritten["ir_metadata"] = self._rewrite_metadata(dict(rewritten.get("ir_metadata", {})))
        rewritten["ir_payload"] = self._fold_constants(dict(rewritten.get("ir_payload", {})))
        rewritten["ir_nodes"] = self._merge_nodes(list(rewritten.get("ir_nodes", [])))
        rewritten["ir_edges"] = self._merge_edges(list(rewritten.get("ir_edges", [])))
        rewritten = self._eliminate_dead(definition=rewritten)
        self._emit_event(rewritten)
        return rewritten

    def _fold_constants(self, payload: dict[str, Any]) -> dict[str, Any]:
        constants = payload.get("constants", [])
        if not isinstance(constants, list):
            return payload
        folded: dict[str, Any] = {}
        for item in constants:
            if not isinstance(item, dict):
                continue
            key = str(item.get("key", "")).strip()
            if not key:
                continue
            folded[key] = item.get("value")
        if folded:
            payload["folded_constants"] = {key: folded[key] for key in sorted(folded.keys())}
        payload.pop("constants", None)
        return payload

    def _merge_nodes(self, nodes: list[dict[str, Any]]) -> list[dict[str, Any]]:
        merged: dict[str, dict[str, Any]] = {}
        for node in nodes:
            if not isinstance(node, dict):
                continue
            node_id = str(node.get("node_id", "")).strip()
            if not node_id:
                continue
            existing = merged.get(node_id)
            if existing is None:
                merged[node_id] = dict(node)
            else:
                existing_meta = dict(existing.get("node_metadata", {})) if isinstance(existing.get("node_metadata", {}), dict) else {}
                candidate_meta = dict(node.get("node_metadata", {})) if isinstance(node.get("node_metadata", {}), dict) else {}
                merged[node_id] = {
                    "node_id": node_id,
                    "node_type": str(existing.get("node_type", node.get("node_type", ""))).strip(),
                    "node_metadata": {**existing_meta, **candidate_meta},
                }
        return [merged[node_id] for node_id in sorted(merged.keys())]

    def _merge_edges(self, edges: list[dict[str, Any]]) -> list[dict[str, Any]]:
        unique: dict[tuple[str, str], dict[str, Any]] = {}
        for edge in edges:
            if not isinstance(edge, dict):
                continue
            source = str(edge.get("source", "")).strip()
            transition = str(edge.get("transition", "")).strip()
            target = str(edge.get("target", "")).strip()
            if not source or not transition or not target:
                continue
            unique[(source, transition)] = {"source": source, "transition": transition, "target": target}
        return [unique[key] for key in sorted(unique.keys())]

    def _eliminate_dead(self, *, definition: dict[str, Any]) -> dict[str, Any]:
        nodes = [node for node in definition.get("ir_nodes", []) if isinstance(node, dict)]
        edges = [edge for edge in definition.get("ir_edges", []) if isinstance(edge, dict)]
        node_ids = {str(node.get("node_id", "")).strip() for node in nodes}
        start_candidates = sorted(node_id for node_id in node_ids if any(node_id == str(node.get("node_id", "")).strip() and str(node.get("node_type", "")).strip() == "start" for node in nodes))
        if not start_candidates:
            return definition
        start = start_candidates[0]
        adjacency: dict[str, list[str]] = {node_id: [] for node_id in node_ids}
        for edge in edges:
            source = str(edge.get("source", "")).strip()
            target = str(edge.get("target", "")).strip()
            if source in adjacency and target in adjacency:
                adjacency[source].append(target)
        queue: deque[str] = deque([start])
        reachable: set[str] = set()
        while queue:
            node_id = queue.popleft()
            if node_id in reachable:
                continue
            reachable.add(node_id)
            for target in sorted(adjacency.get(node_id, [])):
                queue.append(target)
        definition["ir_nodes"] = [node for node in nodes if str(node.get("node_id", "")).strip() in reachable]
        definition["ir_edges"] = [
            edge
            for edge in edges
            if str(edge.get("source", "")).strip() in reachable and str(edge.get("target", "")).strip() in reachable
        ]
        return definition

    def _rewrite_metadata(self, metadata: dict[str, Any]) -> dict[str, Any]:
        metadata["ir_tags"] = sorted({str(item).strip() for item in metadata.get("ir_tags", []) if str(item).strip()})
        metadata["ir_capabilities"] = sorted({str(item).strip() for item in metadata.get("ir_capabilities", []) if str(item).strip()})
        metadata["ir_constraints"] = sorted({str(item).strip() for item in metadata.get("ir_constraints", []) if str(item).strip()})
        return metadata

    def _emit_event(self, rewritten: dict[str, Any]) -> None:
        if self.telemetry is None:
            return
        self.telemetry.emit_ir_event(
            message="ir rewrite rules applied",
            operation="ir_rewrite",
            logical_time=0,
            metadata={
                "ir_id": str(rewritten.get("ir_id", "")),
                "node_count": len(rewritten.get("ir_nodes", [])),
                "edge_count": len(rewritten.get("ir_edges", [])),
                "visibility": {"mode": "public", "exported": True},
            },
        )


__all__ = ["IRRewriteRules"]
