"""Canonical Internal Representation (CIR) — Semantic Normal Form (X.5.0.4)."""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field
from types import MappingProxyType
from typing import Any, Literal, Mapping, Sequence

from chorais.scena.errors import ScenaCanonicalisationError
from chorais.scena.expansion.model import ExpandedScena

# Import Chord IR types for ValueIR handling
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
        HeredocIR,
        ValueIR,
    )
    CHORD_IR_AVAILABLE = True
except ImportError:
    CHORD_IR_AVAILABLE = False


def _freeze_mapping(value: Mapping[str, Any] | dict[str, Any]) -> Mapping[str, Any]:
    """Convert dict to immutable MappingProxyType."""
    return MappingProxyType(dict(value))


def _convert_value_ir(value: Any) -> Any:
    """Convert Chord IR ValueIR types to JSON-serializable dicts/primitives."""
    if not CHORD_IR_AVAILABLE:
        return value
    
    if isinstance(value, StringIR):
        return value.value
    if isinstance(value, NumberIR):
        return value.value
    if isinstance(value, BooleanIR):
        return value.value
    if isinstance(value, NullIR):
        return None
    if isinstance(value, ReferenceIR):
        return {
            "__ir_type": "ReferenceIR",
            "path": value.path,
        }
    if isinstance(value, ListIR):
        return {
            "__ir_type": "ListIR",
            "items": [_convert_value_ir(item) for item in value.items],
        }
    if isinstance(value, MapIR):
        return {
            "__ir_type": "MapIR",
            "entries": {k: _convert_value_ir(value.entries[k]) for k in sorted(value.entries.keys())},
        }
    if isinstance(value, InterpolationIR):
        return {
            "__ir_type": "InterpolationIR",
            "reference_path": value.reference.path,
            "format": value.format,
            "filters": [
                {"name": f.name, "args": [_convert_value_ir(arg) for arg in f.args]}
                for f in value.filters
            ] if value.filters else [],
        }
    if isinstance(value, InterpolatedStringIR):
        converted_parts = []
        for part in value.parts:
            if isinstance(part, str):
                converted_parts.append({"__ir_part_type": "string", "value": part})
            elif isinstance(part, InterpolationIR):
                converted_parts.append({
                    "__ir_part_type": "interpolation",
                    "reference_path": part.reference.path,
                    "format": part.format,
                    "filters": [
                        {"name": f.name, "args": [_convert_value_ir(arg) for arg in f.args]}
                        for f in part.filters
                    ] if part.filters else [],
                })
        return {
            "__ir_type": "InterpolatedStringIR",
            "parts": converted_parts,
        }
    if isinstance(value, HeredocIR):
        return {
            "__ir_type": "HeredocIR",
            "tag": value.tag,
            "raw": value.raw,
            "terminator": value.terminator,
            "content": value.content,
        }
    
    return value


def _normalize_value(value: Any) -> Any:
    """Recursively normalize value for stable representation."""
    # Handle Chord IR types
    if CHORD_IR_AVAILABLE and isinstance(value, ValueIR):
        return _convert_value_ir(value)
    
    if isinstance(value, dict):
        return {k: _normalize_value(value[k]) for k in sorted(value.keys())}
    if isinstance(value, (list, tuple)):
        return tuple(_normalize_value(item) for item in value)
    return value


@dataclass(frozen=True)
class CanonicalVersion:
    """Represents canonical version metadata."""
    
    major: int
    minor: int
    patch: int

    def __post_init__(self) -> None:
        if not isinstance(self.major, int) or self.major < 0:
            raise ValueError("CanonicalVersion.major must be non-negative int")
        if not isinstance(self.minor, int) or self.minor < 0:
            raise ValueError("CanonicalVersion.minor must be non-negative int")
        if not isinstance(self.patch, int) or self.patch < 0:
            raise ValueError("CanonicalVersion.patch must be non-negative int")

    def to_dict(self) -> dict[str, Any]:
        """Convert to dictionary for serialization."""
        return {
            "major": self.major,
            "minor": self.minor,
            "patch": self.patch,
        }

    def to_string(self) -> str:
        """Convert to semantic version string."""
        return f"{self.major}.{self.minor}.{self.patch}"


