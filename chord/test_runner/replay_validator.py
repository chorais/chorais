"""Replay validation for the Chord test-runner pipeline."""

from __future__ import annotations

from dataclasses import dataclass
import hashlib
import json

from chorais.runtime.runtime_classes import to_canonical_dict


@dataclass(frozen=True, slots=True)
class ReplayValidationResult:
    """Replay validation outcome."""

    is_valid: bool
    digest: str
    message: str


def validate_replay(
    runtime_result: object,
    *,
    expected_digest: str | None = None,
) -> ReplayValidationResult:
    """Perform deterministic replay-stability checks.

    The digest is the canonical SHA-256 over the canonicalised runtime result.

    When ``expected_digest`` is supplied the function performs a real replay
    assertion: validity means the computed digest equals the expected digest,
    and a mismatch is reported (never silently accepted). When no expected
    digest is supplied no replay assertion is performed — the message states
    this honestly (AP-1: a computed hash is never claimed as a validated
    replay; within the ``chord test`` pipeline the golden stage carries the
    recorded-payload assertion).
    """
    canonical = to_canonical_dict(runtime_result)
    payload = json.dumps(canonical, sort_keys=True, separators=(",", ":"))
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()

    if expected_digest is not None:
        if digest == expected_digest:
            return ReplayValidationResult(
                is_valid=True,
                digest=digest,
                message="replay assertion passed: digest matches expected",
            )
        return ReplayValidationResult(
            is_valid=False,
            digest=digest,
            message=(
                f"replay assertion failed: expected {expected_digest}, "
                f"computed {digest}"
            ),
        )

    return ReplayValidationResult(
        is_valid=True,
        digest=digest,
        message=(
            "deterministic snapshot hash computed; no expected digest "
            "supplied — replay assertion not performed"
        ),
    )
