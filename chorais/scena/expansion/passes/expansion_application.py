"""Expansion application pass for X.5.2.2."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Mapping

from chorais.scena.expansion.context import ExpansionContext
from chorais.scena.expansion.errors import (
    ExpansionConflictError,
    ExpansionCycleError,
    ExpansionMetadataError,
    ExpansionReferenceError,
    ExpansionSchemaError,
)
from chorais.scena.expansion.model import ExpandedMetadata, ExpandedStage, ExpandedTransition, ExpansionOrigin
from chorais.scena.expansion.trace import ExpansionApplicationTrace
from chorais.scena.validated import ValidatedExpansion, ValidatedScena, ValidatedStage

_ALLOWED_EXPANSION_TARGET_TYPES = {"provider", "memory", "persona", "cluster"}


@dataclass(frozen=True)
class ExpansionApplicationSite:
    target_stage_name: str
    expansion_name: str
    parameters: dict[str, Any]
    ast_path: str | None
    semantic_path: str | None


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


def _site_sort_key(site: ExpansionApplicationSite) -> tuple[str, str, str, str]:
    return (
        site.target_stage_name,
        site.expansion_name,
        site.ast_path or "",
        site.semantic_path or "",
    )


def _sort_nested(value: Any) -> Any:
    if isinstance(value, Mapping):
        return {k: _sort_nested(value[k]) for k in sorted(value.keys(), key=lambda i: str(i))}
    if isinstance(value, list):
        return [_sort_nested(item) for item in value]
    if isinstance(value, tuple):
        return [_sort_nested(item) for item in value]
    return value


def _site_identity(site: ExpansionApplicationSite) -> tuple[str, str, str, str, str]:
    return (
        site.target_stage_name,
        site.expansion_name,
        site.ast_path or "",
        site.semantic_path or "",
        repr(_sort_nested(site.parameters)),
    )


def _substitute(value: Any, params: Mapping[str, Any]) -> Any:
    if isinstance(value, str):
        rendered = value
        for key in sorted(params.keys()):
            token = "${" + key + "}"
            if token in rendered:
                rendered = rendered.replace(token, str(params[key]))
        if rendered.startswith("${") and rendered.endswith("}"):
            direct = rendered[2:-1]
            if direct in params:
                return params[direct]
        return rendered
    if isinstance(value, dict):
        return {k: _substitute(v, params) for k, v in sorted(value.items(), key=lambda item: item[0])}
    if isinstance(value, list):
        return [_substitute(v, params) for v in value]
    if isinstance(value, tuple):
        return tuple(_substitute(v, params) for v in value)
    return value


def _site_paths(stage: ValidatedStage, expansion_name: str, occurrence: int) -> tuple[str, str]:
    return (
        f"stages.{stage.name}.uses.{expansion_name}[{occurrence}]",
        f"stages.{stage.name}.uses.{expansion_name}[{occurrence}]",
    )


class ExpansionApplicationPass:
    name = "expansion_application"

    def run(self, ctx: ExpansionContext) -> None:
        expansion_index = {exp.name: exp for exp in ctx.validated.expansions}
        stage_specs = {stage.name: stage for stage in ctx.validated.stages}
        app_counts: dict[tuple[str, str], int] = {}
        touched_config: dict[str, dict[str, tuple[Any, str]]] = {}
        touched_metadata: dict[str, dict[str, tuple[Any, str]]] = {}

        processed_sites: set[tuple[str, str, str, str, str]] = set()
        while True:
            sites = self._find_expansion_sites(ctx, processed_sites)
            if not sites:
                break

            sites.sort(key=_site_sort_key)

            progressed = False
            for site in sites:
                processed_sites.add(_site_identity(site))

                expansion = expansion_index.get(site.expansion_name)
                if expansion is None:
                    ctx.add_error(
                        ExpansionReferenceError(
                            code="SCENA_EXPANSION_UNKNOWN",
                            message=f"Expansion '{site.expansion_name}' was not found",
                            reference=site.expansion_name,
                            ast_path=site.ast_path,
                            semantic_path=site.semantic_path,
                        )
                    )
                    continue

                base_stage = ctx.get_stage(site.target_stage_name)
                if base_stage is None:
                    ctx.add_error(
                        ExpansionReferenceError(
                            code="SCENA_EXPANSION_TARGET_MISSING",
                            message=f"Expansion target stage '{site.target_stage_name}' is missing",
                            reference=site.target_stage_name,
                            ast_path=site.ast_path,
                            semantic_path=site.semantic_path,
                        )
                    )
                    continue

                # Nested recursion guard: block recursive re-application on expansion-generated stages,
                # but allow explicit repeated uses on original validated stages.
                if site.expansion_name in base_stage.origin.expansions and bool(base_stage.origin.inherited_from):
                    path_nodes = list(base_stage.origin.expansions) + [site.expansion_name]
                    ctx.add_error(
                        ExpansionCycleError(
                            code="SCENA_EXPANSION_CYCLE_NESTED",
                            message=(
                                f"Nested expansion cycle detected while applying '{site.expansion_name}' "
                                f"to stage '{site.target_stage_name}'"
                            ),
                            cycle_paths=(" -> ".join(path_nodes),),
                            ast_path=site.ast_path,
                            semantic_path=site.semantic_path,
                        )
                    )
                    continue

                validated_stage = stage_specs.get(site.target_stage_name)
                if base_stage.type not in _ALLOWED_EXPANSION_TARGET_TYPES:
                    code = (
                        "SCENA_EXPANSION_INVALID_TARGET_TYPE"
                        if validated_stage is not None
                        else "SCENA_EXPANSION_INVALID_NESTED_TARGET"
                    )
                    ctx.add_error(
                        ExpansionSchemaError(
                            code=code,
                            message=(
                                f"Expansion '{site.expansion_name}' cannot target stage type "
                                f"'{base_stage.type}'"
                            ),
                            field="type",
                            ast_path=site.ast_path,
                            semantic_path=site.semantic_path,
                        )
                    )
                    continue

                app_key = (site.target_stage_name, site.expansion_name)
                app_counts[app_key] = app_counts.get(app_key, 0) + 1
                app_index = app_counts[app_key]

                updated_target = self._apply_target_modifications(
                    ctx=ctx,
                    expansion=expansion,
                    site=site,
                    validated_stage=validated_stage,
                    base_stage=base_stage,
                    touched_config=touched_config.setdefault(site.target_stage_name, {}),
                    touched_metadata=touched_metadata.setdefault(site.target_stage_name, {}),
                )
                ctx.set_stage(updated_target)

                chain = tuple(base_stage.origin.expansions) + (expansion.name,)
                instantiated_stages = self._instantiate_body_stages(
                    ctx=ctx,
                    expansion=expansion,
                    site=site,
                    app_index=app_index,
                    expansion_chain=chain,
                )
                instantiated_transitions = self._instantiate_body_transitions(
                    ctx=ctx,
                    expansion=expansion,
                    site=site,
                    stage_name_map=instantiated_stages,
                    expansion_chain=chain,
                )

                ctx.add_trace(
                    ExpansionApplicationTrace(
                        kind="expansion_application",
                        expansion_name=site.expansion_name,
                        target_stage=site.target_stage_name,
                        target_path=site.semantic_path or f"stages.{site.target_stage_name}",
                        details={
                            "nested": bool(base_stage.origin.expansions),
                            "parameters": dict(site.parameters),
                            "instantiated_stages": [instantiated_stages[k] for k in sorted(instantiated_stages.keys())],
                            "instantiated_transitions": sorted(instantiated_transitions),
                        },
                    )
                )
                progressed = True

            if not progressed:
                break

    def _find_expansion_sites(
        self,
        ctx: ExpansionContext,
        processed_sites: set[tuple[str, str, str, str, str]],
    ) -> list[ExpansionApplicationSite]:
        sites: list[ExpansionApplicationSite] = []

        # Keep original behavior for missing-target diagnostics by scanning validated declarations,
        # even when a stage is absent from the mutable expansion index.
        for validated_stage in sorted(ctx.validated.stages, key=lambda stage: (stage.name, stage.index)):
            config = dict(validated_stage.config)
            uses_seen: dict[str, int] = {}

            def _append_validated_site(expansion_name: str, params: Mapping[str, Any] | None = None) -> None:
                occurrence = uses_seen.get(expansion_name, 0)
                uses_seen[expansion_name] = occurrence + 1
                site = ExpansionApplicationSite(
                    target_stage_name=validated_stage.name,
                    expansion_name=expansion_name,
                    parameters=dict(params) if isinstance(params, Mapping) else {},
                    ast_path=f"stages[{validated_stage.index}].uses.{expansion_name}[{occurrence}]",
                    semantic_path=(
                        f"stages.{validated_stage.name}.uses.{expansion_name}[{occurrence}]"
                    ),
                )
                if _site_identity(site) not in processed_sites:
                    sites.append(site)

            direct_name = config.get("expansion")
            if isinstance(direct_name, str) and direct_name:
                params = config.get("expansion_params") if isinstance(config.get("expansion_params"), Mapping) else {}
                _append_validated_site(direct_name, params)

            uses = config.get("uses")
            if isinstance(uses, str):
                _append_validated_site(uses)
            elif isinstance(uses, (list, tuple)):
                for use in uses:
                    if isinstance(use, str):
                        _append_validated_site(use)
                    elif isinstance(use, Mapping):
                        name = use.get("expansion") or use.get("name")
                        params = use.get("parameters") or use.get("params") or {}
                        if isinstance(name, str) and name:
                            _append_validated_site(name, params if isinstance(params, Mapping) else None)

        for stage_name, stage in sorted(ctx.stage_index.items(), key=lambda item: item[0]):
            config = dict(stage.config)
            uses_seen: dict[str, int] = {}

            base_ast_path = stage.origin.ast_path or f"stages.{stage_name}"
            base_semantic_path = stage.origin.semantic_path or f"stages.{stage_name}"

            def _append_site(expansion_name: str, params: Mapping[str, Any] | None = None) -> None:
                occurrence = uses_seen.get(expansion_name, 0)
                uses_seen[expansion_name] = occurrence + 1
                site = ExpansionApplicationSite(
                    target_stage_name=stage_name,
                    expansion_name=expansion_name,
                    parameters=dict(params) if isinstance(params, Mapping) else {},
                    ast_path=f"{base_ast_path}.uses.{expansion_name}[{occurrence}]",
                    semantic_path=f"{base_semantic_path}.uses.{expansion_name}[{occurrence}]",
                )
                if _site_identity(site) not in processed_sites:
                    sites.append(site)

            direct_name = config.get("expansion")
            if isinstance(direct_name, str) and direct_name:
                params = config.get("expansion_params") if isinstance(config.get("expansion_params"), Mapping) else {}
                _append_site(direct_name, params)

            uses = config.get("uses")
            if isinstance(uses, str):
                _append_site(uses)
            elif isinstance(uses, (list, tuple)):
                for use in uses:
                    if isinstance(use, str):
                        _append_site(use)
                    elif isinstance(use, Mapping):
                        name = use.get("expansion") or use.get("name")
                        params = use.get("parameters") or use.get("params") or {}
                        if isinstance(name, str) and name:
                            _append_site(name, params if isinstance(params, Mapping) else None)
        deduped: list[ExpansionApplicationSite] = []
        seen: set[tuple[str, str, str, str, str]] = set()
        for site in sites:
            identity = _site_identity(site)
            if identity in seen:
                continue
            seen.add(identity)
            deduped.append(site)
        return deduped

    def _apply_target_modifications(
        self,
        *,
        ctx: ExpansionContext,
        expansion: ValidatedExpansion,
        site: ExpansionApplicationSite,
        validated_stage: ValidatedStage | None,
        base_stage: ExpandedStage,
        touched_config: dict[str, tuple[Any, str]],
        touched_metadata: dict[str, tuple[Any, str]],
    ) -> ExpandedStage:
        body = dict(expansion.body)
        target = body.get("target") if isinstance(body.get("target"), Mapping) else {}

        config_patch = {}
        if isinstance(body.get("config"), Mapping):
            config_patch.update(dict(body["config"]))
        if isinstance(body.get("target_config"), Mapping):
            config_patch.update(dict(body["target_config"]))
        if isinstance(target, Mapping) and isinstance(target.get("config"), Mapping):
            config_patch.update(dict(target["config"]))
        config_patch = _substitute(config_patch, site.parameters)

        metadata_patch = {}
        if isinstance(body.get("metadata"), Mapping):
            metadata_patch.update(dict(body["metadata"]))
        if isinstance(body.get("target_metadata"), Mapping):
            metadata_patch.update(dict(body["target_metadata"]))
        if isinstance(target, Mapping) and isinstance(target.get("metadata"), Mapping):
            metadata_patch.update(dict(target["metadata"]))
        metadata_patch = _substitute(metadata_patch, site.parameters)

        next_config = dict(base_stage.config)
        # Expansion macros are consumed by this pass and must not remain in expanded config.
        next_config.pop("uses", None)
        next_config.pop("expansion", None)
        next_config.pop("expansion_params", None)
        next_metadata_values = dict(base_stage.metadata.values)

        schema = dict(validated_stage.schema) if validated_stage and validated_stage.schema else {}
        properties = schema.get("properties", {}) if isinstance(schema.get("properties"), dict) else {}
        additional = bool(schema.get("additionalProperties", False))

        for field in sorted(config_patch.keys()):
            value = config_patch[field]
            field_schema = properties.get(field)
            if field not in properties and not additional:
                ctx.add_error(
                    ExpansionSchemaError(
                        code="SCENA_EXPANSION_CONFIG_UNKNOWN_FIELD",
                        message=f"Unknown expansion config field '{field}'",
                        field=field,
                        ast_path=site.ast_path,
                        semantic_path=site.semantic_path,
                    )
                )
                continue
            expected_type = field_schema.get("type") if isinstance(field_schema, Mapping) else None
            if isinstance(expected_type, str) and not _type_matches(value, expected_type):
                ctx.add_error(
                    ExpansionSchemaError(
                        code="SCENA_EXPANSION_CONFIG_TYPE_MISMATCH",
                        message=(
                            f"Expansion config field '{field}' expects '{expected_type}' "
                            f"but received '{type(value).__name__}'"
                        ),
                        field=field,
                        ast_path=site.ast_path,
                        semantic_path=site.semantic_path,
                    )
                )
                continue

            if field in touched_config and touched_config[field][0] != value:
                ctx.add_error(
                    ExpansionConflictError(
                        code="SCENA_EXPANSION_CONFIG_CONFLICT",
                        message=f"Conflicting expansion config update for field '{field}'",
                        field=field,
                        sources=(touched_config[field][1], expansion.name),
                        ast_path=site.ast_path,
                        semantic_path=site.semantic_path,
                    )
                )
                continue
            touched_config[field] = (value, expansion.name)
            next_config[field] = value

        metadata_schema = schema.get("metadata_schema", {}) if isinstance(schema.get("metadata_schema"), Mapping) else {}
        metadata_props = (
            metadata_schema.get("properties", {}) if isinstance(metadata_schema.get("properties"), Mapping) else {}
        )
        metadata_additional = bool(metadata_schema.get("additionalProperties", False)) if metadata_schema else False

        for field in sorted(metadata_patch.keys()):
            value = metadata_patch[field]
            field_schema = metadata_props.get(field)
            if metadata_schema and field not in metadata_props and not metadata_additional:
                ctx.add_error(
                    ExpansionMetadataError(
                        code="SCENA_EXPANSION_METADATA_UNKNOWN_FIELD",
                        message=f"Unknown expansion metadata field '{field}'",
                        metadata_type="expansion.metadata",
                        ast_path=site.ast_path,
                        semantic_path=site.semantic_path,
                    )
                )
                continue
            expected_type = field_schema.get("type") if isinstance(field_schema, Mapping) else None
            if isinstance(expected_type, str) and not _type_matches(value, expected_type):
                ctx.add_error(
                    ExpansionMetadataError(
                        code="SCENA_EXPANSION_METADATA_TYPE_MISMATCH",
                        message=(
                            f"Expansion metadata field '{field}' expects '{expected_type}' "
                            f"but received '{type(value).__name__}'"
                        ),
                        metadata_type="expansion.metadata",
                        ast_path=site.ast_path,
                        semantic_path=site.semantic_path,
                    )
                )
                continue

            if field in touched_metadata and touched_metadata[field][0] != value:
                ctx.add_error(
                    ExpansionConflictError(
                        code="SCENA_EXPANSION_CONFIG_CONFLICT",
                        message=f"Conflicting expansion metadata update for field '{field}'",
                        field=field,
                        sources=(touched_metadata[field][1], expansion.name),
                        ast_path=site.ast_path,
                        semantic_path=site.semantic_path,
                    )
                )
                continue
            touched_metadata[field] = (value, expansion.name)
            next_metadata_values[field] = value

        next_origin = ExpansionOrigin(
            ast_path=base_stage.origin.ast_path,
            semantic_path=base_stage.origin.semantic_path,
            overlays=base_stage.origin.overlays,
            expansions=tuple(base_stage.origin.expansions) + (expansion.name,),
            inherited_from=base_stage.origin.inherited_from,
        )
        next_metadata_origin = ExpansionOrigin(
            ast_path=base_stage.metadata.origin.ast_path,
            semantic_path=base_stage.metadata.origin.semantic_path,
            overlays=base_stage.metadata.origin.overlays,
            expansions=tuple(base_stage.metadata.origin.expansions) + (expansion.name,),
            inherited_from=base_stage.metadata.origin.inherited_from,
        )

        return ExpandedStage(
            name=base_stage.name,
            type=base_stage.type,
            config=next_config,
            metadata=ExpandedMetadata(values=next_metadata_values, origin=next_metadata_origin),
            origin=next_origin,
            index=base_stage.index,
            source_order=base_stage.source_order,
        )

    def _instantiate_body_stages(
        self,
        *,
        ctx: ExpansionContext,
        expansion: ValidatedExpansion,
        site: ExpansionApplicationSite,
        app_index: int,
        expansion_chain: tuple[str, ...],
    ) -> dict[str, str]:
        body = dict(expansion.body)
        raw_stages = body.get("stages")
        if not isinstance(raw_stages, (list, tuple)):
            return {}

        local_to_global: dict[str, str] = {}
        for index, raw in enumerate(raw_stages):
            if not isinstance(raw, Mapping):
                continue
            local_name = str(raw.get("name") or f"stage_{index}")
            concrete_name = f"{site.target_stage_name}__{expansion.name}__{app_index}__{local_name}"
            if concrete_name in ctx.stage_index:
                ctx.add_error(
                    ExpansionConflictError(
                        code="SCENA_EXPANSION_STAGE_NAME_CONFLICT",
                        message=f"Expanded stage name '{concrete_name}' already exists",
                        field=concrete_name,
                        sources=(site.target_stage_name, expansion.name),
                        ast_path=site.ast_path,
                        semantic_path=site.semantic_path,
                    )
                )
                continue

            stage_type = str(raw.get("type") or "provider")
            config = raw.get("config") if isinstance(raw.get("config"), Mapping) else {}
            metadata = raw.get("metadata") if isinstance(raw.get("metadata"), Mapping) else {}
            config = _substitute(dict(config), site.parameters)
            metadata = _substitute(dict(metadata), site.parameters)

            origin = ExpansionOrigin(
                ast_path=f"{site.ast_path}.body.stages[{index}]" if site.ast_path else None,
                semantic_path=f"{site.semantic_path}.body.stages.{local_name}" if site.semantic_path else None,
                overlays=(),
                expansions=expansion_chain,
                inherited_from=(site.target_stage_name,),
            )
            expanded = ExpandedStage(
                name=concrete_name,
                type=stage_type,
                config=config,
                metadata=ExpandedMetadata(values=metadata, origin=origin),
                origin=origin,
                index=None,
                # Expansion-body stages carry their authored position within the
                # expansion body as source_order (WU-2 §2.2 / S8).
                source_order=index,
            )
            ctx.set_stage(expanded)
            local_to_global[local_name] = concrete_name

        return local_to_global

    def _resolve_endpoint(
        self,
        endpoint: str,
        *,
        site: ExpansionApplicationSite,
        stage_name_map: Mapping[str, str],
    ) -> str:
        if endpoint in {"self", "parent", "target"}:
            return site.target_stage_name
        if endpoint in stage_name_map:
            return stage_name_map[endpoint]
        return endpoint

    def _instantiate_body_transitions(
        self,
        *,
        ctx: ExpansionContext,
        expansion: ValidatedExpansion,
        site: ExpansionApplicationSite,
        stage_name_map: Mapping[str, str],
        expansion_chain: tuple[str, ...],
    ) -> list[str]:
        body = dict(expansion.body)
        raw_transitions = body.get("transitions")
        if not isinstance(raw_transitions, (list, tuple)):
            return []

        transition_names: list[str] = []
        for index, raw in enumerate(raw_transitions):
            if not isinstance(raw, Mapping):
                continue
            from_raw = str(raw.get("from") or raw.get("from_") or "")
            to_raw = str(raw.get("to") or "")
            from_stage = self._resolve_endpoint(from_raw, site=site, stage_name_map=stage_name_map)
            to_stage = self._resolve_endpoint(to_raw, site=site, stage_name_map=stage_name_map)

            if from_stage not in ctx.stage_index or to_stage not in ctx.stage_index:
                ctx.add_error(
                    ExpansionReferenceError(
                        code="SCENA_EXPANSION_TRANSITION_ENDPOINT_UNKNOWN",
                        message=(
                            f"Unknown expansion transition endpoint '{from_raw}->{to_raw}' "
                            f"for expansion '{expansion.name}'"
                        ),
                        reference=f"{from_raw}->{to_raw}",
                        ast_path=site.ast_path,
                        semantic_path=site.semantic_path,
                    )
                )
                continue

            transition_key = (from_stage, to_stage)
            if transition_key in ctx.transition_index:
                continue

            condition = _substitute(raw.get("condition"), site.parameters)
            metadata = raw.get("metadata") if isinstance(raw.get("metadata"), Mapping) else {}
            metadata_values = _substitute(dict(metadata), site.parameters)
            origin = ExpansionOrigin(
                ast_path=f"{site.ast_path}.body.transitions[{index}]" if site.ast_path else None,
                semantic_path=f"{site.semantic_path}.body.transitions[{index}]" if site.semantic_path else None,
                overlays=(),
                expansions=expansion_chain,
                inherited_from=(site.target_stage_name,),
            )
            transition = ExpandedTransition(
                from_=from_stage,
                to=to_stage,
                condition=condition if isinstance(condition, str) or condition is None else str(condition),
                metadata=ExpandedMetadata(values=metadata_values, origin=origin),
                origin=origin,
                index=None,
                # Expansion-body transitions carry their authored position within
                # the expansion body as source_order (WU-2 §2.2 / S8).
                source_order=index,
            )
            ctx.set_transition(transition)
            transition_names.append(f"{from_stage}->{to_stage}")

        return transition_names


__all__ = ["ExpansionApplicationPass", "ExpansionApplicationSite"]