@dataclass(frozen=True)
class CanonicalOrigin:
    """Represents where a canonical element came from (provenance tracking)."""
    
    source_type: Literal["ast", "overlay", "expansion", "inheritance"]
    source_name: str | None = None
    path: str | None = None

    def __post_init__(self) -> None:
        if not self.source_type:
            raise ValueError("CanonicalOrigin.source_type must be non-empty")

    def to_dict(self) -> dict[str, Any]:
        """Convert to dictionary for serialization."""
        return {
            "source_type": self.source_type,
            "source_name": self.source_name,
            "path": self.path,
        }


@dataclass(frozen=True)
class CanonicalMetadata:
    """Represents metadata after canonicalisation (normalized, sorted, stable)."""
    
    values: Mapping[str, Any] = field(default_factory=dict)
    schema: Mapping[str, Any] | None = None
    errors: tuple[ScenaCanonicalisationError, ...] = ()

    def __post_init__(self) -> None:
        if isinstance(self.values, dict):
            # Normalize and freeze values dict
            normalized = {k: _normalize_value(self.values[k]) for k in sorted(self.values.keys())}
            object.__setattr__(self, "values", _freeze_mapping(normalized))
        if isinstance(self.schema, dict):
            # Normalize and freeze schema dict
            normalized_schema = {k: _normalize_value(self.schema[k]) for k in sorted(self.schema.keys())}
            object.__setattr__(self, "schema", _freeze_mapping(normalized_schema))
        if isinstance(self.errors, list):
            object.__setattr__(self, "errors", tuple(self.errors))

    def to_dict(self) -> dict[str, Any]:
        """Convert to dictionary for serialization."""
        return {
            "values": dict(self.values),
            "schema": dict(self.schema) if self.schema else None,
            "errors": [err.to_dict() for err in self.errors] if self.errors else [],
        }

    @property
    def has_errors(self) -> bool:
        """Check if metadata has canonicalisation errors."""
        return len(self.errors) > 0


@dataclass(frozen=True)
class CanonicalIO:
    """Canonical typed I/O connector for a stage (X.5.3.0.A).

    Represents one input or output port of a ``CanonicalStage``.
    Each port has a stable name, a schema type, and optional metadata.
    """

    name: str
    type: str
    metadata: CanonicalMetadata | None = None

    def __post_init__(self) -> None:
        if not self.name:
            raise ValueError("CanonicalIO.name must be non-empty")
        if not self.type:
            raise ValueError("CanonicalIO.type must be non-empty")

    def to_dict(self) -> dict[str, Any]:
        """Convert to dictionary for serialisation."""
        return {
            "name": self.name,
            "type": self.type,
            "metadata": self.metadata.to_dict() if self.metadata else None,
        }


@dataclass(frozen=True)
class CanonicalTraceEvent:
    """A single canonical trace event (X.5.3.0.A).

    Canonical trace events are a governed reduction of the expansion trace,
    conforming to the Trace Minimum Contract (docs/specs/trace-minimum-contract.md).
    Populated by X.5.3.3 (TraceNormalisationPass).
    """

    stage_id: str
    event: str
    timestamp: str  # canonical ISO-8601 string
    details: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not self.stage_id:
            raise ValueError("CanonicalTraceEvent.stage_id must be non-empty")
        if not self.event:
            raise ValueError("CanonicalTraceEvent.event must be non-empty")
        if not self.timestamp:
            raise ValueError("CanonicalTraceEvent.timestamp must be non-empty")
        if isinstance(self.details, dict):
            normalized = {k: _normalize_value(self.details[k]) for k in sorted(self.details.keys())}
            object.__setattr__(self, "details", _freeze_mapping(normalized))

    def to_dict(self) -> dict[str, Any]:
        """Convert to dictionary for serialisation."""
        return {
            "stage_id": self.stage_id,
            "event": self.event,
            "timestamp": self.timestamp,
            "details": dict(self.details),
        }


