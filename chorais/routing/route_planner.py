"""
Route Planning for CEIT‑2.7.1 Distributed Routing.

Builds deterministic route plans from scena IR, persona IR, cluster state, and registry.
Routes are canonical and deterministically ordered.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field
from typing import Any, Literal, Optional
from datetime import datetime


@dataclass(frozen=True, slots=True)
class RouteNode:
    """A single node in a route plan."""
    
    partition_id: str
    """Unique partition identifier."""
    
    node_index: int
    """Canonical index in the partition ordering."""
    
    capabilities: frozenset[str] = field(default_factory=frozenset)
    """Frozen set of node capabilities (deterministic)."""
    
    cluster_id: Optional[str] = None
    """Cluster this node belongs to (if any)."""
    
    registry_projection: dict[str, Any] = field(default_factory=dict)
    """Registry metadata projection for this node (frozen to dict for hashing)."""
    
    def to_canonical_dict(self) -> dict[str, Any]:
        """Convert to canonical JSON-serializable dict."""
        return {
            "partition_id": self.partition_id,
            "node_index": self.node_index,
            "capabilities": sorted(self.capabilities),  # Canonical ordering
            "cluster_id": self.cluster_id,
            "registry_projection": self.registry_projection,
        }
    
    def canonical_hash(self) -> str:
        """Compute SHA256 hash of canonical representation."""
        canonical = json.dumps(
            self.to_canonical_dict(),
            sort_keys=True,
            separators=(",", ":"),
            ensure_ascii=True,
        )
        return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


@dataclass(frozen=True, slots=True)
class RoutePlan:
    """A deterministic route plan."""
    
    route_id: str
    """Unique route plan identifier."""
    
    nodes: tuple[RouteNode, ...] = field(default_factory=tuple)
    """Ordered list of nodes in canonical order (immutable)."""
    
    persona_ir: dict[str, Any] = field(default_factory=dict)
    """Persona IR specification."""
    
    scena_ir: dict[str, Any] = field(default_factory=dict)
    """Scena IR specification."""
    
    partition_count: int = 1
    """Total partition count."""
    
    governance_constraints: tuple[str, ...] = field(default_factory=tuple)
    """Governance constraints (frozen)."""
    
    provenance_constraints: tuple[str, ...] = field(default_factory=tuple)
    """Provenance constraints (frozen)."""
    
    registry_constraints: tuple[str, ...] = field(default_factory=tuple)
    """Registry constraints (frozen)."""
    
    cluster_topology: dict[str, Any] = field(default_factory=dict)
    """Cluster topology metadata."""
    
    created_at_utc: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    """UTC timestamp of route plan creation."""
    
    def to_canonical_dict(self) -> dict[str, Any]:
        """Convert to canonical JSON-serializable dict."""
        return {
            "route_id": self.route_id,
            "nodes": [node.to_canonical_dict() for node in self.nodes],
            "persona_ir": self.persona_ir,
            "scena_ir": self.scena_ir,
            "partition_count": self.partition_count,
            "governance_constraints": list(self.governance_constraints),
            "provenance_constraints": list(self.provenance_constraints),
            "registry_constraints": list(self.registry_constraints),
            "cluster_topology": self.cluster_topology,
        }
    
    def canonical_hash(self) -> str:
        """Compute SHA256 hash of canonical representation."""
        canonical = json.dumps(
            self.to_canonical_dict(),
            sort_keys=True,
            separators=(",", ":"),
            ensure_ascii=True,
        )
        return hashlib.sha256(canonical.encode("utf-8")).hexdigest()
    
    def validate(self) -> tuple[bool, list[str]]:
        """Validate route plan. Returns (is_valid, error_list)."""
        errors: list[str] = []
        
        if not self.route_id:
            errors.append("route_id cannot be empty")
        
        if self.partition_count <= 0:
            errors.append(f"partition_count must be > 0, got {self.partition_count}")
        
        if len(self.nodes) == 0:
            errors.append("nodes cannot be empty")
        
        if len(self.nodes) != self.partition_count:
            errors.append(f"nodes count ({len(self.nodes)}) must match partition_count ({self.partition_count})")
        
        # Verify canonical ordering
        for i, node in enumerate(self.nodes):
            if node.node_index != i:
                errors.append(f"Node at position {i} has index {node.node_index}, expected {i}")
        
        return len(errors) == 0, errors


class RoutePlanBuilder:
    """Builds deterministic route plans."""
    
    def __init__(self):
        """Initialize route plan builder."""
        self.route_id: str = ""
        self.persona_ir: dict[str, Any] = {}
        self.scena_ir: dict[str, Any] = {}
        self.partition_count: int = 1
        self.nodes: list[RouteNode] = []
        self.governance_constraints: list[str] = []
        self.provenance_constraints: list[str] = []
        self.registry_constraints: list[str] = []
        self.cluster_topology: dict[str, Any] = {}
    
    def with_route_id(self, route_id: str) -> RoutePlanBuilder:
        """Set route ID."""
        self.route_id = route_id
        return self
    
    def with_persona_ir(self, persona_ir: dict[str, Any]) -> RoutePlanBuilder:
        """Set persona IR."""
        self.persona_ir = persona_ir
        return self
    
    def with_scena_ir(self, scena_ir: dict[str, Any]) -> RoutePlanBuilder:
        """Set scena IR."""
        self.scena_ir = scena_ir
        return self
    
    def with_partition_count(self, partition_count: int) -> RoutePlanBuilder:
        """Set partition count."""
        self.partition_count = partition_count
        return self
    
    def with_cluster_topology(self, topology: dict[str, Any]) -> RoutePlanBuilder:
        """Set cluster topology."""
        self.cluster_topology = topology
        return self
    
    def add_governance_constraint(self, constraint: str) -> RoutePlanBuilder:
        """Add a governance constraint."""
        self.governance_constraints.append(constraint)
        return self
    
    def add_provenance_constraint(self, constraint: str) -> RoutePlanBuilder:
        """Add a provenance constraint."""
        self.provenance_constraints.append(constraint)
        return self
    
    def add_registry_constraint(self, constraint: str) -> RoutePlanBuilder:
        """Add a registry constraint."""
        self.registry_constraints.append(constraint)
        return self
    
    def add_node(
        self,
        partition_id: str,
        capabilities: frozenset[str],
        cluster_id: Optional[str] = None,
        registry_projection: Optional[dict[str, Any]] = None,
    ) -> RoutePlanBuilder:
        """Add a node to the route plan (will be ordered canonically)."""
        node_index = len(self.nodes)  # Nodes added in order
        node = RouteNode(
            partition_id=partition_id,
            node_index=node_index,
            capabilities=capabilities,
            cluster_id=cluster_id,
            registry_projection=registry_projection or {},
        )
        self.nodes.append(node)
        return self
    
    def build(self) -> RoutePlan:
        """Build the route plan."""
        # Nodes are already in canonical order (added sequentially)
        nodes_tuple = tuple(self.nodes)
        
        return RoutePlan(
            route_id=self.route_id,
            nodes=nodes_tuple,
            persona_ir=self.persona_ir,
            scena_ir=self.scena_ir,
            partition_count=self.partition_count,
            governance_constraints=tuple(sorted(self.governance_constraints)),
            provenance_constraints=tuple(sorted(self.provenance_constraints)),
            registry_constraints=tuple(sorted(self.registry_constraints)),
            cluster_topology=self.cluster_topology,
        )


def build_route_plan(
    scena_ir: dict[str, Any],
    persona_ir: dict[str, Any],
    cluster_state: dict[str, Any],
    registry_state: dict[str, Any],
    partition_count: int = 1,
) -> RoutePlan:
    """
    Build a deterministic route plan from IR and state.
    
    Args:
        scena_ir: Scena IR specification
        persona_ir: Persona IR specification
        cluster_state: Cluster state (nodes, topology)
        registry_state: Registry state (metadata, consistency)
        partition_count: Number of partitions to route across
    
    Returns:
        RoutePlan with deterministically ordered nodes
    """
    builder = RoutePlanBuilder()
    builder.with_route_id(f"route-{hashlib.sha256(json.dumps({'scena': scena_ir, 'persona': persona_ir}, sort_keys=True, default=str).encode()).hexdigest()[:16]}")
    builder.with_persona_ir(persona_ir)
    builder.with_scena_ir(scena_ir)
    builder.with_partition_count(partition_count)
    
    # Extract cluster topology
    cluster_topology = cluster_state.get("topology", {})
    builder.with_cluster_topology(cluster_topology)
    
    # Extract nodes from cluster state
    cluster_nodes = cluster_state.get("nodes", {})
    node_ids = sorted(cluster_nodes.keys())  # Canonical ordering
    
    for i, node_id in enumerate(node_ids[:partition_count]):
        node_meta = cluster_nodes.get(node_id, {})
        capabilities = frozenset(node_meta.get("capabilities", []))
        cluster_id = node_meta.get("cluster_id")
        
        # Registry projection
        registry_projection = registry_state.get("node_projections", {}).get(node_id, {})
        
        builder.add_node(
            partition_id=node_id,
            capabilities=capabilities,
            cluster_id=cluster_id,
            registry_projection=registry_projection,
        )
    
    # Extract governance constraints
    governance_constraints = registry_state.get("governance_constraints", [])
    for constraint in governance_constraints:
        builder.add_governance_constraint(constraint)
    
    # Extract provenance constraints
    provenance_constraints = registry_state.get("provenance_constraints", [])
    for constraint in provenance_constraints:
        builder.add_provenance_constraint(constraint)
    
    # Extract registry constraints
    registry_constraints = registry_state.get("consistency_constraints", [])
    for constraint in registry_constraints:
        builder.add_registry_constraint(constraint)
    
    return builder.build()
