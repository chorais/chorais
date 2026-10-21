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

Ordering rules (R1, X.5.3.9 — updated ECOS-A WU-5, WU-2 §2.2/S8)
-----------------------------
stages:       (authored source_order when present, else stage.index, then name/id)
              — authored intent is the semantics-bearing key; the name/id is the
deterministic tie-break. CanonicalStage objects (no source_order) therefore
sort by their assigned index, which X.5.3.1 derives from (source_order, name).
transitions:  (authored source_order when present, else transition.index, then
              from_, to) — same authored-intent-first posture.
trace:        (event.stage_id, event.event, event.timestamp)        — stage grouping, then event type, then time
errors:       (error.severity, error.code, error.message)           — severity, then code, then message
metadata keys: str.lower() order (implemented inside CanonicalMetadata.__post_init__; documented here)
object keys:   sorted() — Python's default lexicographic order
"""

from __future__ import annotations

from typing import Any, Iterable, Sequence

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

def _authored_primary(s: Any) -> int:
    """Authored-intent primary key: source_order when carried, else index."""
    source = getattr(s, "source_order", None)
    if isinstance(source, int) and not isinstance(source, bool):
        return source
    index = getattr(s, "index", 0)
    return index if isinstance(index, int) and not isinstance(index, bool) else 0


def _stage_key(s: CanonicalStage) -> tuple[int, str]:
    """GC ordering key for stages (X.5.3.9, WU-2 §2.2/S8).

    Primary:   authored source_order when carried (ExpandedStage), else the
               canonical index (CanonicalStage) — which X.5.3.1 derives from
               (source_order, name), so authored intent is preserved.
    Secondary: stage.name (== stage.id ordering, ``stage_{name}``), the
               deterministic tie-break.
    """
    name = getattr(s, "name", None)
    if not isinstance(name, str) or not name:
        name = getattr(s, "id", "") or ""
    return (_authored_primary(s), name)


def _transition_key(t: CanonicalTransition) -> tuple[int, str, str]:
    """GC ordering key for transitions (X.5.3.9, WU-2 §2.2/S8).

    Primary:   authored source_order when carried, else the canonical index.
    Secondary: transition.from_ — source stage.
    Tertiary:  transition.to     — target stage.
    """
    return (_authored_primary(t), t.from_, t.to)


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

def sort_stages(stages: Iterable[Any]) -> tuple[Any, ...]:
    """Return a deterministically ordered tuple of stages (X.5.3.9).

    Sort key: ``(authored source_order | index, name)`` — see ``_stage_key``.
    Accepts ExpandedStage (authored ordering intent) and CanonicalStage
    (assigned canonical index).
    """
    return tuple(sorted(stages, key=_stage_key))


def sort_transitions(
    transitions: Iterable[Any],
) -> tuple[Any, ...]:
    """Return a deterministically ordered tuple of transitions (X.5.3.9).

    Sort key: ``(authored source_order | index, from_, to)``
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
