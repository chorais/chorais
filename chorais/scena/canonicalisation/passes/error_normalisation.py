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

# ---------------------------------------------------------------------------
# WS-7 W7-M2 (AD-2/AD-4): severity conversion and error-identity preservation.
# ``critical`` and ``fatal`` are the explicitly mapped top-tier pair. The
# former silent downgrade of unsupported severities to ``error`` is replaced
# by an explicit typed failure (commission W7-M2-AC08): severity information
# is never silently lost. Known X5 diagnostic identities survive collapse to
# ``SCENA_UNKNOWN_ERROR`` via the identity sidecar carried in ``details``;
# genuinely unknown codes remain distinguishable from known-but-unmapped X5
# codes through the recorded identity classification.
# ---------------------------------------------------------------------------

WS7_ERROR_IDENTITY_SCHEMA_VERSION = "ws7-error-identity:1.0"

WS7_X5_KNOWN_CODES: frozenset[str] = frozenset(
    {
        "X5-VAL-001",
        "X5-VAL-002",
        "X5-VAL-003",
        "X5-VAL-004",
        "X5-VAL-010",
        "X5-REF-001",
        "X5-REF-002",
        "X5-REF-003",
    }
)

WS7_ERROR_IDENTITY_CLASSIFICATIONS = ("preserved", "unknown_unmapped")

WS7_ORIGINAL_CODE_SIDECAR_KEY = "ws7_original_code"
WS7_ORIGINAL_SEVERITY_SIDECAR_KEY = "ws7_original_severity"
WS7_IDENTITY_CLASSIFICATION_SIDECAR_KEY = "ws7_identity_classification"


def _normalise_severity(raw: Any) -> str:
    """Map incoming severities into canonical severity levels.

    Canonical levels: info, warning, error, fatal. Unsupported severities
    fail explicitly (W7-M2-AC08); no silent downgrade to ``error``.
    """
    value = str(raw).strip().lower() if raw is not None else ""
    normalised = _SEVERITY_SYNONYMS.get(value)
    if normalised is None:
        raise ValueError(
            f"unsupported error severity {raw!r}: expected one of "
            f"{sorted(_SEVERITY_SYNONYMS)!r}"
        )
    return normalised


def _attach_identity_sidecar(
    details: dict[str, Any],
    raw_code: Any,
    raw_severity: Any,
    normalised_code: str,
) -> dict[str, Any]:
    """Attach the WS-7 error-identity sidecar when a code collapses.

    Collapse is detected by comparing the upper-snake candidate against the
    normalised code: accepted codes (registry, SCENA_/EXPANSION_/METADATA_
    prefix families) pass through unchanged and carry no sidecar, so existing
    canonical output is byte-compatible for unaffected routes. When a non-empty
    original code collapses to ``SCENA_UNKNOWN_ERROR`` its identity, original
    severity and identity classification are preserved in ``details``.
    """
    candidate = _to_upper_snake_case(str(raw_code) if raw_code is not None else "")
    if not candidate or candidate == normalised_code:
        return details
    classification = (
        "preserved"
        if candidate in WS7_X5_KNOWN_CODES or str(raw_code).strip().upper() in WS7_X5_KNOWN_CODES
        else "unknown_unmapped"
    )
    sidecar: dict[str, Any] = {
        WS7_ORIGINAL_CODE_SIDECAR_KEY: str(raw_code),
        WS7_IDENTITY_CLASSIFICATION_SIDECAR_KEY: classification,
    }
    if raw_severity is not None:
        sidecar[WS7_ORIGINAL_SEVERITY_SIDECAR_KEY] = str(raw_severity)
    return {**details, **sidecar}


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
            raw_code = getattr(raw_error, "code", None)
            raw_severity = getattr(raw_error, "severity", None)
            severity = _normalise_severity(raw_severity)
            code = _normalise_error_code(raw_code)
            message = _normalise_message(getattr(raw_error, "message", None))
            details = _normalise_details(getattr(raw_error, "details", None), raw_error)
            details = _attach_identity_sidecar(details, raw_code, raw_severity, code)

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
    "WS7_ERROR_IDENTITY_SCHEMA_VERSION",
    "WS7_X5_KNOWN_CODES",
    "WS7_ERROR_IDENTITY_CLASSIFICATIONS",
    "WS7_ORIGINAL_CODE_SIDECAR_KEY",
    "WS7_ORIGINAL_SEVERITY_SIDECAR_KEY",
    "WS7_IDENTITY_CLASSIFICATION_SIDECAR_KEY",
]
