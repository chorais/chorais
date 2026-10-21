"""Canonicalisation engine and pass protocol for X.5.3.0."""

from __future__ import annotations

from dataclasses import dataclass, field

from chorais.scena.canonical import (
    CanonicalMetadata,
    CanonicalOrigin,
    CanonicalScena,
    CanonicalStage,
    CanonicalTransition,
    CanonicalVersion,
    derive_entry_stage,
)
from chorais.scena.canonicalisation.context import CanonicalisationContext
from chorais.scena.canonicalisation.drift_guard import assert_post_pass_invariants
from chorais.scena.canonicalisation.passes.error_normalisation import ErrorNormalisationPass
from chorais.scena.canonicalisation.passes.hashing import HashingPass
from chorais.scena.canonicalisation.passes.metadata_normalisation import MetadataNormalisationPass
from chorais.scena.canonicalisation.passes.serialisation import SerialisationPass
from chorais.scena.canonicalisation.ordering import sort_stages, sort_transitions
from chorais.scena.canonicalisation.passes.stage_normalisation import StageNormalisationPass
from chorais.scena.canonicalisation.passes.trace_normalisation import TraceNormalisationPass
from chorais.scena.canonicalisation.passes.transition_normalisation import TransitionNormalisationPass
from chorais.scena.expansion.model import ExpandedScena


class CanonicalisationPass:
    """Protocol for all canonicalisation passes.

    Each pass receives the mutable ``CanonicalisationContext`` and applies a
    single, isolated normalisation concern.  Passes must not modify
    ``ctx.expanded`` (the input is read-only).
    """

    name: str

    def run(self, ctx: CanonicalisationContext) -> None:
        """Apply this pass to the mutable context in-place."""
        raise NotImplementedError


@dataclass
class NoOpCanonicalisationPass:
    """Placeholder pass that performs no transformation.

    All downstream X.5.3.1–X.5.3.6 pass slots are registered as
    ``NoOpCanonicalisationPass`` until the implementing ticket replaces them
    with concrete implementations.  This locks the deterministic pass ordering
    before semantic logic is added, mirroring the X.5.2.0 architecture pattern.
    """

    name: str

    def run(self, ctx: CanonicalisationContext) -> None:
        _ = ctx


@dataclass
class CanonicalisationEngine:
    """Orchestrates the ordered sequence of canonicalisation passes.

    Analogous to ``ExpansionEngine`` in ``chorais/scena/expansion/engine.py``.
    """

    passes: list[CanonicalisationPass] = field(default_factory=list)

    def run(self, expanded: ExpandedScena) -> CanonicalScena:
        """Run all passes over a fresh context and return the canonical scena."""
        # GOVERNANCE-CONTROLLED: pass order and invariant checks are compatibility surface.
        ctx = CanonicalisationContext(expanded=expanded)

        for pass_ in self.passes:
            pass_.run(ctx)
            assert_post_pass_invariants(ctx, pass_.name)

        return _build_canonical_scena(ctx)


def default_engine() -> CanonicalisationEngine:
    """Return the canonical default pass chain for X.5.3.

    Pass ordering is locked here; downstream ticket implementations replace
    any remaining ``NoOpCanonicalisationPass`` placeholders with concrete
    implementations.

    Pass chain (mirrors the ticket structure):
      1. stage_normalisation       — X.5.3.1
      2. transition_normalisation  — X.5.3.1
      3. metadata_normalisation    — X.5.3.2
      4. trace_normalisation       — X.5.3.3
      5. error_normalisation       — X.5.3.4
      6. serialisation             — X.5.3.5
      7. hashing                   — X.5.3.6
    """
    passes: list[CanonicalisationPass] = [
        StageNormalisationPass(),
        TransitionNormalisationPass(),
        MetadataNormalisationPass(),
        TraceNormalisationPass(),
        ErrorNormalisationPass(),
        SerialisationPass(),
        HashingPass(),
    ]
    return CanonicalisationEngine(passes=passes)


def _build_canonical_scena(ctx: CanonicalisationContext) -> CanonicalScena:
    """Collapse the mutable context into an immutable ``CanonicalScena``.

    Ordering is delegated to the shared canonical ordering policy (X.5.3.9).
    """
    sorted_stages = sort_stages(ctx.canon_stage_index.values())
    sorted_transitions = sort_transitions(ctx.canon_transition_index.values())
    return CanonicalScena(
        name=ctx.expanded.name,
        version=ctx.canon_version,
        stages=sorted_stages,
        transitions=sorted_transitions,
        metadata=ctx.canon_metadata,
        trace=tuple(ctx.canon_trace),
        hash=ctx.canon_hash,
        errors=tuple(ctx.canon_errors),
        # Declared entry stage (WU-2 §2.2 / S10) — derived once, here.
        entry_stage=derive_entry_stage(sorted_stages, sorted_transitions, ctx.canon_metadata),
    )


__all__ = [
    "CanonicalisationPass",
    "NoOpCanonicalisationPass",
    "CanonicalisationEngine",
    "default_engine",
]
