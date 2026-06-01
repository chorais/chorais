from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .memory_errors import PersonaMemorySafetyError
from .memory_schema import PersonaMemoryEntry


@dataclass(slots=True)
class PersonaMemorySafetyPolicy:
    allowed_memory_types: frozenset[str] = field(default_factory=lambda: frozenset({"short_term", "long_term", "episodic", "semantic"}))
    allowed_visibility: frozenset[str] = field(default_factory=lambda: frozenset({"private", "shared", "exported"}))
    max_payload_keys: int = 32
    max_string_length: int = 512
    forbidden_tokens: tuple[str, ...] = ("password", "secret", "token", "signature", "claim_hash")

    def enforce_entry(self, entry: PersonaMemoryEntry) -> None:
        if entry.memory_type not in self.allowed_memory_types:
            raise PersonaMemorySafetyError(
                code="E-SUT-PER-MEM-SAFETY-TYPE",
                message="memory type is not permitted",
                details={"memory_type": entry.memory_type},
            )
        if entry.memory_visibility not in self.allowed_visibility:
            raise PersonaMemorySafetyError(
                code="E-SUT-PER-MEM-SAFETY-VISIBILITY",
                message="memory visibility is not permitted",
                details={"memory_visibility": entry.memory_visibility},
            )
        payload = entry.canonical_projection()["memory_payload"]
        if len(payload.keys()) > self.max_payload_keys:
            raise PersonaMemorySafetyError(
                code="E-SUT-PER-MEM-SAFETY-SIZE",
                message="memory payload exceeds deterministic key limit",
                details={"max_payload_keys": self.max_payload_keys},
            )
        self._scan_payload(payload)

    def enforce_operation(self, operation: str, *, entry: PersonaMemoryEntry | None = None, memory_id: str | None = None) -> None:
        if operation not in {"read", "write", "update", "delete"}:
            raise PersonaMemorySafetyError(
                code="E-SUT-PER-MEM-SAFETY-OP",
                message="memory operation is not permitted",
                details={"operation": operation},
            )
        if operation in {"write", "update"} and entry is None:
            raise PersonaMemorySafetyError(
                code="E-SUT-PER-MEM-SAFETY-OP",
                message="memory entry is required for write/update operations",
                details={"operation": operation},
            )
        if operation in {"read", "delete"} and not memory_id:
            raise PersonaMemorySafetyError(
                code="E-SUT-PER-MEM-SAFETY-OP",
                message="memory_id is required for read/delete operations",
                details={"operation": operation},
            )
        if entry is not None:
            self.enforce_entry(entry)

    def _scan_payload(self, value: Any) -> None:
        if isinstance(value, dict):
            for key, item in value.items():
                lowered_key = str(key).lower()
                if any(token in lowered_key for token in self.forbidden_tokens):
                    raise PersonaMemorySafetyError(
                        code="E-SUT-PER-MEM-SAFETY-PRIVACY",
                        message="memory payload contains forbidden field",
                        details={"field": key},
                    )
                self._scan_payload(item)
            return
        if isinstance(value, list):
            for item in value:
                self._scan_payload(item)
            return
        if isinstance(value, str):
            if len(value) > self.max_string_length:
                raise PersonaMemorySafetyError(
                    code="E-SUT-PER-MEM-SAFETY-SIZE",
                    message="memory payload string exceeds deterministic size limit",
                    details={"max_string_length": self.max_string_length},
                )
            lowered = value.lower()
            if any(token in lowered for token in self.forbidden_tokens):
                raise PersonaMemorySafetyError(
                    code="E-SUT-PER-MEM-SAFETY-PRIVACY",
                    message="memory payload contains forbidden token",
                    details={"value": value},
                )


__all__ = ["PersonaMemorySafetyPolicy"]
