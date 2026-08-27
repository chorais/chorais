from __future__ import annotations

from dataclasses import dataclass, field
from types import MappingProxyType
from typing import Any

from .errors import IRContractError


def _freeze_value(value: Any) -> Any:
    if isinstance(value, dict):
        return MappingProxyType({str(key): _freeze_value(value[key]) for key in sorted(value.keys(), key=lambda item: str(item))})
    if isinstance(value, list):
        return tuple(_freeze_value(item) for item in value)
    if isinstance(value, tuple):
        return tuple(_freeze_value(item) for item in value)
    return value


def _thaw_value(value: Any) -> Any:
    if isinstance(value, MappingProxyType):
        return {key: _thaw_value(item) for key, item in value.items()}
    if isinstance(value, tuple):
        return [_thaw_value(item) for item in value]
    return value


@dataclass(frozen=True, slots=True)
class IRMetadata:
    ir_description: str
    ir_tags: tuple[str, ...]
    ir_capabilities: tuple[str, ...]
    ir_constraints: tuple[str, ...]
    ir_telemetry_metadata: MappingProxyType[str, Any]

    @classmethod
    def from_definition(cls, definition: dict[str, Any]) -> "IRMetadata":
        if not isinstance(definition, dict):
            raise IRContractError(
                code="E-SUT-IR-METADATA",
                message="ir metadata must be a mapping",
            )
        description = str(definition.get("ir_description", "")).strip()
        if not description:
            raise IRContractError(
                code="E-SUT-IR-METADATA",
                message="ir_description is required",
            )
        tags = tuple(sorted(str(item).strip() for item in definition.get("ir_tags", []) if str(item).strip()))
        capabilities = tuple(sorted(str(item).strip() for item in definition.get("ir_capabilities", []) if str(item).strip()))
        constraints = tuple(sorted(str(item).strip() for item in definition.get("ir_constraints", []) if str(item).strip()))
        telemetry_raw = definition.get("ir_telemetry_metadata", {})
        if not isinstance(telemetry_raw, dict):
            raise IRContractError(
                code="E-SUT-IR-METADATA",
                message="ir_telemetry_metadata must be a mapping",
            )
        metadata = cls(
            ir_description=description,
            ir_tags=tags,
            ir_capabilities=capabilities,
            ir_constraints=constraints,
            ir_telemetry_metadata=_freeze_value(telemetry_raw),
        )
        return metadata

    def canonical_projection(self) -> dict[str, Any]:
        return {
            "ir_description": self.ir_description,
            "ir_tags": list(self.ir_tags),
            "ir_capabilities": list(self.ir_capabilities),
            "ir_constraints": list(self.ir_constraints),
            "ir_telemetry_metadata": _thaw_value(self.ir_telemetry_metadata),
        }


__all__ = ["IRMetadata"]
