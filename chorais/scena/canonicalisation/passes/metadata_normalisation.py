"""Metadata normalisation pass for X.5.3.2 / X.5.3.8."""

from __future__ import annotations

from chorais.scena.canonical import CanonicalError, CanonicalStage, CanonicalTransition
from chorais.scena.canonicalisation.context import CanonicalisationContext
from chorais.scena.canonicalisation.metadata import normalise_metadata_tracked


class MetadataNormalisationPass:
    """Canonical metadata normalisation pass (X.5.3.2 / X.5.3.8).

    Applies metadata normalisation to root, stage, and transition metadata and
    emits a ``CanonicalTraceEvent`` for every normalisation decision (X.5.3.8).
    Events are appended to ``ctx.canon_trace`` for later merging by
    ``TraceNormalisationPass`` (X.5.3.3).
    """

    name = "metadata_normalisation"

    def run(self, ctx: CanonicalisationContext) -> None:
        """Apply metadata normalisation in-place to *ctx*, emitting decision trace events."""
        try:
            # Root scena metadata
            canon_meta, root_events = normalise_metadata_tracked(
                ctx.expanded.metadata,
                context_id="scena",
                path_prefix="metadata",
            )
            ctx.canon_metadata = canon_meta
            ctx.canon_trace.extend(root_events)

            # Stage metadata
            for expanded_stage in ctx.expanded.stages:
                stage_key = expanded_stage.name.strip()
                stage = ctx.canon_stage_index.get(stage_key)
                if stage is None:
                    stage = ctx.canon_stage_index.get(expanded_stage.name)
                if stage is None:
                    continue

                normalised_meta, stage_events = normalise_metadata_tracked(
                    expanded_stage.metadata,
                    context_id=stage.id,
                    path_prefix=f"stage.{stage.name}.metadata",
                )
                ctx.canon_trace.extend(stage_events)

                ctx.set_stage(CanonicalStage(
                    id=stage.id,
                    name=stage.name,
                    type=stage.type,
                    config=dict(stage.config),
                    metadata=normalised_meta,
                    index=stage.index,
                    origin=stage.origin,
                    inputs=stage.inputs,
                    outputs=stage.outputs,
                ))

            # Transition metadata
            for expanded_transition in ctx.expanded.transitions:
                from_key = expanded_transition.from_.strip()
                to_key = expanded_transition.to.strip()
                transition = ctx.canon_transition_index.get((from_key, to_key))
                if transition is None:
                    transition = ctx.canon_transition_index.get(
                        (expanded_transition.from_, expanded_transition.to)
                    )
                if transition is None:
                    continue

                normalised_meta, trans_events = normalise_metadata_tracked(
                    expanded_transition.metadata,
                    context_id="scena",
                    path_prefix=f"transition.{expanded_transition.from_}.{expanded_transition.to}.metadata",
                )
                ctx.canon_trace.extend(trans_events)

                ctx.set_transition(CanonicalTransition(
                    from_=transition.from_,
                    to=transition.to,
                    type=transition.type,
                    condition=transition.condition,
                    metadata=normalised_meta,
                    index=transition.index,
                    origin=transition.origin,
                ))

        except Exception:
            ctx.canon_errors.append(CanonicalError(
                severity="error",
                code="METADATA_TRACE_EMISSION_FAILED",
                message="Metadata decision trace emission failed",
            ))
            raise


__all__ = ["MetadataNormalisationPass"]