@dataclass(frozen=True)
class CanonicalError:
    """A canonical error record within a ``CanonicalScena`` (X.5.3.0.A).

    Distinct from ``ScenaCanonicalisationError`` (which is the pipeline-level
    error type propagated through the semantic pipeline).  ``CanonicalError``
    is the *schema-level* error representation embedded in the canonical scena
    output for downstream consumers.  Populated by X.5.3.4 (ErrorNormalisationPass).
    """

    severity: str  # "error" | "warning" | "info" | "fatal"
    code: str
    message: str
    details: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if self.severity not in ("error", "warning", "info", "fatal"):
            raise ValueError("CanonicalError.severity must be 'error', 'warning', 'info', or 'fatal'")
        if not self.code:
            raise ValueError("CanonicalError.code must be non-empty")
        if not self.message:
            raise ValueError("CanonicalError.message must be non-empty")
        if isinstance(self.details, dict):
            normalized = {k: _normalize_value(self.details[k]) for k in sorted(self.details.keys())}
            object.__setattr__(self, "details", _freeze_mapping(normalized))

    def to_dict(self) -> dict[str, Any]:
        """Convert to dictionary for serialisation."""
        return {
            "severity": self.severity,
            "code": self.code,
            "message": self.message,
            "details": dict(self.details),
        }


# ---------------------------------------------------------------------------
# WS-7 W7-M2 dual CanonicalError conversion (AD-3).
# Additive conversion contract between the runtime CanonicalError TypedDict
# representation and the frozen Scena ``CanonicalError`` dataclass at the
# accepted Chord/Scena execution boundary. Conversion preserves identity,
# severity (via the AD-2 V4<->V5 map), origin and metadata; unavailable
# optional fields are omitted, never fabricated; unsupported representations
# fail explicitly and are never silently replaced by a generic error or
# ``SCENA_UNKNOWN_ERROR``.
# ---------------------------------------------------------------------------

WS7_CANONICAL_ERROR_CONVERSION_SCHEMA_VERSION = "ws7-canonical-error-conversion:1.0"

_WS7_EXECUTION_SCOPE_SIDECAR_KEY = "ws7_execution_scope"

# Explicit-absence marker for the optional ``origin`` field across the
# conversion boundary (commission §7.1 mandatory absence semantics).
_WS7_ORIGIN_PRESENCE_SIDECAR_KEY = "ws7_origin_present"


def _runtime_severity_to_scena(severity: Any) -> str:
    from chorais.scena.errors import severity_v5_to_v4

    if not isinstance(severity, str):
        raise ValueError(
            f"runtime CanonicalError.severity must be a string, got {type(severity).__name__}"
        )
    return severity_v5_to_v4(severity)


def runtime_canonical_error_to_scena(record: Mapping[str, Any]) -> CanonicalError:
    """Convert a runtime ``CanonicalError`` TypedDict into a Scena ``CanonicalError``.

    Preservation contract (AD-3): canonical code, original subsystem code,
    severity, origin, execution scope, error category, metadata, causal
    reference, governance classification and evidence reference survive where
    available as data; absent optionals stay absent. Unsupported severity or a
    missing code/message raises ``ValueError`` — there is no string-only lossy
    conversion and no silent fallback to ``SCENA_UNKNOWN_ERROR``.
    """
    if not isinstance(record, Mapping):
        raise ValueError(
            "runtime CanonicalError conversion requires a mapping record, "
            f"got {type(record).__name__}"
        )
    code = record.get("code")
    if not isinstance(code, str) or not code.strip():
        raise ValueError("runtime CanonicalError conversion requires a non-empty 'code'")
    message = record.get("message")
    if not isinstance(message, str) or not message.strip():
        raise ValueError("runtime CanonicalError conversion requires a non-empty 'message'")
    severity = _runtime_severity_to_scena(record.get("severity"))

    metadata = record.get("metadata")
    details: dict[str, Any] = dict(metadata) if isinstance(metadata, Mapping) else {}
    origin = record.get("origin")
    if origin is not None:
        # Metadata may legitimately carry its own ``origin``; the converting
        # record's origin is preserved without overwriting it.
        details.setdefault("origin", origin)
    else:
        # Explicit absence classification (commission §7.1): an unavailable
        # optional is marked absent rather than fabricated. The marker lets
        # the reverse conversion distinguish a legitimately origin-less
        # record from a representation that simply lost its origin.
        details[_WS7_ORIGIN_PRESENCE_SIDECAR_KEY] = False
    execution_scope = record.get("execution_scope")
    if execution_scope is not None:
        details[_WS7_EXECUTION_SCOPE_SIDECAR_KEY] = execution_scope
    return CanonicalError(
        severity=severity,
        code=code,
        message=message,
        details=details,
    )


