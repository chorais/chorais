from __future__ import annotations

from dataclasses import dataclass, field
import warnings
from typing import Any

from .errors import IRMappingError
from .mapping_persona import IRPersonaMapper
from .mapping_scena import IRScenaMapper
from .schema import IRSchema
from .transforms import IRTransformRuntime


@dataclass(slots=True)
class IRExecutionMapper:
    telemetry: Any | None = None
    transformer: IRTransformRuntime | None = None
    scena_mapper: IRScenaMapper = field(default_factory=IRScenaMapper)
    persona_mapper: IRPersonaMapper = field(default_factory=IRPersonaMapper)
    cluster_adapter: Any | None = None

    def __post_init__(self) -> None:
        if self.transformer is not None:
            self.scena_mapper.transformer = self.transformer
            self.persona_mapper.transformer = self.transformer

    def map_request(
        self,
        contract: IRSchema,
        *,
        cluster_request: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        delegation_mode = "permissive"
        if isinstance(cluster_request, dict):
            delegation_mode = str(cluster_request.get("delegation_mode", "permissive") or "permissive").lower()
            if delegation_mode not in {"strict", "permissive"}:
                delegation_mode = "permissive"

        transformed_contract = contract
        transform_report: dict[str, Any] | None = None
        if self.transformer is not None:
            transformed_contract, report = self.transformer.apply_to_contract(contract)
            transform_report = report.to_dict()
        request: dict[str, Any] = {
            "ir_id": transformed_contract.ir_id,
            "ir_hash": transformed_contract.ir_hash,
            "ir_version": transformed_contract.ir_version,
            "ir_type": transformed_contract.ir_type,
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
            "delegation": {
                "local_execution": "chorais",
                "ir": {
                    "status": "unavailable",
                    "mode": delegation_mode,
                    "diagnostic": "ir_delegation_pending_tranche",
                },
            },
        }
        if delegation_mode == "strict":
            raise IRMappingError(
                code="E-SUT-DELEGATION-IR",
                message="strict delegation requires chorais ir execution surface",
                details={
                    "ir_id": transformed_contract.ir_id,
                    "ir_type": transformed_contract.ir_type,
                    "diagnostic": "ir_delegation_pending_tranche",
                },
            )
        warnings.warn(
            "ir delegation surface unavailable; using mapped fallback until ir delegation tranche",
            RuntimeWarning,
            stacklevel=2,
        )

        if transformed_contract.ir_type == "persona-call":
            persona_request = self.persona_mapper.map_request(transformed_contract)
            request.update(persona_request)
        elif transformed_contract.ir_type == "scena-call":
            scena_request = self.scena_mapper.map_contract(transformed_contract)
            request["scena_id"] = str(transformed_contract.ir_payload.get("scena_id", scena_request["scena_id"]))
            request["scena_version"] = transformed_contract.ir_version
            request["scena_metadata"] = {
                "visibility": {"mode": transformed_contract.ir_visibility, "exported": transformed_contract.ir_visibility != "private"},
                "ir": transformed_contract.canonical_projection(),
            }
            request["decision_inputs"] = {}
        if self.cluster_adapter is not None and cluster_request is not None:
            cluster_id = str(cluster_request.get("cluster_id", "")).strip()
            if cluster_id:
                cluster_context = self.cluster_adapter.route_request(
                    cluster_id=cluster_id,
                    request={
                        "cluster_id": cluster_id,
                        "route_kind": "ir",
                        "ir_id": transformed_contract.ir_id,
                        "scheduling_strategy": str(cluster_request.get("scheduling_strategy", "")).strip(),
                        "failover_strategy": str(cluster_request.get("failover_strategy", "")).strip(),
                        "retry_strategy": str(cluster_request.get("retry_strategy", "")).strip(),
                        "load_balancing_strategy": str(cluster_request.get("load_balancing_strategy", "")).strip(),
                        "max_attempts": int(cluster_request.get("max_attempts", 2) or 2),
                        "metadata": dict(cluster_request.get("metadata", {})) if isinstance(cluster_request.get("metadata", {}), dict) else {},
                    },
                    logical_time=int(cluster_request.get("logical_time", 0) or 0),
                    source="ir",
                )
                request["cluster"] = dict(cluster_context)
                request["cluster_request"] = {
                    "cluster_id": cluster_id,
                    "route_kind": "ir",
                    "scheduling_strategy": str(cluster_request.get("scheduling_strategy", "")).strip(),
                    "failover_strategy": str(cluster_request.get("failover_strategy", "")).strip(),
                    "retry_strategy": str(cluster_request.get("retry_strategy", "")).strip(),
                    "load_balancing_strategy": str(cluster_request.get("load_balancing_strategy", "")).strip(),
                    "max_attempts": int(cluster_request.get("max_attempts", 2) or 2),
                }
        self._emit_event(transformed_contract, request)
        return request

    def _emit_event(self, contract: IRSchema, request: dict[str, Any]) -> None:
        if self.telemetry is None:
            return
        metadata = {
            "ir_id": contract.ir_id,
            "ir_type": contract.ir_type,
            "visibility": {"mode": "public", "exported": True},
        }
        if isinstance(request.get("ir_transform", {}), dict) and request.get("ir_transform"):
            metadata["transform"] = dict(request.get("ir_transform", {}))
        self.telemetry.emit_ir_event(
            message="ir mapped to execution",
            operation="ir_map_execution",
            logical_time=0,
            metadata=metadata,
        )


__all__ = ["IRExecutionMapper"]
