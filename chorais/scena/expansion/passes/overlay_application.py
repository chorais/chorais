"""Overlay application pass for X.5.2.1."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Mapping

from chorais.scena.expansion.context import ExpansionContext
from chorais.scena.expansion.errors import (
    ExpansionConflictError,
    ExpansionMetadataError,
    ExpansionReferenceError,
    ExpansionSchemaError,
)
from chorais.scena.expansion.model import ExpandedMetadata, ExpandedStage, ExpansionOrigin
from chorais.scena.expansion.trace import OverlayApplicationTrace
from chorais.scena.validated import ValidatedMetadata, ValidatedOverlay, ValidatedStage

_ALLOWED_OVERLAY_TARGET_TYPES = {"provider", "memory", "persona", "cluster"}


@dataclass(frozen=True)
class _OverlayDescriptor:
    index: int
    identifier: str
    overlay: ValidatedOverlay


def _overlay_fingerprint(overlay: ValidatedOverlay) -> str:
    patch = dict(overlay.patch)
    metadata = dict(overlay.metadata.values) if overlay.metadata is not None else {}
    return repr(
        (
            sorted((str(k), repr(v)) for k, v in patch.items()),
            sorted((str(k), repr(v)) for k, v in metadata.items()),
        )
    )


def _type_matches(value: Any, type_name: str) -> bool:
    if type_name == "any":
        return True
    if type_name == "string":
        return isinstance(value, str)
    if type_name == "number":
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    if type_name == "boolean":
        return isinstance(value, bool)
    if type_name == "list":
        return isinstance(value, (list, tuple))
    if type_name == "dict":
        return isinstance(value, dict)
    return True


def _overlay_id(overlay: ValidatedOverlay, index: int) -> str:
    patch_name = overlay.patch.get("name") if isinstance(overlay.patch, Mapping) else None
    if isinstance(patch_name, str) and patch_name:
        return patch_name
    return f"overlay[{index}]@{overlay.target}"


def _overlay_paths(index: int, overlay: ValidatedOverlay) -> tuple[str, str]:
    return (f"overlays[{index}]", f"overlays.{overlay.target}.{index}")


def _baseline_metadata(stage: ValidatedStage) -> ExpandedMetadata:
    if stage.metadata is None:
        return ExpandedMetadata(
            values={},
            origin=ExpansionOrigin(
                ast_path=f"stages[{stage.index}].metadata",
                semantic_path=f"stages.{stage.name}.metadata",
            ),
        )
    return ExpandedMetadata(
        values=dict(stage.metadata.values),
        origin=ExpansionOrigin(
            ast_path=f"stages[{stage.index}].metadata",
            semantic_path=f"stages.{stage.name}.metadata",
        ),
    )


def _baseline_stage(stage: ValidatedStage) -> ExpandedStage:
    return ExpandedStage(
        name=stage.name,
        type=stage.type,
        config=dict(stage.config),
        metadata=_baseline_metadata(stage),
        origin=ExpansionOrigin(
            ast_path=f"stages[{stage.index}]",
            semantic_path=f"stages.{stage.name}",
            overlays=(),
            expansions=(),
            inherited_from=(),
        ),
        index=stage.index,
        source_order=stage.source_order,
    )


def _coerce_config_patch(overlay: ValidatedOverlay) -> dict[str, Any]:
    patch = dict(overlay.patch)
    if isinstance(patch.get("config"), dict):
        return dict(patch["config"])
    return {k: v for k, v in patch.items() if k != "metadata"}


def _coerce_metadata_patch(overlay: ValidatedOverlay) -> dict[str, Any]:
    values: dict[str, Any] = {}
    patch = dict(overlay.patch)
    patch_meta = patch.get("metadata")
    if isinstance(patch_meta, dict):
        values.update(patch_meta)
    if overlay.metadata is not None:
        values.update(dict(overlay.metadata.values))
    return values


class OverlayApplicationPass:
    name = "overlay_application"

    def run(self, ctx: ExpansionContext) -> None:
        stage_by_name = {stage.name: stage for stage in ctx.validated.stages}

        # Rebuild deterministic baseline so overlays always apply to a known base.
        ctx.stage_index = {
            stage.name: _baseline_stage(stage)
            for stage in sorted(ctx.validated.stages, key=lambda s: (s.index, s.name))
        }

        overlays = [
            _OverlayDescriptor(index=i, identifier=_overlay_id(ov, i), overlay=ov)
            for i, ov in enumerate(ctx.validated.overlays)
        ]
        overlays.sort(
            key=lambda desc: (
                desc.overlay.target,
                desc.identifier,
                _overlay_fingerprint(desc.overlay),
            )
        )

        if not overlays:
            return

        applied_config_by_stage: dict[str, dict[str, tuple[Any, str]]] = {}
        applied_meta_by_stage: dict[str, dict[str, tuple[Any, str]]] = {}

        for apply_index, desc in enumerate(overlays):
            overlay = desc.overlay
            ast_path, semantic_path = _overlay_paths(apply_index, overlay)

            base_validated = stage_by_name.get(overlay.target)
            if base_validated is None:
                ctx.add_error(
                    ExpansionReferenceError(
                        code="SCENA_OVERLAY_UNKNOWN_TARGET",
                        message=f"Overlay target '{overlay.target}' does not exist",
                        reference=overlay.target,
                        ast_path=ast_path,
                        semantic_path=semantic_path,
                    )
                )
                continue

            if base_validated.type not in _ALLOWED_OVERLAY_TARGET_TYPES:
                ctx.add_error(
                    ExpansionSchemaError(
                        code="SCENA_OVERLAY_INVALID_TARGET_TYPE",
                        message=(
                            f"Overlay target '{overlay.target}' has invalid type "
                            f"'{base_validated.type}'"
                        ),
                        field="type",
                        ast_path=ast_path,
                        semantic_path=semantic_path,
                    )
                )
                continue

            current_stage = ctx.get_stage(base_validated.name)
            if current_stage is None:
                current_stage = _baseline_stage(base_validated)

            next_config, cfg_fields = self._apply_config_patch(
                ctx=ctx,
                stage=current_stage,
                validated_stage=base_validated,
                overlay_desc=desc,
                overlay_index=apply_index,
                applied_config=applied_config_by_stage.setdefault(base_validated.name, {}),
            )
            next_metadata, meta_fields = self._apply_metadata_patch(
                ctx=ctx,
                stage=current_stage,
                validated_stage=base_validated,
                overlay_desc=desc,
                overlay_index=apply_index,
                applied_metadata=applied_meta_by_stage.setdefault(base_validated.name, {}),
            )

            origin = ExpansionOrigin(
                ast_path=current_stage.origin.ast_path,
                semantic_path=current_stage.origin.semantic_path,
                overlays=tuple(current_stage.origin.overlays) + (desc.identifier,),
                expansions=current_stage.origin.expansions,
                inherited_from=current_stage.origin.inherited_from,
            )

            updated_stage = ExpandedStage(
                name=current_stage.name,
                type=current_stage.type,
                config=next_config,
                metadata=next_metadata,
                origin=origin,
                index=current_stage.index,
                source_order=current_stage.source_order,
            )
            ctx.set_stage(updated_stage)

            ctx.add_trace(
                OverlayApplicationTrace(
                    kind="overlay_application",
                    overlay_name=desc.identifier,
                    target_stage=current_stage.name,
                    target_path=current_stage.origin.semantic_path or f"stages.{current_stage.name}",
                    details={
                        "config_fields": sorted(cfg_fields),
                        "metadata_fields": sorted(meta_fields),
                    },
                )
            )

    def _apply_config_patch(
        self,
        *,
        ctx: ExpansionContext,
        stage: ExpandedStage,
        validated_stage: ValidatedStage,
        overlay_desc: _OverlayDescriptor,
        overlay_index: int,
        applied_config: dict[str, tuple[Any, str]],
    ) -> tuple[dict[str, Any], set[str]]:
        patch = _coerce_config_patch(overlay_desc.overlay)
        if not patch:
            return dict(stage.config), set()

        schema = dict(validated_stage.schema or {})
        properties = schema.get("properties", {}) if isinstance(schema.get("properties"), dict) else {}
        additional = bool(schema.get("additionalProperties", False))
        immutable_fields = set(schema.get("immutable_fields", []))

        result = dict(stage.config)
        touched: set[str] = set()
        ast_path, semantic_path = _overlay_paths(overlay_index, overlay_desc.overlay)

        for key, value in patch.items():
            field_schema = properties.get(key)
            if key not in properties and not additional:
                ctx.add_error(
                    ExpansionSchemaError(
                        code="SCENA_OVERLAY_CONFIG_UNKNOWN_FIELD",
                        message=f"Overlay config field '{key}' is not allowed",
                        field=key,
                        ast_path=ast_path,
                        semantic_path=semantic_path,
                    )
                )
                continue
            if key not in properties and additional:
                ctx.add_error(
                    ExpansionSchemaError(
                        code="SCENA_OVERLAY_CONFIG_UNKNOWN_FIELD",
                        message=f"Overlay config field '{key}' is not declared in schema",
                        severity="warning",
                        field=key,
                        ast_path=ast_path,
                        semantic_path=semantic_path,
                    )
                )

            if key in immutable_fields:
                ctx.add_error(
                    ExpansionSchemaError(
                        code="SCENA_OVERLAY_CONFIG_IMMUTABLE_FIELD",
                        message=f"Overlay cannot patch immutable config field '{key}'",
                        field=key,
                        ast_path=ast_path,
                        semantic_path=semantic_path,
                    )
                )
                continue

            expected_type = field_schema.get("type") if isinstance(field_schema, dict) else None
            if isinstance(expected_type, str) and not _type_matches(value, expected_type):
                ctx.add_error(
                    ExpansionSchemaError(
                        code="SCENA_OVERLAY_CONFIG_TYPE_MISMATCH",
                        message=(
                            f"Overlay config field '{key}' expects type '{expected_type}' "
                            f"but received '{type(value).__name__}'"
                        ),
                        field=key,
                        ast_path=ast_path,
                        semantic_path=semantic_path,
                    )
                )
                continue
            if isinstance(expected_type, list):
                allowed_types = [t for t in expected_type if isinstance(t, str)]
                if allowed_types and not any(_type_matches(value, t) for t in allowed_types):
                    ctx.add_error(
                        ExpansionSchemaError(
                            code="SCENA_OVERLAY_CONFIG_TYPE_MISMATCH",
                            message=(
                                f"Overlay config field '{key}' expects one of "
                                f"{allowed_types} but received '{type(value).__name__}'"
                            ),
                            field=key,
                            ast_path=ast_path,
                            semantic_path=semantic_path,
                        )
                    )
                    continue

            if key in applied_config:
                prev_value, prev_source = applied_config[key]
                if prev_value != value:
                    ctx.add_error(
                        ExpansionConflictError(
                            code="SCENA_OVERLAY_CONFLICT",
                            message=f"Overlay conflict on config field '{key}'",
                            field=key,
                            sources=(prev_source, overlay_desc.identifier),
                            ast_path=ast_path,
                            semantic_path=semantic_path,
                        )
                    )
                    continue

            result[key] = value
            applied_config[key] = (value, overlay_desc.identifier)
            touched.add(key)

        return result, touched

    def _apply_metadata_patch(
        self,
        *,
        ctx: ExpansionContext,
        stage: ExpandedStage,
        validated_stage: ValidatedStage,
        overlay_desc: _OverlayDescriptor,
        overlay_index: int,
        applied_metadata: dict[str, tuple[Any, str]],
    ) -> tuple[ExpandedMetadata, set[str]]:
        patch = _coerce_metadata_patch(overlay_desc.overlay)
        if not patch:
            return stage.metadata, set()

        stage_schema = dict(validated_stage.schema or {})
        metadata_schema: Mapping[str, Any] = {}
        if isinstance(stage_schema.get("metadata_schema"), dict):
            metadata_schema = stage_schema["metadata_schema"]
        elif isinstance(validated_stage.metadata, ValidatedMetadata) and isinstance(validated_stage.metadata.schema, Mapping):
            metadata_schema = validated_stage.metadata.schema

        properties = (
            metadata_schema.get("properties", {})
            if isinstance(metadata_schema.get("properties"), dict)
            else {}
        )
        additional = bool(metadata_schema.get("additionalProperties", False)) if metadata_schema else False

        non_overridable = set(metadata_schema.get("non_overridable_fields", [])) if metadata_schema else set()
        for key, schema in properties.items():
            if isinstance(schema, dict) and schema.get("overridable") is False:
                non_overridable.add(key)

        result = dict(stage.metadata.values)
        touched: set[str] = set()
        ast_path, semantic_path = _overlay_paths(overlay_index, overlay_desc.overlay)

        for key, value in patch.items():
            field_schema = properties.get(key)
            if metadata_schema and key not in properties and not additional:
                ctx.add_error(
                    ExpansionMetadataError(
                        code="SCENA_OVERLAY_METADATA_UNKNOWN_FIELD",
                        message=f"Overlay metadata field '{key}' is not allowed",
                        metadata_type="overlay.metadata",
                        ast_path=ast_path,
                        semantic_path=semantic_path,
                    )
                )
                continue

            if metadata_schema and key in non_overridable and key in result and result[key] != value:
                ctx.add_error(
                    ExpansionConflictError(
                        code="SCENA_OVERLAY_CONFLICT",
                        message=f"Overlay metadata field '{key}' is not overridable",
                        field=key,
                        sources=(applied_metadata.get(key, (None, "stage"))[1], overlay_desc.identifier),
                        ast_path=ast_path,
                        semantic_path=semantic_path,
                    )
                )
                continue

            expected_type = field_schema.get("type") if isinstance(field_schema, dict) else None
            if isinstance(expected_type, str) and not _type_matches(value, expected_type):
                ctx.add_error(
                    ExpansionMetadataError(
                        code="SCENA_OVERLAY_METADATA_TYPE_MISMATCH",
                        message=(
                            f"Overlay metadata field '{key}' expects type '{expected_type}' "
                            f"but received '{type(value).__name__}'"
                        ),
                        metadata_type="overlay.metadata",
                        ast_path=ast_path,
                        semantic_path=semantic_path,
                    )
                )
                continue
            if isinstance(expected_type, list):
                allowed_types = [t for t in expected_type if isinstance(t, str)]
                if allowed_types and not any(_type_matches(value, t) for t in allowed_types):
                    ctx.add_error(
                        ExpansionMetadataError(
                            code="SCENA_OVERLAY_METADATA_TYPE_MISMATCH",
                            message=(
                                f"Overlay metadata field '{key}' expects one of "
                                f"{allowed_types} but received '{type(value).__name__}'"
                            ),
                            metadata_type="overlay.metadata",
                            ast_path=ast_path,
                            semantic_path=semantic_path,
                        )
                    )
                    continue

            if key in applied_metadata:
                prev_value, prev_source = applied_metadata[key]
                if prev_value != value:
                    ctx.add_error(
                        ExpansionConflictError(
                            code="SCENA_OVERLAY_CONFLICT",
                            message=f"Overlay conflict on metadata field '{key}'",
                            field=key,
                            sources=(prev_source, overlay_desc.identifier),
                            ast_path=ast_path,
                            semantic_path=semantic_path,
                        )
                    )
                    continue

            result[key] = value
            applied_metadata[key] = (value, overlay_desc.identifier)
            touched.add(key)

        metadata_origin = ExpansionOrigin(
            ast_path=stage.metadata.origin.ast_path,
            semantic_path=stage.metadata.origin.semantic_path,
            overlays=tuple(stage.origin.overlays) + (overlay_desc.identifier,),
            expansions=stage.metadata.origin.expansions,
            inherited_from=stage.metadata.origin.inherited_from,
        )
        return ExpandedMetadata(values=result, origin=metadata_origin), touched


__all__ = ["OverlayApplicationPass"]
