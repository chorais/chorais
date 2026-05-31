from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


class CommunicationError(RuntimeError):
    """Raised when communication runtime operations fail."""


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


class CommunicationContractError(CommunicationError):
    """Raised when canonical communication contract validation fails."""

    def __init__(self, code: str, message: str, details: dict[str, Any] | None = None):
        self.envelope = FailureEnvelope(code=code, message=message, details=details or {})
        super().__init__(f"{code}: {message}")


class EnvelopeIntegrityError(CommunicationError):
    """Raised when an envelope fails canonical validation."""


class CommunicationSafetyError(CommunicationContractError):
    """Raised when communication safety enforcement fails."""


class CommunicationVerificationError(CommunicationContractError):
    """Raised when communication verification fails."""


__all__ = [
    "CommunicationContractError",
    "CommunicationError",
    "CommunicationSafetyError",
    "CommunicationVerificationError",
    "EnvelopeIntegrityError",
    "FailureEnvelope",
]
