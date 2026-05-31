"""Error normalisation pass for X.5.3.4."""

from __future__ import annotations

import re
from typing import Any
from collections.abc import Mapping

from chorais.scena.canonical import CanonicalError
from chorais.scena.canonicalisation.context import CanonicalisationContext
from chorais.scena.canonicalisation.metadata import normalise_metadata
from chorais.scena.canonicalisation.ordering import sort_errors


_CANONICAL_ERROR_CODE_REGISTRY: frozenset[str] = frozenset(
    {
        "SCENA_VALIDATION_FAILED",
        "EXPANSION_CYCLE_DETECTED",
        "METADATA_TYPE_INVALID",
        "SCENA_UNKNOWN_ERROR",
        "SCENA_EXPANSION_ERROR",
    }
)
# GOVERNANCE-CONTROLLED: severity/code normalisation rules are compatibility surface.

_SEVERITY_SYNONYMS: dict[str, str] = {
    "warn": "warning",
    "warning": "warning",
    "info": "info",
    "information": "info",
    "error": "error",
    "err": "error",
    "fatal": "fatal",
    "critical": "fatal",
}


def _normalise_severity(raw: Any) -> str:
    """Map incoming severities into canonical severity levels.

    Canonical levels: info, warning, error, fatal
    Unknown severities default to error.
    """
    value = str(raw).strip().lower() if raw is not None else ""
    return _SEVERITY_SYNONYMS.get(value, "error")


def _to_upper_snake_case(value: str) -> str:
    value = value.strip()
    value = re.sub(r"[\s\-\.]+", "_", value)
    value = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", value)
    value = re.sub(r"[^a-zA-Z0-9_]", "", value)
    value = re.sub(r"_+", "_", value)
    return value.upper().strip("_")


def _normalise_error_code(raw_code: Any) -> str:
    """Canonicalise error code and validate against registry.

    Unknown codes map to SCENA_UNKNOWN_ERROR.
    """
    candidate = _to_upper_snake_case(str(raw_code) if raw_code is not None else "")
    if not candidate:
        return "SCENA_UNKNOWN_ERROR"

    if candidate in _CANONICAL_ERROR_CODE_REGISTRY:
        return candidate

    if candidate.startswith("SCENA_") or candidate.startswith("EXPANSION_") or candidate.startswith("METADATA_"):
        return candidate

    return "SCENA_UNKNOWN_ERROR"


def _normalise_message(raw_message: Any) -> str:
    """Trim and whitespace-normalise canonical error messages."""
    if raw_message is None:
        return "Unknown error"
    text = str(raw_message)
    text = re.sub(r"\s+", " ", text).strip()
    return text or "Unknown error"


def _normalise_details(raw_details: Any, raw_error: Any) -> dict[str, Any]:
    """Normalise and prune error details via metadata normaliser."""
    details: dict[str, Any] = {}

    if isinstance(raw_details, Mapping):
        details.update(dict(raw_details))

    # Preserve optional governed fields from ExpansionError-like objects.
    for key in ("ast_path", "semantic_path", "origin"):
        value = getattr(raw_error, key, None)
        if value is not None:
            details[key] = value

    canonical = normalise_metadata(details)
    return dict(canonical.values) if canonical is not None else {}


class ErrorNormalisationPass:
    """Canonical error normalisation pass (X.5.3.4)."""

    name = "error_normalisation"

    def run(self, ctx: CanonicalisationContext) -> None:
        """Transform expanded errors into canonical output errors."""
        normalised: list[CanonicalError] = []

        for raw_error in ctx.expanded.errors:
            severity = _normalise_severity(getattr(raw_error, "severity", None))
            code = _normalise_error_code(getattr(raw_error, "code", None))
            message = _normalise_message(getattr(raw_error, "message", None))
            details = _normalise_details(getattr(raw_error, "details", None), raw_error)

            normalised.append(
                CanonicalError(
                    severity=severity,
                    code=code,
                    message=message,
                    details=details,
                )
            )

        ctx.canon_errors = list(sort_errors(normalised))


__all__ = [
    "ErrorNormalisationPass",
    "_normalise_severity",
    "_normalise_error_code",
    "_normalise_message",
]
