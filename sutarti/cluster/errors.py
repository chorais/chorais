from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


class ClusterRuntimeError(RuntimeError):
    """Raised when deterministic Sutarti cluster operations fail."""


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


class ClusterError(ClusterRuntimeError):
    """Base class for cluster validation and execution errors."""

    def __init__(self, code: str, message: str, details: dict[str, Any] | None = None):
        self.envelope = FailureEnvelope(code=code, message=message, details=details or {})
        super().__init__(f"{code}: {message}")


class ClusterContractError(ClusterError):
    """Raised when cluster schema validation fails."""


class ClusterRegistryError(ClusterError):
    """Raised when cluster registry loading or lookup fails."""


class ClusterSafetyError(ClusterError):
    """Raised when cluster safety checks fail."""


class ClusterVerificationError(ClusterError):
    """Raised when cluster verification checks fail."""


class ClusterRoutingError(ClusterError):
    """Raised when deterministic routing resolution fails."""


class ClusterExecutionError(ClusterError):
    """Raised when cluster adapter execution preparation fails."""


__all__ = [
    "ClusterContractError",
    "ClusterError",
    "ClusterExecutionError",
    "ClusterRegistryError",
    "ClusterRoutingError",
    "ClusterRuntimeError",
    "ClusterSafetyError",
    "ClusterVerificationError",
    "FailureEnvelope",
]
