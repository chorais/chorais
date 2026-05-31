"""Canonicalisation error model contracts for X.5.3.0."""

from __future__ import annotations

from dataclasses import dataclass, field
from types import MappingProxyType
from typing import Any, Literal, Mapping


CanonicalisationSeverity = Literal["error", "warning"]

# Prefix-ordered severity policy table.  More specific prefixes come first.
# Each downstream pass ticket (X.5.3.1-X.5.3.6) will extend with its own codes.
SEVERITY_POLICY: tuple[tuple[str, CanonicalisationSeverity], ...] = (
    ("SCENA_CANON_SCHEMA_MISSING_", "warning"),
    ("SCENA_CANON_ORDERING_", "error"),
    ("SCENA_CANON_SCHEMA_", "error"),
    ("SCENA_CANON_METADATA_", "error"),
    ("SCENA_CANON_TRACE_", "error"),
    ("SCENA_CANON_HASH_", "error"),
    ("SCENA_CANON_SERIAL_", "error"),
    ("SCENA_CANON_", "error"),
)


def has_explicit_severity_policy(code: str) -> bool:
    """Return True if code is covered by the explicit severity policy table."""
    return any(code.startswith(prefix) for prefix, _ in SEVERITY_POLICY)


def resolve_severity(code: str) -> CanonicalisationSeverity:
    """Resolve severity for an error code using the policy table.

    Falls back to ``"error"`` for any code not mapped by the table and emits
    a ``SCENA_CANON_SEVERITY_POLICY_MISSING`` warning on the caller's behalf.
    """
    for prefix, severity in SEVERITY_POLICY:
        if code.startswith(prefix):
            return severity
    return "error"


def _freeze_mapping(value: Mapping[str, Any] | dict[str, Any]) -> Mapping[str, Any]:
    return MappingProxyType(dict(value))


@dataclass(frozen=True)
class CanonicalisationError:
    """Base canonicalisation engine diagnostic.

    All diagnostics emitted by canonicalisation passes must use this type or
    one of its typed sub-classes.  The error model deliberately mirrors
    ``ExpansionError`` in ``chorais/scena/expansion/errors.py`` so that
    downstream aggregation and governance surfaces are consistent.
    """

    code: str
    message: str
    severity: CanonicalisationSeverity = "error"
    ast_path: str | None = None
    semantic_path: str | None = None
    origin: str | None = None
    details: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not self.code:
            raise ValueError("CanonicalisationError.code must be non-empty")
        if not self.message:
            raise ValueError("CanonicalisationError.message must be non-empty")
        if self.severity not in ("error", "warning"):
            raise ValueError("CanonicalisationError.severity must be 'error' or 'warning'")
        if isinstance(self.details, dict):
            object.__setattr__(self, "details", _freeze_mapping(self.details))

    def to_dict(self) -> dict[str, Any]:
        """Convert to dictionary for serialisation and governance output."""
        return {
            "code": self.code,
            "message": self.message,
            "severity": self.severity,
            "ast_path": self.ast_path,
            "semantic_path": self.semantic_path,
            "origin": self.origin,
            "details": dict(self.details),
        }


@dataclass(frozen=True)
class CanonicalisationOrderingError(CanonicalisationError):
    """Ordering-stability diagnostic.

    Emitted when a pass detects non-deterministic ordering that cannot be
    resolved by the canonical sort key policy.
    """


@dataclass(frozen=True)
class CanonicalisationSchemaError(CanonicalisationError):
    """Schema-conformance diagnostic.

    Emitted when a canonical field value fails schema validation,
    a required canonical field is absent, or a non-canonical field is
    encountered that requires explicit pruning.
    """


__all__ = [
    "CanonicalisationSeverity",
    "SEVERITY_POLICY",
    "has_explicit_severity_policy",
    "resolve_severity",
    "CanonicalisationError",
    "CanonicalisationOrderingError",
    "CanonicalisationSchemaError",
]
