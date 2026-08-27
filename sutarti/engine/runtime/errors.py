from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


class EngineRuntimeError(RuntimeError):
    """Raised when Sutarti engine runtime operations fail."""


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


class EngineContractError(EngineRuntimeError):
    """Raised when deterministic engine contract validation fails."""

    def __init__(self, code: str, message: str, details: dict[str, Any] | None = None):
        self.envelope = FailureEnvelope(code=code, message=message, details=details or {})
        super().__init__(f"{code}: {message}")


class EngineBootstrapError(EngineContractError):
    """Raised when the Sutarti engine cannot bootstrap deterministically."""


class EngineLifecycleError(EngineContractError):
    """Raised when an invalid engine lifecycle transition is requested."""


class EngineSafetyError(EngineContractError):
    """Raised when global engine safety enforcement fails."""


class EngineVerificationError(EngineContractError):
    """Raised when global engine verification fails."""


class EngineRoutingError(EngineContractError):
    """Raised when deterministic subsystem routing fails."""


class EngineCrossInstanceError(EngineContractError):
    """Raised when cross-instance engine routing fails."""


class DelegationError(EngineContractError):
    """Raised when Chorais-first delegation fails under strict enforcement."""


__all__ = [
    "EngineBootstrapError",
    "EngineContractError",
    "EngineCrossInstanceError",
    "DelegationError",
    "EngineLifecycleError",
    "EngineRoutingError",
    "EngineRuntimeError",
    "EngineSafetyError",
    "EngineVerificationError",
    "FailureEnvelope",
]
