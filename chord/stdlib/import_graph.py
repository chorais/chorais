from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
import re

from chord.ir.builder import IRBuilder
from chord.ir.types import ExpansionDependencyIR, ListIR, MapIR, StringIR, ValueIR
from chord.parser.ast import parse_chord_file
from chord.stdlib.loader import resolve_standard_library_namespaces


_ABS_NAME_RE = re.compile(r"^[a-z][a-z0-9_]*(?:\.[a-z][a-z0-9_]*)*$")
_CONSTRAINT_RE = re.compile(r"^[\^~]?\d+\.\d+(?:\.\d+)?$")
_PATH_SEGMENT_RE = re.compile(r"^[a-z][a-z0-9_]*$")
_ASSEMBLY_HEADER_RE = re.compile(
    r"assembly\s+(?P<name>[A-Za-z_][A-Za-z0-9_]*)@(?P<version>\d+\.\d+(?:\.\d+)?)\s*\{"
)
_SCENA_HEADER_RE = re.compile(
    r"scena\s*>\s*(?P<name>[A-Za-z_][A-Za-z0-9_]*)@(?P<version>\d+\.\d+(?:\.\d+)?)\s*\{"
)
_CHORUS_HEADER_RE = re.compile(
    r"chorus\s*>\s*(?P<name>[A-Za-z_][A-Za-z0-9_]*)@(?P<version>\d+\.\d+(?:\.\d+)?)\s*\{"
)
_USES_BLOCK_RE = re.compile(r"uses\s*\{(?P<body>.*?)\}", re.DOTALL)
_ASSEMBLIES_BLOCK_RE = re.compile(r"assemblies\s*\{(?P<body>.*?)\}", re.DOTALL)
_ASSEMBLY_USE_ENTRY_RE = re.compile(
    r"assembly\s+(?P<name>[A-Za-z_][A-Za-z0-9_]*)@(?P<version>\d+\.\d+(?:\.\d+)?)\s+as\s+(?P<alias>[A-Za-z_][A-Za-z0-9_]*)",
)
_EXPANSION_USE_ENTRY_RE = re.compile(
    r"expansion\s+(?P<name>[A-Za-z_][A-Za-z0-9_]*)@(?P<version>\d+\.\d+(?:\.\d+)?)\s+as\s+(?P<alias>[A-Za-z_][A-Za-z0-9_]*)",
)
_CHORUS_ASSEMBLY_ENTRY_RE = re.compile(
    r"(?P<alias>[A-Za-z_][A-Za-z0-9_]*)\s+(?P<name>[A-Za-z_][A-Za-z0-9_]*)@(?P<version>\d+\.\d+(?:\.\d+)?)"
)
_SCENA_RUN_CHORUS_RE = re.compile(
    r"run\s*\{[^{}]*?chorus\s*:\s*(?P<name>[A-Za-z_][A-Za-z0-9_]*)@(?P<version>\d+\.\d+(?:\.\d+)?)[^{}]*\}",
    re.DOTALL,
)


def _to_snake_case(name: str) -> str:
    with_boundaries = re.sub(r"(.)([A-Z][a-z]+)", r"\1_\2", name)
    with_boundaries = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", with_boundaries)
    return with_boundaries.replace("-", "_").lower()


@dataclass(slots=True)
class ImportGraphIssue:
    code: str
    message: str
    path: str


class ImportGraphValidationError(Exception):
    def __init__(self, issues: list[ImportGraphIssue]):
        self.issues = issues
        super().__init__(f"Import graph validation failed with {len(issues)} issue(s)")


@dataclass(slots=True)
class ImportGraphEdge:
    source: str
    target: str
    spec: str
    from_path: Path


@dataclass(slots=True)
class ImportGraph:
    nodes: dict[str, Path] = field(default_factory=dict)
    edges: list[ImportGraphEdge] = field(default_factory=list)


@dataclass(slots=True)
class _Spec:
    name: str
    constraint: str


def _normalize_version(version: str) -> tuple[int, int, int]:
    parts = [int(p) for p in version.split(".")]
    if len(parts) == 2:
        parts.append(0)
    return (parts[0], parts[1], parts[2])


