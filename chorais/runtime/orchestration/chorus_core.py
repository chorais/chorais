from __future__ import annotations

import hashlib
from collections.abc import Mapping
from dataclasses import dataclass, field
from typing import Any

from chord.errors import ChordIRError
from chord.ir.types import ChorusEffectiveIR

from .common import _freeze_mapping, _registry_map, _stable_hash, _to_jsonable
from .graph_runtime import (
    build_chorus_execution_trace,
    topological_sort_graph,
    validate_chorus_runtime_graph,
)


@dataclass(frozen=True, slots=True)
class OrchestrationGraph:
    nodes: tuple[str, ...] = ()
    edges: tuple[tuple[str, str], ...] = ()
    metadata: Mapping[str, Any] = field(default_factory=dict)
    allow_cycles: bool = False
    graph_hash: str = ""

    def __post_init__(self) -> None:
        object.__setattr__(self, "nodes", tuple(sorted(set(self.nodes))))
        ordered_edges = tuple(sorted(set((str(a), str(b)) for a, b in self.edges)))
        object.__setattr__(self, "edges", ordered_edges)
        object.__setattr__(self, "metadata", _freeze_mapping(self.metadata))

        if not self.allow_cycles and self._has_cycle():
            raise ValueError("orchestration graph must be acyclic unless allow_cycles=True")

        if not self.graph_hash:
            payload = {
                "allow_cycles": bool(self.allow_cycles),
                "edges": [[a, b] for a, b in self.edges],
                "metadata": dict(self.metadata),
                "nodes": list(self.nodes),
            }
            object.__setattr__(self, "graph_hash", _stable_hash(payload))

    def _has_cycle(self) -> bool:
        adjacency: dict[str, list[str]] = {node: [] for node in self.nodes}
        for src, dst in self.edges:
            if src in adjacency and dst in adjacency:
                adjacency[src].append(dst)

        visiting: set[str] = set()
        visited: set[str] = set()

        def visit(node: str) -> bool:
            if node in visiting:
                return True
            if node in visited:
                return False
            visiting.add(node)
            for nxt in adjacency.get(node, []):
                if visit(nxt):
                    return True
            visiting.remove(node)
            visited.add(node)
            return False

        return any(visit(node) for node in self.nodes)

    def to_dict(self) -> dict[str, Any]:
        return {
            "allow_cycles": self.allow_cycles,
            "edges": [[a, b] for a, b in self.edges],
            "graph_hash": self.graph_hash,
            "metadata": dict(self.metadata),
            "nodes": list(self.nodes),
        }