def scena_canonical_error_to_runtime(
    error: CanonicalError,
    *,
    origin: str | None = None,
) -> dict[str, Any]:
    """Convert a Scena ``CanonicalError`` into the runtime ``CanonicalError`` shape.

    Severity converts via the AD-2 map. ``origin`` is taken from the explicit
    argument, else from ``details.origin``; neither may be fabricated. A
    Scena error carrying the forward conversion's explicit absence marker
    (``ws7_origin_present = False``) converts without an ``origin`` key —
    absence is preserved, not invented. Any other error with no usable
    origin fails explicitly rather than emitting an invented origin or a
    generic error.
    """
    from chorais.scena.errors import severity_v4_to_v5

    if not isinstance(error, CanonicalError):
        raise ValueError(
            "scena CanonicalError conversion requires a CanonicalError, "
            f"got {type(error).__name__}"
        )
    severity = severity_v4_to_v5(error.severity)
    details = dict(error.details)
    resolved_origin = origin if origin is not None else details.get("origin")
    if resolved_origin is None:
        if details.get(_WS7_ORIGIN_PRESENCE_SIDECAR_KEY) is not False:
            raise ValueError(
                "scena CanonicalError conversion requires an origin: pass 'origin' "
                "explicitly or carry 'origin' in details"
            )
        # Explicit-absence round trip: omit the key entirely.
        metadata = {
            key: value
            for key, value in details.items()
            if key != "origin" and key != _WS7_ORIGIN_PRESENCE_SIDECAR_KEY
        }
        return {
            "severity": severity,
            "code": error.code,
            "message": error.message,
            "metadata": metadata,
        }
    metadata = {
        key: value
        for key, value in details.items()
        if key != "origin" and key != _WS7_ORIGIN_PRESENCE_SIDECAR_KEY
    }
    return {
        "severity": severity,
        "code": error.code,
        "message": error.message,
        "origin": resolved_origin,
        "metadata": metadata,
    }


@dataclass(frozen=True)
class CanonicalStage:
    """Represents a stage after canonicalisation."""
    
    id: str  # canonical, unique, stable identifier
    name: str
    type: str
    config: Mapping[str, Any] = field(default_factory=dict)
    metadata: CanonicalMetadata | None = None
    index: int = 0  # canonical stage index
    origin: CanonicalOrigin = field(default_factory=lambda: CanonicalOrigin("ast"))
    inputs: tuple[CanonicalIO, ...] = ()   # canonical typed input ports (X.5.3.0.A)
    outputs: tuple[CanonicalIO, ...] = ()  # canonical typed output ports (X.5.3.0.A)

    def __post_init__(self) -> None:
        if not self.id:
            raise ValueError("CanonicalStage.id must be non-empty")
        if not self.name:
            raise ValueError("CanonicalStage.name must be non-empty")
        if not self.type:
            raise ValueError("CanonicalStage.type must be non-empty")
        if self.index < 0:
            raise ValueError("CanonicalStage.index must be non-negative")
        if isinstance(self.config, dict):
            # Normalize and freeze config
            normalized = {k: _normalize_value(self.config[k]) for k in sorted(self.config.keys())}
            object.__setattr__(self, "config", _freeze_mapping(normalized))
        if isinstance(self.inputs, list):
            object.__setattr__(self, "inputs", tuple(self.inputs))
        if isinstance(self.outputs, list):
            object.__setattr__(self, "outputs", tuple(self.outputs))

    def to_dict(self) -> dict[str, Any]:
        """Convert to dictionary for serialization."""
        return {
            "id": self.id,
            "name": self.name,
            "type": self.type,
            "config": dict(self.config),
            "metadata": self.metadata.to_dict() if self.metadata else None,
            "index": self.index,
            "origin": self.origin.to_dict(),
            "inputs": [io.to_dict() for io in self.inputs],
            "outputs": [io.to_dict() for io in self.outputs],
        }


