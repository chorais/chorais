"""Public entry point for scena validation (X.5.1.0).

This module exposes the *only* public API for scena validation.
All callers (X.5.2, X.6.0, X.7.x, tests) must use validate_scena().

No other module should instantiate ValidationEngine directly in production code.
"""

from __future__ import annotations

from typing import Any

from chorais.scena.ast import ScenaAST
from chorais.scena.validated import ValidatedScena
from chorais.scena.validation.engine import ValidationEngine


def validate_scena(
    ast: ScenaAST,
    registry: Any = None,
    *,
    metadata_schemas: dict[str, Any] | None = None,
    config_defaults: dict[str, Any] | None = None,
) -> ValidatedScena:
    """Validate a ScenaAST and return a ValidatedScena.

    This is the authoritative entry point for scena validation.
    It instantiates the default engine (all X.5.1.x passes in canonical order)
    and runs it against the provided AST.

    No expansion, canonicalisation, or compilation occurs here — this is
    purely the validation stage of the semantic pipeline.

    Usage::

        from chorais.scena.validation.api import validate_scena

        ast = ScenaAST.from_effective_ir(effective_ir)
        validated = validate_scena(ast, registry=hub)

        if validated.has_errors:
            for err in validated.errors:
                print(err.pretty())

    Args:
        ast: The abstract syntax tree to validate. Must be a ScenaAST.
        registry: Optional runtime registry hub (RuntimeRegistryHub or
                  compatible) for reference resolution (provider/memory/
                  persona/cluster lookups). Pass None to skip registry checks.
        metadata_schemas: Optional mapping of type names to schema dicts,
                          used by the metadata validation pass.
        config_defaults: Optional mapping of config keys to default values,
                         used by the stage validation pass for default resolution.

    Returns:
        A ValidatedScena containing:
        - mapped AST structure (stages, transitions, overlays, expansions)
        - validated metadata
        - all accumulated validation errors (sorted deterministically)

    Note:
        A returned ValidatedScena may contain errors. Callers should check
        validated.has_errors before proceeding to the expansion stage (X.5.2).
        If validated.has_errors is True and the caller requires a clean scena,
        they should abort pipeline processing and surface the errors.
    """
    engine = ValidationEngine.default_engine()
    return engine.run(
        ast,
        registry=registry,
        metadata_schemas=metadata_schemas,
        config_defaults=config_defaults,
    )


__all__ = ["validate_scena"]
