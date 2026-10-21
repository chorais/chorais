"""Inheritance resolution pass for X.5.2.4."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Literal, Mapping

from chorais.scena.expansion.context import ExpansionContext
from chorais.scena.expansion.errors import (
    ExpansionConflictError,
    ExpansionCycleError,
    ExpansionMetadataError,
    ExpansionReferenceError,
    ExpansionSchemaError,
)
from chorais.scena.expansion.model import ExpandedMetadata, ExpandedStage, ExpandedTransition, ExpansionOrigin
from chorais.scena.expansion.trace import InheritanceTrace


@dataclass(frozen=True)
class InheritanceEdge:
    child: str
    parent: str
    kind: Literal["stage", "transition"]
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


def _rotate_to_smallest(nodes: list[str]) -> list[str]:
    if not nodes:
        return []
    min_index = min(range(len(nodes)), key=lambda idx: nodes[idx])
    return nodes[min_index:] + nodes[:min_index]


def _find_cycles(graph: dict[str, set[str]]) -> list[list[str]]:
    nodes = sorted(graph.keys())
    index = {name: idx for idx, name in enumerate(nodes)}
    seen: set[tuple[str, ...]] = set()
    cycles: list[list[str]] = []

    for start in nodes:
        start_idx = index[start]
        stack = [start]
        visiting = {start}

        def dfs(node: str) -> None:
            for nxt in sorted(graph.get(node, set())):
                if nxt not in index:
                    continue
                if index[nxt] < start_idx:
                    continue
                if nxt == start:
                    key = tuple(_rotate_to_smallest(stack.copy()))
                    if key not in seen:
                        seen.add(key)
                        cycles.append(list(key))
                    continue
                if nxt in visiting:
                    continue
                visiting.add(nxt)
                stack.append(nxt)
                dfs(nxt)
                stack.pop()
                visiting.remove(nxt)

        dfs(start)

    cycles.sort(key=lambda c: tuple(c))
    return cycles


def _cycle_paths(cycles: list[list[str]]) -> list[str]:
    return sorted(" -> ".join(c + [c[0]]) for c in cycles if c)


def _as_transition_ref(ref: tuple[str, str]) -> str:
    return f"{ref[0]}->{ref[1]}"


def _parse_transition_ref(value: str) -> tuple[str, str] | None:
    if "->" not in value:
        return None
    left, right = value.split("->", 1)
    left = left.strip()
    right = right.strip()
    if not left or not right:
        return None
    return (left, right)


class InheritanceResolutionPass:
    name = "inheritance_resolution"

    def run(self, ctx: ExpansionContext) -> None:
        stage_edges, transition_edges = self._collect_inheritance_edges(ctx)
        stage_cycles = self._detect_inheritance_cycles(ctx, stage_edges)

        self._apply_scena_defaults(ctx)
        self._resolve_stage_inheritance(ctx, stage_edges, stage_cycles)
        self._resolve_transition_inheritance(ctx, transition_edges)

    def _collect_inheritance_edges(
        self,
        ctx: ExpansionContext,
    ) -> tuple[list[InheritanceEdge], list[InheritanceEdge]]:
        stage_edges: list[InheritanceEdge] = []
        transition_edges: list[InheritanceEdge] = []

        for stage_name, stage in sorted(ctx.stage_index.items(), key=lambda item: item[0]):
            extends = stage.config.get("extends")
            if isinstance(extends, str) and extends:
                stage_edges.append(
                    InheritanceEdge(
                        child=stage_name,
                        parent=extends,
                        kind="stage",
                        ast_path=stage.origin.ast_path,
                        semantic_path=stage.origin.semantic_path,
                    )
                )
            elif isinstance(extends, (list, tuple)):
                for parent in sorted(str(item) for item in extends if isinstance(item, str) and item):
                    stage_edges.append(
                        InheritanceEdge(
                            child=stage_name,
                            parent=parent,
                            kind="stage",
                            ast_path=stage.origin.ast_path,
                            semantic_path=stage.origin.semantic_path,
                        )
                    )

        for ref, transition in sorted(ctx.transition_index.items(), key=lambda item: item[0]):
            metadata = dict(transition.metadata.values)
            parent_ref = metadata.get("extends_transition") or metadata.get("inherits_transition")
            if isinstance(parent_ref, str):
                transition_edges.append(
                    InheritanceEdge(
                        child=_as_transition_ref(ref),
                        parent=parent_ref,
                        kind="transition",
                        ast_path=transition.origin.ast_path,
                        semantic_path=transition.origin.semantic_path,
                    )
                )

        stage_edges.sort(key=lambda e: (e.kind, e.child, e.parent, e.ast_path or ""))
        transition_edges.sort(key=lambda e: (e.kind, e.child, e.parent, e.ast_path or ""))
        return stage_edges, transition_edges

    def _detect_inheritance_cycles(
        self,
        ctx: ExpansionContext,
        stage_edges: list[InheritanceEdge],
    ) -> set[str]:
        graph: dict[str, set[str]] = {name: set() for name in sorted(ctx.stage_index.keys())}
        for edge in stage_edges:
            if edge.child not in graph:
                graph[edge.child] = set()
            graph[edge.child].add(edge.parent)
            if edge.parent not in graph:
                graph[edge.parent] = set()

        cycles = _find_cycles(graph)
        cycle_paths = _cycle_paths(cycles)
        ctx.cycle_state["inheritance_graph"] = {
            node: tuple(sorted(neighbors)) for node, neighbors in sorted(graph.items(), key=lambda item: item[0])
        }
        ctx.cycle_state["inheritance_cycles"] = cycle_paths

        if cycle_paths:
            ctx.add_error(
                ExpansionCycleError(
                    code="SCENA_INHERITANCE_CYCLE",
                    message="Inheritance cycles detected",
                    cycle_paths=cycle_paths,
                    semantic_path="::inheritance_graph",
                )
            )

        blocked: set[str] = set()
        for cycle in cycles:
            blocked.update(cycle)
        return blocked

    def _apply_scena_defaults(self, ctx: ExpansionContext) -> None:
        root_metadata = dict(ctx.validated.metadata.values) if ctx.validated.metadata else {}
        defaults_config = root_metadata.get("stage_defaults_config")
        defaults_meta = root_metadata.get("stage_defaults_metadata")
        defaults_config = dict(defaults_config) if isinstance(defaults_config, Mapping) else {}
        defaults_meta = dict(defaults_meta) if isinstance(defaults_meta, Mapping) else {}

        if not defaults_config and not defaults_meta:
            return

        validated_map = {stage.name: stage for stage in ctx.validated.stages}
        for stage_name in sorted(ctx.stage_index.keys()):
            stage = ctx.stage_index[stage_name]
            validated = validated_map.get(stage_name)
            merged_stage, changed, merged_fields = self._merge_scena_defaults(
                ctx=ctx,
                stage=stage,
                validated=validated,
                defaults_config=defaults_config,
                defaults_metadata=defaults_meta,
            )
            if changed:
                ctx.set_stage(merged_stage)
                ctx.add_trace(
                    InheritanceTrace(
                        kind="inheritance_application",
                        target_path=merged_stage.origin.semantic_path or f"stages.{merged_stage.name}",
                        from_path="scena.defaults",
                        to_path=merged_stage.origin.semantic_path or f"stages.{merged_stage.name}",
                        details={"merged_fields": sorted(merged_fields)},
                    )
                )

    def _merge_scena_defaults(
        self,
        *,
        ctx: ExpansionContext,
        stage: ExpandedStage,
        validated: Any,
        defaults_config: dict[str, Any],
        defaults_metadata: dict[str, Any],
    ) -> tuple[ExpandedStage, bool, set[str]]:
        config = dict(stage.config)
        metadata = dict(stage.metadata.values)
        merged_fields: set[str] = set()

        stage_schema = dict(validated.schema) if validated and validated.schema else {}
        properties = stage_schema.get("properties", {}) if isinstance(stage_schema.get("properties"), Mapping) else {}
        additional = bool(stage_schema.get("additionalProperties", False))
        immutable = set(stage_schema.get("immutable_fields", []))

        metadata_schema = (
            stage_schema.get("metadata_schema", {})
            if isinstance(stage_schema.get("metadata_schema"), Mapping)
            else {}
        )
        metadata_props = (
            metadata_schema.get("properties", {})
            if isinstance(metadata_schema.get("properties"), Mapping)
            else {}
        )
        metadata_additional = bool(metadata_schema.get("additionalProperties", False)) if metadata_schema else False
        non_overridable_meta = set(metadata_schema.get("non_overridable_fields", [])) if metadata_schema else set()
        for key, schema in metadata_props.items():
            if isinstance(schema, Mapping) and schema.get("overridable") is False:
                non_overridable_meta.add(key)

        for key in sorted(defaults_config.keys()):
            value = defaults_config[key]
            field_schema = properties.get(key)
            if key not in properties and not additional:
                ctx.add_error(
                    ExpansionSchemaError(
                        code="SCENA_INHERITANCE_SCHEMA_MISMATCH",
                        message=f"Scena default config field '{key}' is not declared in schema",
                        field=key,
                        semantic_path=stage.origin.semantic_path,
                    )
                )
                continue
            expected_type = field_schema.get("type") if isinstance(field_schema, Mapping) else None
            if isinstance(expected_type, str) and not _type_matches(value, expected_type):
                ctx.add_error(
                    ExpansionSchemaError(
                        code="SCENA_INHERITANCE_SCHEMA_MISMATCH",
                        message=f"Scena default config field '{key}' type mismatch",
                        field=key,
                        semantic_path=stage.origin.semantic_path,
                    )
                )
                continue

            if key in config:
                if key in immutable and config[key] != value:
                    ctx.add_error(
                        ExpansionConflictError(
                            code="SCENA_INHERITANCE_SCENA_STAGE_CONFLICT",
                            message=f"Scena default conflicts with immutable field '{key}'",
                            field=key,
                            sources=("scena.defaults", stage.name),
                            semantic_path=stage.origin.semantic_path,
                        )
                    )
                continue

            config[key] = value
            merged_fields.add(f"config.{key}")

        for key in sorted(defaults_metadata.keys()):
            value = defaults_metadata[key]
            field_schema = metadata_props.get(key)
            if metadata_schema and key not in metadata_props and not metadata_additional:
                ctx.add_error(
                    ExpansionMetadataError(
                        code="SCENA_INHERITANCE_METADATA_UNKNOWN_FIELD",
                        message=f"Scena default metadata field '{key}' is not declared",
                        metadata_type="inheritance",
                        semantic_path=stage.origin.semantic_path,
                    )
                )
                continue
            expected_type = field_schema.get("type") if isinstance(field_schema, Mapping) else None
            if isinstance(expected_type, str) and not _type_matches(value, expected_type):
                ctx.add_error(
                    ExpansionMetadataError(
                        code="SCENA_INHERITANCE_METADATA_TYPE_MISMATCH",
                        message=f"Scena default metadata field '{key}' type mismatch",
                        metadata_type="inheritance",
                        semantic_path=stage.origin.semantic_path,
                    )
                )
                continue

            if key in metadata:
                if key in non_overridable_meta and metadata[key] != value:
                    ctx.add_error(
                        ExpansionConflictError(
                            code="SCENA_INHERITANCE_SCENA_STAGE_CONFLICT",
                            message=f"Scena default conflicts with non-overridable metadata '{key}'",
                            field=key,
                            sources=("scena.defaults", stage.name),
                            semantic_path=stage.origin.semantic_path,
                        )
                    )
                continue

            metadata[key] = value
            merged_fields.add(f"metadata.{key}")

        if not merged_fields:
            return stage, False, merged_fields

        inherited_from = tuple(stage.origin.inherited_from) + ("scena.defaults",)
        next_origin = ExpansionOrigin(
            ast_path=stage.origin.ast_path,
            semantic_path=stage.origin.semantic_path,
            overlays=stage.origin.overlays,
            expansions=stage.origin.expansions,
            inherited_from=inherited_from,
        )
        next_metadata_origin = ExpansionOrigin(
            ast_path=stage.metadata.origin.ast_path,
            semantic_path=stage.metadata.origin.semantic_path,
            overlays=stage.metadata.origin.overlays,
            expansions=stage.metadata.origin.expansions,
            inherited_from=tuple(stage.metadata.origin.inherited_from) + ("scena.defaults",),
        )

        return (
            ExpandedStage(
                name=stage.name,
                type=stage.type,
                config=config,
                metadata=ExpandedMetadata(values=metadata, origin=next_metadata_origin),
                origin=next_origin,
                index=stage.index,
                source_order=stage.source_order,
            ),
            True,
            merged_fields,
        )

    def _resolve_stage_inheritance(
        self,
        ctx: ExpansionContext,
        stage_edges: list[InheritanceEdge],
        blocked_nodes: set[str],
    ) -> None:
        parents_by_child: dict[str, list[InheritanceEdge]] = {}
        for edge in stage_edges:
            parents_by_child.setdefault(edge.child, []).append(edge)

        for child in parents_by_child:
            parents_by_child[child].sort(key=lambda e: (e.parent, e.ast_path or ""))

        validated_map = {stage.name: stage for stage in ctx.validated.stages}
        cache: dict[str, ExpandedStage] = {}
        resolving: set[str] = set()

        def resolve(name: str) -> ExpandedStage | None:
            if name in cache:
                return cache[name]
            stage = ctx.get_stage(name)
            if stage is None:
                return None
            if name in blocked_nodes:
                cache[name] = stage
                return stage
            if name in resolving:
                return stage

            resolving.add(name)
            current = stage
            for edge in parents_by_child.get(name, []):
                parent = resolve(edge.parent)
                if parent is None:
                    ctx.add_error(
                        ExpansionReferenceError(
                            code="SCENA_INHERITANCE_STAGE_UNKNOWN",
                            message=f"Unknown inheritance stage '{edge.parent}'",
                            reference=edge.parent,
                            ast_path=edge.ast_path,
                            semantic_path=edge.semantic_path,
                        )
                    )
                    continue

                merged, merged_fields = self._merge_stage_from_parent(
                    ctx=ctx,
                    child=current,
                    parent=parent,
                    child_validated=validated_map.get(current.name),
                    edge=edge,
                )
                current = merged
                if merged_fields:
                    ctx.add_trace(
                        InheritanceTrace(
                            kind="inheritance_application",
                            target_path=current.origin.semantic_path or f"stages.{current.name}",
                            from_path=parent.origin.semantic_path or parent.name,
                            to_path=current.origin.semantic_path or current.name,
                            details={"merged_fields": sorted(merged_fields)},
                        )
                    )

            resolving.remove(name)
            cache[name] = current
            return current

        for stage_name in sorted(ctx.stage_index.keys()):
            resolved = resolve(stage_name)
            if resolved is not None:
                ctx.set_stage(resolved)

    def _merge_stage_from_parent(
        self,
        *,
        ctx: ExpansionContext,
        child: ExpandedStage,
        parent: ExpandedStage,
        child_validated: Any,
        edge: InheritanceEdge,
    ) -> tuple[ExpandedStage, set[str]]:
        config = dict(parent.config)
        config.update(child.config)
        metadata = dict(parent.metadata.values)
        metadata.update(child.metadata.values)
        merged_fields: set[str] = set()

        stage_schema = dict(child_validated.schema) if child_validated and child_validated.schema else {}
        properties = stage_schema.get("properties", {}) if isinstance(stage_schema.get("properties"), Mapping) else {}
        additional = bool(stage_schema.get("additionalProperties", False))
        immutable = set(stage_schema.get("immutable_fields", []))

        for key in sorted(set(parent.config.keys()) | set(child.config.keys())):
            if key in parent.config and key in child.config and parent.config[key] != child.config[key] and key in immutable:
                ctx.add_error(
                    ExpansionConflictError(
                        code="SCENA_INHERITANCE_CONFIG_CONFLICT",
                        message=f"Child cannot override immutable inherited config field '{key}'",
                        field=key,
                        sources=(parent.name, child.name),
                        ast_path=edge.ast_path,
                        semantic_path=edge.semantic_path,
                    )
                )
                config[key] = parent.config[key]
            field_schema = properties.get(key)
            if key not in properties and not additional:
                ctx.add_error(
                    ExpansionSchemaError(
                        code="SCENA_INHERITANCE_SCHEMA_MISMATCH",
                        message=f"Inherited config field '{key}' not declared in schema",
                        field=key,
                        ast_path=edge.ast_path,
                        semantic_path=edge.semantic_path,
                    )
                )
                config.pop(key, None)
                continue
            expected_type = field_schema.get("type") if isinstance(field_schema, Mapping) else None
            if key in config and isinstance(expected_type, str) and not _type_matches(config[key], expected_type):
                ctx.add_error(
                    ExpansionSchemaError(
                        code="SCENA_INHERITANCE_SCHEMA_MISMATCH",
                        message=f"Inherited config field '{key}' has type mismatch",
                        field=key,
                        ast_path=edge.ast_path,
                        semantic_path=edge.semantic_path,
                    )
                )
                config.pop(key, None)
                continue
            if key in config:
                merged_fields.add(f"config.{key}")

        metadata_schema = (
            stage_schema.get("metadata_schema", {})
            if isinstance(stage_schema.get("metadata_schema"), Mapping)
            else {}
        )
        metadata_props = (
            metadata_schema.get("properties", {})
            if isinstance(metadata_schema.get("properties"), Mapping)
            else {}
        )
        metadata_additional = bool(metadata_schema.get("additionalProperties", False)) if metadata_schema else False
        non_overridable = set(metadata_schema.get("non_overridable_fields", [])) if metadata_schema else set()
        for key, schema in metadata_props.items():
            if isinstance(schema, Mapping) and schema.get("overridable") is False:
                non_overridable.add(key)

        for key in sorted(set(parent.metadata.values.keys()) | set(child.metadata.values.keys())):
            if key in parent.metadata.values and key in child.metadata.values:
                if key in non_overridable and parent.metadata.values[key] != child.metadata.values[key]:
                    ctx.add_error(
                        ExpansionConflictError(
                            code="SCENA_INHERITANCE_CONFIG_CONFLICT",
                            message=f"Child cannot override non-overridable metadata field '{key}'",
                            field=key,
                            sources=(parent.name, child.name),
                            ast_path=edge.ast_path,
                            semantic_path=edge.semantic_path,
                        )
                    )
                    metadata[key] = parent.metadata.values[key]
            field_schema = metadata_props.get(key)
            if metadata_schema and key not in metadata_props and not metadata_additional:
                ctx.add_error(
                    ExpansionMetadataError(
                        code="SCENA_INHERITANCE_METADATA_UNKNOWN_FIELD",
                        message=f"Inherited metadata field '{key}' not declared in schema",
                        metadata_type="inheritance",
                        ast_path=edge.ast_path,
                        semantic_path=edge.semantic_path,
                    )
                )
                metadata.pop(key, None)
                continue
            expected_type = field_schema.get("type") if isinstance(field_schema, Mapping) else None
            if key in metadata and isinstance(expected_type, str) and not _type_matches(metadata[key], expected_type):
                ctx.add_error(
                    ExpansionMetadataError(
                        code="SCENA_INHERITANCE_METADATA_TYPE_MISMATCH",
                        message=f"Inherited metadata field '{key}' has type mismatch",
                        metadata_type="inheritance",
                        ast_path=edge.ast_path,
                        semantic_path=edge.semantic_path,
                    )
                )
                metadata.pop(key, None)
                continue
            if key in metadata:
                merged_fields.add(f"metadata.{key}")

        inherited_path = parent.origin.semantic_path or parent.name
        next_origin = ExpansionOrigin(
            ast_path=child.origin.ast_path,
            semantic_path=child.origin.semantic_path,
            overlays=child.origin.overlays,
            expansions=child.origin.expansions,
            inherited_from=tuple(child.origin.inherited_from) + (inherited_path,),
        )
        next_metadata_origin = ExpansionOrigin(
            ast_path=child.metadata.origin.ast_path,
            semantic_path=child.metadata.origin.semantic_path,
            overlays=child.metadata.origin.overlays,
            expansions=child.metadata.origin.expansions,
            inherited_from=tuple(child.metadata.origin.inherited_from) + (inherited_path,),
        )

        return (
            ExpandedStage(
                name=child.name,
                type=child.type,
                config=config,
                metadata=ExpandedMetadata(values=metadata, origin=next_metadata_origin),
                origin=next_origin,
                index=child.index,
                source_order=child.source_order,
            ),
            merged_fields,
        )

    def _resolve_transition_inheritance(
        self,
        ctx: ExpansionContext,
        transition_edges: list[InheritanceEdge],
    ) -> None:
        for edge in transition_edges:
            child_ref = _parse_transition_ref(edge.child)
            parent_ref = _parse_transition_ref(edge.parent)
            if child_ref is None or parent_ref is None:
                continue

            child = ctx.get_transition(*child_ref)
            parent = ctx.get_transition(*parent_ref)
            if child is None or parent is None:
                ctx.add_error(
                    ExpansionReferenceError(
                        code="SCENA_INHERITANCE_STAGE_UNKNOWN",
                        message=f"Unknown transition inheritance endpoint '{edge.parent}'",
                        reference=edge.parent,
                        ast_path=edge.ast_path,
                        semantic_path=edge.semantic_path,
                    )
                )
                continue

            merged_fields: set[str] = set()
            condition = child.condition
            if condition is None and parent.condition is not None:
                condition = parent.condition
                merged_fields.add("condition")
            elif condition is not None and parent.condition is not None and condition != parent.condition:
                ctx.add_error(
                    ExpansionConflictError(
                        code="SCENA_INHERITANCE_TRANSITION_CONFLICT",
                        message="Transition inheritance condition conflict",
                        field="condition",
                        sources=(_as_transition_ref(parent_ref), _as_transition_ref(child_ref)),
                        ast_path=edge.ast_path,
                        semantic_path=edge.semantic_path,
                    )
                )

            metadata = dict(parent.metadata.values)
            metadata.update(child.metadata.values)
            for key in metadata.keys():
                merged_fields.add(f"metadata.{key}")

            inherited_from = tuple(child.origin.inherited_from) + (parent.origin.semantic_path or _as_transition_ref(parent_ref),)
            next_origin = ExpansionOrigin(
                ast_path=child.origin.ast_path,
                semantic_path=child.origin.semantic_path,
                overlays=child.origin.overlays,
                expansions=child.origin.expansions,
                inherited_from=inherited_from,
            )
            next_metadata_origin = ExpansionOrigin(
                ast_path=child.metadata.origin.ast_path,
                semantic_path=child.metadata.origin.semantic_path,
                overlays=child.metadata.origin.overlays,
                expansions=child.metadata.origin.expansions,
                inherited_from=tuple(child.metadata.origin.inherited_from) + (
                    parent.origin.semantic_path or _as_transition_ref(parent_ref),
                ),
            )

            updated = ExpandedTransition(
                from_=child.from_,
                to=child.to,
                condition=condition,
                kind=child.kind,
                metadata=ExpandedMetadata(values=metadata, origin=next_metadata_origin),
                origin=next_origin,
                index=child.index,
                source_order=child.source_order,
            )
            ctx.set_transition(updated)
            ctx.add_trace(
                InheritanceTrace(
                    kind="inheritance_application",
                    target_path=updated.origin.semantic_path or _as_transition_ref(child_ref),
                    from_path=parent.origin.semantic_path or _as_transition_ref(parent_ref),
                    to_path=updated.origin.semantic_path or _as_transition_ref(child_ref),
                    details={"merged_fields": sorted(merged_fields)},
                )
            )


__all__ = ["InheritanceResolutionPass", "InheritanceEdge"]
