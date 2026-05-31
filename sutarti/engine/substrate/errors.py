from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


class SubstrateError(RuntimeError):
    """Raised when substrate runtime operations fail."""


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


class SubstrateContractError(SubstrateError):
    """Raised when deterministic substrate contract validation fails."""

    def __init__(self, code: str, message: str, details: dict[str, Any] | None = None):
        self.envelope = FailureEnvelope(code=code, message=message, details=details or {})
        super().__init__(f"{code}: {message}")


class CompatibilityError(SubstrateContractError):
    """Raised when a provider claim or substrate capability is incompatible."""


class SubstrateSafetyError(SubstrateContractError):
    """Raised when substrate safety enforcement fails."""


class SubstrateVerificationError(SubstrateContractError):
    """Raised when substrate verification fails."""


__all__ = [
    "CompatibilityError",
    "FailureEnvelope",
    "SubstrateContractError",
    "SubstrateError",
    "SubstrateSafetyError",
    "SubstrateVerificationError",
]
