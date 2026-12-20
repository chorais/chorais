"""Canonical JSON serialisation utilities for X.5.3.5."""

from __future__ import annotations

import json
import math
from decimal import Decimal
from typing import Any, Mapping

from chorais.scena.canonical import (
    CanonicalError,
    CanonicalIO,
    CanonicalMetadata,
    CanonicalOrigin,
    CanonicalScena,
    CanonicalStage,
    CanonicalTraceEvent,
    CanonicalTransition,
    CanonicalVersion,
)

# Import Chord IR types for InterpolatedStringIR handling
try:
    from chord.ir.types import (
        InterpolatedStringIR,
        InterpolationIR,
        StringIR,
        NumberIR,
        BooleanIR,
        NullIR,
        ListIR,
        MapIR,
        ReferenceIR,
    )
    CHORD_IR_AVAILABLE = True
except ImportError:
    CHORD_IR_AVAILABLE = False


# ---------------------------------------------------------------------------
# WS-7 W7-M2 (AD-4): second SCENA_UNKNOWN_ERROR collapse site — reconstruction
# of ``CanonicalError`` records from serialised payloads. When a payload error
# carries no code, the ``SCENA_UNKNOWN_ERROR`` default is retained (no new
# admitted codes) but the absence is explicitly classified in ``details`` via
# the shared WS-7 error-identity sidecar vocabulary, so a missing code is
# distinguishable from an identity-preserving unknown. Payload errors whose
# code is present — including those carrying a normalisation sidecar — are
# reconstructed unchanged, keeping round-trip output byte-compatible.
# ---------------------------------------------------------------------------

# Lazy import note: the sidecar key lives in ``error_normalisation`` (single
# authoritative definition). It must be imported inside the reconstruction
# helper, not at module level — serialisation is itself imported by
# ``canonicalisation.hashing``, so a module-level import would re-enter the
# partially-initialised ``passes`` package and create a circular import.

_WS7_IDENTITY_ABSENT_CODE = "unknown_no_code"


def _reconstruct_canonical_error(err: Mapping[str, Any]) -> CanonicalError:
    """Reconstruct one ``CanonicalError`` from a serialised payload mapping."""
    code = err.get("code")
    details = err.get("details", {})
    if isinstance(code, str) and code.strip():
        return CanonicalError(
            severity=err.get("severity", "error"),
            code=code,
            message=err.get("message", "Unknown error"),
            details=details,
        )
    from chorais.scena.canonicalisation.passes.error_normalisation import (
        WS7_IDENTITY_CLASSIFICATION_SIDECAR_KEY,
    )

    classified_details: dict[str, Any] = dict(details) if isinstance(details, Mapping) else {}
    classified_details[WS7_IDENTITY_CLASSIFICATION_SIDECAR_KEY] = _WS7_IDENTITY_ABSENT_CODE
    return CanonicalError(
        severity=err.get("severity", "error"),
        code="SCENA_UNKNOWN_ERROR",
        message=err.get("message", "Unknown error"),
        details=classified_details,
    )


def _format_float(value: float) -> str:
    """Format float deterministically without scientific notation."""
    if math.isnan(value) or math.isinf(value):
        raise ValueError("Canonical serialisation does not support NaN or Infinity")
    if float(value).is_integer():
        return str(int(value))

    text = format(Decimal(str(value)), "f")
    text = text.rstrip("0").rstrip(".")
    return "0" if text in ("", "-0") else text


def _render_json(value: Any, level: int = 0, indent: int = 2) -> str:
    """Render canonical JSON with sorted keys and deterministic formatting."""
    # GOVERNANCE-CONTROLLED: canonical JSON formatting/ordering policy.
    spacer = " " * (level * indent)
    child_spacer = " " * ((level + 1) * indent)

    if value is None:
        return "null"
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, int):
        return str(value)
    if isinstance(value, float):
        return _format_float(value)
    if isinstance(value, str):
        return json.dumps(value, ensure_ascii=False)

    # Handle Chord IR types (InterpolatedStringIR support)
    if CHORD_IR_AVAILABLE and isinstance(value, InterpolatedStringIR):
        # Render interpolated string with deterministic formatting
        rendered: list[str] = []
        for part in value.parts:
            if isinstance(part, str):
                rendered.append(part)
            elif isinstance(part, InterpolationIR):
                path = ".".join(part.reference.path)
                if part.filters:
                    filter_parts = []
                    for f in part.filters:
                        if f.args:
                            arg_strs = [_render_json(arg, level, indent) for arg in f.args]
                            filter_parts.append(f"{f.name}({', '.join(arg_strs)})")
                        else:
                            filter_parts.append(f.name)
                    rendered.append("${" + path + "|" + "|".join(filter_parts) + "}")
                elif part.format:
                    rendered.append("${" + path + ":" + part.format + "}")
                else:
                    rendered.append("${" + path + "}")
        return json.dumps("".join(rendered), ensure_ascii=False)

    # Handle converted ValueIR dicts (from _convert_value_ir)
    if isinstance(value, dict):
        ir_type = value.get("__ir_type")
        if ir_type == "InterpolatedStringIR":
            rendered: list[str] = []
            for part in value.get("parts", []):
                if part.get("__ir_part_type") == "string":
                    rendered.append(part.get("value", ""))
                elif part.get("__ir_part_type") == "interpolation":
                    path = ".".join(part.get("reference_path", []))
                    filters = part.get("filters", [])
                    if filters:
                        filter_parts = []
                        for f in filters:
                            if f.get("args"):
                                arg_strs = [_render_json(arg, level, indent) for arg in f.get("args", [])]
                                filter_parts.append(f"{f.get('name')}({', '.join(arg_strs)})")
                            else:
                                filter_parts.append(f.get("name"))
                        rendered.append("${" + path + "|" + "|".join(filter_parts) + "}")
                    elif part.get("format"):
                        rendered.append("${" + path + ":" + part.get("format") + "}")
                    else:
                        rendered.append("${" + path + "}")
            return json.dumps("".join(rendered), ensure_ascii=False)

    if isinstance(value, Mapping):
        # Skip __ir_* internal keys when rendering
        keys = sorted(str(k) for k in value.keys() if not str(k).startswith("__ir"))
        if not keys:
            return "{}"
        lines = []
        for key in keys:
            rendered_key = json.dumps(key, ensure_ascii=False)
            rendered_val = _render_json(value[key], level + 1, indent)
            lines.append(f"{child_spacer}{rendered_key}: {rendered_val}")
        return "{\n" + ",\n".join(lines) + f"\n{spacer}" + "}"

    if isinstance(value, (list, tuple)):
        if not value:
            return "[]"
        lines = [f"{child_spacer}{_render_json(item, level + 1, indent)}" for item in value]
        return "[\n" + ",\n".join(lines) + f"\n{spacer}" + "]"

    raise TypeError(f"Unsupported canonical JSON value type: {type(value).__name__}")


