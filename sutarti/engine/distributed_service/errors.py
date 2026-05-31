from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


class DistributedServiceRuntimeError(RuntimeError):
    """Raised when Sutarti distributed service operations fail."""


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


class DistributedServiceError(DistributedServiceRuntimeError):
    """Raised when deterministic distributed service validation fails."""

    def __init__(self, code: str, message: str, details: dict[str, Any] | None = None):
        self.envelope = FailureEnvelope(code=code, message=message, details=details or {})
        super().__init__(f"{code}: {message}")


class DistributedServiceLifecycleError(DistributedServiceError):
    """Raised for invalid distributed service lifecycle transitions."""


class DistributedServiceSafetyError(DistributedServiceError):
    """Raised when distributed safety enforcement fails."""


class DistributedServiceVerificationError(DistributedServiceError):
    """Raised when distributed verification fails."""


class DistributedServiceRoutingError(DistributedServiceError):
    """Raised when distributed routing fails."""


__all__ = [
    "DistributedServiceError",
    "DistributedServiceLifecycleError",
    "DistributedServiceRoutingError",
    "DistributedServiceRuntimeError",
    "DistributedServiceSafetyError",
    "DistributedServiceVerificationError",
    "FailureEnvelope",
]