@dataclass(frozen=True)
class CanonicalTransition:
    """Represents a transition after canonicalisation."""
    
    from_: str
    to: str
    type: str = "default"  # canonical transition type (X.5.3.0.A + Batch M R-C): "default"|"goto"|"conditional"|"error"|"always"
    condition: str | None = None  # guard expression (implementation detail; carried from ExpandedTransition)
    metadata: CanonicalMetadata | None = None
    index: int = 0  # canonical transition index
    origin: CanonicalOrigin = field(default_factory=lambda: CanonicalOrigin("ast"))

    def __post_init__(self) -> None:
        if not self.from_:
            raise ValueError("CanonicalTransition.from_ must be non-empty")
        if not self.to:
            raise ValueError("CanonicalTransition.to must be non-empty")
        if self.index < 0:
            raise ValueError("CanonicalTransition.index must be non-negative")

    def to_dict(self) -> dict[str, Any]:
        """Convert to dictionary for serialization."""
        return {
            "from": self.from_,
            "to": self.to,
            "type": self.type,
            "condition": self.condition,
            "metadata": self.metadata.to_dict() if self.metadata else None,
            "index": self.index,
            "origin": self.origin.to_dict(),
        }


@dataclass(frozen=True)
class CanonicalProjectionRecord:
    """Hashed projection record for an L1 field not representable in L2 form.

    ADR-0078 C1 mechanism (ECOS-A WU-8 I-3): a field dropped at the canonical
    boundary is recorded as ``{field, reason, digest_of_l1_form}``.  The
    digest is sha256 over the canonical JSON (``sort_keys``, compact
    separators) of the L1 form, giving provenance / replay evidence without
    altering the canonical semantic form.
    """

    field: str
    reason: str
    digest_of_l1_form: str

    def to_dict(self) -> dict[str, Any]:
        """Evidence export form — never wired into the canonical serialisation."""
        return {
            "field": self.field,
            "reason": self.reason,
            "digest_of_l1_form": self.digest_of_l1_form,
        }


@dataclass(frozen=True)
class CanonicalProvenance:
    """Merge provenance + projection evidence carried at the canonical boundary.

    WU-8 I-2 (ADR-0078 C3): preserves H.3.3 merge evidence (``origins``,
    ``merge_report``, ``conflicts``, ``inheritance_traces``) that would
    otherwise die at the ScenaAST hop, together with C1 hashed projection
    records (WU-8 I-3) for L1-only fields with no L2 representation.

    NOT part of the canonical semantic form: excluded from
    ``CanonicalScena.to_dict()`` / ``serialise()`` and therefore from the
    canonical structure hash.  Populated at the L1→L2 bridge
    (``chord.bootstrap.chord_to_scena``).  Contents are frozen: mappings
    become ``MappingProxyType``, sequences become tuples.
    """

    origins: Mapping[str, str] = field(default_factory=dict)
    merge_report: Mapping[str, Any] = field(default_factory=dict)
    conflicts: tuple[Mapping[str, Any], ...] = ()
    inheritance_traces: tuple[Mapping[str, Any], ...] = ()
    projection_records: tuple[CanonicalProjectionRecord, ...] = ()

    def __post_init__(self) -> None:
        object.__setattr__(self, "origins", _freeze_mapping(self.origins))
        report = dict(self.merge_report)
        if isinstance(report.get("parent_chain"), list):
            report["parent_chain"] = tuple(report["parent_chain"])
        if isinstance(report.get("fragment_order"), list):
            report["fragment_order"] = tuple(report["fragment_order"])
        if isinstance(report.get("override_map"), dict):
            report["override_map"] = _freeze_mapping(report["override_map"])
        object.__setattr__(self, "merge_report", _freeze_mapping(report))
        if isinstance(self.conflicts, list):
            object.__setattr__(
                self,
                "conflicts",
                tuple(_freeze_mapping(dict(c)) for c in self.conflicts),
            )
        if isinstance(self.inheritance_traces, list):
            object.__setattr__(
                self,
                "inheritance_traces",
                tuple(_freeze_mapping(dict(t)) for t in self.inheritance_traces),
            )
        if isinstance(self.projection_records, list):
            object.__setattr__(self, "projection_records", tuple(self.projection_records))

    def to_dict(self) -> dict[str, Any]:
        """Evidence export form — never wired into the canonical serialisation."""
        return {
            "origins": dict(self.origins),
            "merge_report": {
                "parent_chain": list(self.merge_report.get("parent_chain", ())),
                "fragment_order": list(self.merge_report.get("fragment_order", ())),
                "override_map": dict(self.merge_report.get("override_map", {})),
            },
            "conflicts": [dict(c) for c in self.conflicts],
            "inheritance_traces": [dict(t) for t in self.inheritance_traces],
            "projection_records": [r.to_dict() for r in self.projection_records],
        }


