from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


class ExecutionRuntimeError(RuntimeError):
    """Raised when execution runtime operations fail."""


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


class ExecutionContractError(ExecutionRuntimeError):
    """Raised when canonical execution contract validation fails."""

    def __init__(self, code: str, message: str, details: dict[str, Any] | None = None):
        self.envelope = FailureEnvelope(code=code, message=message, details=details or {})
        super().__init__(f"{code}: {message}")


class DeterminismError(ExecutionContractError):
    """Raised when deterministic execution invariants are violated."""


class ExecutionSafetyError(ExecutionContractError):
    """Raised when execution safety checks fail."""


class ExecutionVerificationError(ExecutionContractError):
    """Raised when execution verification checks fail."""


class RetryDeterminismError(DeterminismError):
    """Raised when retry/backoff determinism is violated."""


class SchedulingDeterminismError(DeterminismError):
    """Raised when scheduler determinism is violated."""


class CrossInstanceExecutionError(ExecutionContractError):
    """Raised when cross-instance execution compatibility fails."""

__all__ = [
    "CrossInstanceExecutionError",
    "DeterminismError",
    "ExecutionContractError",
    "ExecutionRuntimeError",
    "ExecutionSafetyError",
    "ExecutionVerificationError",
    "FailureEnvelope",
    "RetryDeterminismError",
    "SchedulingDeterminismError",
]
