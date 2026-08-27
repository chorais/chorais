from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


class ScenaRuntimeError(RuntimeError):
    """Raised when Sutarti scena bootstrap operations fail."""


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


class ScenaError(ScenaRuntimeError):
    """Raised when deterministic scena validation fails."""

    def __init__(self, code: str, message: str, details: dict[str, Any] | None = None):
        self.envelope = FailureEnvelope(code=code, message=message, details=details or {})
        super().__init__(f"{code}: {message}")


class ScenaContractError(ScenaError):
    """Raised when scena contract schema validation fails."""


class ScenaRegistryError(ScenaError):
    """Raised when deterministic scena registry loading or lookup fails."""


class ScenaSafetyError(ScenaError):
    """Raised when scena safety enforcement fails."""


class ScenaVerificationError(ScenaError):
    """Raised when scena verification hooks fail."""


class ScenaExecutionError(ScenaError):
    """Raised when scena-aware execution fails."""


def propagate_execution_error(
    error: Exception,
    *,
    scena_id: str,
    scena_node_id: str | None = None,
    scena_transition_id: str | None = None,
) -> ScenaExecutionError:
    details = {
        "scena_id": str(scena_id),
        "scena_node_id": str(scena_node_id or ""),
        "scena_transition_id": str(scena_transition_id or ""),
        "upstream_error": type(error).__name__,
    }
    if isinstance(error, ScenaExecutionError):
        return ScenaExecutionError(
            code=error.envelope.code,
            message=error.envelope.message,
            details={**dict(error.envelope.details), **details},
        )
    upstream_name = type(error).__name__
    if upstream_name == "PersonaExecutionError":
        code = "E-SUT-SCENA-EXEC-PERSONA"
        message = "scena execution failed due to persona execution error"
    elif upstream_name == "EngineBootstrapError" or upstream_name == "EngineRoutingError":
        code = "E-SUT-SCENA-EXEC-ENGINE"
        message = "scena execution failed due to engine runtime error"
    elif upstream_name in {"IRExecutionError", "IRVerificationError", "IRMappingError", "IRRegistryError", "IRSafetyError", "IRContractError"}:
        code = "E-SUT-SCENA-EXEC-IR"
        message = "scena execution failed due to IR execution error"
    else:
        code = "E-SUT-SCENA-EXEC"
        message = "scena execution failed"
    details["error"] = str(error)
    return ScenaExecutionError(code=code, message=message, details=details)


__all__ = [
    "FailureEnvelope",
    "ScenaContractError",
    "ScenaError",
    "ScenaExecutionError",
    "ScenaRegistryError",
    "ScenaRuntimeError",
    "ScenaSafetyError",
    "ScenaVerificationError",
    "propagate_execution_error",
]
