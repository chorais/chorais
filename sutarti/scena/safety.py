from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .contracts import ScenaContract
from .errors import ScenaSafetyError


@dataclass(slots=True)
class ScenaSafetyEnforcer:
    forbidden_tokens: tuple[str, ...] = ("secret", "token", "password", "random", "time", "uuid")
    allowed_visibility: frozenset[str] = field(default_factory=lambda: frozenset({"public", "exported"}))
    allowed_node_types: frozenset[str] = field(
        default_factory=lambda: frozenset({"start", "end", "decision", "mapping", "transform", "persona_invoke", "ir_invoke", "error"})
    )

    def enforce_contract(self, contract: ScenaContract) -> None:
        if contract.scena_visibility not in self.allowed_visibility:
            raise ScenaSafetyError(
                code="E-SUT-SCENA-SAFETY-VISIBILITY",
                message="scena visibility is not permitted for bootstrap execution",
                details={"scena_id": contract.scena_id, "scena_visibility": contract.scena_visibility},
            )
        metadata = contract.scena_metadata.canonical_projection()
        self._scan_tokens(metadata)
        for node in contract.scena_nodes:
            if node.node_type not in self.allowed_node_types:
                raise ScenaSafetyError(
                    code="E-SUT-SCENA-SAFETY-NODE",
                    message="scena contains unsupported node type",
                    details={"node_id": node.node_id, "node_type": node.node_type},
                )
            self._scan_tokens(node.canonical_projection().get("node_metadata", {}), allow_time_token=node.node_type == "decision")
        for node_id, mapping in contract.scena_transitions.items():
            for outcome, target in mapping.items():
                if str(outcome) == "default":
                    raise ScenaSafetyError(
                        code="E-SUT-SCENA-SAFETY-TRANSITION",
                        message="default transitions are not permitted",
                        details={"node_id": node_id},
                    )
                if str(node_id) == str(target):
                    raise ScenaSafetyError(
                        code="E-SUT-SCENA-SAFETY-TRANSITION",
                        message="self-loop transitions are not permitted in bootstrap scena",
                        details={"node_id": node_id},
                    )

    def enforce_execution_request(self, contract: ScenaContract, request: dict[str, Any]) -> None:
        if not isinstance(request, dict):
            raise ScenaSafetyError(
                code="E-SUT-SCENA-SAFETY-REQUEST",
                message="scena execution request must be a mapping",
            )
        scena_id = str(request.get("scena_id", "")).strip()
        if scena_id != contract.scena_id:
            raise ScenaSafetyError(
                code="E-SUT-SCENA-SAFETY-IDENTITY",
                message="scena execution request identity mismatch",
                details={"expected": contract.scena_id, "provided": scena_id},
            )
        scena_version = str(request.get("scena_version", contract.scena_version)).strip()
        if scena_version != contract.scena_version:
            raise ScenaSafetyError(
                code="E-SUT-SCENA-SAFETY-VERSION",
                message="scena execution request version mismatch",
                details={"expected": contract.scena_version, "provided": scena_version},
            )
        metadata = request.get("metadata", {}) if isinstance(request.get("metadata", {}), dict) else {}
        self._scan_tokens(metadata)
        persona_id = str(request.get("persona_id", "")).strip()
        if "persona_invoke" in [node.node_type for node in contract.scena_nodes] and not persona_id:
            raise ScenaSafetyError(
                code="E-SUT-SCENA-SAFETY-PERSONA",
                message="persona-compatible scena execution requires persona_id",
                details={"scena_id": contract.scena_id},
            )

    def _scan_tokens(self, value: Any, *, allow_time_token: bool = False) -> None:
        if isinstance(value, dict):
            for key, item in value.items():
                lowered = str(key).lower()
                if self._contains_forbidden(lowered, allow_time_token=allow_time_token):
                    raise ScenaSafetyError(
                        code="E-SUT-SCENA-SAFETY-METADATA",
                        message="scena metadata contains forbidden field",
                        details={"field": key},
                    )
                self._scan_tokens(item, allow_time_token=allow_time_token)
            return
        if isinstance(value, list):
            for item in value:
                self._scan_tokens(item, allow_time_token=allow_time_token)
            return
        if isinstance(value, str):
            lowered = value.lower()
            if self._contains_forbidden(lowered, allow_time_token=allow_time_token):
                raise ScenaSafetyError(
                    code="E-SUT-SCENA-SAFETY-METADATA",
                    message="scena metadata contains forbidden token",
                    details={"value": value},
                )

    def _contains_forbidden(self, value: str, *, allow_time_token: bool) -> bool:
        for token in self.forbidden_tokens:
            if token == "time" and allow_time_token:
                continue
            if token in value:
                return True
        return False


ScenaSafetyPolicy = ScenaSafetyEnforcer


__all__ = ["ScenaSafetyEnforcer", "ScenaSafetyPolicy"]