@dataclass(frozen=True, slots=True)
class ChorusCanonical:
    chorus_id: str
    name: str
    version: str
    orchestration_graph: OrchestrationGraph
    persona_members: tuple[str, ...] = ()
    cluster_members: tuple[str, ...] = ()
    resolved_personas: Mapping[str, Any] = field(default_factory=dict)
    resolved_clusters: Mapping[str, Any] = field(default_factory=dict)
    providers_surface: Mapping[str, Any] = field(default_factory=dict)
    memory_surface: Mapping[str, Any] = field(default_factory=dict)
    safety_surface: Mapping[str, Any] = field(default_factory=dict)
    execution_surface: Mapping[str, Any] = field(default_factory=dict)
    routing_surface: Mapping[str, Any] = field(default_factory=dict)
    metadata_surface: Mapping[str, Any] = field(default_factory=dict)
    assemblies_surface: Mapping[str, Any] = field(default_factory=dict)
    assembly_keys: tuple[str, ...] = ()
    metadata: Any = None
    canonical_hash: str = ""

    def __post_init__(self) -> None:
        if not self.chorus_id:
            raise ValueError("chorus_id must be non-empty")
        if self.metadata is None:
            from ..orchestration_surface_compatibility import OrchestrationMetadata

            object.__setattr__(self, "metadata", OrchestrationMetadata())

        object.__setattr__(self, "persona_members", tuple(sorted(self.persona_members)))
        object.__setattr__(self, "cluster_members", tuple(sorted(self.cluster_members)))
        object.__setattr__(self, "resolved_personas", _freeze_mapping(self.resolved_personas))
        object.__setattr__(self, "resolved_clusters", _freeze_mapping(self.resolved_clusters))
        object.__setattr__(self, "providers_surface", _freeze_mapping(self.providers_surface))
        object.__setattr__(self, "memory_surface", _freeze_mapping(self.memory_surface))
        object.__setattr__(self, "safety_surface", _freeze_mapping(self.safety_surface))
        object.__setattr__(self, "execution_surface", _freeze_mapping(self.execution_surface))
        object.__setattr__(self, "routing_surface", _freeze_mapping(self.routing_surface))
        object.__setattr__(self, "metadata_surface", _freeze_mapping(self.metadata_surface))
        object.__setattr__(self, "assemblies_surface", _freeze_mapping(self.assemblies_surface))
        object.__setattr__(self, "assembly_keys", tuple(sorted(set(self.assembly_keys))))

        if not self.canonical_hash:
            payload = {
                "assembly_keys": list(self.assembly_keys),
                "assemblies_surface": _to_jsonable(self.assemblies_surface),
                "chorus_id": self.chorus_id,
                "cluster_members": list(self.cluster_members),
                "execution_surface": _to_jsonable(self.execution_surface),
                "graph": self.orchestration_graph.to_dict(),
                "memory_surface": _to_jsonable(self.memory_surface),
                "metadata": self.metadata.to_dict(),
                "metadata_surface": _to_jsonable(self.metadata_surface),
                "name": self.name,
                "persona_members": list(self.persona_members),
                "providers_surface": _to_jsonable(self.providers_surface),
                "resolved_clusters": {
                    alias: canonical.canonical_hash
                    for alias, canonical in self.resolved_clusters.items()
                },
                "resolved_personas": {
                    alias: canonical.canonical_hash
                    for alias, canonical in self.resolved_personas.items()
                },
                "routing_surface": _to_jsonable(self.routing_surface),
                "safety_surface": _to_jsonable(self.safety_surface),
                "version": self.version,
            }
            object.__setattr__(self, "canonical_hash", _stable_hash(payload))

    def to_dict(self) -> dict[str, Any]:
        return {
            "assembly_keys": list(self.assembly_keys),
            "assemblies_surface": _to_jsonable(self.assemblies_surface),
            "canonical_hash": self.canonical_hash,
            "chorus_id": self.chorus_id,
            "cluster_members": list(self.cluster_members),
            "execution_surface": _to_jsonable(self.execution_surface),
            "memory_surface": _to_jsonable(self.memory_surface),
            "metadata": self.metadata.to_dict(),
            "metadata_surface": _to_jsonable(self.metadata_surface),
            "name": self.name,
            "orchestration_graph": self.orchestration_graph.to_dict(),
            "persona_members": list(self.persona_members),
            "providers_surface": _to_jsonable(self.providers_surface),
            "resolved_clusters": {
                alias: canonical.to_dict() for alias, canonical in self.resolved_clusters.items()
            },
            "resolved_personas": {
                alias: canonical.to_dict() for alias, canonical in self.resolved_personas.items()
            },
            "routing_surface": _to_jsonable(self.routing_surface),
            "safety_surface": _to_jsonable(self.safety_surface),
            "version": self.version,
        }


@dataclass(frozen=True, slots=True)
class ChorusCanonicalForm:
    """Full canonicalised form for a chorus: canonical + resolved MetadataCanonical."""

    canonical: ChorusCanonical
    metadata_canonical: Any
    form_hash: str = ""

    def __post_init__(self) -> None:
        if not self.form_hash:
            payload = {
                "canonical_hash": self.canonical.canonical_hash,
                "chorus_id": self.canonical.chorus_id,
                "metadata_hash": self.metadata_canonical.metadata_hash,
            }
            object.__setattr__(self, "form_hash", _stable_hash(payload))

    def to_dict(self) -> dict[str, Any]:
        return {
            "canonical": self.canonical.to_dict(),
            "chorus_id": self.canonical.chorus_id,
            "form_hash": self.form_hash,
            "metadata_canonical": self.metadata_canonical.to_dict(),
        }