def _is_version_compatible(candidate: str, constraint: str) -> bool:
    candidate_v = _normalize_version(candidate)

    if constraint.startswith("^"):
        base = _normalize_version(constraint[1:])
        return candidate_v[0] == base[0] and candidate_v >= base

    if constraint.startswith("~"):
        base = _normalize_version(constraint[1:])
        return candidate_v[0] == base[0] and candidate_v[1] == base[1] and candidate_v >= base

    return candidate_v == _normalize_version(constraint)


def _resolve_relative_name(raw_name: str, source_name: str) -> str | None:
    # Base path is source namespace path (exclude source artifact segment).
    base_parts = source_name.split(".")[:-1]
    raw_parts = [part for part in raw_name.split("/") if part not in {"", "."}]

    if not raw_parts:
        return None

    result = list(base_parts)
    for part in raw_parts:
        if part == "..":
            if not result:
                return None
            result.pop()
            continue

        if not _PATH_SEGMENT_RE.match(part):
            return None
        result.append(part)

    if not result:
        return None
    return ".".join(result)


def _parse_spec(spec: str, source_name: str) -> _Spec | None:
    raw = spec.strip()
    if "@" not in raw:
        return None

    raw_name, constraint = raw.rsplit("@", 1)
    if not _CONSTRAINT_RE.match(constraint):
        return None

    # Absolute namespace form: core.researcher@1.0
    if _ABS_NAME_RE.match(raw_name):
        return _Spec(name=raw_name, constraint=constraint)

    # Relative path form: ../core/researcher@1.0
    if raw_name.startswith("./") or raw_name.startswith("../"):
        resolved = _resolve_relative_name(raw_name, source_name)
        if resolved is None:
            return None
        return _Spec(name=resolved, constraint=constraint)

    return None


def _extract_specs_from_value(value: ValueIR) -> list[str]:
    specs: list[str] = []

    if isinstance(value, StringIR):
        specs.append(value.value)
        return specs

    if isinstance(value, ListIR):
        for item in value.items:
            if isinstance(item, StringIR):
                specs.append(item.value)
        return specs

    if isinstance(value, MapIR):
        for key, entry in value.entries.items():
            if key in {"inherits", "uses", "imports", "depends_on"}:
                specs.extend(_extract_specs_from_value(entry))
        return specs

    return specs


def _extract_dependency_specs(fields: dict[str, ValueIR]) -> list[str]:
    specs: list[str] = []
    for key, value in fields.items():
        if key in {"inherits", "uses", "imports", "depends_on"}:
            specs.extend(_extract_specs_from_value(value))
            continue

        # Common container blocks where dependency references may appear.
        if key in {"inheritance_rules", "dependencies"} and isinstance(value, MapIR):
            specs.extend(_extract_specs_from_value(value))
    return specs


def _format_expansion_dependency(dep: ExpansionDependencyIR) -> str:
    normalized_name = dep.name if _PATH_SEGMENT_RE.fullmatch(dep.name) else _to_snake_case(dep.name)
    return f"expansions.{dep.category}.{normalized_name}@{dep.version}"


def _artifact_fq_name(source_name: str, artifact_name: str) -> str:
    normalized_name = (
        artifact_name
        if _PATH_SEGMENT_RE.fullmatch(artifact_name)
        else _to_snake_case(artifact_name)
    )
    if source_name:
        return f"{source_name}.{normalized_name}"
    return normalized_name


def _artifact_node_id(kind: str, fq_name: str, version: str) -> str:
    return f"{kind}:{fq_name}@{version}"


def _add_candidate(
    candidates: dict[tuple[str, str], list[str]],
    *,
    kind: str,
    name: str,
    version: str,
) -> None:
    versions = candidates.setdefault((kind, name), [])
    if version not in versions:
        versions.append(version)


def _detect_cycles(graph: ImportGraph) -> list[list[str]]:
    adjacency: dict[str, list[str]] = {node: [] for node in graph.nodes.keys()}
    for edge in graph.edges:
        adjacency.setdefault(edge.source, []).append(edge.target)

    visiting: set[str] = set()
    visited: set[str] = set()
    stack: list[str] = []
    cycles: list[list[str]] = []

    def dfs(node: str) -> None:
        if node in visited:
            return
        if node in visiting:
            if node in stack:
                idx = stack.index(node)
                cycles.append(stack[idx:] + [node])
            return

        visiting.add(node)
        stack.append(node)
        for nxt in adjacency.get(node, []):
            dfs(nxt)
        stack.pop()
        visiting.remove(node)
        visited.add(node)

    for node in adjacency.keys():
        dfs(node)

    return cycles


