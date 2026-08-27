from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(slots=True)
class ScenaIRSafety:
    forbidden_tokens: tuple[str, ...] = ("secret", "token", "password", "claim_hash", "signature", "random", "uuid")
    ir_system_fields: tuple[str, ...] = ("semantic_bindings", "structural_signature")

    def enforce_scena_to_ir(self, *, transition_metadata: dict[str, Any], ir_request: dict[str, Any]) -> None:
        from ..scena.errors import ScenaSafetyError

        self._scan(transition_metadata, source="scena")
        self._scan(ir_request, source="scena")
        if not isinstance(ir_request.get("metadata", {}), dict):
            raise ScenaSafetyError(
                code="E-SUT-SCENA-IR-SAFETY",
                message="scena->ir metadata must be a mapping",
            )

    def enforce_ir_to_scena(self, *, ir_payload: dict[str, Any], scena_request: dict[str, Any]) -> None:
        from ..ir.errors import IRSafetyError

        sanitized_payload = {key: value for key, value in ir_payload.items() if str(key) not in self.ir_system_fields}
        self._scan(sanitized_payload, source="ir")
        self._scan(scena_request, source="ir")
        if not isinstance(scena_request.get("metadata", {}), dict):
            raise IRSafetyError(
                code="E-SUT-IR-SCENA-SAFETY",
                message="ir->scena metadata must be a mapping",
            )

    def _scan(self, value: Any, *, source: str) -> None:
        from ..ir.errors import IRSafetyError
        from ..scena.errors import ScenaSafetyError

        if isinstance(value, dict):
            for key, item in value.items():
                if source == "ir" and str(key) in self.ir_system_fields:
                    continue
                lowered = str(key).lower()
                if any(token in lowered for token in self.forbidden_tokens):
                    if source == "scena":
                        raise ScenaSafetyError(
                            code="E-SUT-SCENA-IR-SAFETY",
                            message="unsafe scena-ir metadata detected",
                            details={"field": key},
                        )
                    raise IRSafetyError(
                        code="E-SUT-IR-SCENA-SAFETY",
                        message="unsafe ir-scena metadata detected",
                        details={"field": key},
                    )
                self._scan(item, source=source)
            return
        if isinstance(value, list):
            for item in value:
                self._scan(item, source=source)
            return
        if isinstance(value, str):
            lowered = value.lower()
            if any(token in lowered for token in self.forbidden_tokens):
                if source == "scena":
                    raise ScenaSafetyError(
                        code="E-SUT-SCENA-IR-SAFETY",
                        message="unsafe scena-ir token detected",
                        details={"value": value},
                    )
                raise IRSafetyError(
                    code="E-SUT-IR-SCENA-SAFETY",
                    message="unsafe ir-scena token detected",
                    details={"value": value},
                )


__all__ = ["ScenaIRSafety"]
