"""
Cluster-specific Routing for CEIT‑2.7.1 Distributed Routing.

Handles cluster-specific route planning and validation.
"""

from __future__ import annotations

from typing import Any, Optional

from chorais.routing.route_planner import RoutePlan, RoutePlanBuilder


class ClusterRouter:
    """Routes cluster execution across nodes."""
    
    def __init__(self, cluster_id: str, topology: str = "flat"):
        """
        Initialize cluster router.
        
        Args:
            cluster_id: Cluster identifier
            topology: Cluster topology (flat, hierarchical, mesh)
        """
        self.cluster_id = cluster_id
        self.topology = topology
    
    def validate_cluster_routing(
        self,
        route_plan: RoutePlan,
    ) -> tuple[bool, list[str]]:
        """
        Validate that route plan is compatible with cluster.
        
        Args:
            route_plan: Route plan to validate
        
        Returns:
            (is_valid, error_list)
        """
        errors: list[str] = []
        
        # Check cluster topology matches
        cluster_topology = route_plan.cluster_topology
        actual_topology = cluster_topology.get("type", "flat")
        if actual_topology != self.topology:
            errors.append(f"Cluster topology mismatch: expected {self.topology}, got {actual_topology}")
        
        # Check all nodes belong to this cluster
        for node in route_plan.nodes:
            if node.cluster_id and node.cluster_id != self.cluster_id:
                errors.append(f"Node {node.partition_id} belongs to different cluster: {node.cluster_id}")
        
        # Validate node count is within cluster capacity
        cluster_capacity = cluster_topology.get("capacity", 256)
        if route_plan.partition_count > cluster_capacity:
            errors.append(f"Partition count ({route_plan.partition_count}) exceeds cluster capacity ({cluster_capacity})")
        
        # Validate topology-specific constraints
        if self.topology == "hierarchical":
            # Check for proper hierarchy levels
            levels = set(node.registry_projection.get("level", 0) for node in route_plan.nodes)
            if len(levels) <= 1:
                errors.append("Hierarchical topology requires multiple levels")
        
        elif self.topology == "mesh":
            # Mesh requires all nodes connected
            if route_plan.partition_count < 2:
                errors.append("Mesh topology requires at least 2 nodes")
        
        return len(errors) == 0, errors
    
    def build_cluster_route(
        self,
        cluster_state: dict[str, Any],
        partition_count: int = 1,
    ) -> RoutePlan:
        """
        Build a route plan for cluster execution.
        
        Args:
            cluster_state: Cluster state
            partition_count: Number of partitions
        
        Returns:
            RoutePlan
        """
        builder = RoutePlanBuilder()
        
        builder.with_route_id(f"cluster-route-{self.cluster_id}")
        builder.with_partition_count(partition_count)
        
        # Set cluster topology
        cluster_topology = cluster_state.get("topology", {})
        cluster_topology_copy = dict(cluster_topology)
        cluster_topology_copy["type"] = self.topology
        cluster_topology_copy["cluster_id"] = self.cluster_id
        builder.with_cluster_topology(cluster_topology_copy)
        
        # Add nodes from cluster
        cluster_nodes = cluster_state.get("nodes", {})
        node_ids = sorted(cluster_nodes.keys())
        
        for i, node_id in enumerate(node_ids[:partition_count]):
            node_meta = cluster_nodes.get(node_id, {})
            capabilities = frozenset(node_meta.get("capabilities", []))
            registry_projection = node_meta.get("registry_projection", {})
            
            builder.add_node(
                partition_id=node_id,
                capabilities=capabilities,
                cluster_id=self.cluster_id,
                registry_projection=registry_projection,
            )
        
        # Add topology-specific constraints
        if self.topology == "hierarchical":
            builder.add_registry_constraint("consistency_level:strong")
            builder.add_governance_constraint("decision_ordering_strict")
        elif self.topology == "mesh":
            builder.add_registry_constraint("require_all_nodes_connected")
            builder.add_governance_constraint("require_all_approved")
        else:  # flat
            builder.add_registry_constraint("consistency_level:eventual")
        
        builder.add_provenance_constraint("require_all_lineages_identical")
        
        return builder.build()
    
    def estimate_execution_time(
        self,
        route_plan: RoutePlan,
        per_node_time_ms: float = 100.0,
    ) -> float:
        """
        Estimate execution time for route plan on this cluster.
        
        Args:
            route_plan: Route plan to estimate
            per_node_time_ms: Milliseconds per node
        
        Returns:
            Estimated time in milliseconds
        """
        if self.topology == "flat":
            # Sequential execution
            return len(route_plan.nodes) * per_node_time_ms
        elif self.topology == "hierarchical":
            # Level-by-level execution
            levels = max(
                (node.registry_projection.get("level", 0) for node in route_plan.nodes),
                default=0
            )
            return (levels + 1) * per_node_time_ms * 2
        elif self.topology == "mesh":
            # Mostly parallel with coordination overhead
            return per_node_time_ms + (per_node_time_ms * 0.2)
        
        return per_node_time_ms
    
    def compute_communication_cost(
        self,
        route_plan: RoutePlan,
        bytes_per_message: int = 1024,
    ) -> float:
        """
        Estimate communication cost in bytes.
        
        Args:
            route_plan: Route plan
            bytes_per_message: Bytes per message
        
        Returns:
            Estimated communication cost in bytes
        """
        node_count = len(route_plan.nodes)
        
        if self.topology == "flat":
            # Linear: n-1 messages
            return (node_count - 1) * bytes_per_message
        elif self.topology == "hierarchical":
            # Log(n) depth
            import math
            depth = math.log2(max(node_count, 2))
            return int(depth * node_count * bytes_per_message)
        elif self.topology == "mesh":
            # Full mesh: n*(n-1)/2 pairs
            return int((node_count * (node_count - 1) / 2) * bytes_per_message)
        
        return bytes_per_message
