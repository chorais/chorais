"""Stage normalisation pass for X.5.3.1.

Transforms every ``ExpandedStage`` in the canonicalisation context into a
``CanonicalStage`` according to the canonical schema defined in X.5.3.0.A.

Applies:
- canonical ID assignment: ``stage_{name}`` (§5.2)
- field normalisation (whitespace stripping)
- origin flattening to ``CanonicalOrigin`` (§5.3)
- minimal metadata stub (refined by X.5.3.2 MetadataNormalisationPass)
- canonical ordering by ``(source_order, name)`` — authored intent first,
  name as deterministic tie-break (WU-2 §2.2 / S8, X.5.3.9)
- canonical index assignment (0-based, post-sort)
"""

from __future__ import annotations

from chorais.scena.canonical import (
    CanonicalMetadata,
    CanonicalOrigin,
    CanonicalStage,
)
from chorais.scena.canonicalisation.context import CanonicalisationContext
from chorais.scena.canonicalisation.ordering import sort_stages
from chorais.scena.expansion.model import ExpandedMetadata, ExpansionOrigin


def _flatten_origin(
    origin: ExpansionOrigin,
    default_name: str,
    default_path_prefix: str,
) -> CanonicalOrigin:
    """Flatten an ``ExpansionOrigin`` into a single ``CanonicalOrigin`` (§5.3).

    Precedence: ``expansion > overlay > inheritance > ast``.
    The *most recent* entry in each list is used as ``source_name``.
    """
    path = origin.semantic_path or origin.ast_path or f"{default_path_prefix}.{default_name}"

    if origin.expansions:
        return CanonicalOrigin(
            source_type="expansion",
            source_name=origin.expansions[-1],
            path=path,
        )
    if origin.overlays:
        return CanonicalOrigin(
            source_type="overlay",
            source_name=origin.overlays[-1],
            path=path,
        )
    if origin.inherited_from:
        return CanonicalOrigin(
            source_type="inheritance",
            source_name=origin.inherited_from[-1],
            path=path,
        )
    return CanonicalOrigin(source_type="ast", source_name=None, path=path)


def _stub_canonicalise_metadata(
    expanded: ExpandedMetadata | None,
) -> CanonicalMetadata | None:
    """Minimal metadata pass-through pending X.5.3.2 MetadataNormalisationPass.

    Carries ``values`` through; drops ``ExpansionOrigin`` (expansion-internal).
    X.5.3.2 replaces this with schema-driven normalisation.
    """
    if expanded is None:
        return None
    return CanonicalMetadata(values=dict(expanded.values))


class StageNormalisationPass:
    """Canonical stage normalisation (X.5.3.1).

    Transforms every ``ExpandedStage`` from ``ctx.expanded`` into a
    canonically-identified, ordered ``CanonicalStage`` and replaces the
    seeded placeholder entries in ``ctx.canon_stage_index``.

    Ordering: ``(source_order, name)`` — authored intent first (WU-2 §2.2/S8).
    Indices: 0-based, assigned after sort.
    """

    name = "stage_normalisation"

    def run(self, ctx: CanonicalisationContext) -> None:
        """Apply stage normalisation in-place to *ctx*."""
        # --- Phase 1: build canonical stages from expanded sources ------------
        # WU-2 §2.2 (S8/X6): the canonical index derives from authored intent.
        # The shared GC ordering policy (X.5.3.9) orders the expanded stages by
        # (source_order, name) before construction.
        raw: list[CanonicalStage] = []
        for expanded_stage in sort_stages(ctx.expanded.stages):
            normalised_name = expanded_stage.name.strip()
            normalised_type = expanded_stage.type.strip()
            canonical_id = f"stage_{normalised_name}"

            canon_origin = _flatten_origin(
                expanded_stage.origin,
                default_name=normalised_name,
                default_path_prefix="stages",
            )
            canon_metadata = _stub_canonicalise_metadata(expanded_stage.metadata)

            raw.append(
                CanonicalStage(
                    id=canonical_id,
                    name=normalised_name,
                    type=normalised_type,
                    config=dict(expanded_stage.config),
                    metadata=canon_metadata,
                    index=0,    # placeholder — assigned below after sort
                    origin=canon_origin,
                    inputs=(),  # ExpandedStage carries no IO ports; X.5.3+ populates
                    outputs=(),
                )
            )

        # --- Phase 2/3: assign canonical indices and overwrite context -------
        ctx.canon_stage_index.clear()
        for idx, stage in enumerate(raw):
            indexed = CanonicalStage(
                id=stage.id,
                name=stage.name,
                type=stage.type,
                config=dict(stage.config),
                metadata=stage.metadata,
                index=idx,
                origin=stage.origin,
                inputs=stage.inputs,
                outputs=stage.outputs,
            )
            ctx.canon_stage_index[indexed.name] = indexed


__all__ = [
    "StageNormalisationPass",
    "_flatten_origin",
    "_stub_canonicalise_metadata",
]
