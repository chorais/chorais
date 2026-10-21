"""Canonicalisation drift-detection guards for X.5.3.11.

# GOVERNANCE-CONTROLLED: Do not modify without GC approval.

This module provides fail-fast invariant checks that detect unintentional
behavioural drift across canonicalisation passes. Any detected invariant
violation appends a canonical output error and raises a pipeline-level
canonicalisation error.
"""

from __future__ import annotations

import json
import re
from dataclasses import replace
from typing import Any

from chorais.scena.canonical import CanonicalError, CanonicalScena, derive_entry_stage
from chorais.scena.canonicalisation.context import CanonicalisationContext
from chorais.scena.canonicalisation.hashing import compute_hash
from chorais.scena.canonicalisation.ordering import (
    sort_errors,
    sort_stages,
    sort_trace,
    sort_transitions,
)
from chorais.scena.canonicalisation.serialisation import serialise
from chorais.scena.errors import ErrorOrigin, ScenaCanonicalisationError


_HEX64_RE = re.compile(r"^[0-9a-f]{64}$")


def _is_canonical_metadata_value(value: Any) -> bool:
    """Return True if *value* is a canonical metadata value shape."""
    if value is None or isinstance(value, (bool, str, int)):
        return True
    if isinstance(value, float):
        return not (value != value or value in (float("inf"), float("-inf")))
    if isinstance(value, tuple):
        return all(_is_canonical_metadata_value(v) for v in value)
    if isinstance(value, list):
        return all(_is_canonical_metadata_value(v) for v in value)
    if isinstance(value, dict):
        return all(isinstance(k, str) and _is_canonical_metadata_value(v) for k, v in value.items())
    return False


def _fail_drift(ctx: CanonicalisationContext, pass_name: str, reason: str, details: dict[str, Any] | None = None) -> None:
    payload = {"pass": pass_name, "reason": reason}
    if details:
        payload.update(details)

    ctx.canon_errors.append(
        CanonicalError(
            severity="error",
            code="CANONICAL_DRIFT_DETECTED",
            message="Canonicalisation drift detected",
            details=payload,
        )
    )
    raise ScenaCanonicalisationError(
        code="SCENA_CANON_DRIFT_DETECTED",
        message=f"Canonicalisation drift detected in pass '{pass_name}': {reason}",
        severity="error",
        semantic_path="canonicalisation.drift_guard",
        origin=ErrorOrigin(source_type="canonical", source_name="drift_guard", path=pass_name),
        suggested_fix="Review shared canonical policies and invariant checks before retrying.",
    )


def _hashless_snapshot(ctx: CanonicalisationContext) -> CanonicalScena:
    stages = sort_stages(ctx.canon_stage_index.values())
    transitions = sort_transitions(ctx.canon_transition_index.values())
    return CanonicalScena(
        name=ctx.expanded.name,
        version=ctx.canon_version,
        stages=stages,
        transitions=transitions,
        metadata=ctx.canon_metadata,
        trace=sort_trace(ctx.canon_trace),
        hash="",
        errors=sort_errors(ctx.canon_errors),
        entry_stage=derive_entry_stage(stages, transitions, ctx.canon_metadata),
    )


def assert_post_pass_invariants(ctx: CanonicalisationContext, pass_name: str) -> None:
    """Run fail-fast drift assertions for the completed pass."""
    if pass_name == "stage_normalisation":
        stages = tuple(ctx.canon_stage_index.values())
        if stages != sort_stages(stages):
            _fail_drift(ctx, pass_name, "stage ordering mismatch")
        expected_indices = tuple(range(len(stages)))
        actual_indices = tuple(s.index for s in stages)
        if actual_indices != expected_indices:
            _fail_drift(
                ctx,
                pass_name,
                "stage indices not contiguous",
                {"expected": list(expected_indices), "actual": list(actual_indices)},
            )

    elif pass_name == "transition_normalisation":
        transitions = tuple(ctx.canon_transition_index.values())
        if transitions != sort_transitions(transitions):
            _fail_drift(ctx, pass_name, "transition ordering mismatch")
        expected_indices = tuple(range(len(transitions)))
        actual_indices = tuple(t.index for t in transitions)
        if actual_indices != expected_indices:
            _fail_drift(
                ctx,
                pass_name,
                "transition indices not contiguous",
                {"expected": list(expected_indices), "actual": list(actual_indices)},
            )

    elif pass_name == "metadata_normalisation":
        if ctx.canon_metadata is not None:
            for k, v in ctx.canon_metadata.values.items():
                if not isinstance(k, str) or not _is_canonical_metadata_value(v):
                    _fail_drift(ctx, pass_name, "root metadata shape invalid", {"key": str(k)})

    elif pass_name == "trace_normalisation":
        events = tuple(ctx.canon_trace)
        if events != sort_trace(events):
            _fail_drift(ctx, pass_name, "trace ordering mismatch")
        for e in events:
            if e.event == "metadata_normalised" and e.timestamp != "1970-01-01T00:00:00.000Z":
                _fail_drift(ctx, pass_name, "metadata decision event timestamp drift")

    elif pass_name == "error_normalisation":
        errs = tuple(ctx.canon_errors)
        if errs != sort_errors(errs):
            _fail_drift(ctx, pass_name, "error ordering mismatch")

    elif pass_name == "serialisation":
        if ctx.canon_serialised is None:
            _fail_drift(ctx, pass_name, "serialised payload missing")

        expected = serialise(_hashless_snapshot(ctx))
        if ctx.canon_serialised != expected:
            _fail_drift(ctx, pass_name, "serialised payload mismatch")

        payload = json.loads(ctx.canon_serialised.decode("utf-8"))
        expected_keys = {
            "schema_version",
            "scena_id",
            "name",
            "version",
            "stages",
            "transitions",
            "metadata",
            "trace",
            "hash",
            "errors",
            "entry_stage",
        }
        observed = set(payload.keys())
        if observed != expected_keys:
            _fail_drift(
                ctx,
                pass_name,
                "unexpected serialised top-level fields",
                {
                    "missing": sorted(expected_keys - observed),
                    "extra": sorted(observed - expected_keys),
                },
            )

    elif pass_name == "hashing":
        if not _HEX64_RE.match(ctx.canon_hash):
            _fail_drift(ctx, pass_name, "hash format invalid", {"hash": ctx.canon_hash})

        expected_hash = compute_hash(_hashless_snapshot(ctx))
        if ctx.canon_hash != expected_hash:
            _fail_drift(ctx, pass_name, "hash mismatch", {"expected": expected_hash, "actual": ctx.canon_hash})


__all__ = ["assert_post_pass_invariants"]
