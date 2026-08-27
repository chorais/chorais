from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


class IRRuntimeError(RuntimeError):
    """Raised when deterministic Sutarti IR operations fail."""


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


class IRError(IRRuntimeError):
    """Base class for deterministic IR failures."""

    def __init__(self, code: str, message: str, details: dict[str, Any] | None = None):
        self.envelope = FailureEnvelope(code=code, message=message, details=details or {})
        super().__init__(f"{code}: {message}")


class IRContractError(IRError):
    """Raised when IR contract validation fails."""


class IRRegistryError(IRError):
    """Raised when IR registry loading or lookup fails."""


class IRSafetyError(IRError):
    """Raised when deterministic IR safety enforcement fails."""


class IRVerificationError(IRError):
    """Raised when IR verification fails."""


class IRMappingError(IRError):
    """Raised when deterministic IR mapping fails."""


class IRTransformError(IRError):
    """Raised when deterministic IR transform processing fails."""


class IRExecutionError(IRError):
    """Raised when IR-aware execution fails."""


def propagate_ir_error(
    error: Exception,
    *,
    ir_id: str,
    ir_node_id: str | None = None,
    ir_transition_id: str | None = None,
) -> IRExecutionError:
    details = {
        "ir_id": str(ir_id),
        "ir_node_id": str(ir_node_id or ""),
        "ir_transition_id": str(ir_transition_id or ""),
        "upstream_error": type(error).__name__,
    }
    if isinstance(error, IRExecutionError):
        return IRExecutionError(
            code=error.envelope.code,
            message=error.envelope.message,
            details={**dict(error.envelope.details), **details},
        )
    upstream_name = type(error).__name__
    if upstream_name in {"ScenaExecutionError", "ScenaVerificationError", "ScenaSafetyError"}:
        code = "E-SUT-IR-SCENA"
        message = "ir operation failed due to scena integration error"
    elif upstream_name in {"PersonaExecutionError", "PersonaVerificationError", "PersonaSafetyError"}:
        code = "E-SUT-IR-PERSONA"
        message = "ir operation failed due to persona integration error"
    elif upstream_name in {"EngineBootstrapError", "EngineRoutingError", "EngineSafetyError", "EngineVerificationError"}:
        code = "E-SUT-IR-ENGINE"
        message = "ir operation failed due to engine runtime error"
    elif upstream_name in {"IRMappingError", "IRVerificationError", "IRSafetyError", "IRRegistryError", "IRContractError", "IRTransformError"}:
        code = "E-SUT-IR-EXEC"
        message = "ir operation failed"
    else:
        code = "E-SUT-IR-EXEC"
        message = "ir operation failed"
    details["error"] = str(error)
    return IRExecutionError(code=code, message=message, details=details)


__all__ = [
    "FailureEnvelope",
    "IRContractError",
    "IRError",
    "IRExecutionError",
    "IRMappingError",
    "IRRegistryError",
    "IRRuntimeError",
    "IRSafetyError",
    "IRTransformError",
    "IRVerificationError",
    "propagate_ir_error",
]
