from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from .errors import IRMappingError
from .schema import IRSchema
from .transforms import IRTransformRuntime


@dataclass(slots=True)
class IRPersonaMapper:
    telemetry: Any | None = None
    transformer: IRTransformRuntime | None = None

    def map_request(self, contract: IRSchema) -> dict[str, Any]:
        transformed_contract = contract
        transform_report: dict[str, Any] | None = None
        if self.transformer is not None:
            transformed_contract, report = self.transformer.apply_to_contract(contract)
            transform_report = report.to_dict()
        persona_id = str(transformed_contract.ir_payload.get("persona_id", f"{transformed_contract.ir_id}.persona"))
        if transformed_contract.ir_type == "persona-call" and not persona_id:
            raise IRMappingError(
                code="E-SUT-IR-MAP-PERSONA",
                message="persona-compatible ir mapping requires persona_id",
                details={"ir_id": transformed_contract.ir_id},
            )
        request = {
            "ir_id": transformed_contract.ir_id,
            "ir_version": transformed_contract.ir_version,
            "persona_id": persona_id,
            "persona_version": transformed_contract.ir_version,
            "steps": [
                {
                    "step_id": f"ir.{transformed_contract.ir_id}.{node.node_id}",
                    "step_version": transformed_contract.ir_version,
                    "depends_on": [],
                }
                for node in transformed_contract.ir_nodes
            ],
            "metadata": {
                "visibility": {"mode": transformed_contract.ir_visibility, "exported": transformed_contract.ir_visibility != "private"},
                "ir": transformed_contract.canonical_projection(),
            },
            "ir_transform": transform_report or {},
        }
        self._emit_event(transformed_contract, request)
        return request

    def _emit_event(self, contract: IRSchema, request: dict[str, Any]) -> None:
        if self.telemetry is None:
            return
        metadata = {
            "ir_id": contract.ir_id,
            "persona_id": request["persona_id"],
            "visibility": {"mode": "public", "exported": True},
        }
        if isinstance(request.get("ir_transform", {}), dict) and request.get("ir_transform"):
            metadata["transform"] = dict(request.get("ir_transform", {}))
        self.telemetry.emit_ir_event(
            message="ir mapped to persona",
            operation="ir_map_persona",
            logical_time=0,
            metadata=metadata,
        )


__all__ = ["IRPersonaMapper"]
