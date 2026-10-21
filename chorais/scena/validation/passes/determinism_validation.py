"""X.5.1.7 Validation Determinism & Ordering Rules Pass.

Final pass that ensures all validated structures are ordered deterministically,
indices are stable, metadata is recursively normalized, and final errors remain
in canonical order for downstream hashing and canonicalisation.
"""

from __future__ import annotations

from typing import Any

from chorais.scena.errors import ErrorOrigin, ScenaValidationError
from chorais.scena.validated import (
    ValidatedExpansion,
    ValidatedMetadata,
    ValidatedOverlay,
    ValidatedStage,
    ValidatedTransition,
)
from chorais.scena.validation.errors import attach_origin, error
from chorais.scena.validation.passes import ValidationPass
from chorais.scena.validation.utils import sort_dict_by_key, sort_errors, sort_stages, sort_transitions


def _sort_nested(value: Any) -> Any:
    if isinstance(value, dict):
        return {key: _sort_nested(item) for key, item in sort_dict_by_key(value).items()}
    if isinstance(value, list):
        return [_sort_nested(item) for item in value]
    if isinstance(value, tuple):
        return tuple(_sort_nested(item) for item in value)
    return value


def _ordered_shape(value: Any) -> Any:
    if isinstance(value, dict):
        return [(key, _ordered_shape(item)) for key, item in value.items()]
    if isinstance(value, list):
        return [_ordered_shape(item) for item in value]
    if isinstance(value, tuple):
        return tuple(_ordered_shape(item) for item in value)
    return value


def _normalized_metadata(metadata: ValidatedMetadata | None) -> ValidatedMetadata | None:
    if metadata is None:
        return None
    schema = metadata.schema
    normalized_schema = _sort_nested(dict(schema)) if schema is not None else None
    return ValidatedMetadata(
        values=_sort_nested(dict(metadata.values)),
        schema=normalized_schema,
        errors=tuple(sort_errors(list(metadata.errors))),
    )


def _origin(path: str) -> ErrorOrigin:
    return ErrorOrigin(source_type="validated", source_name="determinism", path=path)


def _category_for(err: ScenaValidationError) -> str:
    semantic_path = err.semantic_path or "scena"
    code = err.code.upper()
    if ".stages." in semantic_path or "STAGE" in code:
        return "stage"
    if ".transitions." in semantic_path or "TRANSITION" in code:
        return "transition"
    if ".overlays." in semantic_path or "OVERLAY" in code:
        return "overlay"
    if ".expansions." in semantic_path or "EXPANSION" in code:
        return "expansion"
    if ".version" in semantic_path or "VERSION" in code:
        return "version"
    if ".metadata" in semantic_path or "METADATA" in code:
        return "metadata"
    if ".errors" in semantic_path or "DETERMINISM" in code:
        return "determinism"
    return "scena"


def _make_determinism_error(
    code: str,
    message: str,
    *,
    ast_path: tuple[str, ...],
    semantic_path: str,
    severity: str = "warning",
    fix: str | None = None,
) -> ScenaValidationError:
    return attach_origin(
        error(
            code,
            message,
            ast_path=ast_path,
            semantic_path=semantic_path,
            severity=severity,
            fix=fix,
        ),
        _origin(semantic_path),
    )


