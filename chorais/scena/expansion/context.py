"""Mutable expansion context for X.5.2.0 engine execution."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from chorais.execution.runtime_registry import RuntimeRegistry
from chorais.scena.expansion.errors import ExpansionError
from chorais.scena.expansion.model import (
    ExpandedMetadata,
    ExpandedStage,
    ExpandedTransition,
    ExpansionOrigin,
)
from chorais.scena.expansion.trace import ExpansionTrace, TraceEvent
from chorais.scena.validated import ValidatedMetadata, ValidatedScena


def _validated_metadata_to_expanded(metadata: ValidatedMetadata | None) -> ExpandedMetadata:
    if metadata is None:
        return ExpandedMetadata()
    origin = ExpansionOrigin(
        ast_path="metadata",
        semantic_path="metadata",
    )
    return ExpandedMetadata(values=dict(metadata.values), origin=origin)


@dataclass
class ExpansionContext:
    validated: ValidatedScena
    registry: RuntimeRegistry[Any, Any] | None
    scena_metadata: ExpandedMetadata | None = None
    trace: ExpansionTrace = field(default_factory=ExpansionTrace)
    errors: list[ExpansionError] = field(default_factory=list)
    stage_index: dict[str, ExpandedStage] = field(default_factory=dict)
    transition_index: dict[tuple[str, str], ExpandedTransition] = field(default_factory=dict)
    cycle_state: dict[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if self.scena_metadata is None:
            self.scena_metadata = _validated_metadata_to_expanded(self.validated.metadata)
        if not self.stage_index:
            for stage in self.validated.stages:
                self.stage_index[stage.name] = ExpandedStage(
                    name=stage.name,
                    type=stage.type,
                    config=dict(stage.config),
                    metadata=_validated_metadata_to_expanded(stage.metadata),
                    origin=ExpansionOrigin(
                        ast_path=f"stages[{stage.index}]",
                        semantic_path=f"stages.{stage.name}",
                    ),
                    index=stage.index,
                    source_order=stage.source_order,
                )
        if not self.transition_index:
            for transition in self.validated.transitions:
                self.transition_index[(transition.from_, transition.to)] = ExpandedTransition(
                    from_=transition.from_,
                    to=transition.to,
                    condition=transition.condition,
                    kind=transition.kind,
                    metadata=_validated_metadata_to_expanded(transition.metadata),
                    origin=ExpansionOrigin(
                        ast_path=f"transitions[{transition.index}]",
                        semantic_path=f"transitions.{transition.from_}->{transition.to}",
                    ),
                    index=transition.index,
                    source_order=transition.source_order,
                )

    def add_error(self, error: ExpansionError) -> None:
        self.errors.append(error)

    def add_trace(self, event: TraceEvent) -> None:
        self.trace = self.trace.append(event)

    def get_stage(self, name: str) -> ExpandedStage | None:
        return self.stage_index.get(name)

    def set_stage(self, stage: ExpandedStage) -> None:
        self.stage_index[stage.name] = stage

    def get_transition(self, from_: str, to: str) -> ExpandedTransition | None:
        return self.transition_index.get((from_, to))

    def set_transition(self, transition: ExpandedTransition) -> None:
        self.transition_index[(transition.from_, transition.to)] = transition


__all__ = ["ExpansionContext"]
