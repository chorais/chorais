from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from ..errors import IRContractError


@dataclass(slots=True)
class IRNormalizer:
    telemetry: Any | None = None

    def normalize_definition(self, definition: dict[str, Any]) -> dict[str, Any]:
        if not isinstance(definition, dict):
            raise IRContractError(code="E-SUT-IR-TRANSFORM", message="ir transform input must be a mapping")
        normalized = dict(definition)
        normalized["ir_metadata"] = self._normalize_metadata(definition.get("ir_metadata", {}))
        normalized["ir_nodes"] = self._normalize_nodes(definition.get("ir_nodes", []))
        normalized["ir_edges"] = self._normalize_edges(definition.get("ir_edges", []))
        normalized["ir_payload"] = self._normalize_payload(definition.get("ir_payload", {}))
        self._emit_event(normalized)
        return normalized

    def _normalize_metadata(self, metadata: Any) -> dict[str, Any]:
        if not isinstance(metadata, dict):
            raise IRContractError(code="E-SUT-IR-TRANSFORM", message="ir_metadata must be a mapping")
        return {
            "ir_description": str(metadata.get("ir_description", "")).strip(),
            "ir_tags": list(metadata.get("ir_tags", [])) if isinstance(metadata.get("ir_tags", []), list) else [],
            "ir_capabilities": list(metadata.get("ir_capabilities", [])) if isinstance(metadata.get("ir_capabilities", []), list) else [],
            "ir_constraints": list(metadata.get("ir_constraints", [])) if isinstance(metadata.get("ir_constraints", []), list) else [],
            "ir_telemetry_metadata": dict(metadata.get("ir_telemetry_metadata", {})) if isinstance(metadata.get("ir_telemetry_metadata", {}), dict) else {},
        }

    def _normalize_nodes(self, nodes: Any) -> list[dict[str, Any]]:
        if not isinstance(nodes, list):
            raise IRContractError(code="E-SUT-IR-TRANSFORM", message="ir_nodes must be a list")
        normalized: list[dict[str, Any]] = []
        for node in nodes:
            if not isinstance(node, dict):
                raise IRContractError(code="E-SUT-IR-TRANSFORM", message="ir node entry must be a mapping")
            node_id = str(node.get("node_id", node.get("id", ""))).strip()
            node_type = str(node.get("node_type", node.get("type", ""))).strip()
            node_metadata = node.get("node_metadata", node.get("metadata", {}))
            if not isinstance(node_metadata, dict):
                raise IRContractError(code="E-SUT-IR-TRANSFORM", message="ir node metadata must be a mapping", details={"node_id": node_id})
            normalized.append({"node_id": node_id, "node_type": node_type, "node_metadata": dict(node_metadata)})
        return normalized

    def _normalize_edges(self, edges: Any) -> list[dict[str, Any]]:
        if not isinstance(edges, list):
            raise IRContractError(code="E-SUT-IR-TRANSFORM", message="ir_edges must be a list")
        normalized: list[dict[str, Any]] = []
        for edge in edges:
            if not isinstance(edge, dict):
                raise IRContractError(code="E-SUT-IR-TRANSFORM", message="ir edge entry must be a mapping")
            source = str(edge.get("source", edge.get("source_node_id", ""))).strip()
            target = str(edge.get("target", edge.get("target_node_id", ""))).strip()
            transition = str(edge.get("transition", edge.get("transition_key", ""))).strip()
            normalized.append({"source": source, "transition": transition, "target": target})
        return normalized

    def _normalize_payload(self, payload: Any) -> dict[str, Any]:
        if not isinstance(payload, dict):
            raise IRContractError(code="E-SUT-IR-TRANSFORM", message="ir_payload must be a mapping")
        return dict(payload)

    def _emit_event(self, normalized: dict[str, Any]) -> None:
        if self.telemetry is None:
            return
        self.telemetry.emit_ir_event(
            message="ir normalization applied",
            operation="ir_normalize",
            logical_time=0,
            metadata={
                "ir_id": str(normalized.get("ir_id", "")),
                "visibility": {"mode": "public", "exported": True},
            },
        )


__all__ = ["IRNormalizer"]
