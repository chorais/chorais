from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


class LocalServiceRuntimeError(RuntimeError):
    """Raised when Sutarti local service operations fail."""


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


class LocalServiceError(LocalServiceRuntimeError):
    """Raised when deterministic local service validation fails."""

    def __init__(self, code: str, message: str, details: dict[str, Any] | None = None):
        self.envelope = FailureEnvelope(code=code, message=message, details=details or {})
        super().__init__(f"{code}: {message}")


class LocalServiceLifecycleError(LocalServiceError):
    """Raised for invalid local service lifecycle transitions."""


class LocalServiceSafetyError(LocalServiceError):
    """Raised when local service safety enforcement fails."""


class LocalServiceVerificationError(LocalServiceError):
    """Raised when local service verification fails."""


class LocalServiceRoutingError(LocalServiceError):
    """Raised when local service routing fails."""


__all__ = [
    "FailureEnvelope",
    "LocalServiceError",
    "LocalServiceLifecycleError",
    "LocalServiceRoutingError",
    "LocalServiceRuntimeError",
    "LocalServiceSafetyError",
    "LocalServiceVerificationError",
]
