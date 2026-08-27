from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from ..errors import IRMappingError


@dataclass(slots=True)
class IRSemanticTransformer:
    telemetry: Any | None = None

    def transform(self, definition: dict[str, Any]) -> dict[str, Any]:
        transformed = dict(definition)
        ir_type = str(transformed.get("ir_type", "")).strip()
        payload = dict(transformed.get("ir_payload", {})) if isinstance(transformed.get("ir_payload", {}), dict) else {}
        if ir_type == "persona-call":
            persona_id = str(payload.get("persona_id", "")).strip()
            if not persona_id:
                raise IRMappingError(
                    code="E-SUT-IR-TRANSFORM-SEMANTIC",
                    message="persona-call semantic transform requires persona_id",
                    details={"ir_id": str(transformed.get("ir_id", ""))},
                )
        if ir_type == "scena-call":
            scena_id = str(payload.get("scena_id", "")).strip()
            if not scena_id:
                raise IRMappingError(
                    code="E-SUT-IR-TRANSFORM-SEMANTIC",
                    message="scena-call semantic transform requires scena_id",
                    details={"ir_id": str(transformed.get("ir_id", ""))},
                )
        payload["semantic_bindings"] = {
            "ir_type": ir_type,
            "compatibility": {
                "scena": ir_type in {"mapping", "transform", "orchestration", "scena-call"},
                "persona": ir_type in {"mapping", "transform", "orchestration", "persona-call"},
                "execution": True,
            },
        }
        transformed["ir_payload"] = payload
        self._emit_event(transformed)
        return transformed

    def semantic_to_scena(self, definition: dict[str, Any]) -> dict[str, Any]:
        payload = dict(definition.get("ir_payload", {})) if isinstance(definition.get("ir_payload", {}), dict) else {}
        return {
            "scena_semantics": {
                "ir_type": str(definition.get("ir_type", "")).strip(),
                "semantic_bindings": dict(payload.get("semantic_bindings", {})),
            }
        }

    def semantic_to_persona(self, definition: dict[str, Any]) -> dict[str, Any]:
        payload = dict(definition.get("ir_payload", {})) if isinstance(definition.get("ir_payload", {}), dict) else {}
        return {
            "persona_semantics": {
                "ir_type": str(definition.get("ir_type", "")).strip(),
                "semantic_bindings": dict(payload.get("semantic_bindings", {})),
            }
        }

    def semantic_to_execution(self, definition: dict[str, Any]) -> dict[str, Any]:
        payload = dict(definition.get("ir_payload", {})) if isinstance(definition.get("ir_payload", {}), dict) else {}
        return {
            "execution_semantics": {
                "ir_type": str(definition.get("ir_type", "")).strip(),
                "semantic_bindings": dict(payload.get("semantic_bindings", {})),
            }
        }

    def _emit_event(self, transformed: dict[str, Any]) -> None:
        if self.telemetry is None:
            return
        self.telemetry.emit_ir_event(
            message="ir semantic transform applied",
            operation="ir_semantic_transform",
            logical_time=0,
            metadata={
                "ir_id": str(transformed.get("ir_id", "")),
                "ir_type": str(transformed.get("ir_type", "")),
                "visibility": {"mode": "public", "exported": True},
            },
        )


__all__ = ["IRSemanticTransformer"]
