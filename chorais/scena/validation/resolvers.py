"""Reference resolvers for scena validation (X.5.1.8).

Resolvers look up AST nodes by reference and attach errors to the
ValidationContext when resolution fails. Unlike the raw context lookup
methods (which return None silently), these functions actively generate
ScenaValidationError entries so validation passes don't have to repeat
that boilerplate.

Resolution functions follow these conventions:
  - resolve_stage / resolve_transition: emit *error* on failure
  - resolve_schema: emits *warning* on failure (unknown schema types are
    sometimes expected for custom providers)
  - resolve_metadata_schema: *silent* on failure (metadata validation is
    additive, not restrictive)
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional

from chorais.scena.ast import StageAST, TransitionAST
from chorais.scena.validation.errors import error

if TYPE_CHECKING:
    from chorais.scena.validation.context import ValidationContext


def resolve_stage(
    ctx: "ValidationContext",
    name: str,
    *,
    error_code: str = "X5-REF-001",
    ast_path: tuple[str, ...] | None = None,
) -> Optional[StageAST]:
    """Look up a stage by name, attaching an error if it cannot be found.

    Args:
        ctx: The current ValidationContext.
        name: Stage name to look up.
        error_code: Error code for the "not found" error. Default X5-REF-001.
        ast_path: Optional explicit AST path for the error location.

    Returns:
        The StageAST if found; None if not found (error added to ctx).
    """
    result = ctx.resolve_stage(name)
    if result is None:
        path = ast_path or tuple(s for s in ("scena", "stages", name) if s)
        ctx.add_error(
            error(
                error_code,
                f"Stage '{name}' could not be resolved",
                ast_path=path,
                fix=f"Ensure a stage named '{name}' is defined in this scena",
            )
        )
    return result


def resolve_transition(
    ctx: "ValidationContext",
    from_: str,
    to: str,
    *,
    error_code: str = "X5-REF-002",
    ast_path: tuple[str, ...] | None = None,
) -> Optional[TransitionAST]:
    """Look up a transition by source and target, attaching an error if missing.

    Args:
        ctx: The current ValidationContext.
        from_: Source stage name.
        to: Target stage name.
        error_code: Error code for the "not found" error. Default X5-REF-002.
        ast_path: Optional explicit AST path for the error location.

    Returns:
        The TransitionAST if found; None if not found (error added to ctx).
    """
    result = ctx.resolve_transition(from_, to)
    if result is None:
        edge = f"{from_}:{to}"
        path = ast_path or tuple(s for s in ("scena", "transitions", edge) if s)
        ctx.add_error(
            error(
                error_code,
                f"Transition '{from_}' \u2192 '{to}' could not be resolved",
                ast_path=path,
                fix=f"Ensure a transition from '{from_}' to '{to}' is defined",
            )
        )
    return result


def resolve_schema(
    ctx: "ValidationContext",
    type_name: str,
    *,
    error_code: str = "X5-REF-003",
    ast_path: tuple[str, ...] | None = None,
) -> Optional[dict[str, Any]]:
    """Look up a metadata/config schema by type name.

    Missing schemas generate a *warning* (not an error). Custom provider or
    extension schemas may not be registered, and that is acceptable.

    Args:
        ctx: The current ValidationContext.
        type_name: Schema type identifier to look up.
        error_code: Error code for the "not found" warning. Default X5-REF-003.
        ast_path: Optional explicit AST path for the warning location.

    Returns:
        The schema dict if found; None if not found (warning added to ctx).
    """
    result = ctx.resolve_schema(type_name)
    if result is None:
        path = ast_path or tuple(s for s in ("scena",) if s)
        ctx.add_error(
            error(
                error_code,
                f"No schema registered for type '{type_name}'",
                ast_path=path,
                severity="warning",
                fix=f"Register a schema for type '{type_name}' in the validation context",
            )
        )
    return result


def resolve_metadata_schema(
    ctx: "ValidationContext",
    metadata_type: str,
    *,
    ast_path: tuple[str, ...] | None = None,
) -> Optional[dict[str, Any]]:
    """Look up a metadata schema by type name without adding warnings on miss.

    This is a *soft* lookup. If the metadata type schema is not registered,
    no error or warning is added. This allows scena documents with unknown
    metadata types to pass through unmodified (metadata schema validation is
    additive, not restrictive).

    Args:
        ctx: The current ValidationContext.
        metadata_type: Metadata type identifier.
        ast_path: Present for API consistency; not used by this resolver.

    Returns:
        The schema dict if registered; None otherwise (silently).
    """
    return ctx.resolve_schema(metadata_type)


__all__ = [
    "resolve_stage",
    "resolve_transition",
    "resolve_schema",
    "resolve_metadata_schema",
]
