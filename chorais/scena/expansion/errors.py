"""Expansion error model contracts for X.5.2.0."""

from __future__ import annotations

from dataclasses import dataclass, field
from types import MappingProxyType
from typing import Any, Literal, Mapping


ExpansionSeverity = Literal["error", "warning"]

# Prefix-ordered policy table. More specific prefixes should come first.
SEVERITY_POLICY: tuple[tuple[str, ExpansionSeverity], ...] = (
    ("SCENA_EXPANSION_DEPRECATED_", "warning"),
    ("SCENA_SEVERITY_POLICY_", "warning"),
    ("SCENA_OVERLAY_", "error"),
    ("SCENA_EXPANSION_CYCLE_", "error"),
    ("SCENA_INHERITANCE_CYCLE", "error"),
    ("SCENA_EXPANSION_", "error"),
    ("SCENA_INHERITANCE_", "error"),
    ("SCENA_METADATA_", "error"),
    ("SCENA_DETERMINISM_", "error"),
)


def has_explicit_severity_policy(code: str) -> bool:
    return any(code.startswith(prefix) for prefix, _ in SEVERITY_POLICY)


def resolve_severity(code: str) -> ExpansionSeverity:
    for prefix, severity in SEVERITY_POLICY:
        if code.startswith(prefix):
            return severity
    return "error"


def _freeze_mapping(value: Mapping[str, Any] | dict[str, Any]) -> Mapping[str, Any]:
    return MappingProxyType(dict(value))


def _freeze_sequence(value: tuple[str, ...] | list[str]) -> tuple[str, ...]:
    if isinstance(value, tuple):
        return value
    return tuple(value)


@dataclass(frozen=True)
class ExpansionError:
    code: str
    message: str
    severity: ExpansionSeverity = "error"
    ast_path: str | None = None
    semantic_path: str | None = None
    origin: str | None = None
    details: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not self.code:
            raise ValueError("ExpansionError.code must be non-empty")
        if not self.message:
            raise ValueError("ExpansionError.message must be non-empty")
        if self.severity not in ("error", "warning"):
            raise ValueError("ExpansionError.severity must be 'error' or 'warning'")
        if isinstance(self.details, dict):
            object.__setattr__(self, "details", _freeze_mapping(self.details))

    def to_dict(self) -> dict[str, Any]:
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
class ExpansionCycleError(ExpansionError):
    cycle_paths: tuple[str, ...] | list[str] = ()

    def __post_init__(self) -> None:
        super().__post_init__()
        object.__setattr__(self, "cycle_paths", _freeze_sequence(self.cycle_paths))

    def to_dict(self) -> dict[str, Any]:
        payload = super().to_dict()
        payload["cycle_paths"] = list(self.cycle_paths)
        return payload


@dataclass(frozen=True)
class ExpansionReferenceError(ExpansionError):
    reference: str | None = None

    def to_dict(self) -> dict[str, Any]:
        payload = super().to_dict()
        payload["reference"] = self.reference
        return payload


@dataclass(frozen=True)
class ExpansionSchemaError(ExpansionError):
    field: str | None = None

    def to_dict(self) -> dict[str, Any]:
        payload = super().to_dict()
        payload["field"] = self.field
        return payload


@dataclass(frozen=True)
class ExpansionConflictError(ExpansionError):
    field: str = ""
    sources: tuple[str, ...] | list[str] = ()

    def __post_init__(self) -> None:
        super().__post_init__()
        object.__setattr__(self, "sources", _freeze_sequence(self.sources))

    def to_dict(self) -> dict[str, Any]:
        payload = super().to_dict()
        payload["field"] = self.field
        payload["sources"] = list(self.sources)
        return payload


@dataclass(frozen=True)
class ExpansionMetadataError(ExpansionError):
    metadata_type: str | None = None

    def to_dict(self) -> dict[str, Any]:
        payload = super().to_dict()
        payload["metadata_type"] = self.metadata_type
        return payload


__all__ = [
    "ExpansionError",
    "ExpansionCycleError",
    "ExpansionReferenceError",
    "ExpansionSchemaError",
    "ExpansionConflictError",
    "ExpansionMetadataError",
    "ExpansionSeverity",
    "SEVERITY_POLICY",
    "has_explicit_severity_policy",
    "resolve_severity",
]