def build_standard_library_import_graph(root_path: Path | str) -> tuple[ImportGraph, list[ImportGraphIssue]]:
    root = Path(root_path)
    namespace_records = resolve_standard_library_namespaces(root)

    graph = ImportGraph()
    issues: list[ImportGraphIssue] = []

    # namespace key includes version, example: core.researcher@1.0
    node_index: dict[tuple[str, str, str], str] = {}
    expansion_nodes_by_category: dict[str, list[str]] = {}
    for kind, namespace_key, path in namespace_records:
        node_id = f"{kind}:{namespace_key}"
        graph.nodes[node_id] = path
        name, version = namespace_key.split("@", 1)
        node_index[(kind, name, version)] = node_id
        if kind == "expansion" and name.startswith("expansions."):
            parts = name.split(".")
            if len(parts) >= 3:
                expansion_nodes_by_category.setdefault(parts[1], []).append(node_id)

    # Build lookup per kind/name for version constraint resolution.
    candidates: dict[tuple[str, str], list[str]] = {}
    for kind, namespace_key, _ in namespace_records:
        name, version = namespace_key.split("@", 1)
        candidates.setdefault((kind, name), []).append(version)

    for versions in candidates.values():
        versions.sort(key=_normalize_version)

    for kind, namespace_key, path in namespace_records:
        source_node = f"{kind}:{namespace_key}"
        source_name, _ = namespace_key.split("@", 1)

        try:
            ast = parse_chord_file(str(path))
            file_ir = IRBuilder().build_file_ir(ast)
        except Exception as exc:
            issues.append(
                ImportGraphIssue(
                    code="stdlib.import_graph.parse_error",
                    message=f"Failed to parse/build IR for dependency extraction: {exc}",
                    path=str(path),
                )
            )
            try:
                raw_text = path.read_text(encoding="utf-8")
            except Exception:
                raw_text = ""
            if raw_text:
                _fallback_extract_edges_from_source(
                    raw_text=raw_text,
                    path=path,
                    source_name=source_name,
                    graph=graph,
                    candidates=candidates,
                    node_index=node_index,
                )
            continue

        local_persona_nodes: dict[str, str] = {}
        local_cluster_nodes: dict[str, str] = {}
        local_assembly_nodes: dict[str, str] = {}
        local_chorus_nodes: dict[str, str] = {}
        local_scena_nodes: dict[str, str] = {}

        def _register_local_artifact(local_kind: str, name: str, version: str) -> str:
            fq_name = _artifact_fq_name(source_name, name)
            node_id = _artifact_node_id(local_kind, fq_name, version)
            graph.nodes.setdefault(node_id, path)
            node_index[(local_kind, fq_name, version)] = node_id
            _add_candidate(candidates, kind=local_kind, name=fq_name, version=version)
            return node_id

        for persona in file_ir.personas.values():
            key = f"{persona.name}@{persona.version}"
            local_persona_nodes[key] = _register_local_artifact("persona", persona.name, persona.version)
        for cluster in file_ir.clusters.values():
            key = f"{cluster.name}@{cluster.version}"
            local_cluster_nodes[key] = _register_local_artifact("cluster", cluster.name, cluster.version)
        for assembly in file_ir.assemblies.values():
            key = f"{assembly.name}@{assembly.version}"
            local_assembly_nodes[key] = _register_local_artifact("assembly", assembly.name, assembly.version)
        for chorus in file_ir.choruses.values():
            key = f"{chorus.name}@{chorus.version}"
            local_chorus_nodes[key] = _register_local_artifact("chorus", chorus.name, chorus.version)
        for scena in file_ir.scenas.values():
            key = f"{scena.name}@{scena.version}"
            local_scena_nodes[key] = _register_local_artifact("scena", scena.name, scena.version)

        field_maps: list[dict[str, ValueIR]] = []
        for persona in file_ir.personas.values():
            field_maps.append(persona.cognition)
            field_maps.append(persona.config)
        for cluster in file_ir.clusters.values():
            field_maps.append(cluster.cognition)
            field_maps.append(cluster.config)
        for assembly in file_ir.assemblies.values():
            field_maps.append(assembly.memory)
            field_maps.append(assembly.metadata)
        for expansion in file_ir.expansions.values():
            field_maps.append(expansion.fields)
        for scena in file_ir.scenas.values():
            field_maps.append(scena.providers.values)
            field_maps.append(scena.memory.values)
            field_maps.append(scena.safety.values)
            field_maps.append(scena.metadata.values)
            for category in scena.resources.categories.values():
                field_maps.append(category.entries)
            for entry in scena.ingress.entries.values():
                field_maps.append(entry.fields)

        for fields in field_maps:
            for raw_spec in _extract_dependency_specs(fields):
                parsed = _parse_spec(raw_spec, source_name)
                if parsed is None:
                    issues.append(
                        ImportGraphIssue(
                            code="stdlib.import_graph.invalid_reference_spec",
                            message=(
                                "Dependency reference must be '<namespace.name>@<version_or_constraint>' "
                                "or a relative '<path>@<version_or_constraint>' form like '../core/researcher@1.0' "
                                f"but got '{raw_spec}'"
                            ),
                            path=str(path),
                        )
                    )
                    continue

                resolved_target: str | None = None
                for target_kind in (
                    "persona",
                    "cluster",
                    "assembly",
                    "chorus",
                    "scena",
                    "expansion",
                ):
                    available = candidates.get((target_kind, parsed.name), [])
                    compatible = [v for v in available if _is_version_compatible(v, parsed.constraint)]
                    if not compatible:
                        continue

                    # Deterministic: select highest compatible version.
                    chosen_version = sorted(compatible, key=_normalize_version)[-1]
                    resolved_target = node_index.get(
                        (target_kind, parsed.name, chosen_version),
                        f"{target_kind}:{parsed.name}@{chosen_version}",
                    )
                    break

                if resolved_target is None:
                    issues.append(
                        ImportGraphIssue(
                            code="stdlib.import_graph.unresolved_reference",
                            message=(
                                f"Unresolved dependency '{raw_spec}' in {namespace_key}; "
                                "no compatible discovered item found"
                            ),
                            path=str(path),
                        )
                    )
                    continue

                graph.edges.append(
                    ImportGraphEdge(
                        source=source_node,
                        target=resolved_target,
                        spec=raw_spec,
                        from_path=path,
                    )
                )

        if kind == "expansion":
            for expansion in file_ir.expansions.values():
                source_name, _ = namespace_key.split("@", 1)
                for dep in expansion.uses:
                    raw_spec = _format_expansion_dependency(dep)
                    parsed = _parse_spec(raw_spec, source_name)
                    if parsed is None:
                        issues.append(
                            ImportGraphIssue(
                                code="stdlib.import_graph.invalid_reference_spec",
                                message=(
                                    "Dependency reference must be '<namespace.name>@<version_or_constraint>' "
                                    "or a relative '<path>@<version_or_constraint>' form like '../core/researcher@1.0' "
                                    f"but got '{raw_spec}'"
                                ),
                                path=str(path),
                            )
                        )
                        continue

                    available = candidates.get(("expansion", parsed.name), [])
                    compatible = [v for v in available if _is_version_compatible(v, parsed.constraint)]
                    if not compatible:
                        issues.append(
                            ImportGraphIssue(
                                code="stdlib.import_graph.unresolved_reference",
                                message=(
                                    f"Unresolved dependency '{raw_spec}' in {namespace_key}; "
                                    "no compatible discovered item found"
                                ),
                                path=str(path),
                            )
                        )
                        continue

                    chosen_version = sorted(compatible, key=_normalize_version)[-1]
                    resolved_target = f"expansion:{parsed.name}@{chosen_version}"
                    graph.edges.append(
                        ImportGraphEdge(
                            source=source_node,
                            target=resolved_target,
                            spec=raw_spec,
                            from_path=path,
                        )
                    )

        # Assembly uses: persona/cluster dependencies create assembly-level edges.
        for assembly in file_ir.assemblies.values():
            source_assembly_key = f"{assembly.name}@{assembly.version}"
            source_assembly_node = local_assembly_nodes.get(source_assembly_key)
            if source_assembly_node is None:
                continue

            for dep in assembly.uses:
                dep_kind = dep.kind
                if dep_kind not in {"persona", "cluster", "assembly"}:
                    continue

                local_key = f"{dep.name}@{dep.version}"
                if dep_kind == "persona":
                    target_node = local_persona_nodes.get(local_key)
                elif dep_kind == "cluster":
                    target_node = local_cluster_nodes.get(local_key)
                else:
                    target_node = local_assembly_nodes.get(local_key)

                if target_node is None:
                    raw_spec = f"{dep.name}@{dep.version}"
                    parsed = _parse_spec(raw_spec, source_name)
                    if parsed is not None:
                        available = candidates.get((dep_kind, parsed.name), [])
                        compatible = [v for v in available if _is_version_compatible(v, parsed.constraint)]
                        if compatible:
                            chosen_version = sorted(compatible, key=_normalize_version)[-1]
                            target_node = node_index.get((dep_kind, parsed.name, chosen_version))

                if target_node is None:
                    issues.append(
                        ImportGraphIssue(
                            code="stdlib.import_graph.unresolved_reference",
                            message=(
                                f"Unresolved assembly dependency '{dep.name}@{dep.version}' in {namespace_key}; "
                                "no compatible discovered item found"
                            ),
                            path=str(path),
                        )
                    )
                    continue

                graph.edges.append(
                    ImportGraphEdge(
                        source=source_assembly_node,
                        target=target_node,
                        spec=f"{dep.name}@{dep.version}",
                        from_path=path,
                    )
                )

        # Chorus dependencies: assemblies and persona/cluster uses.
        for chorus in file_ir.choruses.values():
            chorus_key = f"{chorus.name}@{chorus.version}"
            source_chorus_node = local_chorus_nodes.get(chorus_key)
            if source_chorus_node is None:
                continue

            for ref in chorus.assemblies.values():
                target_key = f"{ref.name}@{ref.version}"
                target_node = local_assembly_nodes.get(target_key)
                if target_node is None:
                    issues.append(
                        ImportGraphIssue(
                            code="stdlib.import_graph.unresolved_reference",
                            message=(
                                f"Unresolved chorus assembly reference '{target_key}' in {namespace_key}; "
                                "no matching assembly found"
                            ),
                            path=str(path),
                        )
                    )
                    continue

                graph.edges.append(
                    ImportGraphEdge(
                        source=source_chorus_node,
                        target=target_node,
                        spec=target_key,
                        from_path=path,
                    )
                )

            for dep in chorus.uses:
                dep_kind = dep.dependency_type
                if dep_kind not in {"persona", "cluster"}:
                    # Assembly references are same-file; skip for import graph.
                    continue

                raw_spec = f"{dep.name}@{dep.version}"
                parsed = _parse_spec(raw_spec, source_name)
                if parsed is None:
                    issues.append(
                        ImportGraphIssue(
                            code="stdlib.import_graph.invalid_reference_spec",
                            message=(
                                f"Chorus uses dependency reference must be "
                                f"'<name>@<version>' but got '{raw_spec}'"
                            ),
                            path=str(path),
                        )
                    )
                    continue

                available = candidates.get((dep_kind, parsed.name), [])
                compatible = [v for v in available if _is_version_compatible(v, parsed.constraint)]
                if not compatible:
                    issues.append(
                        ImportGraphIssue(
                            code="stdlib.import_graph.unresolved_reference",
                            message=(
                                f"Unresolved chorus dependency '{raw_spec}' in {namespace_key}; "
                                "no compatible discovered item found"
                            ),
                            path=str(path),
                        )
                    )
                    continue

                chosen_version = sorted(compatible, key=_normalize_version)[-1]
                resolved_target = node_index.get(
                    (dep_kind, parsed.name, chosen_version),
                    f"{dep_kind}:{parsed.name}@{chosen_version}",
                )
                graph.edges.append(
                    ImportGraphEdge(
                        source=source_chorus_node,
                        target=resolved_target,
                        spec=raw_spec,
                        from_path=path,
                    )
                )

        # Scena dependencies: run chorus, uses, expansion categories, and registry overlays.
        for scena in file_ir.scenas.values():
            scena_key = f"{scena.name}@{scena.version}"
            source_scena_node = local_scena_nodes.get(scena_key)
            if source_scena_node is None:
                continue

            run_key = f"{scena.run.name}@{scena.run.version}"
            run_target = local_chorus_nodes.get(run_key)
            if run_target is None:
                issues.append(
                    ImportGraphIssue(
                        code="stdlib.import_graph.unresolved_reference",
                        message=(
                            f"Unresolved scena run dependency '{run_key}' in {namespace_key}; "
                            "no matching chorus found"
                        ),
                        path=str(path),
                    )
                )
            else:
                graph.edges.append(
                    ImportGraphEdge(
                        source=source_scena_node,
                        target=run_target,
                        spec=run_key,
                        from_path=path,
                    )
                )

            for dep in scena.uses:
                dep_kind = dep.dependency_type
                if dep_kind not in {"persona", "cluster", "expansion"}:
                    issues.append(
                        ImportGraphIssue(
                            code="stdlib.import_graph.invalid_reference_spec",
                            message=(
                                f"Unsupported scena dependency type '{dep_kind}' in {namespace_key}; "
                                "expected 'persona', 'cluster', or 'expansion'"
                            ),
                            path=str(path),
                        )
                    )
                    continue

                if dep_kind == "expansion":
                    target_node = _resolve_scena_expansion_target(
                        dep_name=dep.name,
                        dep_version=dep.version,
                        candidates=candidates,
                        node_index=node_index,
                    )
                    if target_node is None:
                        issues.append(
                            ImportGraphIssue(
                                code="stdlib.import_graph.unresolved_reference",
                                message=(
                                    f"Unresolved scena dependency '{dep.name}@{dep.version}' in {namespace_key}; "
                                    "no compatible expansion discovered"
                                ),
                                path=str(path),
                            )
                        )
                        continue

                    graph.edges.append(
                        ImportGraphEdge(
                            source=source_scena_node,
                            target=target_node,
                            spec=f"{dep.name}@{dep.version}",
                            from_path=path,
                        )
                    )
                    continue

                local_key = f"{dep.name}@{dep.version}"
                target_node = (
                    local_persona_nodes.get(local_key)
                    if dep_kind == "persona"
                    else local_cluster_nodes.get(local_key)
                )

                if target_node is None:
                    raw_spec = f"{dep.name}@{dep.version}"
                    parsed = _parse_spec(raw_spec, source_name)
                    if parsed is not None:
                        available = candidates.get((dep_kind, parsed.name), [])
                        compatible = [v for v in available if _is_version_compatible(v, parsed.constraint)]
                        if compatible:
                            chosen_version = sorted(compatible, key=_normalize_version)[-1]
                            target_node = node_index.get((dep_kind, parsed.name, chosen_version))

                if target_node is None:
                    issues.append(
                        ImportGraphIssue(
                            code="stdlib.import_graph.unresolved_reference",
                            message=(
                                f"Unresolved scena dependency '{dep.name}@{dep.version}' in {namespace_key}; "
                                "no compatible discovered item found"
                            ),
                            path=str(path),
                        )
                    )
                    continue

                graph.edges.append(
                    ImportGraphEdge(
                        source=source_scena_node,
                        target=target_node,
                        spec=f"{dep.name}@{dep.version}",
                        from_path=path,
                    )
                )

            for category in ("general", "providers", "memory", "safety"):
                for expansion_node in expansion_nodes_by_category.get(category, []):
                    graph.edges.append(
                        ImportGraphEdge(
                            source=source_scena_node,
                            target=expansion_node,
                            spec=f"expansions.{category}@*",
                            from_path=path,
                        )
                    )

            registry_node = f"registry:{source_name}.{_to_snake_case(scena.name)}@{scena.version}"
            graph.nodes.setdefault(registry_node, path)
            graph.edges.append(
                ImportGraphEdge(
                    source=source_scena_node,
                    target=registry_node,
                    spec="registry.overlay",
                    from_path=path,
                )
            )

        # Supplemental extraction for dependency forms not yet represented
        # in parser IR surfaces (e.g. assembly uses assembly, scena uses expansion).
        try:
            raw_text = path.read_text(encoding="utf-8")
        except Exception:
            raw_text = ""

        if raw_text:
            _add_supplemental_edges_from_source(
                raw_text=raw_text,
                path=path,
                source_name=source_name,
                graph=graph,
                candidates=candidates,
                node_index=node_index,
                local_assembly_nodes=local_assembly_nodes,
                local_scena_nodes=local_scena_nodes,
            )

    cycles = _detect_cycles(graph)
    for cycle in cycles:
        cycle_text = " -> ".join(cycle)
        issues.append(
            ImportGraphIssue(
                code="stdlib.import_graph.cycle_detected",
                message=f"Circular dependency detected: {cycle_text}",
                path="standard_library",
            )
        )

    return graph, issues


