from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .errors import IRSafetyError
from .schema import IRSchema


@dataclass(slots=True)
class IRSafetyEnforcer:
    forbidden_tokens: tuple[str, ...] = ("secret", "token", "password", "random", "time", "uuid")
    allowed_visibility: frozenset[str] = field(default_factory=lambda: frozenset({"public", "exported"}))

    def enforce_contract(self, contract: IRSchema) -> None:
        if contract.ir_visibility not in self.allowed_visibility:
            raise IRSafetyError(
                code="E-SUT-IR-SAFETY-VISIBILITY",
                message="ir visibility is not permitted",
                details={"ir_id": contract.ir_id, "ir_visibility": contract.ir_visibility},
            )
        self._scan_tokens(contract.ir_metadata.canonical_projection())
        self._scan_tokens(contract.ir_payload)
        for node in contract.ir_nodes:
            self._scan_tokens(node.canonical_projection())
        for edge in contract.ir_edges:
            if edge.source == edge.target:
                raise IRSafetyError(
                    code="E-SUT-IR-SAFETY-EDGE",
                    message="ir self-loop is not permitted",
                    details={"ir_id": contract.ir_id, "node_id": edge.source},
                )

    def enforce_execution_request(self, contract: IRSchema, request: dict[str, Any]) -> None:
        if not isinstance(request, dict):
            raise IRSafetyError(
                code="E-SUT-IR-SAFETY-REQUEST",
                message="ir execution request must be a mapping",
            )
        ir_id = str(request.get("ir_id", "")).strip()
        if ir_id != contract.ir_id:
            raise IRSafetyError(
                code="E-SUT-IR-SAFETY-IDENTITY",
                message="ir execution request identity mismatch",
                details={"expected": contract.ir_id, "provided": ir_id},
            )
        ir_version = str(request.get("ir_version", contract.ir_version)).strip()
        if ir_version != contract.ir_version:
            raise IRSafetyError(
                code="E-SUT-IR-SAFETY-VERSION",
                message="ir execution request version mismatch",
                details={"expected": contract.ir_version, "provided": ir_version},
            )
        metadata = request.get("metadata", {}) if isinstance(request.get("metadata", {}), dict) else {}
        visibility = metadata.get("visibility", {}) if isinstance(metadata.get("visibility", {}), dict) else {}
        mode = str(visibility.get("mode", "public"))
        exported = bool(visibility.get("exported", True))
        if mode not in {"public", "exported"} or not exported:
            raise IRSafetyError(
                code="E-SUT-IR-SAFETY-PRIVACY",
                message="ir execution request violates visibility policy",
                details={"mode": mode, "exported": exported},
            )
        self._scan_tokens(metadata)
        persona_id = str(request.get("persona_id", "")).strip()
        scena_id = str(request.get("scena_id", "")).strip()
        if contract.ir_type == "persona-call" and not persona_id:
            raise IRSafetyError(
                code="E-SUT-IR-SAFETY-PERSONA",
                message="persona-compatible ir execution requires persona_id",
                details={"ir_id": contract.ir_id},
            )
        if contract.ir_type == "scena-call" and not scena_id:
            raise IRSafetyError(
                code="E-SUT-IR-SAFETY-SCENA",
                message="scena-compatible ir execution requires scena_id",
                details={"ir_id": contract.ir_id},
            )

    def _scan_tokens(self, value: Any) -> None:
        if isinstance(value, dict):
            for key, item in value.items():
                lowered = str(key).lower()
                if any(token in lowered for token in self.forbidden_tokens):
                    raise IRSafetyError(
                        code="E-SUT-IR-SAFETY-METADATA",
                        message="ir metadata contains forbidden field",
                        details={"field": key},
                    )
                self._scan_tokens(item)
            return
        if isinstance(value, list):
            for item in value:
                self._scan_tokens(item)
            return
        if isinstance(value, tuple):
            for item in value:
                self._scan_tokens(item)
            return
        if isinstance(value, str):
            lowered = value.lower()
            if any(token in lowered for token in self.forbidden_tokens):
                raise IRSafetyError(
                    code="E-SUT-IR-SAFETY-METADATA",
                    message="ir metadata contains forbidden token",
                    details={"value": value},
                )


IRSafetyPolicy = IRSafetyEnforcer


__all__ = ["IRSafetyEnforcer", "IRSafetyPolicy"]
