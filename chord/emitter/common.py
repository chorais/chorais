from __future__ import annotations

import json
from typing import TypeAlias

from chord.ir.types import (
    AssemblyIR,
    ChorusIR,
    BooleanIR,
    ChordFileIR,
    ClusterEffectiveIR,
    ClusterIR,
    DependencyIR,
    EdgeIR,
    AssemblyEffectiveIR,
    ErrorRouteIR,
    EventRouteIR,
    ExpansionDependencyIR,
    ExpansionIR,
    GraphDirectiveIR,
    GraphIR,
    HeredocIR,
    HookIR,
    InterpolatedStringIR,
    InterpolationIR,
    ListIR,
    MapIR,
    NameVersionRef,
    NodeIR,
    NormalizedGraph,
    NullIR,
    NumberIR,
    OverrideIR,
    PersonaEffectiveIR,
    PersonaIR,
    FilterCallIR,
    ReferenceIR,
    SignalIR,
    StringIR,
    UseIR,
    ValueIR,
)
from chord.ir.types import (
    AllowIR,
    ArtifactPatternIR,
    DenyIR,
    IngressIR,
    MemoryConfigIR,
    MetadataIR,
    ProviderConfigIR,
    RegistryOverlayIR,
    ResourcesIR,
    RunChorusIR,
    SafetyConfigIR,
    ScenaIR,
)

BaseIR: TypeAlias = (
    ChordFileIR
    | PersonaIR
    | ClusterIR
    | AssemblyIR
    | ChorusIR
    | ExpansionIR
    | PersonaEffectiveIR
    | ClusterEffectiveIR
    | AssemblyEffectiveIR
    | ScenaIR
)

_RESOURCE_CATEGORY_ORDER: list[str] = [
    "compute",
    "memory",
    "gpu",
    "npu",
    "network",
    "tokens",
    "concurrency",
    "time",
]
_RESOURCE_CATEGORY_ORDER_SET: frozenset[str] = frozenset(_RESOURCE_CATEGORY_ORDER)


class EmitterError(Exception):
    pass


class EmitterUnsupportedIRTypeError(EmitterError):
    pass


class EmitterFormattingError(EmitterError):
    pass


