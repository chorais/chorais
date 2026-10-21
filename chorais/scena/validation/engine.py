"""Validation engine for the Scena Validation Framework (X.5.1.0).

Orchestrates all registered validation passes in deterministic order, aggregates
errors, and constructs the final ValidatedScena from the AST.

Downstream passes (X.5.1.1–X.5.1.8) plug in via register_pass() or by
overriding the pass list at construction time. The default_engine() factory
assembles a fully-wired engine with all standard passes in their canonical order.
"""

from __future__ import annotations

from typing import Any

from chorais.scena.ast import ScenaAST
from chorais.scena.errors import ScenaValidationError
from chorais.scena.validated import (
    ValidatedExpansion,
    ValidatedMetadata,
    ValidatedOverlay,
    ValidatedScena,
    ValidatedStage,
    ValidatedTransition,
)
from chorais.scena.validation.context import ValidationContext
from chorais.scena.validation.passes import ValidationPass
from chorais.scena.validation.utils import sort_errors

def _build_validated_scena(ctx: ValidationContext) -> ValidatedScena:
    """Construct a ValidatedScena from the validation context.

    Maps AST nodes to their validated counterparts and attaches aggregated errors.
    Field values are populated from the AST; semantic enrichment (defaults,
    schema resolution) is handled by individual passes via the context.

    Args:
        ctx: The populated ValidationContext after all passes have run.

    Returns:
        A fully populated ValidatedScena with all errors attached.
    """
    ast = ctx.ast

    if ctx.validated_stages:
        validated_stages = tuple(ctx.validated_stages)
    else:
        validated_stages = tuple(
            ValidatedStage(
                name=stage.name,
                type=stage.type,
                index=position,
                config=dict(stage.config) if stage.config else {},
                metadata=(
                    ValidatedMetadata(values=dict(stage.metadata.values))
                    if stage.metadata
                    else None
                ),
                # WU-2 §2.2 (S8): authored position is the fallback ordering intent.
                source_order=(
                    stage.order
                    if isinstance(stage.order, int) and stage.order >= 0
                    else position
                ),
            )
            for position, stage in enumerate(ast.stages)
        )

    if ctx.validated_transitions:
        validated_transitions = tuple(ctx.validated_transitions)
    else:
        validated_transitions = tuple(
            ValidatedTransition(
                from_=transition.from_,
                to=transition.to,
                condition=transition.condition,
                kind=transition.kind,
                metadata=(
                    ValidatedMetadata(values=dict(transition.metadata.values))
                    if transition.metadata
                    else None
                ),
                source_order=(
                    transition.metadata.values.get("source_order")
                    if transition.metadata
                    and isinstance(transition.metadata.values.get("source_order"), int)
                    and not isinstance(transition.metadata.values.get("source_order"), bool)
                    and transition.metadata.values.get("source_order") >= 0
                    else position
                ),
            )
            for position, transition in enumerate(ast.transitions)
        )

    if ctx.validated_overlays:
        validated_overlays = tuple(ctx.validated_overlays)
    else:
        validated_overlays = tuple(
            ValidatedOverlay(
                target=overlay.target,
                patch=dict(overlay.values) if overlay.values else {},
                metadata=(
                    ValidatedMetadata(values=dict(overlay.metadata.values))
                    if overlay.metadata
                    else None
                ),
            )
            for overlay in ast.overlays
        )

    if ctx.validated_expansions:
        validated_expansions = tuple(ctx.validated_expansions)
    else:
        validated_expansions = tuple(
            ValidatedExpansion(
                name=expansion.name,
                body={},
                metadata=(
                    ValidatedMetadata(values=dict(expansion.metadata.values))
                    if expansion.metadata
                    else None
                ),
            )
            for expansion in ast.expansions
        )

    if ctx.validated_metadata is not None:
        validated_metadata = ctx.validated_metadata
    else:
        validated_metadata = (
            ValidatedMetadata(values=dict(ast.metadata.values))
            if ast.metadata
            else ValidatedMetadata()
        )

    # ErrorAggregationPass may precompute the final ordered error set.
    sorted_errors = ctx.aggregated_errors or tuple(sort_errors(list(ctx.errors)))

    return ValidatedScena(
        name=ast.name,
        version=ast.version,
        stages=validated_stages,
        transitions=validated_transitions,
        overlays=validated_overlays,
        expansions=validated_expansions,
        metadata=validated_metadata,
        errors=sorted_errors,
    )