def serialise(canonical_scena: CanonicalScena) -> bytes:
    """Serialise ``CanonicalScena`` into deterministic canonical JSON bytes."""
    payload = canonical_scena.to_dict()
    text = _render_json(payload, level=0, indent=2)
    return text.encode("utf-8")


def _parse_metadata(payload: Mapping[str, Any] | None) -> CanonicalMetadata | None:
    if payload is None:
        return None
    return CanonicalMetadata(
        values=payload.get("values", {}),
        schema=payload.get("schema"),
        errors=(),
    )


def _parse_origin(payload: Mapping[str, Any] | None) -> CanonicalOrigin:
    if payload is None:
        return CanonicalOrigin(source_type="ast")
    return CanonicalOrigin(
        source_type=payload.get("source_type", "ast"),
        source_name=payload.get("source_name"),
        path=payload.get("path"),
    )


def _parse_version(payload: Mapping[str, Any] | None) -> CanonicalVersion | None:
    if payload is None:
        return None
    return CanonicalVersion(
        major=int(payload.get("major", 0)),
        minor=int(payload.get("minor", 0)),
        patch=int(payload.get("patch", 0)),
    )


def deserialise(data: bytes | str) -> CanonicalScena:
    """Deserialise canonical JSON bytes/string into ``CanonicalScena``."""
    text = data.decode("utf-8") if isinstance(data, bytes) else data
    payload = json.loads(text)

    stages = []
    for stage in payload.get("stages", []):
        inputs = tuple(
            CanonicalIO(
                name=io.get("name", ""),
                type=io.get("type", ""),
                metadata=_parse_metadata(io.get("metadata")),
            )
            for io in stage.get("inputs", [])
        )
        outputs = tuple(
            CanonicalIO(
                name=io.get("name", ""),
                type=io.get("type", ""),
                metadata=_parse_metadata(io.get("metadata")),
            )
            for io in stage.get("outputs", [])
        )
        stages.append(
            CanonicalStage(
                id=stage.get("id", ""),
                name=stage.get("name", ""),
                type=stage.get("type", ""),
                config=stage.get("config", {}),
                metadata=_parse_metadata(stage.get("metadata")),
                index=int(stage.get("index", 0)),
                origin=_parse_origin(stage.get("origin")),
                inputs=inputs,
                outputs=outputs,
            )
        )

    transitions = tuple(
        CanonicalTransition(
            from_=trans.get("from", ""),
            to=trans.get("to", ""),
            type=trans.get("type", "default"),
            condition=trans.get("condition"),
            metadata=_parse_metadata(trans.get("metadata")),
            index=int(trans.get("index", 0)),
            origin=_parse_origin(trans.get("origin")),
        )
        for trans in payload.get("transitions", [])
    )

    trace = tuple(
        CanonicalTraceEvent(
            stage_id=event.get("stage_id", ""),
            event=event.get("event", ""),
            timestamp=event.get("timestamp", ""),
            details=event.get("details", {}),
        )
        for event in payload.get("trace", [])
    )

    errors = tuple(
        _reconstruct_canonical_error(err)
        for err in payload.get("errors", [])
    )

    return CanonicalScena(
        name=payload.get("name", ""),
        schema_version=payload.get("schema_version", "2.0.0"),
        scena_id=payload.get("scena_id", ""),
        version=_parse_version(payload.get("version")),
        stages=tuple(stages),
        transitions=transitions,
        metadata=_parse_metadata(payload.get("metadata")),
        trace=trace,
        hash=payload.get("hash", ""),
        errors=errors,
        entry_stage=payload.get("entry_stage"),
    )


__all__ = ["serialise", "deserialise"]