class _Emitter:
    def __init__(self, *, developer_mode: bool):
        self.developer_mode = developer_mode

    def emit(self, ir: BaseIR) -> str:
        lines = self._emit_ir(ir)
        text = "\n".join(lines).rstrip() + "\n"
        if not isinstance(text, str):
            raise EmitterFormattingError("Emitter did not produce string output")
        return text

    def _emit_ir(self, ir: BaseIR) -> list[str]:
        if isinstance(ir, ChordFileIR):
            return self._emit_file(ir)
        if isinstance(ir, PersonaIR):
            return self._emit_persona_ir(ir)
        if isinstance(ir, ClusterIR):
            return self._emit_cluster_ir(ir)
        if isinstance(ir, AssemblyIR):
            return self._emit_assembly_ir(ir)
        if isinstance(ir, ChorusIR):
            return self._emit_chorus_ir(ir)
        if isinstance(ir, ExpansionIR):
            return self._emit_expansion_ir(ir)
        if isinstance(ir, PersonaEffectiveIR):
            return self._emit_effective_persona(ir)
        if isinstance(ir, ClusterEffectiveIR):
            return self._emit_effective_cluster(ir)
        if isinstance(ir, AssemblyEffectiveIR):
            return self._emit_effective_assembly(ir)
        if isinstance(ir, ScenaIR):
            return self._emit_scena_ir(ir)
        raise EmitterUnsupportedIRTypeError(f"Unsupported IR type: {type(ir).__name__}")

    def _emit_file(self, file_ir: ChordFileIR) -> list[str]:
        declarations: list[list[str]] = []
        for key in sorted(file_ir.personas):
            declarations.append(self._emit_persona_ir(file_ir.personas[key]))
        for key in sorted(file_ir.clusters):
            declarations.append(self._emit_cluster_ir(file_ir.clusters[key]))
        for key in sorted(file_ir.assemblies):
            declarations.append(self._emit_assembly_ir(file_ir.assemblies[key]))
        for key in sorted(file_ir.choruses):
            declarations.append(self._emit_chorus_ir(file_ir.choruses[key]))
        for key in sorted(file_ir.expansions):
            declarations.append(self._emit_expansion_ir(file_ir.expansions[key]))
        for key in sorted(file_ir.scenas):
            declarations.append(self._emit_scena_ir(file_ir.scenas[key]))
        return self._join_sections(declarations)

    def _emit_persona_ir(self, ir: PersonaIR) -> list[str]:
        sections: list[list[str]] = []
        if ir.cognition:
            sections.append(self._emit_named_field_declaration("persona > cognition", ir.name, ir.version, ir.profile, ir.cognition))
        if ir.config:
            sections.append(self._emit_named_field_declaration("persona > config", ir.name, ir.version, ir.profile, ir.config))
        if not sections:
            sections.append(self._emit_named_field_declaration("persona > cognition", ir.name, ir.version, ir.profile, {}))
        return self._join_sections(sections)

    def _emit_cluster_ir(self, ir: ClusterIR) -> list[str]:
        sections: list[list[str]] = []
        if ir.cognition:
            sections.append(self._emit_named_field_declaration("cluster > cognition", ir.name, ir.version, ir.profile, ir.cognition))
        if ir.config:
            sections.append(self._emit_named_field_declaration("cluster > config", ir.name, ir.version, ir.profile, ir.config))
        if not sections:
            sections.append(self._emit_named_field_declaration("cluster > cognition", ir.name, ir.version, ir.profile, {}))
        return self._join_sections(sections)

    def _emit_effective_persona(self, ir: PersonaEffectiveIR) -> list[str]:
        lines = self._emit_named_field_declaration("persona > cognition", ir.name, ir.version, ir.profile, ir.fields)
        return lines

    def _emit_effective_cluster(self, ir: ClusterEffectiveIR) -> list[str]:
        lines = self._emit_named_field_declaration("cluster > cognition", ir.name, ir.version, ir.profile, ir.fields)
        return lines

    def _emit_expansion_ir(self, ir: ExpansionIR) -> list[str]:
        lines = [f"expansion > {ir.category} {ir.name}@{ir.version} {{"]
        body: list[str] = []
        if ir.profile is not None:
            body.append(f"  profile: {json.dumps(ir.profile)}")
        if ir.uses:
            body.extend(self._emit_uses_block_for_expansion(ir.uses, "  "))
        body.extend(self._emit_mapping(ir.fields, "  "))
        lines.extend(body)
        lines.append("}")
        return lines

    def _emit_scena_ir(self, ir: ScenaIR) -> list[str]:
        lines = [f"scena > {ir.name}@{ir.version} {{"]
        sections: list[list[str]] = []

        if ir.resources.categories:
            sections.append(self._emit_scena_resources_block(ir.resources, "  "))
        if ir.providers.values:
            sections.append(self._emit_scena_value_map_block("providers", ir.providers.values, "  "))
        if ir.memory.values:
            sections.append(self._emit_scena_value_map_block("memory", ir.memory.values, "  "))
        if ir.safety.values:
            sections.append(self._emit_scena_value_map_block("safety", ir.safety.values, "  "))
        if ir.ingress.entries:
            sections.append(self._emit_scena_ingress_block(ir.ingress, "  "))
        if ir.allow.patterns:
            sections.append(self._emit_scena_artifact_block("allow", ir.allow.patterns, "  "))
        if ir.deny.patterns:
            sections.append(self._emit_scena_artifact_block("deny", ir.deny.patterns, "  "))
        if ir.registry.entries:
            sections.append(self._emit_scena_registry_block(ir.registry, "  "))
        if ir.run.name:
            sections.append(self._emit_scena_run_block(ir.run, "  "))
        if ir.uses:
            sections.append(self._emit_chorus_uses_block(ir.uses, "  "))
        if ir.metadata.values:
            sections.append(self._emit_scena_value_map_block("metadata", ir.metadata.values, "  "))

        lines.extend(self._join_sections(sections, indent_spacing=True))
        lines.append("}")
        return lines

    def _emit_scena_resources_block(self, resources: ResourcesIR, indent: str) -> list[str]:
        lines = [f"{indent}resources {{"]
        categories = resources.categories
        ordered_keys = [k for k in _RESOURCE_CATEGORY_ORDER if k in categories]
        custom_keys = sorted(k for k in categories if k not in _RESOURCE_CATEGORY_ORDER_SET)
        for key in ordered_keys + custom_keys:
            cat = categories[key]
            lines.append(f"{indent}  {key} {{")
            for entry_key in sorted(cat.entries):
                lines.append(
                    f"{indent}    {entry_key}: {self._render_inline_value(cat.entries[entry_key])}"
                )
            lines.append(f"{indent}  }}")
        lines.append(f"{indent}}}")
        return lines

    def _emit_scena_ingress_block(self, ingress: IngressIR, indent: str) -> list[str]:
        lines = [f"{indent}ingress {{"]
        for entry_name in sorted(ingress.entries):
            entry = ingress.entries[entry_name]
            lines.append(f"{indent}  {entry_name} {{")
            for field_key in sorted(entry.fields):
                lines.append(
                    f"{indent}    {field_key}: {self._render_inline_value(entry.fields[field_key])}"
                )
            lines.append(f"{indent}  }}")
        lines.append(f"{indent}}}")
        return lines

    def _emit_scena_value_map_block(
        self,
        block_name: str,
        mapping: dict[str, ValueIR],
        indent: str,
    ) -> list[str]:
        lines = [f"{indent}{block_name} {{"]
        for key in sorted(mapping):
            lines.append(f"{indent}  {key}: {self._render_inline_value(mapping[key])}")
        lines.append(f"{indent}}}")
        return lines

    def _emit_scena_artifact_block(
        self,
        block_name: str,
        patterns: dict[str, ArtifactPatternIR | list[ArtifactPatternIR]],
        indent: str,
    ) -> list[str]:
        lines = [f"{indent}{block_name} {{"]
        for key in sorted(patterns):
            value = patterns[key]
            if isinstance(value, list):
                rendered = "[" + ", ".join(json.dumps(p.pattern) for p in value) + "]"
                lines.append(f"{indent}  {key}: {rendered}")
            else:
                lines.append(f"{indent}  {key}: {json.dumps(value.pattern)}")
        lines.append(f"{indent}}}")
        return lines

    def _emit_scena_registry_block(self, registry: RegistryOverlayIR, indent: str) -> list[str]:
        lines = [f"{indent}registry {{"]
        for key in sorted(registry.entries):
            lines.append(f"{indent}  {key}: {self._render_inline_value(registry.entries[key])}")
        lines.append(f"{indent}}}")
        return lines

    def _emit_scena_run_block(self, run: RunChorusIR, indent: str) -> list[str]:
        return [
            f"{indent}run {{",
            f"{indent}  chorus: {run.name}@{run.version}",
            f"{indent}}}",
        ]

    def _emit_chorus_ir(self, ir: ChorusIR) -> list[str]:
        lines = [f"chorus > {ir.name}@{ir.version} {{"]
        sections: list[list[str]] = []

        if ir.assemblies:
            sections.append(self._emit_chorus_assemblies_block(ir.assemblies, "  "))
        if ir.routing is not None:
            sections.append(self._emit_named_map_block("routing", ir.routing.values, "  "))
        if ir.providers is not None:
            sections.append(self._emit_named_map_block("providers", ir.providers.values, "  "))
        if ir.memory is not None:
            sections.append(self._emit_named_map_block("memory", ir.memory.values, "  "))
        if ir.safety is not None:
            sections.append(self._emit_named_map_block("safety", ir.safety.values, "  "))
        if ir.execution is not None:
            sections.append(self._emit_named_map_block("execution", ir.execution.values, "  "))
        if ir.uses:
            sections.append(self._emit_chorus_uses_block(ir.uses, "  "))
        if ir.metadata is not None:
            sections.append(self._emit_named_map_block("metadata", ir.metadata.values, "  "))

        lines.extend(self._join_sections(sections, indent_spacing=True))
        lines.append("}")
        return lines

    def _emit_assembly_ir(self, ir: AssemblyIR) -> list[str]:
        return self._emit_assembly_common(
            name=ir.name,
            version=ir.version,
            profile=ir.profile,
            description=ir.description,
            metadata=ir.metadata,
            memory=ir.memory,
            inputs=ir.inputs,
            outputs=ir.outputs,
            uses=ir.uses,
            nodes=ir.nodes or ir.graph.nodes,
            graph=ir.graph,
            hooks=ir.hooks,
            signals=ir.signals,
            overrides=ir.overrides,
            extends=getattr(ir, "extends", None),
        )

    def _emit_effective_assembly(self, ir: AssemblyEffectiveIR) -> list[str]:
        metadata = {key: value for key, value in ir.metadata.items() if key != "graph_metadata"}
        return self._emit_assembly_common(
            name=ir.name,
            version=ir.version,
            profile=ir.profile,
            description=ir.description,
            metadata=metadata,
            memory=ir.memory,
            inputs=ir.inputs,
            outputs=ir.outputs,
            uses=ir.uses,
            nodes=ir.nodes,
            graph=ir.graph,
            hooks=ir.hooks,
            signals=ir.signals,
            overrides=[],
            extends=getattr(ir, "extends", None),
        )

    def _emit_assembly_common(
        self,
        *,
        name: str,
        version: str,
        profile: str | None,
        description: str | None,
        metadata: dict[str, ValueIR],
        memory: dict[str, ValueIR],
        inputs: dict[str, ValueIR],
        outputs: dict[str, ValueIR],
        uses: list[UseIR] | dict[str, NameVersionRef],
        nodes: dict[str, NodeIR],
        graph: GraphIR | NormalizedGraph,
        hooks: dict[str, HookIR],
        signals: dict[str, SignalIR],
        overrides: list[OverrideIR],
        extends: str | None = None,
    ) -> list[str]:
        if extends:
            lines = [f"assembly {name}@{version} extends {extends} {{"]
        else:
            lines = [f"assembly {name}@{version} {{"]
        sections: list[list[str]] = []

        if description is not None:
            sections.append([f"  description: {json.dumps(description)}"])
        if profile is not None:
            sections.append([f"  profile: {json.dumps(profile)}"])
        if metadata:
            sections.append(self._emit_named_map_block("metadata", metadata, "  "))
        if inputs:
            sections.append(self._emit_named_map_block("inputs", inputs, "  "))
        if outputs:
            sections.append(self._emit_named_map_block("outputs", outputs, "  "))
        if uses:
            sections.append(self._emit_uses_block(uses, "  "))
        if memory:
            sections.append(self._emit_named_map_block("memory", memory, "  "))
        if hooks:
            sections.append(self._emit_hooks_block(hooks, "  "))
        if signals:
            sections.append(self._emit_signals_block(signals, "  "))
        if nodes:
            sections.append(self._emit_nodes_block(nodes, "  "))
        graph_lines = self._emit_graph_block(graph, "  ")
        if graph_lines is not None:
            sections.append(graph_lines)
        if overrides:
            sections.append(self._emit_overrides_block(overrides, "  "))

        if self.developer_mode:
            missing = []
            if not metadata:
                missing.append("  // TODO: Add metadata")
            if not memory:
                missing.append("  // TODO: Add memory config")
            if not signals:
                missing.append("  // TODO: Add signals")
            if not hooks:
                missing.append("  // TODO: Add hooks")
            if missing:
                sections.append(missing)

        lines.extend(self._join_sections(sections, indent_spacing=True))
        lines.append("}")
        return lines

    def _emit_named_field_declaration(
        self,
        head: str,
        name: str,
        version: str,
        profile: str | None,
        fields: dict[str, ValueIR],
    ) -> list[str]:
        lines = [f"{head} {name}@{version} {{"]
        body: list[str] = []
        if profile is not None:
            body.append(f"  profile: {json.dumps(profile)}")
        body.extend(self._emit_mapping(fields, "  "))
        lines.extend(body)
        lines.append("}")
        return lines

    def _emit_mapping(self, mapping: dict[str, ValueIR], indent: str) -> list[str]:
        lines: list[str] = []
        for key in sorted(mapping):
            value = mapping[key]
            lines.extend(self._emit_key_value(key, value, indent))
        return lines

    def _emit_key_value(self, key: str, value: ValueIR, indent: str) -> list[str]:
        if not isinstance(value, ValueIR):
            raise EmitterFormattingError(f"Expected ValueIR for key '{key}', got {type(value).__name__}")

        if isinstance(value, MapIR):
            if not value.entries:
                return [f"{indent}{key} {{}}"]
            lines = [f"{indent}{key} {{"]
            lines.extend(self._emit_mapping(value.entries, indent + "  "))
            lines.append(f"{indent}}}")
            return lines

        if isinstance(value, HeredocIR):
            terminator = value.terminator or "EOF"
            lines = [f"{indent}{key}: <<{terminator}"]
            content = value.content.rstrip("\n")
            if content:
                lines.extend(content.splitlines())
            lines.append(terminator)
            return lines

        return [f"{indent}{key}: {self._render_inline_value(value)}"]

    def _render_inline_value(self, value: ValueIR) -> str:
        if isinstance(value, StringIR):
            return json.dumps(value.value)
        if isinstance(value, NumberIR):
            return str(value.value)
        if isinstance(value, BooleanIR):
            return "true" if value.value else "false"
        if isinstance(value, NullIR):
            return "null"
        if isinstance(value, ReferenceIR):
            return ".".join(value.path)
        if isinstance(value, InterpolatedStringIR):
            return json.dumps(self._render_interpolated_string(value))
        if isinstance(value, ListIR):
            return "[" + ", ".join(self._render_list_item(item) for item in value.items) + "]"
        if isinstance(value, MapIR):
            return self._render_inline_map(value)
        if isinstance(value, HeredocIR):
            raise EmitterFormattingError("Heredoc values require block emission")
        raise EmitterFormattingError(f"Unsupported ValueIR type: {type(value).__name__}")

    def _render_list_item(self, value: ValueIR) -> str:
        if isinstance(value, MapIR):
            return self._render_inline_map(value)
        return self._render_inline_value(value)

    def _render_inline_map(self, value: MapIR) -> str:
        if not value.entries:
            return "{}"
        parts = [f"{key}: {self._render_inline_value(value.entries[key])}" for key in sorted(value.entries)]
        return "{ " + ", ".join(parts) + " }"

    def _render_interpolated_string(self, value: InterpolatedStringIR) -> str:
        rendered: list[str] = []
        for part in value.parts:
            if isinstance(part, str):
                rendered.append(part)
                continue
            if not isinstance(part, InterpolationIR):
                raise EmitterFormattingError(
                    f"Unsupported interpolation part type: {type(part).__name__}"
                )
            path = ".".join(part.reference.path)
            # Render chains in canonical pipe syntax. The previous colon-style
            # rendering (${path:filter(args)|filter}) is deprecated and did
            # not round-trip: on re-parse the pipe branch consumed the colon
            # text into the reference path, destroying filters that carry args.
            segments = [self._render_filter_call(call) for call in part.filters]
            if part.format:
                segments.append(part.format)
            if segments:
                rendered.append("${" + path + " | " + " | ".join(segments) + "}")
            else:
                rendered.append("{{" + path + "}}")
        return "".join(rendered)

    def _render_filter_call(self, filter_call: FilterCallIR) -> str:
        if filter_call.args:
            rendered_args = [self._render_inline_value(arg) for arg in filter_call.args]
            return f"{filter_call.name}({', '.join(rendered_args)})"
        return filter_call.name

    def _emit_named_map_block(self, name: str, mapping: dict[str, ValueIR], indent: str) -> list[str]:
        lines = [f"{indent}{name} {{"]
        lines.extend(self._emit_mapping(mapping, indent + "  "))
        lines.append(f"{indent}}}")
        return lines

    def _emit_chorus_assemblies_block(self, assemblies: dict[str, object], indent: str) -> list[str]:
        lines = [f"{indent}assemblies {{"]
        for alias in sorted(assemblies):
            ref = assemblies[alias]
            name = getattr(ref, "name", None)
            version = getattr(ref, "version", None)
            if not isinstance(name, str) or not isinstance(version, str):
                raise EmitterFormattingError(
                    f"Invalid chorus assembly reference for alias '{alias}'"
                )
            lines.append(f"{indent}  {alias} {name}@{version}")
        lines.append(f"{indent}}}")
        return lines

    def _emit_uses_block(self, uses: list[UseIR] | dict[str, NameVersionRef], indent: str) -> list[str]:
        lines = [f"{indent}uses {{"]
        entries: list[str] = []
        if isinstance(uses, dict):
            for alias, ref in sorted(uses.items()):
                entries.append(f"{indent}  persona {ref.name}@{ref.version} as {alias}")
        else:
            for use in sorted(uses, key=lambda item: (item.kind, item.alias, item.name, item.version)):
                entries.append(f"{indent}  {use.kind} {use.name}@{use.version} as {use.alias}")
        lines.extend(entries)
        lines.append(f"{indent}}}")
        return lines

    def _emit_chorus_uses_block(self, uses: list[DependencyIR], indent: str) -> list[str]:
        lines = [f"{indent}uses {{"]
        for dep in sorted(uses, key=lambda item: (item.dependency_type, item.alias, item.name, item.version)):
            # WS6-D D2-L2 (COMMISSION-02 §7, IMP-02/IMP-03): additive emission
            # of predicate filtering and versioned selection-policy carriage.
            # Classic entries keep their byte-identical single-line shape.
            # Grammar order: type name@version [where expr] [select policy "p"] as alias.
            clauses = f"{dep.dependency_type} {dep.name}@{dep.version}"
            if dep.predicate is not None:
                clauses += f" where {_render_predicate_operand(dep.predicate)}"
            if dep.select_policy is not None:
                clauses += f" select policy {json.dumps(dep.select_policy)}"
            clauses += f" as {dep.alias}"
            lines.append(f"{indent}  {clauses}")
        lines.append(f"{indent}}}")
        return lines

    def _emit_uses_block_for_expansion(self, uses: list[ExpansionDependencyIR], indent: str) -> list[str]:
        lines = [f"{indent}uses {{"]
        for dep in sorted(uses, key=lambda item: (item.category, item.name, item.version, item.alias or "")):
            alias = f" as {dep.alias}" if dep.alias else ""
            lines.append(f"{indent}  {dep.category} {dep.name}@{dep.version}{alias}")
        lines.append(f"{indent}}}")
        return lines

    def _emit_nodes_block(self, nodes: dict[str, NodeIR], indent: str) -> list[str]:
        lines = [f"{indent}nodes {{"]
        for node_id in sorted(nodes):
            lines.extend(self._emit_node(nodes[node_id], indent + "  "))
        lines.append(f"{indent}}}")
        return lines

    def _emit_node(self, node: NodeIR, indent: str) -> list[str]:
        using = node.using if isinstance(node.using, str) else f"{node.using.name}@{node.using.version}"
        lines = [f"{indent}node {node.id} using {using} {{"]
        sections: list[list[str]] = []
        for block_name in ("args", "routing", "providers", "models", "execution", "memory"):
            mapping = getattr(node, block_name)
            if mapping:
                sections.append(self._emit_named_map_block(block_name, mapping, indent + "  "))
        if node.generic_blocks:
            for block_name in sorted(node.generic_blocks):
                sections.append(self._emit_named_map_block(block_name, node.generic_blocks[block_name], indent + "  "))
        if node.hooks:
            sections.append(self._emit_hooks_block(node.hooks, indent + "  "))
        if node.signals:
            sections.append(self._emit_signals_block(node.signals, indent + "  "))
        lines.extend(self._join_sections(sections, indent_spacing=True))
        lines.append(f"{indent}}}")
        return lines

    def _emit_graph_block(self, graph: GraphIR | NormalizedGraph, indent: str) -> list[str] | None:
        sections: list[list[str]] = []
        directives = getattr(graph, "directives", []) if isinstance(graph, GraphIR) else []
        edges = graph.edges
        event_routes = graph.event_routes
        error_routes = graph.error_routes

        if directives:
            block = [f"{indent}graph {{"]
            for directive in sorted(directives, key=lambda item: item.name):
                block.extend(self._emit_graph_directive(directive, indent + "  "))
            if edges:
                block.extend(self._emit_edges_block(edges, indent + "  "))
            if error_routes:
                block.extend(self._emit_error_routes_block(error_routes, indent + "  "))
            if event_routes:
                block.extend(self._emit_event_routes(event_routes, indent + "  "))
            block.append(f"{indent}}}")
            return block

        if not edges and not event_routes and not error_routes:
            return None

        lines = [f"{indent}graph {{"]
        if edges:
            lines.extend(self._emit_edges_block(edges, indent + "  "))
        if error_routes:
            lines.extend(self._emit_error_routes_block(error_routes, indent + "  "))
        if event_routes:
            lines.extend(self._emit_event_routes(event_routes, indent + "  "))
        lines.append(f"{indent}}}")
        return lines

    def _emit_edges_block(self, edges: list[EdgeIR], indent: str) -> list[str]:
        lines = [f"{indent}edges {{"]
        for edge in sorted(edges, key=lambda item: (item.source, item.target)):
            lines.append(f"{indent}  {edge.source} -> {edge.target}")
        lines.append(f"{indent}}}")
        return lines

    def _emit_error_routes_block(self, routes: list[ErrorRouteIR], indent: str) -> list[str]:
        lines = [f"{indent}on_error {{"]
        for route in sorted(routes, key=lambda item: (item.source, item.target)):
            lines.append(f"{indent}  {route.source} -> {route.target}")
        lines.append(f"{indent}}}")
        return lines

    def _emit_event_routes(self, routes: list[EventRouteIR], indent: str) -> list[str]:
        lines: list[str] = []
        for route in sorted(routes, key=lambda item: (item.event, item.source, item.target)):
            lines.append(f"{indent}on {route.event} {{")
            if route.source == "any":
                lines.append(f"{indent}  route -> {route.target}")
            else:
                lines.append(f"{indent}  route {route.source} -> {route.target}")
            lines.append(f"{indent}}}")
        return lines

    def _emit_graph_directive(self, directive: GraphDirectiveIR, indent: str) -> list[str]:
        head = directive.name
        if directive.reference is not None:
            head += " " + ".".join(directive.reference.path)
        lines = [f"{indent}{head} {{"]
        lines.extend(self._emit_mapping(directive.params, indent + "  "))
        lines.append(f"{indent}}}")
        return lines

    def _emit_hooks_block(self, hooks: dict[str, HookIR], indent: str) -> list[str]:
        lines = [f"{indent}hooks {{"]
        for hook_name in sorted(hooks):
            hook = hooks[hook_name]
            lines.append(f"{indent}  {hook.name} {{")
            for key in sorted(hook.body):
                value = hook.body[key]
                if isinstance(value, MapIR) and " " in key:
                    lines.append(f"{indent}    {key} {{")
                    lines.extend(self._emit_mapping(value.entries, indent + "      "))
                    lines.append(f"{indent}    }}")
                else:
                    lines.extend(self._emit_key_value(key, value, indent + "    "))
            lines.append(f"{indent}  }}")
        lines.append(f"{indent}}}")
        return lines

    def _emit_signals_block(self, signals: dict[str, SignalIR], indent: str) -> list[str]:
        lines = [f"{indent}signals {{"]
        for name in sorted(signals):
            signal = signals[name]
            lines.append(f"{indent}  {signal.name}: {json.dumps(signal.description)}")
        lines.append(f"{indent}}}")
        return lines

    def _emit_overrides_block(self, overrides: list[OverrideIR], indent: str) -> list[str]:
        lines = [f"{indent}overrides {{"]
        for override in overrides:
            target = override.target_name
            if override.target_version is not None:
                target = f"{target}@{override.target_version}"
            prefix = override.target_kind + " " if override.target_kind else ""
            lines.append(f"{indent}  {prefix}{target} {{")
            lines.extend(self._emit_mapping(override.fields, indent + "    "))
            lines.append(f"{indent}  }}")
        lines.append(f"{indent}}}")
        return lines

    def _join_sections(self, sections: list[list[str]], indent_spacing: bool = False) -> list[str]:
        joined: list[str] = []
        for idx, section in enumerate(sections):
            if idx > 0:
                joined.append("")
            joined.extend(section)
            if indent_spacing:
                joined.append("")
        while joined and joined[-1] == "":
            joined.pop()
        return joined


