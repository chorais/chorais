from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


class PersonaScenaRuntimeError(RuntimeError):
    """Raised when deterministic persona-scena operations fail."""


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


class PersonaScenaError(PersonaScenaRuntimeError):
    """Base class for deterministic persona-scena integration errors."""

    def __init__(self, code: str, message: str, details: dict[str, Any] | None = None):
        self.envelope = FailureEnvelope(code=code, message=message, details=details or {})
        super().__init__(f"{code}: {message}")


class PersonaScenaCompatibilityError(PersonaScenaError):
    """Raised when persona-scena compatibility checks fail."""


class PersonaScenaSafetyError(PersonaScenaError):
    """Raised when persona-scena safety checks fail."""


class PersonaScenaVerificationError(PersonaScenaError):
    """Raised when persona-scena verification checks fail."""


class PersonaScenaInvocationError(PersonaScenaError):
    """Raised when persona->scena invocation checks fail."""


class ScenaPersonaReturnError(PersonaScenaError):
    """Raised when scena->persona invocation checks fail."""


__all__ = [
    "FailureEnvelope",
    "PersonaScenaCompatibilityError",
    "PersonaScenaError",
    "PersonaScenaInvocationError",
    "PersonaScenaRuntimeError",
    "PersonaScenaSafetyError",
    "PersonaScenaVerificationError",
    "ScenaPersonaReturnError",
]
