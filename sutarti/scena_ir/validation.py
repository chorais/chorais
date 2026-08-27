from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(slots=True)
class ScenaIRCompatibilityValidator:
    def validate_scena_ir_contracts(self, *, scena_contract: Any, ir_contract: Any) -> None:
        from ..ir.errors import IRMappingError
        from ..scena.errors import ScenaExecutionError

        scena_capabilities = set(getattr(getattr(scena_contract, "scena_metadata", None), "scena_capabilities", ()))
        ir_capabilities = set(getattr(getattr(ir_contract, "ir_metadata", None), "ir_capabilities", ()))
        if "execute" not in scena_capabilities:
            raise ScenaExecutionError(
                code="E-SUT-SCENA-IR-COMPAT",
                message="scena-ir compatibility requires scena execute capability",
                details={"scena_id": str(getattr(scena_contract, "scena_id", ""))},
            )
        if "execute" not in ir_capabilities:
            raise IRMappingError(
                code="E-SUT-IR-SCENA-COMPAT",
                message="scena-ir compatibility requires ir execute capability",
                details={"ir_id": str(getattr(ir_contract, "ir_id", ""))},
            )
        scena_constraints = set(getattr(getattr(scena_contract, "scena_metadata", None), "scena_constraints", ()))
        ir_constraints = set(getattr(getattr(ir_contract, "ir_metadata", None), "ir_constraints", ()))
        required = {"deterministic_only"}
        if not required.issubset(scena_constraints):
            raise ScenaExecutionError(
                code="E-SUT-SCENA-IR-COMPAT",
                message="scena constraints are incompatible with ir",
                details={"required": sorted(required)},
            )
        if not required.issubset(ir_constraints):
            raise IRMappingError(
                code="E-SUT-IR-SCENA-COMPAT",
                message="ir constraints are incompatible with scena",
                details={"required": sorted(required)},
            )

    def validate_metadata(self, *, scena_metadata: dict[str, Any], ir_metadata: dict[str, Any]) -> None:
        self._validate_visibility(scena_metadata, source="scena")
        self._validate_visibility(ir_metadata, source="ir")

    def _validate_visibility(self, metadata: dict[str, Any], *, source: str) -> None:
        from ..ir.errors import IRMappingError
        from ..scena.errors import ScenaExecutionError

        visibility = dict(metadata.get("visibility", {})) if isinstance(metadata.get("visibility", {}), dict) else {}
        mode = str(visibility.get("mode", "public"))
        exported = bool(visibility.get("exported", True))
        if mode not in {"public", "explicit_export"} or not exported:
            if source == "scena":
                raise ScenaExecutionError(
                    code="E-SUT-SCENA-IR-COMPAT",
                    message="scena metadata is incompatible with ir",
                    details={"mode": mode, "exported": exported},
                )
            raise IRMappingError(
                code="E-SUT-IR-SCENA-COMPAT",
                message="ir metadata is incompatible with scena",
                details={"mode": mode, "exported": exported},
            )


__all__ = ["ScenaIRCompatibilityValidator"]
