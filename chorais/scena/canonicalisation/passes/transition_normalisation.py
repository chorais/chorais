"""Transition normalisation pass for X.5.3.1.

Transforms every ``ExpandedTransition`` in the canonicalisation context into a
``CanonicalTransition`` according to the canonical schema defined in X.5.3.0.A.

Applies:
- field normalisation (whitespace stripping)
- canonical type assignment via the ratified lossless mapping table
  (Batch M / M.2.1 R-C): ``goto``→``goto``, ``when``→``conditional``,
  ``on_error``→``error``, untyped/default→``default`` (whose predicate
  fall-through to ``always`` is defined by ``_normalise_predicate``)
- origin flattening to ``CanonicalOrigin`` (§5.3)
- minimal metadata stub (refined by X.5.3.2 MetadataNormalisationPass)
- canonical ordering by ``(from_, to, type)`` lexicographically (§4.2)
- canonical index assignment (0-based, post-sort)
"""

from __future__ import annotations

from chorais.scena.canonical import CanonicalTransition
from chorais.scena.canonicalisation.context import CanonicalisationContext
from chorais.scena.canonicalisation.ordering import sort_transitions
from chorais.scena.canonicalisation.passes.stage_normalisation import (
    _flatten_origin,
    _stub_canonicalise_metadata,
)


# Ratified transition-kind → canonical-type mapping (Batch M / M.2.1 R-C).
# Authored TransitionIR.kind values must survive canonicalisation unchanged in
# meaning (M-S9: no silent semantic degradation). Untyped transitions retain
# the canonical "default" type; the predicate layer maps "default" to
# "always" (executable_plan._normalise_predicate).
TRANSITION_KIND_TO_CANONICAL_TYPE = {
    "goto": "goto",
    "when": "conditional",
    "on_error": "error",
    "default": "default",
}


class TransitionNormalisationPass:
    """Canonical transition normalisation (X.5.3.1).

    Transforms every ``ExpandedTransition`` from ``ctx.expanded`` into a
    canonically-typed, ordered ``CanonicalTransition`` and replaces the seeded
    placeholder entries in ``ctx.canon_transition_index``.

    Ordering: lexicographic by ``(from_, to, type)`` (§4.2).
    Indices: 0-based, assigned after sort.
    """

    name = "transition_normalisation"

    def run(self, ctx: CanonicalisationContext) -> None:
        """Apply transition normalisation in-place to *ctx*."""
        # --- Phase 1: build canonical transitions from expanded sources -------
        raw: list[CanonicalTransition] = []
        for expanded_trans in ctx.expanded.transitions:
            normalised_from = expanded_trans.from_.strip()
            normalised_to = expanded_trans.to.strip()
            edge_name = f"{normalised_from}->{normalised_to}"

            canon_origin = _flatten_origin(
                expanded_trans.origin,
                default_name=edge_name,
                default_path_prefix="transitions",
            )
            canon_metadata = _stub_canonicalise_metadata(expanded_trans.metadata)

            raw.append(
                CanonicalTransition(
                    from_=normalised_from,
                    to=normalised_to,
                    type=TRANSITION_KIND_TO_CANONICAL_TYPE.get(
                        expanded_trans.kind, "default"
                    ),
                    condition=expanded_trans.condition,
                    metadata=canon_metadata,
                    index=0,            # placeholder — assigned below after sort
                    origin=canon_origin,
                )
            )

        # --- Phase 2: canonical ordering by (from_, to, type) (§4.2 / R3) ---
        raw = list(sort_transitions(raw))

        # --- Phase 3: assign canonical indices and overwrite context ---------
        ctx.canon_transition_index.clear()
        for idx, trans in enumerate(raw):
            indexed = CanonicalTransition(
                from_=trans.from_,
                to=trans.to,
                type=trans.type,
                condition=trans.condition,
                metadata=trans.metadata,
                index=idx,
                origin=trans.origin,
            )
            ctx.canon_transition_index[(indexed.from_, indexed.to)] = indexed


__all__ = ["TransitionNormalisationPass", "TRANSITION_KIND_TO_CANONICAL_TYPE"]
