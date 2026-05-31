"""Mutable canonicalisation context for X.5.3.0 engine execution."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from chorais.scena.canonical import (
    CanonicalError,
    CanonicalMetadata,
    CanonicalOrigin,
    CanonicalScena,
    CanonicalStage,
    CanonicalTraceEvent,
    CanonicalTransition,
    CanonicalVersion,
)
from chorais.scena.canonicalisation.errors import CanonicalisationError
from chorais.scena.expansion.model import ExpandedScena


@dataclass
class CanonicalisationContext:
    """Mutable working state threaded through all canonicalisation passes.

    Seeded from an ``ExpandedScena``.  Each pass reads and mutates the
    ``canon_*`` index dictionaries to progressively refine the canonical
    representation.  ``_build_canonical_scena()`` collapses this context into
    an immutable ``CanonicalScena`` after all passes have run.

    Fields:
        expanded:               The macro-free expanded scena (read-only input).
        canon_stage_index:      Mutable stage registry keyed by stage name.
                                Seeded with placeholder ``CanonicalStage`` objects;
                                normalisation passes in X.5.3.1+ replace them.
        canon_transition_index: Mutable transition registry keyed by (from_, to).
                                Seeded with placeholder ``CanonicalTransition`` objects.
        canon_metadata:         Root-level canonical metadata (None until X.5.3.2).
        canon_trace:            Canonical trace events accumulated by passes
                                (populated by X.5.3.3; empty list until then).
        errors:                 Canonicalisation diagnostics accumulated by passes.
        canon_version:          Canonical version (carried through from ExpandedScena).
    """

    expanded: ExpandedScena
    canon_stage_index: dict[str, CanonicalStage] = field(default_factory=dict)
    canon_transition_index: dict[tuple[str, str], CanonicalTransition] = field(
        default_factory=dict
    )
    canon_metadata: CanonicalMetadata | None = None
    canon_trace: list[CanonicalTraceEvent] = field(default_factory=list)
    canon_errors: list[CanonicalError] = field(default_factory=list)
    canon_serialised: bytes | None = None
    canon_hash: str = ""
    errors: list[CanonicalisationError] = field(default_factory=list)
    canon_version: CanonicalVersion | None = None

    def __post_init__(self) -> None:
        # Seed canon_version from expanded version if present.
        if self.canon_version is None and self.expanded.version is not None:
            v = self.expanded.version
            object.__setattr__(
                self,
                "canon_version",
                CanonicalVersion(
                    major=v.major,
                    minor=v.minor,
                    patch=v.patch,
                ),
            )
        # Seed placeholder stage index from expanded stages.
        # X.5.3.1 (StageNormalisationPass) replaces these with correctly-ordered,
        # canonically-identified CanonicalStage objects.
        if not self.canon_stage_index:
            for i, stage in enumerate(self.expanded.stages):
                self.canon_stage_index[stage.name] = CanonicalStage(
                    id=f"stage_{stage.name}",  # placeholder ID; X.5.3.1 assigns canonical ID
                    name=stage.name,
                    type=stage.type,
                    config=dict(stage.config),
                    metadata=None,  # placeholder; X.5.3.2 populates
                    index=i,        # placeholder; X.5.3.1 assigns canonical index
                    origin=CanonicalOrigin(
                        source_type="ast",
                        source_name=stage.name,
                        path=f"stages.{stage.name}",
                    ),
                )
        # Seed placeholder transition index from expanded transitions.
        # X.5.3.1 (TransitionNormalisationPass) replaces these.
        if not self.canon_transition_index:
            for i, transition in enumerate(self.expanded.transitions):
                key = (transition.from_, transition.to)
                self.canon_transition_index[key] = CanonicalTransition(
                    from_=transition.from_,
                    to=transition.to,
                    condition=transition.condition,
                    metadata=None,  # placeholder; X.5.3.2 populates
                    index=i,        # placeholder; X.5.3.1 assigns canonical index
                    origin=CanonicalOrigin(
                        source_type="ast",
                        path=f"transitions.{transition.from_}->{transition.to}",
                    ),
                )

    # ------------------------------------------------------------------
    # Mutation helpers
    # ------------------------------------------------------------------

    def add_error(self, error: CanonicalisationError) -> None:
        """Append a canonicalisation diagnostic to the error list."""
        self.errors.append(error)

    def get_stage(self, name: str) -> CanonicalStage | None:
        """Return the current canonical stage for *name*, or None."""
        return self.canon_stage_index.get(name)

    def set_stage(self, stage: CanonicalStage) -> None:
        """Replace the canonical stage entry for *stage.name*."""
        self.canon_stage_index[stage.name] = stage

    def get_transition(self, from_: str, to: str) -> CanonicalTransition | None:
        """Return the current canonical transition for *(from_, to)*, or None."""
        return self.canon_transition_index.get((from_, to))

    def set_transition(self, transition: CanonicalTransition) -> None:
        """Replace the canonical transition entry for *(from_, to)*."""
        self.canon_transition_index[(transition.from_, transition.to)] = transition

    def add_trace_event(self, event: CanonicalTraceEvent) -> None:
        """Append a canonical trace event to the context."""
        self.canon_trace.append(event)

    def add_canonical_error(self, error: CanonicalError) -> None:
        """Append a canonical output error to the canonical error list."""
        self.canon_errors.append(error)


__all__ = ["CanonicalisationContext"]
