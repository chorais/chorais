"""X.8.4.7 — Canonical security diagnostics model.

Defines the immutable security diagnostic structure, canonical severity mapping,
deterministic ordering, provenance handling, and replay-safe serialization.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import Any, Iterable


class SecuritySeverity(str, Enum):
    """Canonical security severity levels."""

    BLOCK = "BLOCK"
    ERROR = "ERROR"
    WARN = "WARN"
    INFO = "INFO"


_SECURITY_SEVERITY_ORDER: dict[str, int] = {
    SecuritySeverity.BLOCK.value: 0,
    SecuritySeverity.ERROR.value: 1,
    SecuritySeverity.WARN.value: 2,
    SecuritySeverity.INFO.value: 3,
}

_SECURITY_EVALUATOR_ORDER: dict[str, int] = {
    "security": 0,
    "governance": 1,
    "precedence": 2,
    "federation": 3,
    "compatibility": 4,
    "replay_sealing": 5,
}

_SECURITY_POSTURE_DOMAIN_ORDER: dict[str, int] = {
    "security": 0,
    "trust": 1,
    "federated": 2,
    "provenance": 3,
    "governance": 4,
    "precedence": 5,
    "compatibility": 6,
    "replay": 7,
}


@dataclass(frozen=True, slots=True)
class SecurityDiagnostic:
    """Canonical immutable security diagnostic.

    This structure is replay-safe and hash-stable for envelope integration.
    """

    code: str
    severity: str
    message: str
    evaluator: str
    posture_domain: str
    provenance: tuple[str, ...] = ()
    timestamp_recorded: str = ""

    def __post_init__(self) -> None:
        object.__setattr__(self, "code", str(self.code).strip())
        object.__setattr__(self, "severity", normalize_security_severity(self.severity))
        object.__setattr__(self, "message", str(self.message))
        object.__setattr__(self, "evaluator", str(self.evaluator).strip().lower())
        object.__setattr__(self, "posture_domain", str(self.posture_domain).strip().lower())
        object.__setattr__(self, "provenance", tuple(sorted(set(_normalize_provenance(self.provenance)))))
        object.__setattr__(self, "timestamp_recorded", str(self.timestamp_recorded or ""))

    def canonical_payload(self) -> dict[str, Any]:
        return {
            "code": self.code,
            "severity": self.severity,
            "message": self.message,
            "evaluator": self.evaluator,
            "posture_domain": self.posture_domain,
            "provenance": list(self.provenance),
            "timestamp_recorded": self.timestamp_recorded,
        }


def normalize_security_severity(value: Any) -> str:
    text = str(value or "").strip().upper()
    if text in _SECURITY_SEVERITY_ORDER:
        return text
    if text in {"FAIL_CLOSED", "DENY"}:
        return SecuritySeverity.BLOCK.value
    if text in {"WARNING"}:
        return SecuritySeverity.WARN.value
    return SecuritySeverity.ERROR.value


def security_severity_for_violation(*, violation_type: str, posture_allows_continue: bool = False) -> str:
    """Map violation categories to canonical security severity."""
    normalized = str(violation_type or "").strip().lower()
    if normalized in {
        "trusted_authority",
        "valid_provenance",
        "valid_trust_boundaries",
        "accepted",
    }:
        return SecuritySeverity.INFO.value
    if normalized in {
        "guest_trust",
        "non_trusted_authority",
        "degraded_trust_posture",
    }:
        return SecuritySeverity.WARN.value
    if normalized in {
        "invalid_metadata",
        "invalid_trust_configuration",
        "invalid_routing_configuration",
    }:
        return SecuritySeverity.ERROR.value
    if normalized in {
        "invalid_signature",
        "invalid_provenance",
        "expired_provenance",
        "revoked_authority",
        "untrusted_component",
        "unknown_component",
        "trust_mismatch",
        "federated_trust_violation",
        "replay_divergence",
        "block",
    }:
        return SecuritySeverity.BLOCK.value
    if posture_allows_continue:
        return SecuritySeverity.ERROR.value
    return SecuritySeverity.BLOCK.value


def security_diagnostic_sort_key(diagnostic: SecurityDiagnostic) -> tuple[int, int, str, str, int, str]:
    return (
        _SECURITY_EVALUATOR_ORDER.get(diagnostic.evaluator, 999),
        _SECURITY_SEVERITY_ORDER.get(normalize_security_severity(diagnostic.severity), 999),
        diagnostic.code,
        diagnostic.timestamp_recorded,
        _SECURITY_POSTURE_DOMAIN_ORDER.get(diagnostic.posture_domain, 999),
        diagnostic.message,
    )


def canonicalize_security_diagnostics(diagnostics: Iterable[SecurityDiagnostic]) -> tuple[SecurityDiagnostic, ...]:
    """Canonical deterministic ordering for security diagnostics."""
    normalized = tuple(
        SecurityDiagnostic(
            code=item.code,
            severity=item.severity,
            message=item.message,
            evaluator=item.evaluator,
            posture_domain=item.posture_domain,
            provenance=tuple(item.provenance),
            timestamp_recorded=item.timestamp_recorded,
        )
        for item in diagnostics
    )
    return tuple(sorted(normalized, key=security_diagnostic_sort_key))


def diagnostics_are_canonically_sorted(diagnostics: Iterable[SecurityDiagnostic]) -> bool:
    snapshot = tuple(diagnostics)
    return snapshot == canonicalize_security_diagnostics(snapshot)


def project_to_security_diagnostics(items: Iterable[Any]) -> tuple[SecurityDiagnostic, ...]:
    """Project runtime/evaluator diagnostics onto canonical SecurityDiagnostic objects."""
    projected: list[SecurityDiagnostic] = []
    for item in items:
        code = str(getattr(item, "code", "")).strip()
        severity = normalize_security_severity(getattr(item, "severity", "ERROR"))
        message = str(getattr(item, "message", ""))
        evaluator = str(getattr(item, "evaluator", getattr(item, "evaluator_name", "security")) or "security")
        posture_domain = str(getattr(item, "posture_domain", "security") or "security")
        provenance = tuple(getattr(item, "provenance", ()) or ())
        timestamp_recorded = str(getattr(item, "timestamp_recorded", "") or "")
        projected.append(
            SecurityDiagnostic(
                code=code,
                severity=severity,
                message=message,
                evaluator=evaluator,
                posture_domain=posture_domain,
                provenance=provenance,
                timestamp_recorded=timestamp_recorded,
            )
        )
    return canonicalize_security_diagnostics(projected)


def _normalize_provenance(value: Any) -> list[str]:
    if value is None:
        return []
    if isinstance(value, str):
        text = value.strip()
        return [text] if text else []
    normalized: list[str] = []
    for item in value:
        text = str(item).strip()
        if text:
            normalized.append(text)
    return normalized


SECURITY_EVALUATOR_ORDER = _SECURITY_EVALUATOR_ORDER
SECURITY_SEVERITY_ORDER = _SECURITY_SEVERITY_ORDER
