from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


class PersonaMemoryRuntimeError(RuntimeError):
    """Raised when deterministic persona memory operations fail."""


@dataclass(slots=True)
class FailureEnvelope:
    code: str
    message: str
    details: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return {
            "code": self.code,
            "message": self.message,
            "details": dict(self.details),
        }


class PersonaMemoryError(PersonaMemoryRuntimeError):
    """Raised when deterministic persona memory validation fails."""

    def __init__(self, code: str, message: str, details: dict[str, Any] | None = None):
        self.envelope = FailureEnvelope(code=code, message=message, details=details or {})
        super().__init__(f"{code}: {message}")


class PersonaMemorySchemaError(PersonaMemoryError):
    """Raised when a persona memory entry schema is malformed."""


class PersonaMemorySafetyError(PersonaMemoryError):
    """Raised when persona memory safety checks fail."""


class PersonaMemoryVerificationError(PersonaMemoryError):
    """Raised when persona memory verification rules fail."""


class PersonaMemoryOperationError(PersonaMemoryError):
    """Raised when a persona memory operation is invalid."""


__all__ = [
    "FailureEnvelope",
    "PersonaMemoryError",
    "PersonaMemoryOperationError",
    "PersonaMemoryRuntimeError",
    "PersonaMemorySafetyError",
    "PersonaMemorySchemaError",
    "PersonaMemoryVerificationError",
]