class DeterminismValidationPass(ValidationPass):
    """Finalize deterministic ordering for validated scena output."""

    name = "determinism_validation"

    def run(self, ctx: Any) -> None:
        determinism_errors: list[ScenaValidationError] = []

        # Stages
        source_stages = list(ctx.validated_stages)
        sorted_source_stages = sort_stages(source_stages)
        if len({stage.name for stage in sorted_source_stages}) != len(sorted_source_stages):
            determinism_errors.append(
                _make_determinism_error(
                    "SCENA_DETERMINISM_STAGE_ORDERING_CONFLICT",
                    "Validated stages could not be assigned a unique deterministic ordering",
                    ast_path=("scena", "stages"),
                    semantic_path="scena.stages",
                    severity="error",
                    fix="Ensure stage names are unique before deterministic ordering.",
                )
            )
        ctx.validated_stages = tuple(
            ValidatedStage(
                name=stage.name,
                type=stage.type,
                index=index,
                config=_sort_nested(dict(stage.config)),
                metadata=_normalized_metadata(stage.metadata),
                schema=_sort_nested(dict(stage.schema)) if stage.schema is not None else None,
                source_order=stage.source_order,
            )
            for index, stage in enumerate(sorted_source_stages)
        )
        ctx.stage_index = {stage.name: stage.index for stage in ctx.validated_stages}

        # Transitions
        source_transitions = list(ctx.validated_transitions)
        sorted_source_transitions = sort_transitions(source_transitions)
        transition_keys = [(transition.from_, transition.to) for transition in sorted_source_transitions]
        if len(set(transition_keys)) != len(transition_keys):
            determinism_errors.append(
                _make_determinism_error(
                    "SCENA_DETERMINISM_TRANSITION_ORDERING_CONFLICT",
                    "Validated transitions could not be assigned a unique deterministic ordering",
                    ast_path=("scena", "transitions"),
                    semantic_path="scena.transitions",
                    severity="error",
                    fix="Ensure transition endpoints are unique before deterministic ordering.",
                )
            )
        ctx.validated_transitions = tuple(
            ValidatedTransition(
                from_=transition.from_,
                to=transition.to,
                index=index,
                condition=transition.condition,
                kind=transition.kind,
                metadata=_normalized_metadata(transition.metadata),
                is_valid=transition.is_valid,
                error=transition.error,
                source_order=transition.source_order,
            )
            for index, transition in enumerate(sorted_source_transitions)
        )
        ctx.transition_index = {
            f"{transition.from_}:{transition.to}": transition.index
            for transition in ctx.validated_transitions
        }

        # Metadata / overlays / expansions normalization
        if ctx.validated_metadata is not None:
            before_root_metadata = dict(ctx.validated_metadata.values)
            normalized_root_metadata = _normalized_metadata(ctx.validated_metadata)
            ctx.validated_metadata = normalized_root_metadata
            if _ordered_shape(before_root_metadata) != _ordered_shape(dict(normalized_root_metadata.values)):
                determinism_errors.append(
                    _make_determinism_error(
                        "SCENA_DETERMINISM_METADATA_ORDERING_CONFLICT",
                        "Root metadata required deterministic key re-ordering",
                        ast_path=("scena", "metadata"),
                        semantic_path="scena.metadata",
                        fix="Normalize metadata key ordering before serialization.",
                    )
                )

        ctx.validated_overlays = tuple(
            sorted(
                (
                    ValidatedOverlay(
                        target=overlay.target,
                        patch=_sort_nested(dict(overlay.patch)),
                        metadata=_normalized_metadata(overlay.metadata),
                        is_valid=overlay.is_valid,
                        error=overlay.error,
                    )
                    for overlay in ctx.validated_overlays
                ),
                key=lambda overlay: overlay.target,
            )
        )

        ctx.validated_expansions = tuple(
            sorted(
                (
                    ValidatedExpansion(
                        name=expansion.name,
                        body=_sort_nested(dict(expansion.body)),
                        metadata=_normalized_metadata(expansion.metadata),
                        is_valid=expansion.is_valid,
                        error=expansion.error,
                    )
                    for expansion in ctx.validated_expansions
                ),
                key=lambda expansion: expansion.name,
            )
        )

        # Errors
        current_errors = list(ctx.aggregated_errors or tuple(ctx.errors))
        sorted_final_errors = tuple(sort_errors(current_errors))
        if current_errors != list(sorted_final_errors):
            determinism_errors.append(
                _make_determinism_error(
                    "SCENA_DETERMINISM_ERROR_ORDERING_CONFLICT",
                    "Validation errors required deterministic re-ordering",
                    ast_path=("scena", "errors"),
                    semantic_path="scena.errors",
                    severity="warning",
                    fix="Ensure earlier passes emit canonical error ordering.",
                )
            )
        final_errors = tuple(sort_errors(list(sorted_final_errors) + determinism_errors))
        ctx.errors = list(final_errors)
        ctx.aggregated_errors = final_errors

        grouped: dict[tuple[str, str, str], list[ScenaValidationError]] = {}
        for err in final_errors:
            semantic_path = err.semantic_path or "scena"
            group_key = (_category_for(err), semantic_path, err.code)
            grouped.setdefault(group_key, []).append(err)
        ctx.grouped_errors = {
            key: tuple(grouped[key])
            for key in sorted(grouped, key=lambda item: (item[0], item[1], item[2]))
        }


__all__ = ["DeterminismValidationPass"]
