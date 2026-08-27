from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from ..persona.errors import PersonaExecutionError
from ..scena.errors import ScenaExecutionError


@dataclass(slots=True)
class PersonaScenaCompatibilityValidator:
    def validate_persona_scena_contracts(self, *, persona_contract: Any, scena_contract: Any) -> None:
        persona_capabilities = set(getattr(persona_contract, "capabilities", ()))
        scena_capabilities = set(getattr(getattr(scena_contract, "scena_metadata", None), "scena_capabilities", ()))
        if "execute" not in persona_capabilities:
            raise PersonaExecutionError(
                code="E-SUT-PER-SCENA-COMPAT",
                message="persona-scena compatibility requires persona execute capability",
                details={"persona_id": str(getattr(persona_contract, "persona_id", ""))},
            )
        if "execute" not in scena_capabilities:
            raise ScenaExecutionError(
                code="E-SUT-SCENA-PER-COMPAT",
                message="persona-scena compatibility requires scena execute capability",
                details={"scena_id": str(getattr(scena_contract, "scena_id", ""))},
            )
        persona_constraints = set(getattr(persona_contract, "constraints", ()))
        scena_constraints = set(getattr(getattr(scena_contract, "scena_metadata", None), "scena_constraints", ()))
        required_constraints = {"deterministic_only"}
        if not required_constraints.issubset(persona_constraints):
            raise PersonaExecutionError(
                code="E-SUT-PER-SCENA-COMPAT",
                message="persona constraints are incompatible with scena",
                details={
                    "persona_id": str(getattr(persona_contract, "persona_id", "")),
                    "required": sorted(required_constraints),
                },
            )
        if not required_constraints.issubset(scena_constraints):
            raise ScenaExecutionError(
                code="E-SUT-SCENA-PER-COMPAT",
                message="scena constraints are incompatible with persona",
                details={
                    "scena_id": str(getattr(scena_contract, "scena_id", "")),
                    "required": sorted(required_constraints),
                },
            )

    def validate_metadata(self, *, persona_metadata: dict[str, Any], scena_metadata: dict[str, Any]) -> None:
        self._validate_visibility(persona_metadata, source="persona")
        self._validate_visibility(scena_metadata, source="scena")

    def _validate_visibility(self, metadata: dict[str, Any], *, source: str) -> None:
        visibility = dict(metadata.get("visibility", {})) if isinstance(metadata.get("visibility", {}), dict) else {}
        mode = str(visibility.get("mode", "public"))
        exported = bool(visibility.get("exported", True))
        if mode not in {"public", "explicit_export"} or not exported:
            code = "E-SUT-PER-SCENA-COMPAT" if source == "persona" else "E-SUT-SCENA-PER-COMPAT"
            message = "persona metadata is incompatible with scena" if source == "persona" else "scena metadata is incompatible with persona"
            error_cls = PersonaExecutionError if source == "persona" else ScenaExecutionError
            raise error_cls(
                code=code,
                message=message,
                details={"mode": mode, "exported": exported},
            )


__all__ = ["PersonaScenaCompatibilityValidator"]
