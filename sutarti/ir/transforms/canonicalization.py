from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from ...engine.communication.signer import CanonicalSigner


@dataclass(slots=True)
class IRCanonicalizer:
    telemetry: Any | None = None
    signer: CanonicalSigner = CanonicalSigner()

    def canonicalize_definition(self, definition: dict[str, Any]) -> dict[str, Any]:
        nodes = [dict(node) for node in definition.get("ir_nodes", []) if isinstance(node, dict)]
        edges = [dict(edge) for edge in definition.get("ir_edges", []) if isinstance(edge, dict)]
        metadata = dict(definition.get("ir_metadata", {})) if isinstance(definition.get("ir_metadata", {}), dict) else {}
        payload = dict(definition.get("ir_payload", {})) if isinstance(definition.get("ir_payload", {}), dict) else {}
        canonical = {
            "ir_id": str(definition.get("ir_id", "")).strip(),
            "ir_version": str(definition.get("ir_version", "")).strip(),
            "ir_type": str(definition.get("ir_type", "")).strip(),
            "ir_visibility": str(definition.get("ir_visibility", "")).strip(),
            "ir_metadata": self._canonicalize_metadata(metadata),
            "ir_nodes": sorted(nodes, key=lambda node: (str(node.get("node_id", "")), str(node.get("node_type", "")))),
            "ir_edges": sorted(
                edges,
                key=lambda edge: (str(edge.get("source", "")), str(edge.get("transition", "")), str(edge.get("target", ""))),
            ),
            "ir_payload": self._canonicalize_mapping(payload),
        }
        canonical_hash = self.signer.canonical_hash(canonical, apply_redaction=False)
        canonical["ir_hash"] = canonical_hash
        self._emit_event(canonical)
        return canonical

    def _canonicalize_metadata(self, metadata: dict[str, Any]) -> dict[str, Any]:
        canonical = {
            "ir_description": str(metadata.get("ir_description", "")).strip(),
            "ir_tags": sorted(str(item).strip() for item in metadata.get("ir_tags", []) if str(item).strip()),
            "ir_capabilities": sorted(str(item).strip() for item in metadata.get("ir_capabilities", []) if str(item).strip()),
            "ir_constraints": sorted(str(item).strip() for item in metadata.get("ir_constraints", []) if str(item).strip()),
            "ir_telemetry_metadata": self._canonicalize_mapping(
                dict(metadata.get("ir_telemetry_metadata", {})) if isinstance(metadata.get("ir_telemetry_metadata", {}), dict) else {}
            ),
        }
        return canonical

    def _canonicalize_mapping(self, value: dict[str, Any]) -> dict[str, Any]:
        canonical: dict[str, Any] = {}
        for key in sorted(value.keys(), key=lambda item: str(item)):
            item = value[key]
            canonical_key = str(key)
            if isinstance(item, dict):
                canonical[canonical_key] = self._canonicalize_mapping(item)
            elif isinstance(item, list):
                canonical[canonical_key] = [self._canonicalize_list_value(x) for x in item]
            else:
                canonical[canonical_key] = item
        return canonical

    def _canonicalize_list_value(self, value: Any) -> Any:
        if isinstance(value, dict):
            return self._canonicalize_mapping(value)
        if isinstance(value, list):
            return [self._canonicalize_list_value(item) for item in value]
        return value

    def _emit_event(self, canonical: dict[str, Any]) -> None:
        if self.telemetry is None:
            return
        self.telemetry.emit_ir_event(
            message="ir canonicalization applied",
            operation="ir_canonicalize",
            logical_time=0,
            metadata={
                "ir_id": canonical.get("ir_id", ""),
                "ir_hash": canonical.get("ir_hash", ""),
                "visibility": {"mode": "public", "exported": True},
            },
        )


__all__ = ["IRCanonicalizer"]