def emit_canonical_common(ir: BaseIR) -> str:
    return _Emitter(developer_mode=False).emit(ir)


def emit_developer_common(ir: BaseIR) -> str:
    return _Emitter(developer_mode=True).emit(ir)


__all__ = [
    "BaseIR",
    "EmitterError",
    "EmitterFormattingError",
    "EmitterUnsupportedIRTypeError",
    "emit_canonical_common",
    "emit_developer_common",
]


# ==========================================================================
# WS6-D D2-L2 (COMMISSION-02 §7): additive predicate rendering for uses
# entries. The renderer is the exact inverse of the AST visitor's typed
# operand shapes (literal/reference/expression) so that
# parse(emit(parse(source))) yields an identical predicate dict — the g26
# roundtrip contract. Rendering is deterministic and side-effect free.
# ==========================================================================


def _render_predicate_operand(operand: dict, _context: str = "or") -> str:
    """Render a typed predicate operand dict back to Chord expression text.

    ``_context`` records the binding tightness of the enclosing operator so
    precedence-correct parentheses are emitted: values used are "or",
    "and", "not" and "comparison-operand".
    """
    operand_type = operand.get("type")
    if operand_type == "literal":
        value_type = operand["value_type"]
        value = operand["value"]
        if value_type == "boolean":
            return "true" if value else "false"
        if value_type == "null":
            return "null"
        if value_type == "string":
            return json.dumps(value)
        # integer/number: repr is deterministic for finite int/float and
        # re-parses to the same value type (int stays int, float stays float).
        return repr(value)
    if operand_type == "reference":
        path = operand["path"]
        kinds = operand.get("segment_kinds") or ["field"] * len(path)
        rendered = str(path[0])
        for kind, text in zip(kinds[1:], path[1:]):
            if kind in ("index", "computed_index"):
                # Bracket form re-parses with kind 'index' and the identical
                # raw text (LANG-AP25..AP30); numeric-segment dotted form
                # would re-parse as field kind and break the roundtrip.
                # WS-LE LE-M1: computed_index segments render as their raw
                # operand source in brackets so where-predicate roundtrips
                # preserve the computed form (LE-M1 certified-surface
                # addendum: minimum emitter addition for round-trip fidelity).
                rendered += f"[{text}]"
            else:
                rendered += f".{text}"
        return rendered
    if operand_type == "expression":
        return _render_predicate_expression(operand, _context)
    raise EmitterFormattingError(
        f"Unsupported predicate operand type: {operand_type!r}"
    )