def _resolve_scena_expansion_target(
    dep_name: str,
    dep_version: str,
    candidates: dict[tuple[str, str], list[str]],
    node_index: dict[tuple[str, str, str], str],
) -> str | None:
    # Scena expansion references are authored as Name@Version (e.g. BaseTools@1.0).
    # Match against discovered expansion namespaces ending with .<snake_case(name)>.
    normalized_name = _to_snake_case(dep_name)
    compatible_targets: list[tuple[str, str]] = []
    for (kind, fq_name), versions in candidates.items():
        if kind != "expansion":
            continue
        if not fq_name.endswith(f".{normalized_name}"):
            continue
        if dep_version in versions:
            compatible_targets.append((fq_name, dep_version))

    if not compatible_targets:
        return None

    chosen_name, chosen_version = sorted(
        compatible_targets,
        key=lambda item: item[0],
    )[0]
    return node_index.get(("expansion", chosen_name, chosen_version))


def _add_supplemental_edges_from_source(
    *,
    raw_text: str,
    path: Path,
    source_name: str,
    graph: ImportGraph,
    candidates: dict[tuple[str, str], list[str]],
    node_index: dict[tuple[str, str, str], str],
    local_assembly_nodes: dict[str, str],
    local_scena_nodes: dict[str, str],
) -> None:
    # Assembly -> Assembly dependencies.
    for assembly_name, assembly_version, body in _iter_named_blocks(raw_text, _ASSEMBLY_HEADER_RE):
        assembly_key = f"{assembly_name}@{assembly_version}"
        source_node = local_assembly_nodes.get(assembly_key)
        if source_node is None:
            continue

        uses_match = _USES_BLOCK_RE.search(body)
        if uses_match is None:
            continue

        uses_body = uses_match.group("body")
        for dep in _ASSEMBLY_USE_ENTRY_RE.finditer(uses_body):
            dep_name = dep.group("name")
            dep_version = dep.group("version")
            local_key = f"{dep_name}@{dep_version}"
            target_node = local_assembly_nodes.get(local_key)

            if target_node is None:
                parsed = _parse_spec(f"{dep_name}@{dep_version}", source_name)
                if parsed is not None:
                    available = candidates.get(("assembly", parsed.name), [])
                    compatible = [v for v in available if _is_version_compatible(v, parsed.constraint)]
                    if compatible:
                        chosen_version = sorted(compatible, key=_normalize_version)[-1]
                        target_node = node_index.get(("assembly", parsed.name, chosen_version))

            if target_node is not None:
                graph.edges.append(
                    ImportGraphEdge(
                        source=source_node,
                        target=target_node,
                        spec=f"{dep_name}@{dep_version}",
                        from_path=path,
                    )
                )

    # Scena -> Expansion dependencies.
    for scena_name, scena_version, body in _iter_named_blocks(raw_text, _SCENA_HEADER_RE):
        scena_key = f"{scena_name}@{scena_version}"
        source_node = local_scena_nodes.get(scena_key)
        if source_node is None:
            continue

        uses_match = _USES_BLOCK_RE.search(body)
        if uses_match is None:
            continue

        uses_body = uses_match.group("body")
        for dep in _EXPANSION_USE_ENTRY_RE.finditer(uses_body):
            dep_name = dep.group("name")
            dep_version = dep.group("version")
            target_node = _resolve_scena_expansion_target(
                dep_name=dep_name,
                dep_version=dep_version,
                candidates=candidates,
                node_index=node_index,
            )
            if target_node is not None:
                graph.edges.append(
                    ImportGraphEdge(
                        source=source_node,
                        target=target_node,
                        spec=f"{dep_name}@{dep_version}",
                        from_path=path,
                    )
                )


