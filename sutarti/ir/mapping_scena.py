from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .errors import IRMappingError
from .schema import IRSchema
from .transforms import IRTransformRuntime
from ..scena_ir.runtime import ScenaIRIntegrationRuntime


@dataclass(slots=True)
class IRScenaMapper:
    telemetry: Any | None = None
    transformer: IRTransformRuntime | None = None
    scena_registry: Any | None = None
    scena_ir_runtime: ScenaIRIntegrationRuntime = field(default_factory=ScenaIRIntegrationRuntime)

    def map_contract(self, contract: IRSchema) -> dict[str, Any]:
        self.scena_ir_runtime.set_telemetry(self.telemetry)
        transformed_contract = contract
        transform_report: dict[str, Any] | None = None
        if self.transformer is not None:
            transformed_contract, report = self.transformer.apply_to_contract(contract)
            transform_report = report.to_dict()
        scena_ir_envelope: dict[str, Any] | None = None
        scena_ir_target_id = str(transformed_contract.ir_payload.get("scena_id", "")).strip()
        if transformed_contract.ir_type == "scena-call":
            if not scena_ir_target_id:
                raise IRMappingError(
                    code="E-SUT-IR-SCENA-RETURN",
                    message="ir->scena invocation requires scena_id",
                    details={"ir_id": transformed_contract.ir_id},
                )
            if self.scena_registry is not None:
                try:
                    scena_contract = self.scena_registry.lookup(scena_ir_target_id)
                    scena_request = {
                        "scena_id": scena_ir_target_id,
                        "metadata": {
                            "visibility": {"mode": transformed_contract.ir_visibility, "exported": transformed_contract.ir_visibility != "private"},
                            "ir_id": transformed_contract.ir_id,
                        },
                    }
                    self.scena_ir_runtime.validate_ir_to_scena(
                        ir_contract=transformed_contract,
                        scena_contract=scena_contract,
                        scena_request=scena_request,
                        ir_metadata={
                            "ir_id": transformed_contract.ir_id,
                            "ir_hash": transformed_contract.ir_hash,
                            "visibility": {"mode": transformed_contract.ir_visibility, "exported": transformed_contract.ir_visibility != "private"},
                        },
                        ir_payload=dict(transformed_contract.ir_payload),
                    )
                    scena_ir_envelope = self.scena_ir_runtime.build_envelope(
                        scena_id=scena_ir_target_id,
                        ir_id=transformed_contract.ir_id,
                        scena_metadata={
                            "scena_id": scena_ir_target_id,
                            "visibility": {"mode": scena_contract.scena_visibility, "exported": scena_contract.scena_visibility != "private"},
                        },
                        ir_metadata={
                            "ir_id": transformed_contract.ir_id,
                            "ir_hash": transformed_contract.ir_hash,
                            "visibility": {"mode": transformed_contract.ir_visibility, "exported": transformed_contract.ir_visibility != "private"},
                        },
                        scena_transition_metadata={"direction": "ir_to_scena", "entry": "start"},
                        ir_transform_metadata=transform_report or {},
                    )
                except IRMappingError:
                    raise
                except Exception as exc:
                    raise IRMappingError(
                        code="E-SUT-IR-SCENA-RETURN",
                        message="ir->scena invocation failed",
                        details={
                            "ir_id": transformed_contract.ir_id,
                            "scena_id": scena_ir_target_id,
                            "upstream_error": type(exc).__name__,
                            "error": str(exc),
                        },
                    ) from exc
        scena_definition = {
            "scena_id": scena_ir_target_id or f"{transformed_contract.ir_id}.scena",
            "scena_version": transformed_contract.ir_version,
            "scena_type": self._scena_type(transformed_contract.ir_type),
            "scena_visibility": transformed_contract.ir_visibility,
            "scena_metadata": {
                "scena_description": transformed_contract.ir_metadata.ir_description,
                "scena_tags": list(transformed_contract.ir_metadata.ir_tags),
                "scena_capabilities": list(transformed_contract.ir_metadata.ir_capabilities),
                "scena_constraints": list(transformed_contract.ir_metadata.ir_constraints),
                "scena_telemetry_metadata": {
                    **transformed_contract.ir_metadata.canonical_projection().get("ir_telemetry_metadata", {}),
                    "ir_id": transformed_contract.ir_id,
                    "ir_hash": transformed_contract.ir_hash,
                },
                "scena_ir": dict(scena_ir_envelope or {}),
            },
            "scena_nodes": [
                {
                    "node_id": node.node_id,
                    "node_type": self._node_type(node.node_type),
                    "node_metadata": {
                        **node.canonical_projection().get("node_metadata", {}),
                        "ir_node_type": node.node_type,
                    },
                }
                for node in transformed_contract.ir_nodes
            ],
            "scena_transitions": self._group_edges(transformed_contract),
        }
        self._validate_scena_definition(scena_definition)
        result = {
            "ir_id": transformed_contract.ir_id,
            "ir_hash": transformed_contract.ir_hash,
            "scena_definition": scena_definition,
            "scena_contract": scena_definition,
            "scena_id": scena_definition["scena_id"],
            "ir_transform": transform_report or {},
            "scena_ir": dict(scena_ir_envelope or {}),
        }
        self._emit_event(transformed_contract, scena_definition, transform_report=transform_report)
        return result

    def _scena_type(self, ir_type: str) -> str:
        if ir_type == "mapping":
            return "flow"
        if ir_type == "transform":
            return "mapping"
        return "orchestration"

    def _node_type(self, ir_node_type: str) -> str:
        if ir_node_type in {"persona-call", "scena-call"}:
            return "persona_invoke" if ir_node_type == "persona-call" else "ir_invoke"
        return ir_node_type if ir_node_type in {"start", "end", "mapping", "transform", "decision", "error"} else "mapping"

    def _emit_event(self, contract: IRSchema, scena_definition: dict[str, Any], *, transform_report: dict[str, Any] | None) -> None:
        if self.telemetry is None:
            return
        metadata = {
            "ir_id": contract.ir_id,
            "scena_id": scena_definition["scena_id"],
            "visibility": {"mode": "public", "exported": True},
        }
        if transform_report is not None:
            metadata["transform"] = dict(transform_report)
        self.telemetry.emit_ir_event(
            message="ir mapped to scena",
            operation="ir_map_scena",
            logical_time=0,
            metadata=metadata,
        )

    def _group_edges(self, contract: IRSchema) -> dict[str, dict[str, str]]:
        grouped: dict[str, dict[str, str]] = {}
        for edge in contract.ir_edges:
            grouped.setdefault(edge.source, {})[edge.transition] = edge.target
        return {source: {transition: grouped[source][transition] for transition in sorted(grouped[source].keys())} for source in sorted(grouped.keys())}

    def _validate_scena_definition(self, scena_definition: dict[str, Any]) -> None:
        nodes = scena_definition.get("scena_nodes", [])
        transitions = scena_definition.get("scena_transitions", {})
        start_nodes = [node for node in nodes if node.get("node_type") == "start"]
        end_nodes = [node for node in nodes if node.get("node_type") == "end"]
        if len(start_nodes) != 1 or len(end_nodes) != 1:
            raise IRMappingError(
                code="E-SUT-IR-MAP-SCENA",
                message="mapped scena definition is not compatible",
                details={"scena_id": scena_definition["scena_id"]},
            )
        node_ids = {str(node.get("node_id", "")) for node in nodes}
        for source, mapping in transitions.items():
            if str(source) not in node_ids:
                raise IRMappingError(
                    code="E-SUT-IR-MAP-SCENA",
                    message="mapped scena transition source is invalid",
                    details={"source": source},
                )
            for target in mapping.values():
                if str(target) not in node_ids:
                    raise IRMappingError(
                        code="E-SUT-IR-MAP-SCENA",
                        message="mapped scena transition target is invalid",
                        details={"source": source, "target": target},
                    )


__all__ = ["IRScenaMapper"]