def _render_predicate_expression(operand: dict, context: str) -> str:
    op = operand["op"]
    operands = operand["operands"]
    if op == "not":
        rendered = f"not {_render_predicate_operand(operands[0], 'not')}"
    elif op in {"and", "or"}:
        rendered = f" {op} ".join(
            _render_predicate_operand(child, op) for child in operands
        )
    else:
        # Comparison operators: operands are always primaries (literals,
        # references or parenthesised groups) in the D2 bounded grammar.
        rendered = f" {op} ".join(
            _render_predicate_operand(child, "comparison-operand")
            for child in operands
        )
    if _needs_parentheses(op, context):
        return f"({rendered})"
    return rendered


def _needs_parentheses(op: str, context: str) -> bool:
    """True when an ``op`` expression must be parenthesised in ``context``
    so re-parsing recovers the original tree shape (and > not > or >
    comparison precedence, per the regenerated grammar's orExpr/andExpr/
    notExpr/comparison chain).
    """
    if context == "comparison-operand":
        # Comparison operands are primaries; every expression needs parens.
        return True
    if context == "not":
        # `not` binds tighter than and/or; a nested and/or needs parens.
        return op in {"and", "or"}
    if context == "and":
        # `and` binds tighter than `or`; nested or needs parens. Nested and
        # is flattened at parse time and cannot occur as a child.
        return op == "or"
    # context == "or": children are and/not/comparison — all tighter; and
    # nested or is flattened into the parent's operand list.
    return False