@dataclass(frozen=True)
class CanonicalScena:
    """Canonical Internal Representation (CIR) — the semantic normal form of a scena."""
    
    name: str
    # Canonical schema version (X.5.3.0.A, governance-controlled). Bumped 2.0.0
    # in ECOS-A WU-5: canonical index derivation changed from name-order to
    # authored (source_order, name) intent (WU-2 §2.2 / S8, X6) — a
    # compatibility-breaking ordering-semantics change per X.5.3.9.
    schema_version: str = "2.0.0"
    scena_id: str = ""           # stable scena identifier (populated by X.5.3.1)
    version: CanonicalVersion | None = None
    stages: tuple[CanonicalStage, ...] = ()
    transitions: tuple[CanonicalTransition, ...] = ()
    metadata: CanonicalMetadata | None = None
    trace: tuple[CanonicalTraceEvent, ...] = ()  # canonical trace (populated by X.5.3.3)
    hash: str = ""              # structure hash (populated by X.5.3.6)
    errors: tuple[CanonicalError, ...] = ()
    # Declared entry stage (WU-2 §2.2 / S10): canonical stage id, derived by
    # ``derive_entry_stage`` — the only conformant entry rule.
    entry_stage: str | None = None
    # Merge provenance + projection evidence (WU-8 I-2/I-3, ADR-0078 C1/C3).
    # NOT part of the canonical semantic form: excluded from ``to_dict()``,
    # ``serialise()`` and the canonical structure hash.  Populated at the
    # L1→L2 bridge; ``None`` for canonicals built without evidence carriage.
    provenance: CanonicalProvenance | None = None

    def __post_init__(self) -> None:
        if not self.name:
            raise ValueError("CanonicalScena.name must be non-empty")
        if isinstance(self.stages, list):
            object.__setattr__(self, "stages", tuple(self.stages))
        if isinstance(self.transitions, list):
            object.__setattr__(self, "transitions", tuple(self.transitions))
        if isinstance(self.trace, list):
            object.__setattr__(self, "trace", tuple(self.trace))
        if isinstance(self.errors, list):
            object.__setattr__(self, "errors", tuple(self.errors))

    def to_dict(self) -> dict[str, Any]:
        """Convert to dictionary for serialization."""
        return {
            "schema_version": self.schema_version,
            "scena_id": self.scena_id,
            "name": self.name,
            "version": self.version.to_dict() if self.version else None,
            "stages": [stage.to_dict() for stage in self.stages],
            "transitions": [trans.to_dict() for trans in self.transitions],
            "metadata": self.metadata.to_dict() if self.metadata else None,
            "trace": [event.to_dict() for event in self.trace],
            "hash": self.hash,
            "errors": [err.to_dict() for err in self.errors],
            "entry_stage": self.entry_stage,
        }

    def ordering_hash(self) -> str:
        """Compute stable hash of ordering (for replay determinism)."""
        ordering_data = {
            "stages": [stage.id for stage in self.stages],
            "transitions": [{"from": t.from_, "to": t.to} for t in self.transitions],
        }
        payload = json.dumps(ordering_data, sort_keys=True, separators=(",", ":"))
        return hashlib.sha256(payload.encode("utf-8")).hexdigest()

    def structure_hash(self) -> str:
        """Compute stable hash of structure (for governance and diffing)."""
        structure_data = self.to_dict()
        # Remove the hash field itself to avoid circular dependency
        structure_data.pop("hash", None)
        payload = json.dumps(structure_data, sort_keys=True, separators=(",", ":"))
        return hashlib.sha256(payload.encode("utf-8")).hexdigest()

    @property
    def has_errors(self) -> bool:
        """Check if scena has canonicalisation errors."""
        return len(self.errors) > 0

    @classmethod
    def from_expanded(cls, expanded: ExpandedScena) -> "CanonicalScena":
        """Create CanonicalScena from an ExpandedScena.

        S5/R2 (ECOS-A WU-5): the canonicalisation engine is the single L2
        construction path — this constructor delegates to it so every entry
        point produces identical canonical semantics (shared ordering keys,
        ADR-0094 §4.1 mapping, entry-stage derivation, hashing).
        """
        # Imported lazily: the canonicalisation package imports this module's
        # canonical types, so a module-level import here would be circular.
        from chorais.scena.canonicalisation.api import canonicalise

        return canonicalise(expanded)


