"""Metadata resolution pass for X.5.2.5."""

from __future__ import annotations

from typing import Any, Mapping

from chorais.scena.expansion.context import ExpansionContext
from chorais.scena.expansion.errors import (
    ExpansionConflictError,
    ExpansionMetadataError,
    ExpansionSchemaError,
)
from chorais.scena.expansion.model import ExpandedMetadata, ExpandedStage, ExpandedTransition, ExpansionOrigin
from chorais.scena.expansion.trace import TraceEvent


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


def _registry_lookup_schema(ctx: ExpansionContext, candidates: list[str]) -> dict[str, Any] | None:
    if ctx.registry is None:
        return None
    for key in candidates:
        try:
            payload = ctx.registry.get(key)
        except Exception:
            continue
        if isinstance(payload, Mapping):
            if isinstance(payload.get("metadata_schema"), Mapping):
                return dict(payload["metadata_schema"])
            return dict(payload)
    return None


def _cycle_nodes_from_state(ctx: ExpansionContext) -> set[str]:
    nodes: set[str] = set()
    for bucket in ("stage_cycles", "inheritance_cycles"):
        for path in ctx.cycle_state.get(bucket, []):
            if not isinstance(path, str):
                continue
            parts = [part.strip() for part in path.split("->")]
            for part in parts:
                if part:
                    nodes.add(part)
    return nodes


