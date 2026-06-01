from __future__ import annotations

from dataclasses import dataclass
from types import MappingProxyType
from typing import Any, Mapping

from ..engine.communication.signer import CanonicalSigner
from ..engine.communication.serializer import CanonicalSerializer
from .memory_errors import PersonaMemorySchemaError


_ALLOWED_MEMORY_TYPES = frozenset({"short_term", "long_term", "episodic", "semantic"})
_ALLOWED_VISIBILITY = frozenset({"private", "shared", "exported"})


def _freeze_value(value: Any) -> Any:
    if isinstance(value, dict):
        return MappingProxyType({str(key): _freeze_value(value[key]) for key in sorted(value.keys(), key=lambda item: str(item))})
    if isinstance(value, list):
        return tuple(_freeze_value(item) for item in value)
    if isinstance(value, tuple):
        return tuple(_freeze_value(item) for item in value)
    if value is None or isinstance(value, (bool, int, float, str)):
        return value
    raise PersonaMemorySchemaError(
        code="E-SUT-PER-MEM-SCHEMA",
        message="memory payload contains unsupported value type",
        details={"type": type(value).__name__},
    )


def _thaw_value(value: Any) -> Any:
    if isinstance(value, Mapping):
        return {str(key): _thaw_value(value[key]) for key in sorted(value.keys(), key=lambda item: str(item))}
    if isinstance(value, tuple):
        return [_thaw_value(item) for item in value]
    return value


@dataclass(frozen=True, slots=True)
class PersonaMemoryEntry:
    memory_id: str
    persona_id: str
    memory_type: str
    memory_visibility: str
    memory_payload: Mapping[str, Any]
    logical_time: int
    memory_hash: str

    @classmethod
    def from_definition(
        cls,
        definition: dict[str, Any],
        *,
        serializer: CanonicalSerializer | None = None,
        signer: CanonicalSigner | None = None,
    ) -> "PersonaMemoryEntry":
        if not isinstance(definition, dict):
            raise PersonaMemorySchemaError(
                code="E-SUT-PER-MEM-SCHEMA",
                message="memory definition must be a mapping",
            )
        serializer = serializer or CanonicalSerializer()
        signer = signer or CanonicalSigner()
        memory_id = str(definition.get("memory_id", "")).strip()
        persona_id = str(definition.get("persona_id", "")).strip()
        memory_type = str(definition.get("memory_type", "")).strip()
        memory_visibility = str(definition.get("memory_visibility", "")).strip()
        logical_time = definition.get("logical_time")
        memory_payload_raw = definition.get("memory_payload", {})

        if not memory_id or not persona_id:
            raise PersonaMemorySchemaError(
                code="E-SUT-PER-MEM-SCHEMA",
                message="memory_id and persona_id are required",
            )
        if memory_type not in _ALLOWED_MEMORY_TYPES:
            raise PersonaMemorySchemaError(
                code="E-SUT-PER-MEM-SCHEMA",
                message="memory_type is invalid",
                details={"memory_type": memory_type},
            )
        if memory_visibility not in _ALLOWED_VISIBILITY:
            raise PersonaMemorySchemaError(
                code="E-SUT-PER-MEM-SCHEMA",
                message="memory_visibility is invalid",
                details={"memory_visibility": memory_visibility},
            )
        if not isinstance(logical_time, int) or logical_time < 0:
            raise PersonaMemorySchemaError(
                code="E-SUT-PER-MEM-SCHEMA",
                message="logical_time must be non-negative integer",
            )
        if not isinstance(memory_payload_raw, dict):
            raise PersonaMemorySchemaError(
                code="E-SUT-PER-MEM-SCHEMA",
                message="memory_payload must be a mapping",
            )

        memory_payload = _freeze_value(serializer.canonical_projection(memory_payload_raw))
        projection = {
            "memory_id": memory_id,
            "persona_id": persona_id,
            "memory_type": memory_type,
            "memory_visibility": memory_visibility,
            "memory_payload": _thaw_value(memory_payload),
            "logical_time": logical_time,
        }
        memory_hash = signer.canonical_hash(projection, apply_redaction=False)
        provided_hash = definition.get("memory_hash")
        if provided_hash is not None and str(provided_hash) != memory_hash:
            raise PersonaMemorySchemaError(
                code="E-SUT-PER-MEM-HASH",
                message="memory hash mismatch",
                details={"expected": memory_hash, "provided": str(provided_hash)},
            )
        return cls(
            memory_id=memory_id,
            persona_id=persona_id,
            memory_type=memory_type,
            memory_visibility=memory_visibility,
            memory_payload=memory_payload,
            logical_time=logical_time,
            memory_hash=memory_hash,
        )

    def canonical_projection(self) -> dict[str, Any]:
        return {
            "memory_id": self.memory_id,
            "persona_id": self.persona_id,
            "memory_type": self.memory_type,
            "memory_visibility": self.memory_visibility,
            "memory_payload": _thaw_value(self.memory_payload),
            "logical_time": self.logical_time,
            "memory_hash": self.memory_hash,
        }


__all__ = ["PersonaMemoryEntry"]
