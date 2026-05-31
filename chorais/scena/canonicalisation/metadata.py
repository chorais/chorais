"""Reusable metadata normalisation utilities for X.5.3.2 / X.5.3.8.

# GOVERNANCE-CONTROLLED: Do not modify normalisation semantics without GC approval.

Public API:
    normalise_metadata(raw_metadata) -> CanonicalMetadata | None
    normalise_metadata_tracked(raw_metadata, *, context_id, path_prefix) ->
        tuple[CanonicalMetadata | None, list[CanonicalTraceEvent]]

This module is intentionally pass-agnostic so it can be reused by stage,
transition, trace, error, and serialisation tickets.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, is_dataclass
from typing import Any, Mapping

from chorais.scena.canonical import CanonicalMetadata, CanonicalTraceEvent
from chorais.scena.expansion.model import ExpandedMetadata

_DROP = object()

# Deterministic epoch timestamp used for all metadata decision trace events.
# Using epoch guarantees full determinism across runs, machines, and Python versions.
_EPOCH_TS = "1970-01-01T00:00:00.000Z"


@dataclass
class _MetadataDecision:
    """Internal record of a single metadata normalisation decision (X.5.3.8)."""

    path: str
    action: str   # pruned | coerced | array_filtered
    reason: str   # nan_or_infinity | integral_float_to_int | non_string_key | unsupported_type | element_removed
    old_value: Any = None
    new_value: Any = None


def _safe_detail(v: Any) -> Any:
    """Convert *v* to a type that is safe for inclusion in CanonicalTraceEvent details."""
    if v is None or isinstance(v, (bool, str)):
        return v
    if isinstance(v, int):
        return v
    if isinstance(v, float):
        return repr(v) if (math.isnan(v) or math.isinf(v)) else v
    return str(v)[:200]


def _decision_to_event(decision: _MetadataDecision, context_id: str) -> CanonicalTraceEvent:
    """Convert a ``_MetadataDecision`` into a ``CanonicalTraceEvent``."""
    details: dict[str, Any] = {
        "path": decision.path,
        "action": decision.action,
        "reason": decision.reason,
    }
    if decision.old_value is not None:
        details["old_value"] = _safe_detail(decision.old_value)
    if decision.new_value is not None:
        details["new_value"] = _safe_detail(decision.new_value)
    return CanonicalTraceEvent(
        stage_id=context_id,
        event="metadata_normalised",
        timestamp=_EPOCH_TS,
        details=details,
    )


def _normalise_value_tracked(value: Any, path: str, decisions: list[_MetadataDecision]) -> Any:
    """Decision-aware variant of ``normalise_metadata_value``.

    Produces identical transformed output while recording every normalisation
    decision into *decisions* in depth-first, lexicographic-key order.

    Array-element removals record both the leaf reason (e.g. ``pruned/nan_or_infinity``)
    and an ``array_filtered/element_removed`` event at the containing array index so
    governance tooling can identify impacted arrays directly.
    """
    if value is None:
        return None
    if isinstance(value, bool):
        return value
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        if isinstance(value, float):
            if math.isnan(value) or math.isinf(value):
                decisions.append(_MetadataDecision(
                    path=path, action="pruned", reason="nan_or_infinity",
                    old_value=_safe_detail(value),
                ))
                return _DROP
            if float(value).is_integer():
                coerced = int(value)
                decisions.append(_MetadataDecision(
                    path=path, action="coerced", reason="integral_float_to_int",
                    old_value=value, new_value=coerced,
                ))
                return coerced
        return value
    if isinstance(value, str):
        return value
    if isinstance(value, CanonicalMetadata):
        return dict(value.values)
    if isinstance(value, Mapping):
        normalised: dict[str, Any] = {}
        for k in value.keys():
            if not isinstance(k, str):
                decisions.append(_MetadataDecision(
                    path=f"{path}.[non_string_key]", action="pruned",
                    reason="non_string_key", old_value=type(k).__name__,
                ))
        str_keys = sorted(k for k in value.keys() if isinstance(k, str))
        for key in str_keys:
            item = _normalise_value_tracked(value[key], f"{path}.{key}", decisions)
            if item is _DROP:
                continue  # decision recorded by recursive call
            normalised[key] = item
        return normalised
    if isinstance(value, (list, tuple)):
        out: list[Any] = []
        for idx, item in enumerate(value):
            child_path = f"{path}[{idx}]"
            normalised_item = _normalise_value_tracked(item, child_path, decisions)
            if normalised_item is _DROP:
                # Leaf already recorded the specific reason; add array-level impact.
                decisions.append(_MetadataDecision(
                    path=child_path, action="array_filtered", reason="element_removed",
                ))
                continue
            out.append(normalised_item)
        return out
    # Dataclass instances and arbitrary objects are not canonical metadata values.
    decisions.append(_MetadataDecision(
        path=path, action="pruned", reason="unsupported_type",
        old_value=type(value).__name__,
    ))
    return _DROP


def _normalise_number(value: int | float) -> int | float | object:
    """Normalise numbers for canonical metadata values.

    Rules:
    - booleans are handled by caller and never reach here
    - NaN / Infinity are dropped (non-JSON canonical)
    - float values representing integral numbers are converted to int
    - all other finite floats are preserved
    """
    if isinstance(value, bool):
        return value
    if isinstance(value, int):
        return value

    if math.isnan(value) or math.isinf(value):
        return _DROP

    if float(value).is_integer():
        return int(value)
    return value


def normalise_metadata_value(value: Any) -> Any:
    """Normalise a single metadata value recursively.

    Allowed canonical output types:
    - str
    - int/float (finite only; integral floats collapsed to int)
    - bool
    - None
    - dict[str, CanonicalMetadataValue]
    - list[CanonicalMetadataValue]

    Unsupported values are dropped by returning a private sentinel.

    Array policy:
    - preserve input order because metadata list order can be semantic
    - recursively canonicalise each element
    - drop unsupported elements
    """
    if value is None:
        return None
    if isinstance(value, bool):
        return value
    if isinstance(value, (int, float)):
        return _normalise_number(value)
    if isinstance(value, str):
        return value

    if isinstance(value, CanonicalMetadata):
        return dict(value.values)

    if isinstance(value, Mapping):
        normalised: dict[str, Any] = {}
        keys = sorted(k for k in value.keys() if isinstance(k, str))
        for key in keys:
            item = normalise_metadata_value(value[key])
            if item is _DROP:
                continue
            normalised[key] = item
        return normalised

    if isinstance(value, (list, tuple)):
        out: list[Any] = []
        for item in value:
            normalised_item = normalise_metadata_value(item)
            if normalised_item is _DROP:
                continue
            out.append(normalised_item)
        return out

    # Dataclass instances and arbitrary objects are not canonical metadata values.
    if is_dataclass(value):
        return _DROP
    return _DROP


def _extract_values(raw_metadata: ExpandedMetadata | CanonicalMetadata | Mapping[str, Any]) -> Mapping[str, Any]:
    if isinstance(raw_metadata, ExpandedMetadata):
        return raw_metadata.values
    if isinstance(raw_metadata, CanonicalMetadata):
        return raw_metadata.values
    return raw_metadata


def normalise_metadata(
    raw_metadata: ExpandedMetadata | CanonicalMetadata | Mapping[str, Any] | None,
) -> CanonicalMetadata | None:
    """Normalise raw metadata into ``CanonicalMetadata``.

    This is the stable cross-ticket API for metadata canonicalisation.
    """
    if raw_metadata is None:
        return None

    source = _extract_values(raw_metadata)
    normalised_values: dict[str, Any] = {}
    keys = sorted(k for k in source.keys() if isinstance(k, str))
    for key in keys:
        normalised_value = normalise_metadata_value(source[key])
        if normalised_value is _DROP:
            continue
        normalised_values[key] = normalised_value

    return CanonicalMetadata(values=normalised_values)


def normalise_metadata_tracked(
    raw_metadata: ExpandedMetadata | CanonicalMetadata | Mapping[str, Any] | None,
    *,
    context_id: str,
    path_prefix: str = "metadata",
) -> tuple[CanonicalMetadata | None, list[CanonicalTraceEvent]]:
    """Decision-aware metadata normalisation (X.5.3.8).

    Returns ``(CanonicalMetadata | None, list[CanonicalTraceEvent])``.
    The ``CanonicalMetadata`` output is identical to ``normalise_metadata()``.
    The event list captures every transformation decision in depth-first,
    lexicographic-key order with deterministic epoch timestamps.
    """
    if raw_metadata is None:
        return None, []

    source = _extract_values(raw_metadata)
    decisions: list[_MetadataDecision] = []

    for k in source.keys():
        if not isinstance(k, str):
            decisions.append(_MetadataDecision(
                path=f"{path_prefix}.[non_string_key]", action="pruned",
                reason="non_string_key", old_value=type(k).__name__,
            ))

    normalised_values: dict[str, Any] = {}
    str_keys = sorted(k for k in source.keys() if isinstance(k, str))
    for key in str_keys:
        item = _normalise_value_tracked(source[key], f"{path_prefix}.{key}", decisions)
        if item is _DROP:
            continue
        normalised_values[key] = item

    result = CanonicalMetadata(values=normalised_values)
    events = [_decision_to_event(d, context_id) for d in decisions]
    return result, events


__all__ = [
    "normalise_metadata",
    "normalise_metadata_value",
    "normalise_metadata_tracked",
]
