"""Expansion model contracts for X.5.2.0."""

from __future__ import annotations

from dataclasses import dataclass, field
from types import MappingProxyType
from typing import Any, Mapping, TypeAlias

from chorais.scena.expansion.errors import ExpansionError
from chorais.scena.expansion.trace import ExpansionTrace
from chorais.scena.validated import VersionAST

StageType: TypeAlias = str


def _freeze_mapping(value: Mapping[str, Any] | dict[str, Any]) -> Mapping[str, Any]:
    return MappingProxyType(dict(value))


def _freeze_sequence(value: tuple[str, ...] | list[str]) -> tuple[str, ...]:
    if isinstance(value, tuple):
        return value
    return tuple(value)


@dataclass(frozen=True)
class ExpansionOrigin:
    ast_path: str | None = None
    semantic_path: str | None = None
    overlays: tuple[str, ...] | list[str] = ()
    expansions: tuple[str, ...] | list[str] = ()
    inherited_from: tuple[str, ...] | list[str] = ()

    def __post_init__(self) -> None:
        object.__setattr__(self, "overlays", _freeze_sequence(self.overlays))
        object.__setattr__(self, "expansions", _freeze_sequence(self.expansions))
        object.__setattr__(self, "inherited_from", _freeze_sequence(self.inherited_from))

    def to_dict(self) -> dict[str, Any]:
        return {
            "ast_path": self.ast_path,
            "semantic_path": self.semantic_path,
            "overlays": list(self.overlays),
            "expansions": list(self.expansions),
            "inherited_from": list(self.inherited_from),
        }


@dataclass(frozen=True)
class ExpandedMetadata:
    values: Mapping[str, Any] = field(default_factory=dict)
    origin: ExpansionOrigin = field(default_factory=ExpansionOrigin)

    def __post_init__(self) -> None:
        if isinstance(self.values, dict):
            object.__setattr__(self, "values", _freeze_mapping(self.values))

    def to_dict(self) -> dict[str, Any]:
        return {
            "values": dict(self.values),
            "origin": self.origin.to_dict(),
        }


@dataclass(frozen=True)
class ExpandedStage:
    name: str
    type: StageType
    config: Mapping[str, Any] = field(default_factory=dict)
    metadata: ExpandedMetadata = field(default_factory=ExpandedMetadata)
    origin: ExpansionOrigin = field(default_factory=ExpansionOrigin)
    index: int | None = None
    # Authored ordering intent (WU-2 §2.2 / S8): carried losslessly from the
    # validated layer; the semantics-bearing sort key is (source_order, name).
    source_order: int = 0

    def __post_init__(self) -> None:
        if not self.name:
            raise ValueError("ExpandedStage.name must be non-empty")
        if not self.type:
            raise ValueError("ExpandedStage.type must be non-empty")
        if not isinstance(self.source_order, int) or self.source_order < 0:
            raise ValueError("ExpandedStage.source_order must be a non-negative integer")
        if isinstance(self.config, dict):
            object.__setattr__(self, "config", _freeze_mapping(self.config))

    def to_dict(self) -> dict[str, Any]:
        return {
            "name": self.name,
            "type": self.type,
            "config": dict(self.config),
            "metadata": self.metadata.to_dict(),
            "origin": self.origin.to_dict(),
            "index": self.index,
            "source_order": self.source_order,
        }


@dataclass(frozen=True)
class ExpandedTransition:
    from_: str
    to: str
    condition: str | None = None
    kind: str = "default"  # authored transition kind (TransitionIR.kind): "goto"|"when"|"on_error"|"default"
    metadata: ExpandedMetadata = field(default_factory=ExpandedMetadata)
    origin: ExpansionOrigin = field(default_factory=ExpansionOrigin)
    index: int | None = None
    # Authored ordering intent (WU-2 §2.2 / S8): carried losslessly from the
    # validated layer; the semantics-bearing sort key is (source_order, from_, to).
    source_order: int = 0

    def __post_init__(self) -> None:
        if not self.from_:
            raise ValueError("ExpandedTransition.from_ must be non-empty")
        if not self.to:
            raise ValueError("ExpandedTransition.to must be non-empty")
        if not isinstance(self.source_order, int) or self.source_order < 0:
            raise ValueError("ExpandedTransition.source_order must be a non-negative integer")

    def to_dict(self) -> dict[str, Any]:
        return {
            "from_": self.from_,
            "to": self.to,
            "condition": self.condition,
            "kind": self.kind,
            "metadata": self.metadata.to_dict(),
            "origin": self.origin.to_dict(),
            "index": self.index,
            "source_order": self.source_order,
        }


@dataclass(frozen=True)
class ExpandedScena:
    name: str
    version: VersionAST | None = None
    stages: tuple[ExpandedStage, ...] | list[ExpandedStage] = ()
    transitions: tuple[ExpandedTransition, ...] | list[ExpandedTransition] = ()
    metadata: ExpandedMetadata = field(default_factory=ExpandedMetadata)
    trace: ExpansionTrace = field(default_factory=ExpansionTrace)
    errors: tuple[ExpansionError, ...] | list[ExpansionError] = ()

    def __post_init__(self) -> None:
        if not self.name:
            raise ValueError("ExpandedScena.name must be non-empty")
        if isinstance(self.stages, list):
            object.__setattr__(self, "stages", tuple(self.stages))
        if isinstance(self.transitions, list):
            object.__setattr__(self, "transitions", tuple(self.transitions))
        if isinstance(self.errors, list):
            object.__setattr__(self, "errors", tuple(self.errors))

    @property
    def has_errors(self) -> bool:
        return any(err.severity == "error" for err in self.errors)

    def to_dict(self) -> dict[str, Any]:
        return {
            "name": self.name,
            "version": self.version.raw if self.version else None,
            "stages": [stage.to_dict() for stage in self.stages],
            "transitions": [transition.to_dict() for transition in self.transitions],
            "metadata": self.metadata.to_dict(),
            "trace": self.trace.to_dict(),
            "errors": [err.to_dict() for err in self.errors],
        }


__all__ = [
    "StageType",
    "ExpansionOrigin",
    "ExpandedMetadata",
    "ExpandedStage",
    "ExpandedTransition",
    "ExpandedScena",
]
