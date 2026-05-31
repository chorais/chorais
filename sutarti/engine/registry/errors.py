from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


class RegistryHubError(RuntimeError):
    """Raised when registry hub operations fail."""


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


class RegistryContractError(RegistryHubError):
    """Raised when deterministic contract validation fails."""

    def __init__(self, code: str, message: str, details: dict[str, Any] | None = None):
        self.envelope = FailureEnvelope(code=code, message=message, details=details or {})
        super().__init__(f"{code}: {message}")


class RegistryResolutionError(RegistryHubError):
    """Raised when a registry entry cannot be resolved deterministically."""


class RegistrySafetyError(RegistryContractError):
    """Raised when safety enforcement fails closed."""


class RegistryVerificationError(RegistryContractError):
    """Raised when verification hook evaluation fails."""


__all__ = [
    "FailureEnvelope",
    "RegistryContractError",
    "RegistryHubError",
    "RegistryResolutionError",
    "RegistrySafetyError",
    "RegistryVerificationError",
]
