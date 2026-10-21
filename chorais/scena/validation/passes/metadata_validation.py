"""X.5.1.3 Metadata Validation Pass.

Validates metadata blocks across scena root, stages, transitions, overlays,
and expansions. Applies schema-driven defaults, validates inheritance merges,
and attaches deterministic ValidatedMetadata outputs to the validation context.
"""

from __future__ import annotations

from typing import Any

from chorais.scena.ast import ExpansionAST, MetadataAST, OverlayAST, StageAST, TransitionAST
from chorais.scena.errors import ScenaValidationError
from chorais.scena.validated import (
    ValidatedExpansion,
    ValidatedMetadata,
    ValidatedOverlay,
    ValidatedScena,
    ValidatedStage,
    ValidatedTransition,
    _authored_source_order,
)
from chorais.scena.validation.defaults import resolve_missing_fields
from chorais.scena.validation.errors import error
from chorais.scena.validation.schemas import validate_metadata_schema
from chorais.scena.validation.utils import is_dict, sort_dict_by_key

from chorais.scena.validation.passes import ValidationPass


def _path(scope: str, *parts: str) -> tuple[str, ...]:
    return ("scena", scope, *parts)


def _map_metadata_error(err: ScenaValidationError, *, fallback_path: tuple[str, ...]) -> ScenaValidationError:
    code_map = {
        "X5-VAL-001": "SCENA_METADATA_REQUIRED_FIELD_MISSING",
        "X5-VAL-002": "SCENA_METADATA_TYPE_MISMATCH",
    }
    mapped = code_map.get(err.code, "SCENA_METADATA_INVALID_STRUCTURE")
    return error(
        mapped,
        err.message,
        ast_path=err.ast_path or fallback_path,
        severity=err.severity,
        fix=err.suggested_fix,
    )


def _unknown_field_errors(
    values: dict[str, Any],
    schema: dict[str, Any],
    *,
    base_path: tuple[str, ...],
) -> list[ScenaValidationError]:
    if not isinstance(schema, dict):
        return []
    props = schema.get("properties", {})
    if not isinstance(props, dict):
        return []
    additional = schema.get("additionalProperties", False)
    errors: list[ScenaValidationError] = []
    for key in sorted(k for k in values if k not in props):
        if additional is True:
            continue
        severity = "warning" if additional == "warning" else "error"
        errors.append(
            error(
                "SCENA_METADATA_UNKNOWN_FIELD",
                f"Unknown metadata field '{key}'",
                ast_path=base_path + (key,),
                severity=severity,
            )
        )
    return errors


def _resolve_schema_from_registry(ctx: Any, metadata_type: str) -> dict[str, Any] | None:
    if ctx.registry is None:
        return None
    for category in ("providers", "memory", "personas", "clusters"):
        try:
            reg = ctx.registry.get_registry(category)
            payload = reg.get(metadata_type)
        except Exception:
            continue
        if isinstance(payload, dict) and isinstance(payload.get("metadata_schema"), dict):
            return payload["metadata_schema"]
    return None


def _inherit_metadata(
    parent: dict[str, Any],
    child: dict[str, Any],
    *,
    base_path: tuple[str, ...],
) -> tuple[dict[str, Any], list[ScenaValidationError]]:
    merged = dict(parent)
    errors: list[ScenaValidationError] = []
    for key, value in child.items():
        if key in merged and merged[key] != value:
            if type(merged[key]) is not type(value):
                errors.append(
                    error(
                        "SCENA_METADATA_INHERITANCE_TYPE_MISMATCH",
                        f"Inherited metadata key '{key}' has incompatible types",
                        ast_path=base_path + (key,),
                    )
                )
            else:
                errors.append(
                    error(
                        "SCENA_METADATA_INHERITANCE_CONFLICT",
                        f"Inherited metadata key '{key}' overrides parent value",
                        ast_path=base_path + (key,),
                        severity="warning",
                    )
                )
        merged[key] = value
    return merged, errors


