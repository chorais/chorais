from __future__ import annotations

from dataclasses import dataclass, field
from collections.abc import Mapping
from typing import Any

from ..persona.errors import PersonaExecutionError
from .validation import PersonaScenaCompatibilityValidator


@dataclass(slots=True)
class PersonaToScenaInvocationRules:
    validator: PersonaScenaCompatibilityValidator = field(default_factory=PersonaScenaCompatibilityValidator)

    def validate_invocation(
        self,
        *,
        persona_contract: Any,
        scena_contract: Any,
        scena_request: dict[str, Any],
        persona_metadata: dict[str, Any],
    ) -> None:
        self.validator.validate_persona_scena_contracts(persona_contract=persona_contract, scena_contract=scena_contract)
        self.validator.validate_metadata(
            persona_metadata=dict(persona_metadata),
            scena_metadata=dict(scena_request.get("metadata", {})) if isinstance(scena_request.get("metadata", {}), dict) else {},
        )
        requested_scena_id = str(scena_request.get("scena_id", "")).strip()
        if not requested_scena_id or requested_scena_id != str(getattr(scena_contract, "scena_id", "")):
            raise PersonaExecutionError(
                code="E-SUT-PER-SCENA-INVOKE",
                message="persona->scena invocation target mismatch",
                details={
                    "requested_scena_id": requested_scena_id,
                    "registered_scena_id": str(getattr(scena_contract, "scena_id", "")),
                },
            )
        node_index = scena_contract.node_index()
        start_nodes = [node_id for node_id, node in node_index.items() if str(node.node_type) == "start"]
        if len(start_nodes) != 1:
            raise PersonaExecutionError(
                code="E-SUT-PER-SCENA-INVOKE",
                message="persona->scena invocation requires deterministic start node",
                details={"scena_id": str(getattr(scena_contract, "scena_id", ""))},
            )
        transition_map = scena_contract.scena_transitions.get(start_nodes[0], {})
        if not isinstance(transition_map, Mapping) or not transition_map:
            raise PersonaExecutionError(
                code="E-SUT-PER-SCENA-INVOKE",
                message="persona->scena invocation requires deterministic start transitions",
                details={"scena_id": str(getattr(scena_contract, "scena_id", ""))},
            )
        transition_keys = sorted(str(key) for key in transition_map.keys())
        if any("default" == key or "random" in key.lower() or "time" in key.lower() or "uuid" in key.lower() for key in transition_keys):
            raise PersonaExecutionError(
                code="E-SUT-PER-SCENA-INVOKE",
                message="persona->scena invocation contains nondeterministic transition",
                details={"scena_id": str(getattr(scena_contract, "scena_id", ""))},
            )


__all__ = ["PersonaToScenaInvocationRules"]
