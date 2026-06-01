from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


class TelemetryRuntimeError(RuntimeError):
    """Raised when Sutarti telemetry operations fail."""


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


class TelemetryError(TelemetryRuntimeError):
    """Raised when deterministic telemetry validation fails."""

    def __init__(self, code: str, message: str, details: dict[str, Any] | None = None):
        self.envelope = FailureEnvelope(code=code, message=message, details=details or {})
        super().__init__(f"{code}: {message}")


class TelemetrySafetyError(TelemetryError):
    """Raised for telemetry safety/privacy enforcement failures."""


class TelemetryVerificationError(TelemetryError):
    """Raised for telemetry envelope/structure verification failures."""


class TelemetryExportError(TelemetryError):
    """Raised for telemetry export configuration/payload failures."""


class TelemetryCorrelationError(TelemetryError):
    """Raised for telemetry correlation conflicts or ambiguity."""


__all__ = [
    "FailureEnvelope",
    "TelemetryCorrelationError",
    "TelemetryError",
    "TelemetryExportError",
    "TelemetryRuntimeError",
    "TelemetrySafetyError",
    "TelemetryVerificationError",
]
