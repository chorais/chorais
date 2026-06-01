from __future__ import annotations

from dataclasses import dataclass, field
from types import MappingProxyType
from typing import Any

from ..engine.communication.serializer import CanonicalSerializer
from .errors import ScenaContractError


def _freeze_value(value: Any) -> Any:
    if isinstance(value, dict):
        return MappingProxyType({str(key): _freeze_value(value[key]) for key in sorted(value.keys(), key=lambda item: str(item))})
    if isinstance(value, list):
        return tuple(_freeze_value(item) for item in value)
    if value is None or isinstance(value, (bool, int, float, str)):
        return value
    raise ScenaContractError(
        code="E-SUT-SCENA-METADATA",
        message="scena metadata contains non-canonical value",
        details={"type": type(value).__name__},
    )


def thaw_value(value: Any) -> Any:
    if isinstance(value, MappingProxyType):
        return {str(key): thaw_value(value[key]) for key in sorted(value.keys())}
    if isinstance(value, tuple):
        return [thaw_value(item) for item in value]
    return value


@dataclass(frozen=True, slots=True)
class ScenaMetadata:
    scena_description: str
    scena_tags: tuple[str, ...]
    scena_capabilities: tuple[str, ...]
    scena_constraints: tuple[str, ...]
    scena_telemetry_metadata: MappingProxyType[str, Any]
    serializer: CanonicalSerializer = field(default_factory=CanonicalSerializer, repr=False, compare=False)

    @classmethod
    def from_definition(cls, definition: dict[str, Any]) -> "ScenaMetadata":
        if not isinstance(definition, dict):
            raise ScenaContractError(
                code="E-SUT-SCENA-METADATA",
                message="scena metadata must be a mapping",
            )
        description = str(definition.get("scena_description", "")).strip()
        if not description:
            raise ScenaContractError(
                code="E-SUT-SCENA-METADATA",
                message="scena_description is required",
            )
        tags = cls._normalize_string_list(definition.get("scena_tags", []), field_name="scena_tags")
        capabilities = cls._normalize_string_list(definition.get("scena_capabilities", []), field_name="scena_capabilities")
        constraints = cls._normalize_string_list(definition.get("scena_constraints", []), field_name="scena_constraints")
        telemetry_metadata_raw = definition.get("scena_telemetry_metadata", {})
        if not isinstance(telemetry_metadata_raw, dict):
            raise ScenaContractError(
                code="E-SUT-SCENA-METADATA",
                message="scena_telemetry_metadata must be a mapping",
            )
        serializer = CanonicalSerializer()
        telemetry_metadata = _freeze_value(serializer.canonical_projection(telemetry_metadata_raw))
        return cls(
            scena_description=description,
            scena_tags=tags,
            scena_capabilities=capabilities,
            scena_constraints=constraints,
            scena_telemetry_metadata=telemetry_metadata,
            serializer=serializer,
        )

    @staticmethod
    def _normalize_string_list(value: Any, *, field_name: str) -> tuple[str, ...]:
        if not isinstance(value, list):
            raise ScenaContractError(
                code="E-SUT-SCENA-METADATA",
                message=f"{field_name} must be a list",
            )
        normalized = tuple(sorted(str(item).strip() for item in value if str(item).strip()))
        return normalized

    def canonical_projection(self) -> dict[str, Any]:
        return {
            "scena_description": self.scena_description,
            "scena_tags": list(self.scena_tags),
            "scena_capabilities": list(self.scena_capabilities),
            "scena_constraints": list(self.scena_constraints),
            "scena_telemetry_metadata": thaw_value(self.scena_telemetry_metadata),
        }


__all__ = ["ScenaMetadata", "thaw_value"]
