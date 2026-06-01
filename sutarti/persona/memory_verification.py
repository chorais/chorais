from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .memory_errors import PersonaMemoryVerificationError
from .memory_safety import PersonaMemorySafetyPolicy
from .memory_schema import PersonaMemoryEntry


@dataclass(slots=True)
class PersonaMemoryVerifier:
    safety: PersonaMemorySafetyPolicy = field(default_factory=PersonaMemorySafetyPolicy)

    def verify_entry(self, entry: PersonaMemoryEntry) -> None:
        try:
            if not entry.memory_hash:
                raise ValueError("missing memory_hash")
            self.safety.enforce_entry(entry)
        except Exception as exc:
            if isinstance(exc, PersonaMemoryVerificationError):
                raise
            raise PersonaMemoryVerificationError(
                code="E-SUT-PER-MEM-VERIFY-ENTRY",
                message="memory entry verification failed",
                details={"error": str(exc), "memory_id": entry.memory_id},
            ) from exc

    def verify_operation(self, operation: str, *, payload: dict[str, Any] | None = None, memory_id: str | None = None) -> None:
        if operation not in {"read", "write", "update", "delete"}:
            raise PersonaMemoryVerificationError(
                code="E-SUT-PER-MEM-VERIFY-OP",
                message="memory operation is invalid",
                details={"operation": operation},
            )
        if operation in {"write", "update"} and not isinstance(payload, dict):
            raise PersonaMemoryVerificationError(
                code="E-SUT-PER-MEM-VERIFY-OP",
                message="memory operation payload must be a mapping",
                details={"operation": operation},
            )
        if operation in {"read", "delete"} and not memory_id:
            raise PersonaMemoryVerificationError(
                code="E-SUT-PER-MEM-VERIFY-OP",
                message="memory operation requires memory_id",
                details={"operation": operation},
            )


__all__ = ["PersonaMemoryVerifier"]
