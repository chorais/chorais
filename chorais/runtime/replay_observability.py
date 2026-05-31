"""Replay-Indexed Observability.

This module provides lightweight utilities for correlating runtime traces
and observability surfaces with deterministic replay entities.  Enriching
traces with ``replay_id`` and ``provenance_hash`` enables the
"replay this incident" workflow: a runtime event stream recorded during
production execution can be directly linked to the canonical replay scenario
that reproduces it.

Usage pattern
-------------
1. Obtain a :class:`ReplayCorrelationMetadata` from a completed replay run::

       metadata = ReplayCorrelationMetadata.from_provenance(provenance_bundle)

2. Enrich trace events before emission::

       enriched = enrich_trace_events(raw_events, metadata)

3. Reconstruct correlation metadata from a stored enriched event stream::

       metadata = extract_replay_correlation(stored_events)

4. Attach metadata to an observability report for audit surfacing::

       report = attach_replay_metadata_to_report(observability_report, metadata)
"""
from __future__ import annotations

from dataclasses import dataclass, field, replace
from typing import Any, Sequence

from chorais.runtime.replay_contract import (
    ProvenanceBundle,
    hash_provenance_bundle,
)

# Key injected into every enriched trace event's ``metadata`` dict.
REPLAY_ID_KEY = "replay_id"
PROVENANCE_HASH_KEY = "provenance_hash"
SCHEMA_VERSION_KEY = "replay_schema_version"


@dataclass(frozen=True, slots=True)
class ReplayCorrelationMetadata:
    """Replay correlation identifiers carried in enriched traces.

    Attributes:
        replay_id:         Canonical hash of the provenance bundle at the time
                           the replay completed.  Stable for identical inputs.
        provenance_hash:   Same as ``replay_id`` for explicit field access.
        schema_version:    Schema version of the source provenance bundle.
    """

    replay_id: str
    provenance_hash: str
    schema_version: str

    @classmethod
    def from_provenance(cls, bundle: ProvenanceBundle) -> "ReplayCorrelationMetadata":
        """Derive correlation metadata from a provenance bundle.

        The ``replay_id`` is the canonical hash of the provenance bundle
        (excluding the variable ``canon_confidence`` field).  This hash is
        deterministic for unchanged replay inputs and can be re-derived at any
        time to verify replay correlation integrity.
        """
        h = hash_provenance_bundle(bundle)
        return cls(
            replay_id=h,
            provenance_hash=h,
            schema_version=bundle.schema_version,
        )


def enrich_trace_event(
    event: dict[str, Any],
    correlation: ReplayCorrelationMetadata,
) -> dict[str, Any]:
    """Return a copy of *event* with replay correlation metadata injected.

    The correlation keys are merged into the event's ``metadata`` sub-dict.
    Existing keys in ``metadata`` are preserved; replay keys override any
    conflicting entries.

    Only plain dicts are supported.  Non-dict events are returned unchanged.
    """
    if not isinstance(event, dict):
        return event
    metadata: dict[str, Any] = dict(event.get("metadata") or {})
    metadata[REPLAY_ID_KEY] = correlation.replay_id
    metadata[PROVENANCE_HASH_KEY] = correlation.provenance_hash
    metadata[SCHEMA_VERSION_KEY] = correlation.schema_version
    return {**event, "metadata": metadata}


def enrich_trace_events(
    events: Sequence[dict[str, Any]],
    correlation: ReplayCorrelationMetadata,
) -> list[dict[str, Any]]:
    """Enrich every event in *events* with replay correlation metadata."""
    return [enrich_trace_event(event, correlation) for event in events]


def extract_replay_correlation(
    events: Sequence[dict[str, Any]],
) -> ReplayCorrelationMetadata | None:
    """Scan *events* for the first enriched event and return its metadata.

    Returns ``None`` when no event carries replay correlation keys (i.e. the
    trace was recorded without replay enrichment).

    This function enables the "replay this incident" pattern: given a stored
    enriched event stream, the operator can recover the canonical
    ``replay_id`` / ``provenance_hash`` and pass it to the replay harness to
    reproduce the original execution deterministically.
    """
    for event in events:
        if not isinstance(event, dict):
            continue
        metadata = event.get("metadata")
        if not isinstance(metadata, dict):
            continue
        replay_id = metadata.get(REPLAY_ID_KEY)
        provenance_hash = metadata.get(PROVENANCE_HASH_KEY)
        schema_version = metadata.get(SCHEMA_VERSION_KEY)
        if replay_id is not None and provenance_hash is not None:
            return ReplayCorrelationMetadata(
                replay_id=str(replay_id),
                provenance_hash=str(provenance_hash),
                schema_version=str(schema_version) if schema_version is not None else "unknown",
            )
    return None


@dataclass(frozen=True, slots=True)
class ReplayIndexedObservabilityReport:
    """Thin wrapper that colocates an observability report with replay correlation.

    Stored alongside runtime observability reports so that audit surfaces can
    link operational metrics to canonical replay scenarios without requiring
    in-band trace enrichment.
    """

    observability_diagnostics: dict[str, Any]
    total_stages_executed: int
    total_tool_invocations: int
    total_memory_operations: int
    policy_violations: int
    routing_decisions: int
    termination_reason: str | None
    logical_time_end: int
    replay_correlation: ReplayCorrelationMetadata | None = None


def build_replay_indexed_report(
    *,
    observability_report: Any,
    correlation: ReplayCorrelationMetadata | None = None,
) -> ReplayIndexedObservabilityReport:
    """Build a replay-indexed report from an existing observability report.

    Extracts the standard fields from *observability_report* (expected to be a
    ``RuntimeObservabilityReport`` or compatible dataclass) and wraps them
    together with the optional replay *correlation*.
    """
    return ReplayIndexedObservabilityReport(
        observability_diagnostics=dict(getattr(observability_report, "diagnostics", {})),
        total_stages_executed=int(getattr(observability_report, "total_stages_executed", 0)),
        total_tool_invocations=int(getattr(observability_report, "total_tool_invocations", 0)),
        total_memory_operations=int(getattr(observability_report, "total_memory_operations", 0)),
        policy_violations=int(getattr(observability_report, "policy_violations", 0)),
        routing_decisions=int(getattr(observability_report, "routing_decisions", 0)),
        termination_reason=getattr(observability_report, "termination_reason", None),
        logical_time_end=int(getattr(observability_report, "logical_time_end", 0)),
        replay_correlation=correlation,
    )