class MetadataResolutionPass:
    name = "metadata_resolution"

    def run(self, ctx: ExpansionContext) -> None:
        cycle_nodes = _cycle_nodes_from_state(ctx)

        self._resolve_scena_metadata(ctx)

        validated_stage_map = {stage.name: stage for stage in ctx.validated.stages}
        for stage_name in sorted(ctx.stage_index.keys()):
            stage = ctx.stage_index[stage_name]
            schema = self._resolve_stage_schema(ctx, stage_name, validated_stage_map.get(stage_name))
            updated = self._resolve_stage_metadata(
                ctx=ctx,
                stage=stage,
                schema=schema,
                cycle_tainted=stage_name in cycle_nodes,
            )
            ctx.set_stage(updated)

        validated_transition_map = {
            (trans.from_, trans.to): trans for trans in ctx.validated.transitions
        }
        for key in sorted(ctx.transition_index.keys()):
            transition = ctx.transition_index[key]
            schema = self._resolve_transition_schema(ctx, key, validated_transition_map.get(key))
            updated = self._resolve_transition_metadata(
                ctx=ctx,
                transition=transition,
                schema=schema,
                cycle_tainted=key[0] in cycle_nodes or key[1] in cycle_nodes,
            )
            ctx.set_transition(updated)

    def _resolve_scena_schema(self, ctx: ExpansionContext) -> dict[str, Any] | None:
        if ctx.validated.metadata and isinstance(ctx.validated.metadata.schema, Mapping):
            return dict(ctx.validated.metadata.schema)
        schema = _registry_lookup_schema(ctx, ["scena.metadata", "metadata", "scena"])
        if schema is None:
            ctx.add_error(
                ExpansionSchemaError(
                    code="SCENA_METADATA_SCHEMA_NOT_FOUND",
                    message="Scena metadata schema was not found",
                    semantic_path="scena.metadata",
                )
            )
        return schema

    def _resolve_stage_schema(
        self,
        ctx: ExpansionContext,
        stage_name: str,
        validated_stage: Any,
    ) -> dict[str, Any] | None:
        if validated_stage and isinstance(validated_stage.schema, Mapping):
            stage_schema = dict(validated_stage.schema)
            if isinstance(stage_schema.get("metadata_schema"), Mapping):
                return dict(stage_schema["metadata_schema"])
        if validated_stage and validated_stage.metadata and isinstance(validated_stage.metadata.schema, Mapping):
            return dict(validated_stage.metadata.schema)

        stage = ctx.stage_index.get(stage_name)
        stage_type = stage.type if stage is not None else None
        candidates = []
        if stage_type:
            candidates.extend([f"{stage_type}.metadata", stage_type])
        candidates.extend(["stage.metadata", "metadata"])
        schema = _registry_lookup_schema(ctx, candidates)
        if schema is None:
            ctx.add_error(
                ExpansionSchemaError(
                    code="SCENA_METADATA_SCHEMA_NOT_FOUND",
                    message=f"Stage metadata schema was not found for '{stage_name}'",
                    semantic_path=f"stages.{stage_name}.metadata",
                )
            )
        return schema

    def _resolve_transition_schema(
        self,
        ctx: ExpansionContext,
        key: tuple[str, str],
        validated_transition: Any,
    ) -> dict[str, Any] | None:
        if validated_transition and validated_transition.metadata and isinstance(validated_transition.metadata.schema, Mapping):
            return dict(validated_transition.metadata.schema)

        schema = _registry_lookup_schema(ctx, ["transition.metadata", "transitions.metadata", "transition", "metadata"])
        if schema is None:
            ctx.add_error(
                ExpansionSchemaError(
                    code="SCENA_METADATA_SCHEMA_NOT_FOUND",
                    message=f"Transition metadata schema was not found for '{key[0]}->{key[1]}'",
                    semantic_path=f"transitions.{key[0]}->{key[1]}.metadata",
                )
            )
        return schema

    def _resolve_scena_metadata(self, ctx: ExpansionContext) -> None:
        schema = self._resolve_scena_schema(ctx)
        base = dict(ctx.scena_metadata.values) if ctx.scena_metadata else {}
        defaults = {}
        if ctx.validated.metadata:
            raw = dict(ctx.validated.metadata.values)
            if isinstance(raw.get("metadata_defaults"), Mapping):
                defaults = dict(raw["metadata_defaults"])

        merged, sources = self._merge_layers(
            ctx=ctx,
            target_path="scena.metadata",
            schema=schema,
            layers=[("scena.defaults", defaults), ("scena.explicit", base)],
        )
        origin = ctx.scena_metadata.origin if ctx.scena_metadata else ExpansionOrigin(
            ast_path="scena.metadata",
            semantic_path="scena.metadata",
        )
        ctx.scena_metadata = ExpandedMetadata(values=merged, origin=origin)
        ctx.add_trace(
            TraceEvent(
                kind="metadata_resolution",
                target_path="scena.metadata",
                details={"sources": sources, "final_keys": sorted(merged.keys())},
            )
        )

    def _resolve_stage_metadata(
        self,
        *,
        ctx: ExpansionContext,
        stage: ExpandedStage,
        schema: dict[str, Any] | None,
        cycle_tainted: bool,
    ) -> ExpandedStage:
        root_defaults = dict(ctx.validated.metadata.values) if ctx.validated.metadata else {}
        stage_defaults = root_defaults.get("stage_defaults_metadata")
        defaults_layer = dict(stage_defaults) if isinstance(stage_defaults, Mapping) else {}
        explicit_layer = dict(stage.metadata.values)

        merged, sources = self._merge_layers(
            ctx=ctx,
            target_path=stage.origin.semantic_path + ".metadata" if stage.origin.semantic_path else f"stages.{stage.name}.metadata",
            schema=schema,
            layers=[("scena.defaults", defaults_layer), ("stage.explicit", explicit_layer)],
        )

        if cycle_tainted:
            ctx.add_error(
                ExpansionMetadataError(
                    code="SCENA_METADATA_CYCLE_TAINTED",
                    message=f"Metadata resolved for cycle-tainted stage '{stage.name}'",
                    metadata_type="stage",
                    semantic_path=stage.origin.semantic_path,
                    severity="warning",
                )
            )

        updated = ExpandedStage(
            name=stage.name,
            type=stage.type,
            config=dict(stage.config),
            metadata=ExpandedMetadata(values=merged, origin=stage.metadata.origin),
            origin=stage.origin,
            index=stage.index,
            source_order=stage.source_order,
        )
        ctx.add_trace(
            TraceEvent(
                kind="metadata_resolution",
                target_path=stage.origin.semantic_path or f"stages.{stage.name}",
                details={"sources": sources, "final_keys": sorted(merged.keys())},
            )
        )
        return updated

    def _resolve_transition_metadata(
        self,
        *,
        ctx: ExpansionContext,
        transition: ExpandedTransition,
        schema: dict[str, Any] | None,
        cycle_tainted: bool,
    ) -> ExpandedTransition:
        root_defaults = dict(ctx.validated.metadata.values) if ctx.validated.metadata else {}
        trans_defaults = root_defaults.get("transition_defaults_metadata")
        defaults_layer = dict(trans_defaults) if isinstance(trans_defaults, Mapping) else {}
        explicit_layer = dict(transition.metadata.values)

        merged, sources = self._merge_layers(
            ctx=ctx,
            target_path=transition.origin.semantic_path + ".metadata" if transition.origin.semantic_path else f"transitions.{transition.from_}->{transition.to}.metadata",
            schema=schema,
            layers=[("scena.defaults", defaults_layer), ("transition.explicit", explicit_layer)],
        )

        if cycle_tainted:
            ctx.add_error(
                ExpansionMetadataError(
                    code="SCENA_METADATA_CYCLE_TAINTED",
                    message=(
                        f"Metadata resolved for cycle-tainted transition "
                        f"'{transition.from_}->{transition.to}'"
                    ),
                    metadata_type="transition",
                    semantic_path=transition.origin.semantic_path,
                    severity="warning",
                )
            )

        updated = ExpandedTransition(
            from_=transition.from_,
            to=transition.to,
            condition=transition.condition,
            kind=transition.kind,
            metadata=ExpandedMetadata(values=merged, origin=transition.metadata.origin),
            origin=transition.origin,
            index=transition.index,
            source_order=transition.source_order,
        )
        ctx.add_trace(
            TraceEvent(
                kind="metadata_resolution",
                target_path=transition.origin.semantic_path or f"transitions.{transition.from_}->{transition.to}",
                details={"sources": sources, "final_keys": sorted(merged.keys())},
            )
        )
        return updated

    def _merge_layers(
        self,
        *,
        ctx: ExpansionContext,
        target_path: str,
        schema: dict[str, Any] | None,
        layers: list[tuple[str, dict[str, Any]]],
    ) -> tuple[dict[str, Any], list[str]]:
        result: dict[str, Any] = {}
        provenance: dict[str, str] = {}
        sources: list[str] = []

        properties = schema.get("properties", {}) if isinstance(schema, Mapping) else {}
        properties = properties if isinstance(properties, Mapping) else {}
        additional = bool(schema.get("additionalProperties", False)) if isinstance(schema, Mapping) else True
        required = schema.get("required", []) if isinstance(schema, Mapping) else []
        required = required if isinstance(required, list) else []
        defaults = schema.get("defaults", {}) if isinstance(schema, Mapping) else {}
        defaults = defaults if isinstance(defaults, Mapping) else {}

        non_overridable = set(schema.get("non_overridable_fields", [])) if isinstance(schema, Mapping) else set()
        if isinstance(properties, Mapping):
            for key, field_schema in properties.items():
                if isinstance(field_schema, Mapping) and field_schema.get("overridable") is False:
                    non_overridable.add(str(key))

        for source_name, layer in layers:
            if not layer:
                continue
            sources.append(source_name)
            for key in sorted(layer.keys()):
                value = layer[key]
                field_schema = properties.get(key) if isinstance(properties, Mapping) else None

                if isinstance(schema, Mapping) and key not in properties and not additional:
                    ctx.add_error(
                        ExpansionMetadataError(
                            code="SCENA_METADATA_UNKNOWN_FIELD",
                            message=f"Unknown metadata field '{key}'",
                            metadata_type="metadata",
                            semantic_path=target_path,
                        )
                    )
                    continue
                if isinstance(schema, Mapping) and key not in properties and additional:
                    ctx.add_error(
                        ExpansionMetadataError(
                            code="SCENA_METADATA_UNKNOWN_FIELD",
                            message=f"Metadata field '{key}' allowed via additionalProperties",
                            metadata_type="metadata",
                            semantic_path=target_path,
                            severity="warning",
                        )
                    )

                expected = field_schema.get("type") if isinstance(field_schema, Mapping) else None
                if isinstance(expected, str) and not _type_matches(value, expected):
                    ctx.add_error(
                        ExpansionMetadataError(
                            code="SCENA_METADATA_TYPE_MISMATCH",
                            message=(
                                f"Metadata field '{key}' expects '{expected}' "
                                f"but got '{type(value).__name__}'"
                            ),
                            metadata_type="metadata",
                            semantic_path=target_path,
                        )
                    )
                    continue

                if key in result and result[key] != value and key in non_overridable:
                    prev_source = provenance.get(key, "unknown")
                    conflict_code = (
                        "SCENA_METADATA_INHERITANCE_CONFLICT"
                        if "inherit" in prev_source or "defaults" in prev_source
                        else "SCENA_METADATA_OVERRIDE_CONFLICT"
                    )
                    ctx.add_error(
                        ExpansionConflictError(
                            code=conflict_code,
                            message=f"Metadata field '{key}' is non-overridable",
                            field=key,
                            sources=(prev_source, source_name),
                            semantic_path=target_path,
                        )
                    )
                    continue

                result[key] = value
                provenance[key] = source_name

        for key in sorted(defaults.keys()):
            if key not in result:
                result[key] = defaults[key]

        if isinstance(properties, Mapping):
            for key in sorted(properties.keys()):
                field_schema = properties.get(key)
                if key not in result and isinstance(field_schema, Mapping) and "default" in field_schema:
                    result[key] = field_schema["default"]

        for key in sorted(required):
            if key not in result:
                default_from_property = None
                field_schema = properties.get(key) if isinstance(properties, Mapping) else None
                if isinstance(field_schema, Mapping) and "default" in field_schema:
                    default_from_property = field_schema["default"]
                if default_from_property is not None:
                    result[key] = default_from_property
                else:
                    ctx.add_error(
                        ExpansionMetadataError(
                            code="SCENA_METADATA_REQUIRED_FIELD_MISSING",
                            message=f"Required metadata field '{key}' is missing",
                            metadata_type="metadata",
                            semantic_path=target_path,
                        )
                    )

        return ({k: result[k] for k in sorted(result.keys())}, sources)


__all__ = ["MetadataResolutionPass"]