@dataclass(frozen=True, slots=True)
class ChorusRuntime:
    id: str
    graph: OrchestrationGraph
    personas: tuple[Any, ...]
    clusters: tuple[Any, ...]
    governance: Mapping[str, Any]
    schedule: Mapping[str, Any]
    context: Mapping[str, Any]
    expansions: Mapping[str, Any]
    memory: Mapping[str, Any] = field(default_factory=dict)
    providers: Mapping[str, Any] = field(default_factory=dict)
    execution: Mapping[str, Any] = field(default_factory=dict)
    metadata_surface: Mapping[str, Any] = field(default_factory=dict)
    execution_plan: tuple[str, ...] = ()
    execution_trace: tuple[Mapping[str, Any], ...] = ()
    state: Mapping[str, Any] = field(default_factory=dict)
    deterministic_seed: str = ""
    canonical_hash: str = ""
    runtime_hash: str = ""

    def __post_init__(self) -> None:
        object.__setattr__(self, "personas", tuple(self.personas))
        object.__setattr__(self, "clusters", tuple(self.clusters))
        object.__setattr__(self, "governance", _freeze_mapping(self.governance))
        object.__setattr__(self, "schedule", _freeze_mapping(self.schedule))
        object.__setattr__(self, "context", _freeze_mapping(self.context))
        object.__setattr__(self, "expansions", _freeze_mapping(self.expansions))
        object.__setattr__(self, "memory", _freeze_mapping(self.memory))
        object.__setattr__(self, "providers", _freeze_mapping(self.providers))
        object.__setattr__(self, "execution", _freeze_mapping(self.execution))
        object.__setattr__(self, "metadata_surface", _freeze_mapping(self.metadata_surface))
        object.__setattr__(self, "execution_plan", tuple(self.execution_plan))
        object.__setattr__(
            self,
            "execution_trace",
            tuple(_freeze_mapping(item) for item in self.execution_trace),
        )
        object.__setattr__(self, "state", _freeze_mapping(self.state))
        if not self.runtime_hash:
            payload = {
                "canonical_hash": self.canonical_hash,
                "clusters": [item.canonical_hash for item in self.clusters],
                "context": _to_jsonable(self.context),
                "deterministic_seed": self.deterministic_seed,
                "execution": _to_jsonable(self.execution),
                "execution_plan": list(self.execution_plan),
                "execution_trace": _to_jsonable(self.execution_trace),
                "expansions": _to_jsonable(self.expansions),
                "governance": _to_jsonable(self.governance),
                "id": self.id,
                "memory": _to_jsonable(self.memory),
                "metadata_surface": _to_jsonable(self.metadata_surface),
                "personas": [item.canonical_hash for item in self.personas],
                "providers": _to_jsonable(self.providers),
                "schedule": _to_jsonable(self.schedule),
                "state": _to_jsonable(self.state),
            }
            object.__setattr__(self, "runtime_hash", _stable_hash(payload))

    def to_dict(self) -> dict[str, Any]:
        return {
            "canonical_hash": self.canonical_hash,
            "clusters": [item.to_dict() for item in self.clusters],
            "context": dict(self.context),
            "deterministic_seed": self.deterministic_seed,
            "execution": dict(self.execution),
            "execution_plan": list(self.execution_plan),
            "execution_trace": [_to_jsonable(item) for item in self.execution_trace],
            "expansions": dict(self.expansions),
            "governance": dict(self.governance),
            "id": self.id,
            "memory": dict(self.memory),
            "metadata_surface": _to_jsonable(self.metadata_surface),
            "personas": [item.to_dict() for item in self.personas],
            "providers": dict(self.providers),
            "runtime_hash": self.runtime_hash,
            "schedule": dict(self.schedule),
            "state": dict(self.state),
        }


