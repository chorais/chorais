from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from ..scena.errors import ScenaExecutionError
from .validation import PersonaScenaCompatibilityValidator


@dataclass(slots=True)
class ScenaToPersonaReturnRules:
    validator: PersonaScenaCompatibilityValidator = field(default_factory=PersonaScenaCompatibilityValidator)

    def validate_return(
        self,
        *,
        scena_contract: Any,
        persona_contract: Any,
        persona_request: dict[str, Any],
        scena_metadata: dict[str, Any],
    ) -> None:
        self.validator.validate_persona_scena_contracts(persona_contract=persona_contract, scena_contract=scena_contract)
        self.validator.validate_metadata(
            persona_metadata=dict(persona_request.get("metadata", {})) if isinstance(persona_request.get("metadata", {}), dict) else {},
            scena_metadata=dict(scena_metadata),
        )
        requested_persona_id = str(persona_request.get("persona_id", "")).strip()
        if not requested_persona_id or requested_persona_id != str(getattr(persona_contract, "persona_id", "")):
            raise ScenaExecutionError(
                code="E-SUT-SCENA-PER-RETURN",
                message="scena->persona invocation target mismatch",
                details={
                    "requested_persona_id": requested_persona_id,
                    "registered_persona_id": str(getattr(persona_contract, "persona_id", "")),
                },
            )
        steps = persona_request.get("steps", [])
        if not isinstance(steps, list) or not steps:
            raise ScenaExecutionError(
                code="E-SUT-SCENA-PER-RETURN",
                message="scena->persona invocation requires deterministic entry steps",
                details={"persona_id": requested_persona_id},
            )
        for step in steps:
            if not isinstance(step, dict):
                raise ScenaExecutionError(
                    code="E-SUT-SCENA-PER-RETURN",
                    message="scena->persona invocation step must be a mapping",
                    details={"persona_id": requested_persona_id},
                )
            step_id = str(step.get("step_id", ""))
            if not step_id or any(token in step_id.lower() for token in ("random", "time", "uuid")):
                raise ScenaExecutionError(
                    code="E-SUT-SCENA-PER-RETURN",
                    message="scena->persona invocation contains nondeterministic entry step",
                    details={"persona_id": requested_persona_id, "step_id": step_id},
                )


__all__ = ["ScenaToPersonaReturnRules"]
