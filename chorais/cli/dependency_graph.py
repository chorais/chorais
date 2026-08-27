"""
Dependency Graph Generator for CEIT‑2.8.0.

Generates and analyzes dependency graphs for chord files.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Mapping, Optional, Set


@dataclass(frozen=True, slots=True)
class DependencyNode:
    """Single dependency node."""
    
    node_id: str
    """Node ID."""
    
    node_type: str
    """Type: cluster, persona, scena, pipe, filter, registry, governance, provenance."""
    
    dependencies: Set[str] = field(default_factory=set)
    """Dependent node IDs."""
    
    attributes: Mapping[str, Any] = field(default_factory=dict)
    """Node attributes."""
    
    def to_dict(self) -> Mapping[str, Any]:
        """Convert to dictionary."""
        return {
            "node_id": self.node_id,
            "node_type": self.node_type,
            "dependencies": sorted(list(self.dependencies)),
            "attributes": dict(self.attributes),
        }


class DependencyGraph:
    """Dependency graph for chord execution."""
    
    def __init__(self):
        """Initialize dependency graph."""
        self.nodes: dict[str, DependencyNode] = {}
        self.edges: dict[str, Set[str]] = {}
    
    def add_node(
        self,
        node_id: str,
        node_type: str,
        attributes: Optional[Mapping[str, Any]] = None,
    ) -> None:
        """
        Add node to graph.
        
        Args:
            node_id: Node ID
            node_type: Node type
            attributes: Optional attributes
        """
        self.nodes[node_id] = DependencyNode(
            node_id=node_id,
            node_type=node_type,
            attributes=attributes or {},
        )
        if node_id not in self.edges:
            self.edges[node_id] = set()
    
    def add_edge(self, from_id: str, to_id: str) -> None:
        """
        Add edge (dependency).
        
        Args:
            from_id: From node ID
            to_id: To node ID (dependency)
        """
        if from_id not in self.edges:
            self.edges[from_id] = set()
        self.edges[from_id].add(to_id)
    
    def get_dependencies(self, node_id: str) -> Set[str]:
        """Get all dependencies for a node."""
        return self.edges.get(node_id, set())
    
    def get_dependents(self, node_id: str) -> Set[str]:
        """Get all nodes that depend on this node."""
        dependents = set()
        for from_id, deps in self.edges.items():
            if node_id in deps:
                dependents.add(from_id)
        return dependents
    
    def get_transitive_dependencies(self, node_id: str) -> Set[str]:
        """Get all transitive dependencies for a node."""
        visited = set()
        stack = [node_id]
        
        while stack:
            current = stack.pop()
            if current in visited:
                continue
            visited.add(current)
            
            deps = self.get_dependencies(current)
            stack.extend(deps - visited)
        
        visited.discard(node_id)
        return visited
    
    def get_transitive_dependents(self, node_id: str) -> Set[str]:
        """Get all transitive dependents for a node."""
        visited = set()
        stack = [node_id]
        
        while stack:
            current = stack.pop()
            if current in visited:
                continue
            visited.add(current)
            
            deps = self.get_dependents(current)
            stack.extend(deps - visited)
        
        visited.discard(node_id)
        return visited
    
    def to_dict(self) -> Mapping[str, Any]:
        """Convert to dictionary."""
        return {
            "nodes": {node_id: node.to_dict() for node_id, node in self.nodes.items()},
            "edges": {from_id: sorted(list(deps)) for from_id, deps in self.edges.items()},
        }


class DependencyGraphBuilder:
    """Builder for dependency graphs from chord files."""
    
    def __init__(self, scena_ir: Mapping[str, Any], persona_ir: Mapping[str, Any]):
        """
        Initialize builder.
        
        Args:
            scena_ir: Scena IR
            persona_ir: Persona IR
        """
        self.scena_ir = scena_ir
        self.persona_ir = persona_ir
        self.graph = DependencyGraph()
    
    def build(self) -> DependencyGraph:
        """
        Build dependency graph.
        
        Returns:
            Dependency graph
        """
        # Extract clusters
        self._add_cluster_nodes()
        
        # Extract personas
        self._add_persona_nodes()
        
        # Extract scena nodes
        self._add_scena_nodes()
        
        # Extract pipes
        self._add_pipe_nodes()
        
        # Extract filters
        self._add_filter_nodes()
        
        # Add registry dependencies
        self._add_registry_dependencies()
        
        # Add governance dependencies
        self._add_governance_dependencies()
        
        # Add provenance dependencies
        self._add_provenance_dependencies()
        
        return self.graph
    
    def _add_cluster_nodes(self) -> None:
        """Extract and add cluster nodes."""
        clusters = self.scena_ir.get("clusters", [])
        for cluster in clusters:
            cluster_id = cluster.get("id", "unknown")
            self.graph.add_node(
                cluster_id,
                "cluster",
                {
                    "topology": cluster.get("topology", "flat"),
                    "node_count": cluster.get("node_count", 1),
                },
            )
    
    def _add_persona_nodes(self) -> None:
        """Extract and add persona nodes."""
        personas = self.persona_ir.get("personas", [])
        for persona in personas:
            persona_id = persona.get("id", "unknown")
            self.graph.add_node(
                persona_id,
                "persona",
                {
                    "capability": persona.get("capability", "unknown"),
                    "lifecycle": persona.get("lifecycle", "unknown"),
                },
            )
    
    def _add_scena_nodes(self) -> None:
        """Extract and add scena nodes."""
        scena_nodes = self.scena_ir.get("nodes", [])
        for node in scena_nodes:
            node_id = node.get("id", "unknown")
            self.graph.add_node(
                node_id,
                "scena",
                {
                    "scena_type": node.get("type", "unknown"),
                    "next_nodes": node.get("next", []),
                },
            )
            
            # Add edges to dependent nodes
            for next_node in node.get("next", []):
                self.graph.add_edge(node_id, next_node)
    
    def _add_pipe_nodes(self) -> None:
        """Extract and add pipe nodes."""
        pipes = self.scena_ir.get("pipes", [])
        for pipe in pipes:
            pipe_id = pipe.get("id", "unknown")
            self.graph.add_node(
                pipe_id,
                "pipe",
                {
                    "source": pipe.get("source", "unknown"),
                    "sink": pipe.get("sink", "unknown"),
                },
            )
            
            # Add edge to source and sink
            source = pipe.get("source", "")
            sink = pipe.get("sink", "")
            if source:
                self.graph.add_edge(pipe_id, source)
            if sink:
                self.graph.add_edge(pipe_id, sink)
    
    def _add_filter_nodes(self) -> None:
        """Extract and add filter nodes."""
        filters = self.scena_ir.get("filters", [])
        for filt in filters:
            filter_id = filt.get("id", "unknown")
            self.graph.add_node(
                filter_id,
                "filter",
                {
                    "filter_type": filt.get("type", "unknown"),
                    "predicate": filt.get("predicate", "unknown"),
                },
            )
            
            # Filters don't have direct dependencies in basic mode
    
    def _add_registry_dependencies(self) -> None:
        """Add registry entry dependencies."""
        registry_entries = self.scena_ir.get("registry_entries", [])
        if registry_entries:
            registry_id = "registry"
            self.graph.add_node(registry_id, "registry", {"entry_count": len(registry_entries)})
            
            # Every scena node potentially depends on registry
            for node_id in self.graph.nodes:
                if self.graph.nodes[node_id].node_type == "scena":
                    self.graph.add_edge(node_id, registry_id)
    
    def _add_governance_dependencies(self) -> None:
        """Add governance chain dependencies."""
        governance_chains = self.persona_ir.get("governance_chains", [])
        if governance_chains:
            gov_id = "governance"
            self.graph.add_node(gov_id, "governance", {"chain_count": len(governance_chains)})
            
            # Every persona potentially depends on governance
            for node_id in self.graph.nodes:
                if self.graph.nodes[node_id].node_type == "persona":
                    self.graph.add_edge(node_id, gov_id)
    
    def _add_provenance_dependencies(self) -> None:
        """Add provenance lineage dependencies."""
        provenance_lineages = self.persona_ir.get("provenance_lineages", [])
        if provenance_lineages:
            prov_id = "provenance"
            self.graph.add_node(prov_id, "provenance", {"lineage_count": len(provenance_lineages)})
            
            # Every execution potentially depends on provenance
            for node_id in list(self.graph.nodes.keys()):
                if self.graph.nodes[node_id].node_type in ("scena", "pipe"):
                    self.graph.add_edge(node_id, prov_id)


class DependencyAnalyzer:
    """Analyzer for dependency graphs."""
    
    def __init__(self, graph: DependencyGraph):
        """
        Initialize analyzer.
        
        Args:
            graph: Dependency graph
        """
        self.graph = graph
    
    def find_critical_paths(self) -> list[list[str]]:
        """
        Find critical paths in graph.
        
        Returns:
            List of critical paths (node sequences)
        """
        # Find leaf nodes (no outgoing edges)
        leaf_nodes = [
            node_id
            for node_id, deps in self.graph.edges.items()
            if not deps
        ]
        
        paths = []
        for leaf in leaf_nodes:
            path = self._trace_path_backward(leaf)
            if path:
                paths.append(path)
        
        # Sort by length (longest first)
        return sorted(paths, key=len, reverse=True)
    
    def _trace_path_backward(self, node_id: str) -> list[str]:
        """Trace a path backward to root nodes."""
        path = [node_id]
        current = node_id
        
        # Find nodes that depend on current
        while True:
            dependents = self.graph.get_dependents(current)
            if not dependents:
                break
            # Take first dependent (simplified)
            current = list(dependents)[0]
            path.insert(0, current)
        
        return path
    
    def find_circular_dependencies(self) -> list[list[str]]:
        """
        Find circular dependencies.
        
        Returns:
            List of circular dependency paths
        """
        cycles = []
        visited = set()
        
        for node_id in self.graph.nodes:
            if node_id not in visited:
                cycle = self._detect_cycle(node_id, visited, [])
                if cycle:
                    cycles.append(cycle)
        
        return cycles
    
    def _detect_cycle(self, node_id: str, visited: Set[str], path: list[str]) -> Optional[list[str]]:
        """Detect cycle starting from node."""
        if node_id in path:
            # Found a cycle
            cycle_start = path.index(node_id)
            return path[cycle_start:] + [node_id]
        
        if node_id in visited:
            return None
        
        visited.add(node_id)
        path.append(node_id)
        
        for dep in self.graph.get_dependencies(node_id):
            cycle = self._detect_cycle(dep, visited, path.copy())
            if cycle:
                return cycle
        
        return None
    
    def get_statistics(self) -> Mapping[str, Any]:
        """
        Get graph statistics.
        
        Returns:
            Statistics dictionary
        """
        node_types = {}
        for node_id, node in self.graph.nodes.items():
            ntype = node.node_type
            node_types[ntype] = node_types.get(ntype, 0) + 1
        
        total_edges = sum(len(deps) for deps in self.graph.edges.values())
        
        return {
            "node_count": len(self.graph.nodes),
            "edge_count": total_edges,
            "by_type": node_types,
            "critical_paths": len(self.find_critical_paths()),
            "circular_dependencies": len(self.find_circular_dependencies()),
        }