__all__ = [
    "CanonicalScena",
    "CanonicalStage",
    "CanonicalTransition",
    "CanonicalMetadata",
    "CanonicalOrigin",
    "CanonicalVersion",
    "CanonicalIO",
    "CanonicalTraceEvent",
    "CanonicalError",
    "CanonicalProvenance",
    "CanonicalProjectionRecord",
    "ENTRY_STAGE_METADATA_KEY",
    "derive_entry_stage",
    "WS7_CANONICAL_ERROR_CONVERSION_SCHEMA_VERSION",
    "runtime_canonical_error_to_scena",
    "scena_canonical_error_to_runtime",
]


# ---------------------------------------------------------------------------
# Entry-stage derivation (WU-2 §2.2 / S10 — the only conformant entry rule)
# ---------------------------------------------------------------------------

ENTRY_STAGE_METADATA_KEY = "entry_stage_id"


def derive_entry_stage(
    stages: Sequence[CanonicalStage],
    transitions: Sequence[CanonicalTransition],
    metadata: CanonicalMetadata | None,
) -> str | None:
    """Derive the declared L2 entry stage (WU-2 §2.2, S10 expectation).

    Contract fallback chain — no other entry rule is conformant:

      1. explicit metadata hint (``entry_stage_id``) when it names a stage
         (canonical id or stage name both resolve); an unknown hint is a
         canonicalisation error;
      2. lexicographic-min root (stage with no incoming transition);
      3. lowest ``(index, id)`` among cycle members when no root exists.

    The returned value is always a canonical stage id (``stage_{name}``),
    matching the L3 ``ExecutablePlan.entry_stage_id`` surface. The runtime
    bridge already implements this same chain; consuming the declared L2
    value is WU-6 wiring (frozen bridge untouched in WU-5).
    """
    names_to_id = {s.name: s.id for s in stages}
    ids = {s.id for s in stages}

    hint: str | None = None
    if metadata is not None:
        raw = metadata.values.get(ENTRY_STAGE_METADATA_KEY)
        if raw is not None:
            hint = str(raw)
    if hint is not None:
        if hint in names_to_id:
            return names_to_id[hint]
        if hint in ids:
            return hint
        raise ScenaCanonicalisationError(
            code="SCENA_CANON_ENTRY_STAGE_UNKNOWN",
            message=(
                f"metadata {ENTRY_STAGE_METADATA_KEY} {hint!r} does not exist "
                "in scena stages"
            ),
            severity="error",
            semantic_path="scena.metadata",
            suggested_fix=(
                f"Set {ENTRY_STAGE_METADATA_KEY} to an existing stage name or "
                "canonical stage id, or remove the hint."
            ),
        )

    targets = {t.to for t in transitions}
    roots = sorted(name for name in names_to_id if name not in targets)
    if roots:
        return names_to_id[roots[0]]
    if stages:
        best = min(stages, key=lambda s: (s.index, s.id))
        return best.id
    return None
