"""Validation context for the Scena Validation Framework (X.5.1.0).

The ValidationContext is the shared state carrier passed through every
validation pass. It holds the AST under validation, accumulated errors,
registry references, and resolved indexes for fast lookups.

This is the *only* mutable structure in the validation pipeline — only the
errors list grows as passes run. All other fields are read-only after construction.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Optional

from chorais.scena.ast import ScenaAST, StageAST, TransitionAST
from chorais.scena.errors import ScenaValidationError
from chorais.scena.validated import (
    ValidatedExpansion,
    ValidatedMetadata,
    ValidatedOverlay,
    ValidatedStage,
    ValidatedTransition,
)
from chorais.scena.versioning import ScenaVersion


@dataclass
class ValidationContext:
    """Shared mutable context for all validation passes.

    Carries all information needed to validate a ScenaAST. Passes append errors
    by calling add_error(); all other fields are read-only after construction.

    Attributes:
        ast: The abstract syntax tree being validated.
        errors: Accumulated validation errors (grows as passes run).
        registry: Optional runtime registry for reference resolution
                  (provider/memory/persona/cluster schemas).
        version: Parsed scena version, if available.
        metadata_schemas: Schemas for metadata validation keyed by type name.
        stage_index: Maps stage name → position index for O(1) lookups.
        transition_index: Maps "from_:to" key → position index.
        config_defaults: Default config values applied during validation.
    """

    ast: ScenaAST
    errors: list[ScenaValidationError] = field(default_factory=list)
    registry: Any = None  # RuntimeRegistryHub | None
    version: Optional[ScenaVersion] = None
    metadata_schemas: dict[str, Any] = field(default_factory=dict)
    stage_index: dict[str, int] = field(default_factory=dict)
    transition_index: dict[str, int] = field(default_factory=dict)
    validated_stages: tuple[ValidatedStage, ...] = ()
    validated_transitions: tuple[ValidatedTransition, ...] = ()
    validated_overlays: tuple[ValidatedOverlay, ...] = ()
    validated_expansions: tuple[ValidatedExpansion, ...] = ()
    validated_metadata: ValidatedMetadata | None = None
    config_defaults: dict[str, Any] = field(default_factory=dict)
    aggregated_errors: tuple[ScenaValidationError, ...] = ()
    grouped_errors: dict[tuple[str, str, str], tuple[ScenaValidationError, ...]] = field(
        default_factory=dict
    )

    def __post_init__(self) -> None:
        """Build lookup indexes from the AST immediately after construction."""
        if not isinstance(self.stage_index, dict) or not self.stage_index:
            self.stage_index = {
                stage.name: idx for idx, stage in enumerate(self.ast.stages)
            }
        if not isinstance(self.transition_index, dict) or not self.transition_index:
            self.transition_index = {
                f"{t.from_}:{t.to}": idx
                for idx, t in enumerate(self.ast.transitions)
            }

    # ------------------------------------------------------------------
    # Mutating helpers (only errors may grow)
    # ------------------------------------------------------------------

    def add_error(self, error: ScenaValidationError) -> None:
        """Append a validation error to the accumulated list.

        This is the *only* mutation allowed on the context. All other fields
        are set at construction and must not be modified by passes.

        Args:
            error: A ScenaValidationError to attach to the context.
        """
        if not isinstance(error, ScenaValidationError):
            raise TypeError(
                f"ValidationContext.add_error expects ScenaValidationError, got {type(error).__name__}"
            )
        self.errors.append(error)

    # ------------------------------------------------------------------
    # Read-only lookup helpers
    # ------------------------------------------------------------------

    def resolve_stage(self, name: str) -> Optional[StageAST]:
        """Look up a stage from the AST by name.

        Args:
            name: Stage name to look up.

        Returns:
            The StageAST if found, or None.
        """
        # Name-based lookup remains correct even if stage_index is remapped by
        # deterministic pass outputs (validated stage ordering may differ from AST order).
        for stage in self.ast.stages:
            if stage.name == name:
                return stage
        return None

    def resolve_transition(self, from_: str, to: str) -> Optional[TransitionAST]:
        """Look up a transition from the AST by source and target stage names.

        Args:
            from_: Source stage name.
            to: Target stage name.

        Returns:
            The TransitionAST if found, or None.
        """
        for transition in self.ast.transitions:
            if transition.from_ == from_ and transition.to == to:
                return transition
        return None

    def resolve_schema(self, type_name: str) -> Optional[dict[str, Any]]:
        """Look up a metadata schema by type name.

        Args:
            type_name: Schema type identifier.

        Returns:
            Schema dict if registered, or None.
        """
        return self.metadata_schemas.get(type_name)

    def resolve_metadata_schema(self, metadata_type: str) -> Optional[dict[str, Any]]:
        """Look up a metadata schema by type name.

        This is a soft resolver helper used by metadata validation.

        Args:
            metadata_type: Metadata schema type identifier.

        Returns:
            Schema dict if registered, or None.
        """
        return self.metadata_schemas.get(metadata_type)

    # ------------------------------------------------------------------
    # Utility integration helpers
    # ------------------------------------------------------------------

    def apply_defaults(
        self,
        config: dict[str, Any],
        schema: dict[str, Any] | None,
    ) -> dict[str, Any]:
        """Apply schema defaults to *config* for any absent fields.

        Delegates to :func:`chorais.scena.validation.defaults.resolve_missing_fields`.
        Uses a lazy import to avoid module-initialisation cycles.

        Args:
            config: The original config dict.
            schema: Schema definition (may contain a ``"defaults"`` key), or None.

        Returns:
            New dict with defaults applied.
        """
        from chorais.scena.validation.defaults import resolve_missing_fields

        return resolve_missing_fields(config, schema or {})

    def validate_metadata(
        self,
        metadata: Any,
        schema: dict[str, Any] | None,
    ) -> list[ScenaValidationError]:
        """Validate a metadata object against a schema.

        Delegates to :func:`chorais.scena.validation.schemas.validate_metadata_schema`.
        Uses a lazy import to avoid module-initialisation cycles.

        Args:
            metadata: Metadata object or plain dict to validate.
            schema: Schema definition, or None (returns empty list when None).

        Returns:
            List of ScenaValidationError; empty if valid.
        """
        from chorais.scena.validation.schemas import validate_metadata_schema

        return validate_metadata_schema(metadata, schema or {})

    def has_errors(self) -> bool:
        """Return True if any errors have been accumulated."""
        return bool(self.errors)

    def error_count(self) -> int:
        """Return the number of accumulated errors."""
        return len(self.errors)

    @classmethod
    def for_ast(
        cls,
        ast: ScenaAST,
        *,
        registry: Any = None,
        metadata_schemas: dict[str, Any] | None = None,
        config_defaults: dict[str, Any] | None = None,
    ) -> "ValidationContext":
        """Convenience constructor — build a context for a given AST.

        Args:
            ast: The AST to validate.
            registry: Optional runtime registry hub.
            metadata_schemas: Optional type→schema dict for metadata validation.
            config_defaults: Optional default config values.

        Returns:
            A fresh ValidationContext ready for passes to run against.
        """
        version: ScenaVersion | None = None
        try:
            from chorais.scena.versioning import ScenaVersion
            version = ScenaVersion(
                major=ast.version.major,
                minor=ast.version.minor,
                patch=ast.version.patch,
            )
        except Exception:
            pass

        return cls(
            ast=ast,
            registry=registry,
            version=version,
            metadata_schemas=metadata_schemas or {},
            config_defaults=config_defaults or {},
        )


__all__ = ["ValidationContext"]
