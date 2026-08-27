from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from ..errors import IRMappingError


@dataclass(slots=True)
class IRStructuralTransformer:
    telemetry: Any | None = None

    def transform(self, definition: dict[str, Any]) -> dict[str, Any]:
        transformed = dict(definition)
        nodes = [node for node in transformed.get("ir_nodes", []) if isinstance(node, dict)]
        edges = [edge for edge in transformed.get("ir_edges", []) if isinstance(edge, dict)]
        node_ids = {str(node.get("node_id", "")).strip() for node in nodes}
        for edge in edges:
            source = str(edge.get("source", "")).strip()
            target = str(edge.get("target", "")).strip()
            if source == target:
                raise IRMappingError(
                    code="E-SUT-IR-TRANSFORM-STRUCT",
                    message="unsafe structural self-loop rewrite",
                    details={"source": source},
                )
            if source not in node_ids or target not in node_ids:
                raise IRMappingError(
                    code="E-SUT-IR-TRANSFORM-STRUCT",
                    message="unsafe structural rewrite references unknown node",
                    details={"source": source, "target": target},
                )
        transformed["ir_payload"] = {
            **dict(transformed.get("ir_payload", {})),
            "structural_signature": {
                "node_ids": sorted(node_ids),
                "edge_count": len(edges),
            },
        }
        self._emit_event(transformed)
        return transformed

    def structural_to_scena(self, definition: dict[str, Any]) -> dict[str, Any]:
        return {
            "scena_nodes": [
                {"node_id": str(node.get("node_id", "")).strip(), "node_type": str(node.get("node_type", "")).strip()}
                for node in sorted(definition.get("ir_nodes", []), key=lambda node: str(node.get("node_id", "")))
                if isinstance(node, dict)
            ]
        }

    def structural_to_persona(self, definition: dict[str, Any]) -> dict[str, Any]:
        return {
            "persona_steps": [
                {
                    "step_id": f"ir.{str(definition.get('ir_id', '')).strip()}.{str(node.get('node_id', '')).strip()}",
                    "step_version": str(definition.get("ir_version", "")).strip(),
                    "depends_on": [],
                }
                for node in sorted(definition.get("ir_nodes", []), key=lambda node: str(node.get("node_id", "")))
                if isinstance(node, dict)
            ]
        }

    def _emit_event(self, transformed: dict[str, Any]) -> None:
        if self.telemetry is None:
            return
        self.telemetry.emit_ir_event(
            message="ir structural transform applied",
            operation="ir_structural_transform",
            logical_time=0,
            metadata={
                "ir_id": str(transformed.get("ir_id", "")),
                "visibility": {"mode": "public", "exported": True},
            },
        )


__all__ = ["IRStructuralTransformer"]
