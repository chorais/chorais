"""
Persona-specific Routing for CEIT‑2.7.1 Distributed Routing.

Handles persona-specific route planning and validation.
"""

from __future__ import annotations

from typing import Any, Optional

from chorais.routing.route_planner import RoutePlan, RoutePlanBuilder


class PersonaRouter:
    """Routes persona execution across partitions."""
    
    def __init__(self, persona_id: str, capabilities: set[str]):
        """
        Initialize persona router.
        
        Args:
            persona_id: Persona identifier
            capabilities: Set of persona capabilities
        """
        self.persona_id = persona_id
        self.capabilities = capabilities
    
    def validate_persona_routing(
        self,
        route_plan: RoutePlan,
    ) -> tuple[bool, list[str]]:
        """
        Validate that route plan is compatible with persona.
        
        Args:
            route_plan: Route plan to validate
        
        Returns:
            (is_valid, error_list)
        """
        errors: list[str] = []
        
        # Check if persona ID matches
        persona_ir = route_plan.persona_ir
        if persona_ir.get("persona_id") != self.persona_id:
            errors.append(f"Route persona_id mismatch: expected {self.persona_id}, got {persona_ir.get('persona_id')}")
        
        # Check if all required capabilities are available
        required_capabilities = set(persona_ir.get("required_capabilities", []))
        if not required_capabilities.issubset(self.capabilities):
            missing = required_capabilities - self.capabilities
            errors.append(f"Missing capabilities: {missing}")
        
        # Validate each node has required capabilities
        for node in route_plan.nodes:
            node_capabilities = node.capabilities
            if not required_capabilities.issubset(node_capabilities):
                missing = required_capabilities - node_capabilities
                errors.append(f"Node {node.partition_id} missing capabilities: {missing}")
        
        return len(errors) == 0, errors
    
    def build_persona_route(
        self,
        persona_ir: dict[str, Any],
        cluster_state: dict[str, Any],
        partition_count: int = 1,
    ) -> RoutePlan:
        """
        Build a route plan for persona execution.
        
        Args:
            persona_ir: Persona IR
            cluster_state: Cluster state
            partition_count: Number of partitions
        
        Returns:
            RoutePlan
        """
        builder = RoutePlanBuilder()
        
        builder.with_route_id(f"persona-route-{self.persona_id}")
        builder.with_persona_ir(persona_ir)
        builder.with_partition_count(partition_count)
        
        # Add nodes from cluster
        cluster_nodes = cluster_state.get("nodes", {})
        node_ids = sorted(cluster_nodes.keys())
        
        for i, node_id in enumerate(node_ids[:partition_count]):
            node_meta = cluster_nodes.get(node_id, {})
            capabilities = frozenset(node_meta.get("capabilities", []))
            
            # Filter to only persona-compatible capabilities
            compatible_capabilities = capabilities & self.capabilities
            if not compatible_capabilities:
                compatible_capabilities = capabilities
            
            builder.add_node(
                partition_id=node_id,
                capabilities=compatible_capabilities,
                cluster_id=node_meta.get("cluster_id"),
            )
        
        # Add persona constraints
        builder.add_governance_constraint("require_all_approved")
        builder.add_provenance_constraint("require_all_lineages_identical")
        
        return builder.build()
