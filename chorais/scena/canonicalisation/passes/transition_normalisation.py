"""Transition normalisation pass for X.5.3.1.

Transforms every ``ExpandedTransition`` in the canonicalisation context into a
``CanonicalTransition`` according to the canonical schema defined in X.5.3.0.A.

Applies:
- field normalisation (whitespace stripping)
- canonical type assignment via the ratified single mapping table
  (ADR-0094 §4.1, applied once at L2): ``goto``→``always``,
  ``when``→``conditional`` (condition mandatory), ``on_error``→``error``,
  ``default``→``default`` (whose predicate fall-through to ``always`` is
  defined by ``executable_plan._normalise_predicate``), ``never``→``never``
  (reserved-but-unused: error-precedence unreachable, never scheduled)
- origin flattening to ``CanonicalOrigin`` (§5.3)
- minimal metadata stub (refined by X.5.3.2 MetadataNormalisationPass)
- canonical ordering by ``(source_order, from_, to)`` — authored intent
  first (WU-2 §2.2 / S8, §4.2)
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
from chorais.scena.errors import ScenaCanonicalisationError


# Ratified transition-kind → canonical-type mapping (ADR-0094 §4.1; applied
# exactly once at L2 canonicalisation). The canonical predicate vocabulary is
# {always, conditional, error}; kind-less/default transitions retain the
# canonical "default" type (M.2.1 layer ruling), whose predicate fall-through
# to "always" is defined by executable_plan._normalise_predicate. "never" is
# reserved-but-unused (WU-2 §4.1): retained losslessly, treated as
# error-precedence unreachable and never scheduled.
TRANSITION_KIND_TO_CANONICAL_TYPE = {
    "goto": "always",
    "when": "conditional",
    "on_error": "error",
    "default": "default",
    "never": "never",
}


class TransitionNormalisationPass:
    """Canonical transition normalisation (X.5.3.1).

    Transforms every ``ExpandedTransition`` from ``ctx.expanded`` into a
    canonically-typed, ordered ``CanonicalTransition`` and replaces the seeded
    placeholder entries in ``ctx.canon_transition_index``.

    Ordering: ``(source_order, from_, to)`` — authored intent first
    (WU-2 §2.2/S8, §4.2). Indices: 0-based, assigned after sort.
    """

    name = "transition_normalisation"

    def run(self, ctx: CanonicalisationContext) -> None:
        """Apply transition normalisation in-place to *ctx*."""
        # --- Phase 1: build canonical transitions from expanded sources -------
        # WU-2 §2.2 (S8/X6): the canonical index derives from authored intent.
        # The shared GC ordering policy (X.5.3.9) orders the expanded
        # transitions by (source_order, from_, to) before construction.
        raw: list[CanonicalTransition] = []
        for expanded_trans in sort_transitions(ctx.expanded.transitions):
            normalised_from = expanded_trans.from_.strip()
            normalised_to = expanded_trans.to.strip()
            edge_name = f"{normalised_from}->{normalised_to}"

            # --- ADR-0094 §4.1 single mapping, applied once at L2 -------------
            authored_kind = expanded_trans.kind
            canonical_type = TRANSITION_KIND_TO_CANONICAL_TYPE.get(authored_kind)
            if canonical_type is None:
                raise ScenaCanonicalisationError(
                    code="SCENA_CANON_TRANSITION_UNKNOWN_KIND",
                    message=(
                        f"Transition '{edge_name}' has unknown authored kind "
                        f"{authored_kind!r}"
                    ),
                    severity="error",
                    semantic_path=f"transitions.{edge_name}",
                    suggested_fix=(
                        "Use one of the closed authored kinds: goto, when, "
                        "on_error, default (never is reserved-but-unused)."
                    ),
                )
            if canonical_type == "conditional" and not (expanded_trans.condition or "").strip():
                raise ScenaCanonicalisationError(
                    code="SCENA_CANON_TRANSITION_CONDITION_REQUIRED",
                    message=(
                        f"Conditional transition '{edge_name}' (authored kind "
                        f"'when') requires a condition"
                    ),
                    severity="error",
                    semantic_path=f"transitions.{edge_name}.condition",
                    suggested_fix="Add a guard expression to the 'when' transition.",
                )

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
                    type=canonical_type,
                    condition=expanded_trans.condition,
                    metadata=canon_metadata,
                    index=0,            # placeholder — assigned below after sort
                    origin=canon_origin,
                )
            )

        # --- Always-class audit (ADR-0094 §4.1 resolved item 1) --------------
        # Mirrors the executable predicate lowering (executable_plan
        # ._normalise_predicate): type "always" lowers to always; type
        # "default" lowers to always only when no condition is carried (a
        # condition-carrying default edge lowers to conditional). Such an edge
        # is the stage's lowest-priority fall-through; more than one per stage
        # is a canonicalisation error. "never" is reserved-unreachable and
        # never scheduled, so it is never always-class.
        always_class_by_stage: dict[str, list[str]] = {}
        for trans in raw:
            is_always_class = trans.type == "always" or (
                trans.type == "default" and not (trans.condition or "").strip()
            )
            if is_always_class:
                always_class_by_stage.setdefault(trans.from_, []).append(
                    f"{trans.from_}->{trans.to}"
                )
        for stage_name in sorted(always_class_by_stage):
            edges = sorted(always_class_by_stage[stage_name])
            if len(edges) > 1:
                raise ScenaCanonicalisationError(
                    code="SCENA_CANON_TRANSITION_ALWAYS_CLASS_CONFLICT",
                    message=(
                        f"Stage '{stage_name}' has {len(edges)} always-class "
                        f"outgoing edges ({', '.join(edges)}); at most one "
                        f"always-class edge (always|default) is permitted per stage"
                    ),
                    severity="error",
                    semantic_path=f"stages.{stage_name}.transitions",
                    suggested_fix=(
                        "Keep a single unconditional fall-through edge per stage; "
                        "use conditional edges for the remaining targets."
                    ),
                )

        # --- Phase 2/3: assign canonical indices and overwrite context ---------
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
