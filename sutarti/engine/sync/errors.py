from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


class SyncError(RuntimeError):
    """Raised when sync runtime operations fail."""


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


class SyncContractError(SyncError):
    """Raised when canonical sync contract validation fails."""

    def __init__(self, code: str, message: str, details: dict[str, Any] | None = None):
        self.envelope = FailureEnvelope(code=code, message=message, details=details or {})
        super().__init__(f"{code}: {message}")


class SyncProtocolError(SyncError):
    """Raised when sync protocol invariants are violated."""


class SyncSafetyError(SyncContractError):
    """Raised when sync safety enforcement fails."""


class SyncVerificationError(SyncContractError):
    """Raised when sync verification checks fail."""


__all__ = [
    "FailureEnvelope",
    "SyncContractError",
    "SyncError",
    "SyncProtocolError",
    "SyncSafetyError",
    "SyncVerificationError",
]
