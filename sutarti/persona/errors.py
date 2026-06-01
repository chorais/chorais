from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


class PersonaRuntimeError(RuntimeError):
    """Raised when Sutarti persona bootstrap operations fail."""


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


class PersonaError(PersonaRuntimeError):
    """Raised when deterministic persona validation fails."""

    def __init__(self, code: str, message: str, details: dict[str, Any] | None = None):
        self.envelope = FailureEnvelope(code=code, message=message, details=details or {})
        super().__init__(f"{code}: {message}")


class PersonaContractError(PersonaError):
    """Raised when persona contract schema validation fails."""


class PersonaRegistryError(PersonaError):
    """Raised when deterministic persona registry loading or lookup fails."""


class PersonaSafetyError(PersonaError):
    """Raised when persona safety enforcement fails."""


class PersonaVerificationError(PersonaError):
    """Raised when persona verification hooks fail."""


class PersonaExecutionError(PersonaError):
    """Raised when persona-aware execution fails."""


__all__ = [
    "FailureEnvelope",
    "PersonaContractError",
    "PersonaError",
    "PersonaExecutionError",
    "PersonaRegistryError",
    "PersonaRuntimeError",
    "PersonaSafetyError",
    "PersonaVerificationError",
]
