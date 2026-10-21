"""Expansion engine and pass protocol for X.5.2.0."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Protocol

from chorais.execution.runtime_registry import RuntimeRegistry
from chorais.scena.expansion.context import ExpansionContext
from chorais.scena.expansion.model import (
    ExpandedMetadata,
    ExpandedScena,
    ExpansionOrigin,
)
from chorais.scena.expansion.passes import (
    ExpansionApplicationPass,
    ExpansionCycleDetectionPass,
    ExpansionDeterminismPass,
    ExpansionErrorAggregationPass,
    InheritanceResolutionPass,
    MetadataResolutionPass,
    OverlayApplicationPass,
    TraceFinalisationPass,
)
from chorais.scena.expansion.trace import ExpansionTrace
from chorais.scena.validated import ValidatedScena


class ExpansionPass(Protocol):
    name: str

    def run(self, ctx: ExpansionContext) -> None:
        """Apply a single expansion pass to the mutable context."""


@dataclass
class NoOpExpansionPass:
    name: str

    def run(self, ctx: ExpansionContext) -> None:
        _ = ctx


@dataclass
class ExpansionEngine:
    passes: list[ExpansionPass] = field(default_factory=list)

    def run(
        self,
        validated: ValidatedScena,
        registry: RuntimeRegistry[Any, Any] | None,
    ) -> ExpandedScena:
        ctx = ExpansionContext(
            validated=validated,
            registry=registry,
            scena_metadata=None,
            trace=ExpansionTrace(events=()),
            errors=[],
            stage_index={},
            transition_index={},
            cycle_state={},
        )

        for pass_ in self.passes:
            pass_.run(ctx)

        return _build_expanded_scena(ctx)


def default_engine() -> ExpansionEngine:
    placeholders: list[ExpansionPass] = [
        OverlayApplicationPass(),
        ExpansionApplicationPass(),
        ExpansionCycleDetectionPass(),
        InheritanceResolutionPass(),
        MetadataResolutionPass(),
        ExpansionDeterminismPass(),
        TraceFinalisationPass(),
        ExpansionErrorAggregationPass(),
        NoOpExpansionPass(name="parameter_binding"),
        NoOpExpansionPass(name="graph_materialization"),
        NoOpExpansionPass(name="defaults_resolution"),
        NoOpExpansionPass(name="conflict_detection"),
    ]
    return ExpansionEngine(passes=placeholders)


def _build_expanded_scena(ctx: ExpansionContext) -> ExpandedScena:
    # Insertion order is authoritative: the determinism pass (X.5.2.6) rebuilds
    # both indexes in (source_order, name)-derived order (WU-2 §2.2 / S8), so
    # re-sorting by key here would destroy authored ordering intent again.
    ordered_stages = tuple(ctx.stage_index.values())
    ordered_transitions = tuple(ctx.transition_index.values())

    metadata = ctx.scena_metadata or ExpandedMetadata(
        values={},
        origin=ExpansionOrigin(ast_path="scena.metadata", semantic_path="scena.metadata"),
    )

    return ExpandedScena(
        name=ctx.validated.name,
        version=ctx.validated.version,
        stages=ordered_stages,
        transitions=ordered_transitions,
        metadata=metadata,
        trace=ctx.trace,
        errors=tuple(ctx.errors),
    )


__all__ = [
    "ExpansionPass",
    "ExpansionEngine",
    "NoOpExpansionPass",
    "default_engine",
]