class ValidationEngine:
    """Orchestrates all validation passes over a ScenaAST.

    The engine runs passes in deterministic order, aggregates errors via the
    shared ValidationContext, then constructs a ValidatedScena.

    Attributes:
        passes: Ordered list of ValidationPass instances to execute.
    """

    def __init__(self, passes: list[ValidationPass] | None = None) -> None:
        """Create a ValidationEngine with the given ordered passes.

        Args:
            passes: Validation passes to run in order. If None, starts empty.
        """
        self.passes: list[ValidationPass] = list(passes) if passes else []

    def register_pass(self, validation_pass: ValidationPass) -> None:
        """Append a validation pass to the end of the pass list.

        Passes are always run in registration order. Register passes in the
        correct semantic dependency order (e.g. stage rules before transition
        rules, since transitions depend on stages being validated first).

        Args:
            validation_pass: A ValidationPass instance to add.
        """
        if not isinstance(validation_pass, ValidationPass):
            raise TypeError(
                f"register_pass expects a ValidationPass, got {type(validation_pass).__name__}"
            )
        self.passes.append(validation_pass)

    def run(
        self,
        ast: ScenaAST,
        *,
        registry: Any = None,
        metadata_schemas: dict[str, Any] | None = None,
        config_defaults: dict[str, Any] | None = None,
    ) -> ValidatedScena:
        """Run all validation passes over the given AST and return a ValidatedScena.

        Steps:
          1. Build a fresh ValidationContext from the AST.
          2. Execute all registered passes in deterministic order.
          3. Sort accumulated errors (severity → path → code → message).
          4. Construct and return the ValidatedScena with errors attached.

        Args:
            ast: The ScenaAST to validate.
            registry: Optional runtime registry hub for reference resolution.
            metadata_schemas: Optional type→schema mapping for metadata passes.
            config_defaults: Optional default config values for default resolution.

        Returns:
            A fully populated ValidatedScena (may contain errors).
        """
        ctx = ValidationContext.for_ast(
            ast,
            registry=registry,
            metadata_schemas=metadata_schemas,
            config_defaults=config_defaults,
        )

        for validation_pass in self.passes:
            validation_pass.run(ctx)

        return _build_validated_scena(ctx)

    @classmethod
    def default_engine(cls) -> "ValidationEngine":
        """Return an engine pre-populated with all standard X.5.1.x passes.

        The canonical pass order is:
          1. Stage validation        (X.5.1.1) — validates names, types, fields
          2. Transition validation   (X.5.1.2) — validates transitions and ordering
          3. Metadata validation     (X.5.1.3) — validates metadata schemas
          4. Overlay/expansion pre-validation (X.5.1.4) — structural pre-check
          5. Version validation      (X.5.1.5) — version + compatibility checks
          6. Error aggregation       (X.5.1.6) — normalize and attach final errors
          7. Determinism validation  (X.5.1.7) — final stable ordering/indexing

        X.5.1.6 (error aggregation) and X.5.1.8 (utilities) are cross-cutting
        concerns used by the above passes and the engine itself.

        Returns:
            A ValidationEngine with all standard passes registered.
        """
        engine = cls()

        # Standard passes are registered in semantic dependency order.
        from chorais.scena.validation.passes import (
            DeterminismValidationPass,
            MetadataValidationPass,
            ErrorAggregationPass,
            OverlayExpansionPreValidationPass,
            StageValidationPass,
            TransitionValidationPass,
            VersionValidationPass,
        )

        # Slot 1: Stage validation (X.5.1.1)
        stage_pass = StageValidationPass()
        engine.register_pass(stage_pass)

        # Slot 2: Transition validation (X.5.1.2)
        transition_pass = TransitionValidationPass()
        engine.register_pass(transition_pass)

        # Slot 3: Metadata validation (X.5.1.3)
        metadata_pass = MetadataValidationPass()
        engine.register_pass(metadata_pass)

        # Slot 4: Overlay/expansion pre-validation (X.5.1.4)
        overlay_pass = OverlayExpansionPreValidationPass()
        engine.register_pass(overlay_pass)

        # Slot 5: Version validation (X.5.1.5)
        version_pass = VersionValidationPass()
        engine.register_pass(version_pass)

        # Slot 6: Error aggregation (X.5.1.6)
        error_aggregation_pass = ErrorAggregationPass()
        engine.register_pass(error_aggregation_pass)

        # Slot 7: Determinism validation (X.5.1.7)
        determinism_pass = DeterminismValidationPass()
        engine.register_pass(determinism_pass)

        return engine

    def pass_names(self) -> list[str]:
        """Return the names of all registered passes in order.

        Useful for introspection and testing determinism of pass ordering.

        Returns:
            List of pass name strings.
        """
        return [
            getattr(p, "name", type(p).__name__) for p in self.passes
        ]


__all__ = ["ValidationEngine"]
