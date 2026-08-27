from __future__ import annotations

from dataclasses import dataclass
from types import MappingProxyType
from typing import Any

from ..engine.communication.serializer import CanonicalSerializer
from .errors import ClusterContractError


def _freeze_value(value: Any) -> Any:
    if isinstance(value, dict):
        return MappingProxyType({str(key): _freeze_value(value[key]) for key in sorted(value.keys(), key=lambda item: str(item))})
    if isinstance(value, list):
        return tuple(_freeze_value(item) for item in value)
    if value is None or isinstance(value, (bool, int, float, str)):
        return value
    raise ClusterContractError(
        code="E-SUT-CLUSTER-METADATA",
        message="cluster metadata contains non-canonical value",
        details={"type": type(value).__name__},
    )


def thaw_value(value: Any) -> Any:
    if isinstance(value, MappingProxyType):
        return {str(key): thaw_value(value[key]) for key in sorted(value.keys())}
    if isinstance(value, tuple):
        return [thaw_value(item) for item in value]
    return value


@dataclass(frozen=True, slots=True)
class ClusterMetadata:
    cluster_description: str
    cluster_tags: tuple[str, ...]
    cluster_capabilities: tuple[str, ...]
    cluster_constraints: tuple[str, ...]
    cluster_telemetry_metadata: MappingProxyType[str, Any]

    @classmethod
    def from_definition(cls, definition: dict[str, Any]) -> "ClusterMetadata":
        if not isinstance(definition, dict):
            raise ClusterContractError(
                code="E-SUT-CLUSTER-METADATA",
                message="cluster metadata must be a mapping",
            )
        description = str(definition.get("cluster_description", "")).strip()
        if not description:
            raise ClusterContractError(
                code="E-SUT-CLUSTER-METADATA",
                message="cluster_description is required",
            )
        tags = cls._normalize_string_list(definition.get("cluster_tags", []), field_name="cluster_tags")
        capabilities = cls._normalize_string_list(definition.get("cluster_capabilities", []), field_name="cluster_capabilities")
        constraints = cls._normalize_string_list(definition.get("cluster_constraints", []), field_name="cluster_constraints")
        telemetry = definition.get("cluster_telemetry_metadata", {})
        if not isinstance(telemetry, dict):
            raise ClusterContractError(
                code="E-SUT-CLUSTER-METADATA",
                message="cluster_telemetry_metadata must be a mapping",
            )
        serializer = CanonicalSerializer()
        return cls(
            cluster_description=description,
            cluster_tags=tags,
            cluster_capabilities=capabilities,
            cluster_constraints=constraints,
            cluster_telemetry_metadata=_freeze_value(serializer.canonical_projection(telemetry)),
        )

    @staticmethod
    def _normalize_string_list(value: Any, *, field_name: str) -> tuple[str, ...]:
        if not isinstance(value, list):
            raise ClusterContractError(
                code="E-SUT-CLUSTER-METADATA",
                message=f"{field_name} must be a list",
            )
        return tuple(sorted(str(item).strip() for item in value if str(item).strip()))

    def canonical_projection(self) -> dict[str, Any]:
        return {
            "cluster_description": self.cluster_description,
            "cluster_tags": list(self.cluster_tags),
            "cluster_capabilities": list(self.cluster_capabilities),
            "cluster_constraints": list(self.cluster_constraints),
            "cluster_telemetry_metadata": thaw_value(self.cluster_telemetry_metadata),
        }


__all__ = ["ClusterMetadata", "thaw_value"]