class MetadataValidationPass(ValidationPass):
    """Validate metadata schemas, structure, defaults, and inheritance rules."""

    name = "metadata_validation"

    def _resolve_schema(self, ctx: Any, values: dict[str, Any], scope_key: str) -> tuple[dict[str, Any] | None, list[ScenaValidationError]]:
        errors: list[ScenaValidationError] = []
        metadata_type = values.get("type") if isinstance(values.get("type"), str) else None

        schema: dict[str, Any] | None = None
        if metadata_type:
            schema = ctx.resolve_metadata_schema(metadata_type)
            if schema is None:
                schema = _resolve_schema_from_registry(ctx, metadata_type)
            if schema is None:
                errors.append(
                    error(
                        "SCENA_METADATA_SCHEMA_NOT_FOUND",
                        f"Metadata schema not found for type '{metadata_type}'",
                        ast_path=("scena", scope_key),
                    )
                )
        else:
            schema = ctx.resolve_metadata_schema(f"{scope_key}.metadata")
            if schema is None:
                schema = ctx.resolve_metadata_schema("metadata")

        if metadata_type and schema is None:
            errors.append(
                error(
                    "SCENA_METADATA_UNKNOWN_TYPE",
                    f"Unknown metadata type '{metadata_type}'",
                    ast_path=("scena", scope_key),
                )
            )

        return schema, errors

    def _validate_block(
        self,
        ctx: Any,
        metadata_obj: MetadataAST | None,
        *,
        scope_key: str,
        path_key: tuple[str, ...],
        inherited_values: dict[str, Any] | None = None,
    ) -> tuple[ValidatedMetadata, list[ScenaValidationError]]:
        errors: list[ScenaValidationError] = []

        raw_values: Any = dict(metadata_obj.values) if metadata_obj else {}
        if not is_dict(raw_values):
            errors.append(
                error(
                    "SCENA_METADATA_INVALID_STRUCTURE",
                    "Metadata block must be a dictionary",
                    ast_path=path_key,
                )
            )
            values: dict[str, Any] = {}
        else:
            values = dict(raw_values)

        schema, schema_errors = self._resolve_schema(ctx, values, scope_key)
        errors.extend(schema_errors)

        merged_values = dict(values)
        if inherited_values:
            merged_values, inheritance_errors = _inherit_metadata(
                inherited_values,
                merged_values,
                base_path=path_key,
            )
            errors.extend(inheritance_errors)

        if schema is not None:
            try:
                merged_values = resolve_missing_fields(merged_values, schema)
            except Exception as exc:
                errors.append(
                    error(
                        "SCENA_METADATA_DEFAULT_RESOLUTION_ERROR",
                        f"Failed to resolve metadata defaults: {exc}",
                        ast_path=path_key,
                    )
                )

            for err in validate_metadata_schema(
                MetadataAST(values=merged_values),
                schema,
                path_prefix=path_key,
            ):
                errors.append(_map_metadata_error(err, fallback_path=path_key))

            errors.extend(_unknown_field_errors(merged_values, schema, base_path=path_key))

        final_values = sort_dict_by_key(merged_values)
        validated = ValidatedMetadata(
            values=final_values,
            schema=schema,
            errors=tuple(errors),
        )
        return validated, errors

    def run(self, ctx: Any) -> None:
        # Root metadata
        root_validated, root_errors = self._validate_block(
            ctx,
            ctx.ast.metadata,
            scope_key="scena",
            path_key=("scena", "metadata"),
        )
        for err in root_errors:
            ctx.add_error(err)
        ctx.validated_metadata = root_validated

        root_values = dict(root_validated.values)

        # Stage metadata
        source_stages = ctx.validated_stages or tuple(
            ValidatedStage(
                name=stage.name,
                type=stage.type,
                config=dict(stage.config),
                metadata=ValidatedMetadata(values=dict(stage.metadata.values) if stage.metadata else {}),
                schema=None,
                source_order=(
                    stage.order
                    if isinstance(stage.order, int) and stage.order >= 0
                    else position
                ),
            )
            for position, stage in enumerate(ctx.ast.stages)
        )

        stage_values_by_name: dict[str, dict[str, Any]] = {}
        stage_meta_by_name: dict[str, ValidatedMetadata] = {}
        stage_map = {s.name: s for s in ctx.ast.stages}
        updated_stages: list[ValidatedStage] = []
        for vstg in source_stages:
            stage_ast = stage_map.get(vstg.name)
            validated_meta, meta_errors = self._validate_block(
                ctx,
                stage_ast.metadata if stage_ast else None,
                scope_key="stage",
                path_key=("scena", "stages", vstg.name, "metadata"),
                inherited_values=root_values,
            )
            for err in meta_errors:
                ctx.add_error(err)
            updated_stages.append(
                ValidatedStage(
                    name=vstg.name,
                    type=vstg.type,
                    config=dict(vstg.config),
                    metadata=validated_meta,
                    schema=vstg.schema,
                    source_order=vstg.source_order,
                )
            )
            stage_values_by_name[vstg.name] = dict(validated_meta.values)
            stage_meta_by_name[vstg.name] = validated_meta

        ctx.validated_stages = tuple(updated_stages)

        # Transition metadata (inherits from source stage)
        source_transitions = ctx.validated_transitions or tuple(
            ValidatedTransition(
                from_=t.from_,
                to=t.to,
                condition=t.condition,
                kind=t.kind,
                metadata=ValidatedMetadata(values=dict(t.metadata.values) if t.metadata else {}),
                is_valid=True,
                error=None,
                source_order=_authored_source_order(
                    t.metadata.values if t.metadata else None,
                    position,
                ),
            )
            for position, t in enumerate(ctx.ast.transitions)
        )
        transition_ast_map = {(t.from_, t.to): t for t in ctx.ast.transitions}
        updated_transitions: list[ValidatedTransition] = []
        for vtr in source_transitions:
            tr_ast = transition_ast_map.get((vtr.from_, vtr.to))
            parent_values = stage_values_by_name.get(vtr.from_, root_values)
            validated_meta, meta_errors = self._validate_block(
                ctx,
                tr_ast.metadata if tr_ast else None,
                scope_key="transition",
                path_key=("scena", "transitions", f"{vtr.from_}:{vtr.to}", "metadata"),
                inherited_values=parent_values,
            )
            for err in meta_errors:
                ctx.add_error(err)
            updated_transitions.append(
                ValidatedTransition(
                    from_=vtr.from_,
                    to=vtr.to,
                    condition=vtr.condition,
                    kind=vtr.kind,
                    metadata=validated_meta,
                    is_valid=vtr.is_valid,
                    error=vtr.error,
                    source_order=vtr.source_order,
                )
            )

        ctx.validated_transitions = tuple(updated_transitions)

        # Overlay metadata (inherits from target stage metadata when target exists)
        updated_overlays: list[ValidatedOverlay] = []
        for overlay in ctx.ast.overlays:
            inherited = stage_values_by_name.get(overlay.target, root_values)
            validated_meta, meta_errors = self._validate_block(
                ctx,
                overlay.metadata,
                scope_key="overlay",
                path_key=("scena", "overlays", overlay.target, "metadata"),
                inherited_values=inherited,
            )
            for err in meta_errors:
                ctx.add_error(err)
            updated_overlays.append(
                ValidatedOverlay(
                    target=overlay.target,
                    patch=dict(overlay.values),
                    metadata=validated_meta,
                    is_valid=True,
                    error=None,
                )
            )

        ctx.validated_overlays = tuple(updated_overlays)

        # Expansion metadata (inherits from source stage metadata when resolvable)
        updated_expansions: list[ValidatedExpansion] = []
        for expansion in ctx.ast.expansions:
            inherited = (
                stage_values_by_name.get(expansion.source)
                if expansion.source
                else None
            ) or root_values
            validated_meta, meta_errors = self._validate_block(
                ctx,
                expansion.metadata,
                scope_key="expansion",
                path_key=("scena", "expansions", expansion.name, "metadata"),
                inherited_values=inherited,
            )
            for err in meta_errors:
                ctx.add_error(err)
            updated_expansions.append(
                ValidatedExpansion(
                    name=expansion.name,
                    body={},
                    metadata=validated_meta,
                    is_valid=True,
                    error=None,
                )
            )

        ctx.validated_expansions = tuple(updated_expansions)


__all__ = ["MetadataValidationPass"]
