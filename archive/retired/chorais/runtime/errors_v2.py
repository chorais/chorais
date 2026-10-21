from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Literal, Mapping

from .canonical import canonical_json, canonicalize
from .error_registry import RecoverabilityClass, classify_recoverability


ErrorSeverityV2 = Literal["info", "warning", "error", "critical"]
RecoverabilityClassV2 = RecoverabilityClass


@dataclass(frozen=True, slots=True)
class CanonicalErrorEnvelopeV2:
    code: str
    message: str
    severity: ErrorSeverityV2
    recoverability_class: RecoverabilityClassV2
    origin_phase: str
    transition_id: str
    route_id: str
    determinism_profile_id: str
    recovery_action: str
    metadata: Mapping[str, Any]

    def to_mapping(self) -> dict[str, Any]:
        return {
            "code": str(self.code),
            "message": str(self.message),
            "severity": str(self.severity),
            "recoverability_class": str(self.recoverability_class),
            "origin_phase": str(self.origin_phase),
            "transition_id": str(self.transition_id),
            "route_id": str(self.route_id),
            "determinism_profile_id": str(self.determinism_profile_id),
            "recovery_action": str(self.recovery_action),
            "metadata": canonicalize(dict(self.metadata)),
        }


def build_error_envelope(
    *,
    code: str,
    message: str,
    origin_phase: str,
    transition_id: str,
    route_id: str,
    determinism_profile_id: str,
    metadata: Mapping[str, Any] | None = None,
    severity: ErrorSeverityV2 = "error",
    recoverability_class: RecoverabilityClassV2 | None = None,
    recovery_action: str = "",
) -> CanonicalErrorEnvelopeV2:
    recoverability = recoverability_class or classify_recoverability(code)
    return CanonicalErrorEnvelopeV2(
        code=str(code),
        message=str(message),
        severity=severity,
        recoverability_class=recoverability,
        origin_phase=str(origin_phase),
        transition_id=str(transition_id),
        route_id=str(route_id),
        determinism_profile_id=str(determinism_profile_id),
        recovery_action=str(recovery_action),
        metadata=canonicalize(dict(metadata or {})),
    )
