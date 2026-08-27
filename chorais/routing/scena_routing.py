"""
Scena-specific Routing for CEIT‑2.7.1 Distributed Routing.

Handles scena-specific route planning and validation.
"""

from __future__ import annotations

from typing import Any, Optional

from chorais.routing.route_planner import RoutePlan, RoutePlanBuilder


class ScenaRouter:
    """Routes scena execution across partitions."""
    
    def __init__(self, scena_type: str):
        """
        Initialize scena router.
        
        Args:
            scena_type: Type of scena (e.g., "linear", "branching", "loop")
        """
        self.scena_type = scena_type
    
    def validate_scena_routing(
        self,
        route_plan: RoutePlan,
    ) -> tuple[bool, list[str]]:
        """
        Validate that route plan is compatible with scena.
        
        Args:
            route_plan: Route plan to validate
        
        Returns:
            (is_valid, error_list)
        """
        errors: list[str] = []
        
        scena_ir = route_plan.scena_ir
        scena_nodes = scena_ir.get("nodes", [])
        
        # Check if scena has nodes
        if not scena_nodes:
            errors.append("Scena IR has no nodes")
        
        # Validate node types match scena structure
        scena_node_types = set(node.get("type", "unknown") for node in scena_nodes)
        required_types = self._get_required_node_types_for_scena()
        
        if required_types and not required_types.issubset(scena_node_types):
            missing = required_types - scena_node_types
            errors.append(f"Scena missing required node types: {missing}")
        
        # Validate partition count is sufficient for scena
        min_partitions = self._get_min_partitions_for_scena(scena_ir)
        if route_plan.partition_count < min_partitions:
            errors.append(f"Insufficient partitions ({route_plan.partition_count}) for scena (requires {min_partitions})")
        
        return len(errors) == 0, errors
    
    def build_scena_route(
        self,
        scena_ir: dict[str, Any],
        cluster_state: dict[str, Any],
        partition_count: int = 1,
    ) -> RoutePlan:
        """
        Build a route plan for scena execution.
        
        Args:
            scena_ir: Scena IR
            cluster_state: Cluster state
            partition_count: Number of partitions
        
        Returns:
            RoutePlan
        """
        builder = RoutePlanBuilder()
        
        builder.with_route_id(f"scena-route-{self.scena_type}")
        builder.with_scena_ir(scena_ir)
        builder.with_partition_count(partition_count)
        
        # Add nodes from cluster
        cluster_nodes = cluster_state.get("nodes", {})
        node_ids = sorted(cluster_nodes.keys())
        
        for i, node_id in enumerate(node_ids[:partition_count]):
            node_meta = cluster_nodes.get(node_id, {})
            capabilities = frozenset(node_meta.get("capabilities", []))
            
            builder.add_node(
                partition_id=node_id,
                capabilities=capabilities,
                cluster_id=node_meta.get("cluster_id"),
            )
        
        # Add scena constraints based on type
        if self.scena_type == "branching":
            builder.add_governance_constraint("require_all_approved")
            builder.add_registry_constraint("consistency_level:eventual")
        elif self.scena_type == "loop":
            builder.add_governance_constraint("decision_ordering_strict")
            builder.add_provenance_constraint("require_all_lineages_identical")
        else:  # linear
            builder.add_governance_constraint("require_all_approved")
            builder.add_provenance_constraint("require_all_lineages_identical")
        
        return builder.build()
    
    def _get_required_node_types_for_scena(self) -> set[str]:
        """Get required node types for scena type."""
        if self.scena_type == "branching":
            return {"persona-invoke", "conditional"}
        elif self.scena_type == "loop":
            return {"persona-invoke", "loop"}
        else:  # linear
            return {"persona-invoke"}
    
    def _get_min_partitions_for_scena(self, scena_ir: dict[str, Any]) -> int:
        """Get minimum partitions required for scena."""
        nodes = scena_ir.get("nodes", [])
        
        # Branching requires more partitions for parallel branches
        if self.scena_type == "branching":
            branches = len([n for n in nodes if n.get("type") == "conditional"])
            return max(1, branches)
        
        # Others work with single partition
        return 1
