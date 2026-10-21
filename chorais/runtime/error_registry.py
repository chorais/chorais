"""Authoritative canonical error-family registry (ECOS-A WU-3D D2, DECOR-ECOS.1).

Single implementation of the canonical error-code -> family mapping and the
recoverability classification, previously duplicated between
``chord.pipeline_v2.errors`` (code -> family registry) and
``chorais.runtime.errors_v2`` (recoverability classification). Assimilated
under the ECOS-A convergence mandate so error-family semantics hold one
authority alongside the runtime error hierarchy in ``chorais.runtime.errors``.

The registry is descriptive (lookup/classification only): it introduces no new
emission path and does not alter any existing error emission behaviour.

Recoverability classes:

- ``FAIL_STOP`` — no recovery; terminal for the execution attempt
- ``RETRYABLE_DETERMINISTIC`` — deterministic retry is admissible
- ``RECOVERABLE_FALLBACK`` — deterministic fallback route is admissible
- ``COMPENSATING_ACTION_REQUIRED`` — compensation semantics required
"""

from __future__ import annotations

from typing import Literal

__all__ = [
    "ERROR_CODE_FAMILY",
    "RecoverabilityClass",
    "classify_recoverability",
    "family_for_code",
]


RecoverabilityClass = Literal[
    "FAIL_STOP",
    "RETRYABLE_DETERMINISTIC",
    "RECOVERABLE_FALLBACK",
    "COMPENSATING_ACTION_REQUIRED",
]


ERROR_CODE_FAMILY: dict[str, str] = {
    # IR v2 families.
    "E-IR-METADATA-MISSING-SCHEMA-VERSION": "E-IR-METADATA",
    "E-IR-METADATA-MISSING-DETERMINISM-PROFILE": "E-IR-METADATA",
    "E-IR-IDENTITY-UNKNOWN-ENTRY-STAGE": "E-IR-IDENTITY",
    "E-IR-IDENTITY-UNKNOWN-TRANSITION-TARGET": "E-IR-IDENTITY",
    # EffectiveIR v2 families.
    "E-EIR-METADATA-MISSING-SCHEMA-VERSION": "E-EIR-METADATA",
    "E-EIR-METADATA-INVALID-SCHEMA-VERSION": "E-EIR-METADATA",
    "E-EIR-PROJECTION-DUPLICATE-STAGE-ID": "E-EIR-PROJECTION",
    "E-EIR-PROJECTION-UNKNOWN-ENTRY-STAGE": "E-EIR-PROJECTION",
    "E-EIR-PROJECTION-UNKNOWN-TARGET-STAGE": "E-EIR-PROJECTION",
    "E-EIR-DETERMINISM-MISSING-PROFILE": "E-EIR-DETERMINISM",
    "E-EIR-DETERMINISM-MISSING-ORDERING-PROFILE": "E-EIR-DETERMINISM",
    "E-EIR-DISTRIBUTED-MISSING-KEYS": "E-EIR-DISTRIBUTED",
    "E-EIR-PERSONA-MISSING-PERSONA-ID": "E-EIR-PERSONA",
    "E-EIR-CAPABILITY-MISSING-CAPABILITY-ID": "E-EIR-CAPABILITY",
    "E-EIR-CAPABILITY-PROVIDERS-REQUIRED": "E-EIR-CAPABILITY",
    # Scena v2 semantic families used by compiler pipeline enforcement.
    "E-SCENA-SEMANTIC-MISSING-PERSONA": "E-SCENA-SEMANTIC",
    "E-SCENA-SEMANTIC-MISSING-CAPABILITY": "E-SCENA-SEMANTIC",
    "E-SCENA-SEMANTIC-CAPABILITY-PROVIDERS-REQUIRED": "E-SCENA-SEMANTIC",
}


def family_for_code(code: str) -> str | None:
    """Return the canonical family for a registered error code, else ``None``."""
    return ERROR_CODE_FAMILY.get(str(code).strip().upper())


def classify_recoverability(code: str) -> RecoverabilityClass:
    """Classify an error code into the canonical recoverability classes."""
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