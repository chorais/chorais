"""Shared Canonical Ordering Policy — X.5.3.9.

This module is the **single source of truth** for all canonical ordering rules
in the scena canonicalisation pipeline.  Every component that needs to order
canonical objects (serialisation pass, hashing pass, engine) **must** call the
helpers defined here rather than implement its own sort keys.

Governance contract
-------------------
All ordering rules defined in this module are **governance-controlled (GC)**.
Any change to a sort key is a **compatibility-breaking change** that requires:

  1. GC approval
  2. A semantic-version bump of the canonical schema
  3. Regression suite update (X.5.3.7)

Do **not** inline sort keys anywhere else in the codebase.

Ordering rules (R1, X.5.3.9)
-----------------------------
stages:       (stage.index, stage.id)     — positional precedence, then lexicographic id for ties
transitions:  (transition.index, transition.from_, transition.to)   — positional, then source/target
trace:        (event.stage_id, event.event, event.timestamp)        — stage grouping, then event type, then time
errors:       (error.severity, error.code, error.message)           — severity, then code, then message
metadata keys: str.lower() order (implemented inside CanonicalMetadata.__post_init__; documented here)
object keys:   sorted() — Python's default lexicographic order
"""

from __future__ import annotations

from typing import Iterable, Sequence

from chorais.scena.canonical import (
    CanonicalError,
    CanonicalStage,
    CanonicalTraceEvent,
    CanonicalTransition,
)

# ---------------------------------------------------------------------------
# Public sort key constants (documented as GC surface)
# ---------------------------------------------------------------------------

# NOTE: These lambda-free module-level keys avoid late-binding issues and are
# directly importable by callers that build their own sorted() expressions.
# They are intentionally not lambdas so they are picklable and repr-stable.

def _stage_key(s: CanonicalStage) -> tuple[int, str]:
    """GC ordering key for CanonicalStage (X.5.3.9).

    Primary:   stage.index   — preserves positional precedence from expansion
    Secondary: stage.id      — lexicographic tiebreak for determinism
    """
    return (s.index, s.id)


def _transition_key(t: CanonicalTransition) -> tuple[int, str, str]:
    """GC ordering key for CanonicalTransition (X.5.3.9).

    Primary:   transition.index  — positional precedence
    Secondary: transition.from_  — source stage
    Tertiary:  transition.to     — target stage
    """
    return (t.index, t.from_, t.to)


def _trace_key(e: CanonicalTraceEvent) -> tuple[str, str, str]:
    """GC ordering key for CanonicalTraceEvent (X.5.3.9).

    Groups events by stage, then event type, then chronological timestamp.
    """
    return (e.stage_id, e.event, e.timestamp)


def _error_key(e: CanonicalError) -> tuple[str, str, str]:
    """GC ordering key for CanonicalError (X.5.3.9).

    Groups by severity level, then error code, then message for full stability.
    """
    return (e.severity, e.code, e.message)


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------

def sort_stages(stages: Iterable[CanonicalStage]) -> tuple[CanonicalStage, ...]:
    """Return a deterministically ordered tuple of stages (X.5.3.9).

    Sort key: ``(stage.index, stage.id)`` — see ``_stage_key``.
    """
    return tuple(sorted(stages, key=_stage_key))


def sort_transitions(
    transitions: Iterable[CanonicalTransition],
) -> tuple[CanonicalTransition, ...]:
    """Return a deterministically ordered tuple of transitions (X.5.3.9).

    Sort key: ``(transition.index, transition.from_, transition.to)``
    — see ``_transition_key``.
    """
    return tuple(sorted(transitions, key=_transition_key))


def sort_trace(
    events: Iterable[CanonicalTraceEvent],
) -> tuple[CanonicalTraceEvent, ...]:
    """Return a deterministically ordered tuple of trace events (X.5.3.9).

    Sort key: ``(event.stage_id, event.event, event.timestamp)``
    — see ``_trace_key``.
    """
    return tuple(sorted(events, key=_trace_key))


def sort_errors(
    errors: Iterable[CanonicalError],
) -> tuple[CanonicalError, ...]:
    """Return a deterministically ordered tuple of errors (X.5.3.9).

    Sort key: ``(error.severity, error.code, error.message)``
    — see ``_error_key``.
    """
    return tuple(sorted(errors, key=_error_key))


def sort_object_keys(obj: dict) -> dict:  # type: ignore[type-arg]
    """Return *obj* with keys sorted lexicographically (X.5.3.9).

    Used for JSON serialisation to guarantee stable key ordering.
    """
    return dict(sorted(obj.items()))


__all__ = [
    # Sort functions
    "sort_stages",
    "sort_transitions",
    "sort_trace",
    "sort_errors",
    "sort_object_keys",
    # Sort key functions (exported so callers can access GC keys directly)
    "_stage_key",
    "_transition_key",
    "_trace_key",
    "_error_key",
]
