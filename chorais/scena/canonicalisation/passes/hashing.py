"""Hashing pass for X.5.3.6."""

from __future__ import annotations

from chorais.scena.canonical import (
    CanonicalError,
    CanonicalScena,
    derive_entry_stage,
)
from chorais.scena.canonicalisation.context import CanonicalisationContext
from chorais.scena.canonicalisation.hashing import compute_hash
from chorais.scena.canonicalisation.ordering import (
    sort_errors,
    sort_stages,
    sort_trace,
    sort_transitions,
)


def _snapshot(ctx: CanonicalisationContext) -> CanonicalScena:
    """Build a deterministic canonical snapshot from context state.

    Ordering is delegated to the shared canonical ordering policy (X.5.3.9).
    The declared entry stage (WU-2 §2.2 / S10) is derived identically to the
    final build so the canonical hash covers the complete canonical form.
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


class HashingPass:
    """Canonical hashing pass (X.5.3.6)."""

    name = "hashing"

    def run(self, ctx: CanonicalisationContext) -> None:
        """Compute and persist canonical SHA-256 hash in the context."""
        try:
            ctx.canon_hash = compute_hash(_snapshot(ctx))
        except Exception:
            # Emit governed canonical output error before re-raising pipeline error.
            ctx.canon_errors.append(
                CanonicalError(
                    severity="error",
                    code="HASHING_FAILED",
                    message="Canonical hashing failed",
                )
            )
            raise


__all__ = ["HashingPass"]
