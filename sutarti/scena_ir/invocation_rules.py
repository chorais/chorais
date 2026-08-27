from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .validation import ScenaIRCompatibilityValidator


@dataclass(slots=True)
class ScenaToIRInvocationRules:
    validator: ScenaIRCompatibilityValidator = field(default_factory=ScenaIRCompatibilityValidator)

    def validate_invocation(
        self,
        *,
        scena_contract: Any,
        ir_contract: Any,
        ir_request: dict[str, Any],
        scena_metadata: dict[str, Any],
    ) -> None:
        from ..scena.errors import ScenaExecutionError

        self.validator.validate_scena_ir_contracts(scena_contract=scena_contract, ir_contract=ir_contract)
        self.validator.validate_metadata(
            scena_metadata=dict(scena_metadata),
            ir_metadata=dict(ir_request.get("metadata", {})) if isinstance(ir_request.get("metadata", {}), dict) else {},
        )
        requested_ir_id = str(ir_request.get("ir_id", "")).strip()
        if not requested_ir_id or requested_ir_id != str(getattr(ir_contract, "ir_id", "")):
            raise ScenaExecutionError(
                code="E-SUT-SCENA-IR-INVOKE",
                message="scena->ir invocation target mismatch",
                details={
                    "requested_ir_id": requested_ir_id,
                    "registered_ir_id": str(getattr(ir_contract, "ir_id", "")),
                },
            )
        nodes = tuple(getattr(ir_contract, "ir_nodes", ()))
        start_nodes = sorted(node.node_id for node in nodes if str(getattr(node, "node_type", "")) == "start")
        if len(start_nodes) != 1:
            raise ScenaExecutionError(
                code="E-SUT-SCENA-IR-INVOKE",
                message="scena->ir invocation requires deterministic ir start node",
                details={"ir_id": str(getattr(ir_contract, "ir_id", ""))},
            )
        edges = tuple(getattr(ir_contract, "ir_edges", ()))
        start_transitions = sorted(
            str(edge.transition)
            for edge in edges
            if str(edge.source) == start_nodes[0]
        )
        if not start_transitions:
            raise ScenaExecutionError(
                code="E-SUT-SCENA-IR-INVOKE",
                message="scena->ir invocation requires deterministic ir start transitions",
                details={"ir_id": str(getattr(ir_contract, "ir_id", ""))},
            )
        if any(token in transition.lower() for transition in start_transitions for token in ("random", "time", "uuid", "default")):
            raise ScenaExecutionError(
                code="E-SUT-SCENA-IR-INVOKE",
                message="scena->ir invocation contains nondeterministic transition",
                details={"ir_id": str(getattr(ir_contract, "ir_id", ""))},
            )


__all__ = ["ScenaToIRInvocationRules"]
