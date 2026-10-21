"""Serialisation pass for X.5.3.5."""

from __future__ import annotations

from chorais.scena.canonical import CanonicalScena, derive_entry_stage
from chorais.scena.canonicalisation.context import CanonicalisationContext
from chorais.scena.canonicalisation.ordering import (
    sort_errors,
    sort_stages,
    sort_trace,
    sort_transitions,
)
from chorais.scena.canonicalisation.serialisation import serialise


def _snapshot(ctx: CanonicalisationContext) -> CanonicalScena:
    """Build a deterministic canonical snapshot from context state.

    Ordering is delegated to the shared canonical ordering policy (X.5.3.9).
    The declared entry stage (WU-2 §2.2 / S10) is derived identically to the
    final build and the hashing snapshot so the serialised bytes match the
    canonical form.
    """
    stages = sort_stages(ctx.canon_stage_index.values())
    transitions = sort_transitions(ctx.canon_transition_index.values())
    return CanonicalScena(
        name=ctx.expanded.name,
        version=ctx.canon_version,
        stages=stages,
        transitions=transitions,
        metadata=ctx.canon_metadata,
        trace=sort_trace(ctx.canon_trace),
        hash="",
        errors=sort_errors(ctx.canon_errors),
        entry_stage=derive_entry_stage(stages, transitions, ctx.canon_metadata),
    )


class SerialisationPass:
    """Canonical JSON serialisation pass (X.5.3.5)."""

    name = "serialisation"

    def run(self, ctx: CanonicalisationContext) -> None:
        """Serialise current canonical snapshot into deterministic UTF-8 bytes."""
        ctx.canon_serialised = serialise(_snapshot(ctx))


__all__ = ["SerialisationPass"]