def build_chorus_canonical(
    chorus: ChorusEffectiveIR,
    *,
    persona_members: tuple[str, ...] | list[str] = (),
    cluster_members: tuple[str, ...] | list[str] = (),
    registries: Mapping[str, Mapping[str, Any]] | None = None,
    filename: str | None = None,
) -> ChorusCanonical:
    from .. import orchestration_surface_compatibility as models
    from .cluster import ClusterCanonical
    from .persona import PersonaCanonical

    fields = {str(key): models._value_ir_to_python(value) for key, value in chorus.metadata.items()}
    metadata = models._extract_metadata(fields)

    persona_members_t = models._normalise_member_aliases(
        persona_members,
        member_kind="persona member",
        filename=filename,
    )
    cluster_members_t = models._normalise_member_aliases(
        cluster_members,
        member_kind="cluster member",
        filename=filename,
    )
    overlapping_aliases = sorted(set(persona_members_t).intersection(cluster_members_t))
    if overlapping_aliases:
        overlap = ", ".join(overlapping_aliases)
        raise ChordIRError(
            f"Chorus member aliases must be unique across persona and cluster membership: {overlap}",
            filename=filename,
        )

    assembly_keys = tuple(sorted(chorus.assemblies.keys()))
    providers_surface = {
        str(key): models._value_ir_to_python(value)
        for key, value in sorted(chorus.providers.items(), key=lambda item: item[0])
    }
    memory_surface = {
        str(key): models._value_ir_to_python(value)
        for key, value in sorted(chorus.memory.items(), key=lambda item: item[0])
    }
    safety_surface = {
        str(key): models._value_ir_to_python(value)
        for key, value in sorted(chorus.safety.items(), key=lambda item: item[0])
    }
    execution_surface = {
        str(key): models._value_ir_to_python(value)
        for key, value in sorted(chorus.execution.items(), key=lambda item: item[0])
    }
    metadata_surface = {
        str(key): models._value_ir_to_python(value)
        for key, value in sorted(chorus.metadata.items(), key=lambda item: item[0])
    }
    routing = {
        str(key): models._value_ir_to_python(value)
        for key, value in sorted(chorus.routing.items(), key=lambda item: item[0])
    }
    assemblies_surface = {
        alias: {
            "name": assembly.name,
            "version": assembly.version,
            "uses": {
                str(use_alias): {
                    "name": ref.name,
                    "version": ref.version,
                }
                for use_alias, ref in sorted(assembly.uses.items(), key=lambda item: item[0])
            },
        }
        for alias, assembly in sorted(chorus.assemblies.items(), key=lambda item: item[0])
    }

    graph_nodes = tuple(sorted(set(persona_members_t + cluster_members_t + assembly_keys)))

    raw_edges = routing.get("edges")
    edges: list[tuple[str, str]] = []
    if isinstance(raw_edges, list):
        for item in raw_edges:
            if isinstance(item, Mapping):
                src = item.get("from")
                dst = item.get("to")
                if isinstance(src, str) and isinstance(dst, str):
                    edges.append((src, dst))
            elif isinstance(item, list | tuple) and len(item) == 2:
                src, dst = item
                if isinstance(src, str) and isinstance(dst, str):
                    edges.append((src, dst))

    invalid_edge_refs = sorted(
        {
            ref
            for src, dst in edges
            for ref in (src, dst)
            if ref not in graph_nodes
        }
    )
    if invalid_edge_refs:
        refs = ", ".join(invalid_edge_refs)
        raise ChordIRError(
            f"Chorus routing edges reference unknown orchestration nodes: {refs}",
            filename=filename,
        )

    graph = OrchestrationGraph(
        nodes=graph_nodes,
        edges=tuple(edges),
        metadata={"routing": routing},
        allow_cycles=False,
    )

    models._validate_chorus_registry_refs(
        persona_members=persona_members_t,
        cluster_members=cluster_members_t,
        metadata=metadata,
        registries=registries,
        filename=filename,
    )

    resolved_personas: dict[str, Any] = {}
    persona_registry = _registry_map(registries, "persona")
    for alias in persona_members_t:
        entry = persona_registry.get(alias)
        if isinstance(entry, PersonaCanonical):
            resolved_personas[alias] = entry

    resolved_clusters: dict[str, Any] = {}
    cluster_registry = _registry_map(registries, "cluster")
    for alias in cluster_members_t:
        entry = cluster_registry.get(alias)
        if isinstance(entry, ClusterCanonical):
            resolved_clusters[alias] = entry

    direct_persona_aliases = set(persona_members_t)
    for cluster_alias, cluster_canonical in resolved_clusters.items():
        overlapping_persona_instances = sorted(
            direct_persona_aliases.intersection(cluster_canonical.persona_members)
        )
        if overlapping_persona_instances:
            refs = ", ".join(overlapping_persona_instances)
            raise ChordIRError(
                "Chorus cannot include the same persona instance both directly and via cluster "
                f"'{cluster_alias}': {refs}",
                filename=filename,
            )

    return ChorusCanonical(
        chorus_id=f"{chorus.name}@{chorus.version}",
        name=chorus.name,
        version=chorus.version,
        orchestration_graph=graph,
        persona_members=persona_members_t,
        cluster_members=cluster_members_t,
        resolved_personas=resolved_personas,
        resolved_clusters=resolved_clusters,
        providers_surface=providers_surface,
        memory_surface=memory_surface,
        safety_surface=safety_surface,
        execution_surface=execution_surface,
        routing_surface=routing,
        metadata_surface=metadata_surface,
        assemblies_surface=assemblies_surface,
        assembly_keys=assembly_keys,
        metadata=metadata,
    )


