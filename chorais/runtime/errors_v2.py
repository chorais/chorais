from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any, Literal, Mapping


ErrorSeverityV2 = Literal["info", "warning", "error", "critical"]
RecoverabilityClassV2 = Literal[
    "FAIL_STOP",
    "RETRYABLE_DETERMINISTIC",
    "RECOVERABLE_FALLBACK",
    "COMPENSATING_ACTION_REQUIRED",
]


def _canonical(value: Any) -> Any:
    if isinstance(value, Mapping):
        return {str(key): _canonical(value[key]) for key in sorted(value.keys(), key=lambda item: str(item))}
    if isinstance(value, list):
        return [_canonical(item) for item in value]
    return value


def canonical_json(value: Any) -> str:
    return json.dumps(_canonical(value), sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def classify_recoverability(code: str) -> RecoverabilityClassV2:
    normalized = str(code).strip().upper()
    if normalized.startswith("E-PROVIDER-"):
        return "RECOVERABLE_FALLBACK"
    if normalized.startswith("E-ROUTE-"):
        return "RECOVERABLE_FALLBACK"
    if normalized.startswith("E-REPLAY-"):
        return "FAIL_STOP"
    if normalized.startswith("E-PERSONA-"):
        return "FAIL_STOP"
    if normalized.startswith("E-DETERMINISM-"):
        return "FAIL_STOP"
    if normalized.startswith("E-DIST-"):
        return "COMPENSATING_ACTION_REQUIRED"
    return "FAIL_STOP"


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
            "metadata": _canonical(dict(self.metadata)),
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
        metadata=_canonical(dict(metadata or {})),
    )