def _iter_named_blocks(raw_text: str, header_re: re.Pattern[str]) -> list[tuple[str, str, str]]:
    blocks: list[tuple[str, str, str]] = []
    pos = 0
    while True:
        match = header_re.search(raw_text, pos)
        if match is None:
            break

        name = match.group("name")
        version = match.group("version")
        open_brace_index = match.end() - 1

        depth = 0
        close_brace_index = -1
        for idx in range(open_brace_index, len(raw_text)):
            char = raw_text[idx]
            if char == "{":
                depth += 1
            elif char == "}":
                depth -= 1
                if depth == 0:
                    close_brace_index = idx
                    break

        if close_brace_index == -1:
            pos = match.end()
            continue

        body = raw_text[open_brace_index + 1 : close_brace_index]
        blocks.append((name, version, body))
        pos = close_brace_index + 1

    return blocks


def _fallback_extract_edges_from_source(
    *,
    raw_text: str,
    path: Path,
    source_name: str,
    graph: ImportGraph,
    candidates: dict[tuple[str, str], list[str]],
    node_index: dict[tuple[str, str, str], str],
) -> None:
    local_assembly_nodes: dict[str, str] = {}
    local_chorus_nodes: dict[str, str] = {}
    local_scena_nodes: dict[str, str] = {}

    def _register(kind: str, name: str, version: str) -> str:
        fq_name = _artifact_fq_name(source_name, name)
        node_id = _artifact_node_id(kind, fq_name, version)
        graph.nodes.setdefault(node_id, path)
        node_index[(kind, fq_name, version)] = node_id
        _add_candidate(candidates, kind=kind, name=fq_name, version=version)
        return node_id

    for name, version, _ in _iter_named_blocks(raw_text, _ASSEMBLY_HEADER_RE):
        local_assembly_nodes[f"{name}@{version}"] = _register("assembly", name, version)

    for name, version, _ in _iter_named_blocks(raw_text, _CHORUS_HEADER_RE):
        local_chorus_nodes[f"{name}@{version}"] = _register("chorus", name, version)

    for name, version, _ in _iter_named_blocks(raw_text, _SCENA_HEADER_RE):
        local_scena_nodes[f"{name}@{version}"] = _register("scena", name, version)

    _add_supplemental_edges_from_source(
        raw_text=raw_text,
        path=path,
        source_name=source_name,
        graph=graph,
        candidates=candidates,
        node_index=node_index,
        local_assembly_nodes=local_assembly_nodes,
        local_scena_nodes=local_scena_nodes,
    )

    for chorus_name, chorus_version, body in _iter_named_blocks(raw_text, _CHORUS_HEADER_RE):
        chorus_key = f"{chorus_name}@{chorus_version}"
        source_chorus_node = local_chorus_nodes.get(chorus_key)
        if source_chorus_node is None:
            continue

        assemblies_match = _ASSEMBLIES_BLOCK_RE.search(body)
        if assemblies_match is None:
            continue

        for ref in _CHORUS_ASSEMBLY_ENTRY_RE.finditer(assemblies_match.group("body")):
            local_key = f"{ref.group('name')}@{ref.group('version')}"
            target_node = local_assembly_nodes.get(local_key)
            if target_node is None:
                continue
            graph.edges.append(
                ImportGraphEdge(
                    source=source_chorus_node,
                    target=target_node,
                    spec=local_key,
                    from_path=path,
                )
            )

    for scena_name, scena_version, body in _iter_named_blocks(raw_text, _SCENA_HEADER_RE):
        scena_key = f"{scena_name}@{scena_version}"
        source_scena_node = local_scena_nodes.get(scena_key)
        if source_scena_node is None:
            continue

        run_match = _SCENA_RUN_CHORUS_RE.search(body)
        if run_match is None:
            continue

        run_key = f"{run_match.group('name')}@{run_match.group('version')}"
        target_node = local_chorus_nodes.get(run_key)
        if target_node is None:
            continue

        graph.edges.append(
            ImportGraphEdge(
                source=source_scena_node,
                target=target_node,
                spec=run_key,
                from_path=path,
            )
        )


def validate_standard_library_import_graph(root_path: Path | str) -> ImportGraph:
    graph, issues = build_standard_library_import_graph(root_path)
    if issues:
        raise ImportGraphValidationError(issues)
    return graph


__all__ = [
    "ImportGraph",
    "ImportGraphEdge",
    "ImportGraphIssue",
    "ImportGraphValidationError",
    "build_standard_library_import_graph",
    "validate_standard_library_import_graph",
]