def build_chorus_runtime(
    canonical: ChorusCanonical,
    *,
    persona_runtimes: Mapping[str, Any] | None = None,
    cluster_runtimes: Mapping[str, Any] | None = None,
) -> ChorusRuntime:
    persona_runtimes = persona_runtimes or {}
    cluster_runtimes = cluster_runtimes or {}

    for persona_id in canonical.persona_members:
        if persona_id not in persona_runtimes:
            raise ChordIRError(f"Chorus member persona '{persona_id}' is missing PersonaRuntime")

    for cluster_id in canonical.cluster_members:
        if cluster_id not in cluster_runtimes:
            raise ChordIRError(f"Chorus member cluster '{cluster_id}' is missing ClusterRuntime")

    validate_chorus_runtime_graph(canonical)

    ordered_node_ids = topological_sort_graph(
        canonical.orchestration_graph.nodes,
        canonical.orchestration_graph.edges,
    )

    ordered_personas: list[Any] = []
    ordered_clusters: list[Any] = []
    for node_id in ordered_node_ids:
        if node_id in persona_runtimes:
            ordered_personas.append(persona_runtimes[node_id])
        elif node_id in cluster_runtimes:
            ordered_clusters.append(cluster_runtimes[node_id])

    graph_node_set = set(canonical.orchestration_graph.nodes)
    for persona_id in sorted(canonical.persona_members):
        if persona_id not in graph_node_set:
            ordered_personas.append(persona_runtimes[persona_id])
    for cluster_id in sorted(canonical.cluster_members):
        if cluster_id not in graph_node_set:
            ordered_clusters.append(cluster_runtimes[cluster_id])

    execution_plan = tuple(ordered_node_ids)
    execution_trace = build_chorus_execution_trace(canonical, execution_plan)
    state_surface = {
        "lifecycle": {
            "initialised": True,
            "graph_prepared": True,
            "executed": True,
            "finalised": True,
        },
        "outputs": {
            node_id: {
                "status": event.get("status"),
                "output_ref": event.get("output_ref"),
            }
            for node_id, event in ((item["node"], item) for item in execution_trace)
        },
    }

    return ChorusRuntime(
        id=canonical.chorus_id,
        graph=canonical.orchestration_graph,
        personas=tuple(ordered_personas),
        clusters=tuple(ordered_clusters),
        governance=canonical.metadata.governance,
        schedule=canonical.metadata.schedule,
        context=canonical.metadata.context,
        expansions=canonical.metadata.expansions,
        memory=canonical.memory_surface,
        providers=canonical.providers_surface,
        execution=canonical.execution_surface,
        metadata_surface=canonical.metadata_surface,
        execution_plan=execution_plan,
        execution_trace=execution_trace,
        state=state_surface,
        deterministic_seed=hashlib.sha256(
            f"chorus-seed:{canonical.canonical_hash}".encode("utf-8")
        ).hexdigest(),
        canonical_hash=canonical.canonical_hash,
    )


def lower_chorus_to_scena_graph(canonical: ChorusCanonical) -> dict[str, Any]:
    ordered_nodes = topological_sort_graph(
        canonical.orchestration_graph.nodes,
        canonical.orchestration_graph.edges,
    )

    stages = [
        {
            "id": (
                f"chorus_persona_{node.replace('@', '_').replace('.', '_')}"
                if node in canonical.persona_members
                else (
                    f"chorus_cluster_{node.replace('@', '_').replace('.', '_')}"
                    if node in canonical.cluster_members
                    else f"chorus_assembly_{node.replace('@', '_').replace('.', '_')}"
                )
            ),
            "name": node,
            "type": (
                "persona"
                if node in canonical.persona_members
                else "cluster" if node in canonical.cluster_members else "assembly"
            ),
            "config": {
                "chorus_id": canonical.chorus_id,
                "context": dict(canonical.metadata.context),
                "governance": dict(canonical.metadata.governance),
                "memory": _to_jsonable(canonical.memory_surface),
                "providers": _to_jsonable(canonical.providers_surface),
                "execution": _to_jsonable(canonical.execution_surface),
                "metadata": _to_jsonable(canonical.metadata_surface),
                "schedule": dict(canonical.metadata.schedule),
            },
        }
        for node in ordered_nodes
    ]

    stage_id_map = {node: stage["id"] for node, stage in zip(ordered_nodes, stages)}
    transitions = [
        {"from": stage_id_map[src], "to": stage_id_map[dst]}
        for src, dst in sorted(canonical.orchestration_graph.edges)
        if src in stage_id_map and dst in stage_id_map
    ]

    return {
        "chorus_id": canonical.chorus_id,
        "stages": stages,
        "transitions": transitions,
    }

__all__ = [
    "ChorusCanonical",
    "ChorusCanonicalForm",
    "ChorusRuntime",
    "OrchestrationGraph",
    "build_chorus_canonical",
    "build_chorus_runtime",
    "lower_chorus_to_scena_graph",
    "topological_sort_graph",
    "validate_chorus_runtime_graph",
    "build_chorus_execution_trace",
]
