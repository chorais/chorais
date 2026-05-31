"""Expansion trace model contracts for X.5.2.0."""

from __future__ import annotations

from dataclasses import dataclass, field
from types import MappingProxyType
from typing import Any, Mapping


def _freeze_mapping(value: Mapping[str, Any] | dict[str, Any]) -> Mapping[str, Any]:
    return MappingProxyType(dict(value))


@dataclass(frozen=True)
class TraceEvent:
    kind: str
    target_path: str
    group: str = ""
    ast_path: str | None = None
    origin: str | None = None
    semantic_context: Mapping[str, Any] | None = None
    details: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not self.kind:
            raise ValueError("TraceEvent.kind must be non-empty")
        if not self.target_path:
            raise ValueError("TraceEvent.target_path must be non-empty")
        if isinstance(self.semantic_context, dict):
            object.__setattr__(self, "semantic_context", _freeze_mapping(self.semantic_context))
        if isinstance(self.details, dict):
            object.__setattr__(self, "details", _freeze_mapping(self.details))

    def to_dict(self) -> dict[str, Any]:
        return {
            "kind": self.kind,
            "target_path": self.target_path,
            "group": self.group,
            "ast_path": self.ast_path,
            "origin": self.origin,
            "semantic_context": dict(self.semantic_context) if self.semantic_context is not None else None,
            "details": dict(self.details),
        }


@dataclass(frozen=True)
class OverlayApplicationTrace(TraceEvent):
    overlay_name: str = ""
    target_stage: str = ""

    def to_dict(self) -> dict[str, Any]:
        payload = super().to_dict()
        payload["overlay_name"] = self.overlay_name
        payload["target_stage"] = self.target_stage
        return payload


@dataclass(frozen=True)
class ExpansionApplicationTrace(TraceEvent):
    expansion_name: str = ""
    target_stage: str = ""

    def to_dict(self) -> dict[str, Any]:
        payload = super().to_dict()
        payload["expansion_name"] = self.expansion_name
        payload["target_stage"] = self.target_stage
        return payload


@dataclass(frozen=True)
class InheritanceTrace(TraceEvent):
    from_path: str = ""
    to_path: str = ""

    def to_dict(self) -> dict[str, Any]:
        payload = super().to_dict()
        payload["from_path"] = self.from_path
        payload["to_path"] = self.to_path
        return payload


@dataclass(frozen=True)
class ExpansionTrace:
    events: tuple[TraceEvent, ...] | list[TraceEvent] = ()

    def __post_init__(self) -> None:
        if isinstance(self.events, list):
            object.__setattr__(self, "events", tuple(self.events))

    def append(self, event: TraceEvent) -> "ExpansionTrace":
        return ExpansionTrace(events=tuple(self.events) + (event,))

    def to_dict(self) -> dict[str, Any]:
        return {"events": [event.to_dict() for event in self.events]}


__all__ = [
    "TraceEvent",
    "OverlayApplicationTrace",
    "ExpansionApplicationTrace",
    "InheritanceTrace",
    "ExpansionTrace",
]
