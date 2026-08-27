from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from ..persona.errors import PersonaExecutionError
from ..scena.errors import ScenaExecutionError


@dataclass(slots=True)
class PersonaScenaSafety:
    forbidden_tokens: tuple[str, ...] = ("secret", "token", "password", "claim_hash", "signature", "random", "uuid")

    def enforce_persona_to_scena(self, *, memory_context: dict[str, Any], scena_request: dict[str, Any]) -> None:
        self._scan(memory_context, source="persona")
        self._scan(scena_request, source="persona")
        if not isinstance(scena_request.get("decision_inputs", {}), dict):
            raise PersonaExecutionError(
                code="E-SUT-PER-SCENA-SAFETY",
                message="persona->scena decision_inputs must be a mapping",
            )

    def enforce_scena_to_persona(self, *, transition_metadata: dict[str, Any], persona_request: dict[str, Any]) -> None:
        self._scan(transition_metadata, source="scena")
        self._scan(persona_request, source="scena")
        steps = persona_request.get("steps", [])
        if not isinstance(steps, list) or not steps:
            raise ScenaExecutionError(
                code="E-SUT-SCENA-PER-SAFETY",
                message="scena->persona requires deterministic steps",
            )

    def _scan(self, value: Any, *, source: str) -> None:
        if isinstance(value, dict):
            for key, item in value.items():
                lowered = str(key).lower()
                if any(token in lowered for token in self.forbidden_tokens):
                    if source == "persona":
                        raise PersonaExecutionError(
                            code="E-SUT-PER-SCENA-SAFETY",
                            message="unsafe persona->scena metadata detected",
                            details={"field": key},
                        )
                    raise ScenaExecutionError(
                        code="E-SUT-SCENA-PER-SAFETY",
                        message="unsafe scena->persona metadata detected",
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
                if source == "persona":
                    raise PersonaExecutionError(
                        code="E-SUT-PER-SCENA-SAFETY",
                        message="unsafe persona->scena token detected",
                        details={"value": value},
                    )
                raise ScenaExecutionError(
                    code="E-SUT-SCENA-PER-SAFETY",
                    message="unsafe scena->persona token detected",
                    details={"value": value},
                )


__all__ = ["PersonaScenaSafety"]
