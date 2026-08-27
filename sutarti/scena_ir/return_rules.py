from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, field
from typing import Any

from .validation import ScenaIRCompatibilityValidator


@dataclass(slots=True)
class IRToScenaReturnRules:
    validator: ScenaIRCompatibilityValidator = field(default_factory=ScenaIRCompatibilityValidator)

    def validate_return(
        self,
        *,
        ir_contract: Any,
        scena_contract: Any,
        scena_request: dict[str, Any],
        ir_metadata: dict[str, Any],
    ) -> None:
        from ..ir.errors import IRMappingError

        self.validator.validate_scena_ir_contracts(scena_contract=scena_contract, ir_contract=ir_contract)
        self.validator.validate_metadata(
            scena_metadata=dict(scena_request.get("metadata", {})) if isinstance(scena_request.get("metadata", {}), dict) else {},
            ir_metadata=dict(ir_metadata),
        )
        requested_scena_id = str(scena_request.get("scena_id", "")).strip()
        if not requested_scena_id or requested_scena_id != str(getattr(scena_contract, "scena_id", "")):
            raise IRMappingError(
                code="E-SUT-IR-SCENA-RETURN",
                message="ir->scena invocation target mismatch",
                details={
                    "requested_scena_id": requested_scena_id,
                    "registered_scena_id": str(getattr(scena_contract, "scena_id", "")),
                },
            )
        node_index = scena_contract.node_index()
        start_nodes = sorted(node_id for node_id, node in node_index.items() if str(node.node_type) == "start")
        if len(start_nodes) != 1:
            raise IRMappingError(
                code="E-SUT-IR-SCENA-RETURN",
                message="ir->scena invocation requires deterministic scena start node",
                details={"scena_id": str(getattr(scena_contract, "scena_id", ""))},
            )
        transitions = scena_contract.scena_transitions.get(start_nodes[0], {})
        if not isinstance(transitions, Mapping) or not transitions:
            raise IRMappingError(
                code="E-SUT-IR-SCENA-RETURN",
                message="ir->scena invocation requires deterministic scena start transitions",
                details={"scena_id": str(getattr(scena_contract, "scena_id", ""))},
            )
        transition_keys = sorted(str(key) for key in transitions.keys())
        if any(token in key.lower() for key in transition_keys for token in ("random", "time", "uuid", "default")):
            raise IRMappingError(
                code="E-SUT-IR-SCENA-RETURN",
                message="ir->scena invocation contains nondeterministic transition",
                details={"scena_id": str(getattr(scena_contract, "scena_id", ""))},
            )


__all__ = ["IRToScenaReturnRules"]
