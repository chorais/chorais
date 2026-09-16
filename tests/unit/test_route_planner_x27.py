"""
Unit tests for Route Planner (CEIT‑2.7.1).

Tests route plan construction, canonicalization, and validation.
"""

import pytest
import hashlib
import json
from chorais.routing.route_planner import (
    RouteNode,
    RoutePlan,
    RoutePlanBuilder,
    build_route_plan,
)


class TestRouteNode:
    """Tests for RouteNode."""
    
    def test_route_node_creation(self):
        """Test basic route node creation."""
        node = RouteNode(
            partition_id="partition-0",
            node_index=0,
            capabilities=frozenset(["read", "write"]),
        )
        assert node.partition_id == "partition-0"
        assert node.node_index == 0
        assert "read" in node.capabilities
    
    def test_route_node_immutable(self):
        """Test that route nodes are immutable (frozen)."""
        node = RouteNode(
            partition_id="partition-0",
            node_index=0,
        )
        with pytest.raises(Exception):  # FrozenInstanceError
            node.partition_id = "partition-1"
    
    def test_route_node_canonical_dict(self):
        """Test canonical dict generation."""
        node = RouteNode(
            partition_id="partition-0",
            node_index=0,
            capabilities=frozenset(["write", "read"]),  # Unordered
        )
        canonical = node.to_canonical_dict()
        
        # Should have sorted capabilities
        assert canonical["capabilities"] == ["read", "write"]
        assert canonical["partition_id"] == "partition-0"
        assert canonical["node_index"] == 0
    
    def test_route_node_deterministic_hash(self):
        """Test deterministic hashing of nodes."""
        node1 = RouteNode(
            partition_id="partition-0",
            node_index=0,
            capabilities=frozenset(["write", "read"]),
        )
        node2 = RouteNode(
            partition_id="partition-0",
            node_index=0,
            capabilities=frozenset(["read", "write"]),
        )
        
        # Same node with different capability order should have same hash
        assert node1.canonical_hash() == node2.canonical_hash()
    
    def test_route_node_with_registry_projection(self):
        """Test node with registry projection."""
        projection = {"trust_rank": 0.99, "uptime": 0.98}
        node = RouteNode(
            partition_id="partition-0",
            node_index=0,
            registry_projection=projection,
        )
        
        canonical = node.to_canonical_dict()
        assert canonical["registry_projection"] == projection


class TestRoutePlan:
    """Tests for RoutePlan."""
    
    def test_route_plan_creation(self):
        """Test basic route plan creation."""
        nodes = (
            RouteNode(partition_id="p0", node_index=0),
            RouteNode(partition_id="p1", node_index=1),
        )
        
        plan = RoutePlan(
            route_id="route-001",
            nodes=nodes,
            partition_count=2,
        )
        
        assert plan.route_id == "route-001"
        assert len(plan.nodes) == 2
        assert plan.partition_count == 2
    
    def test_route_plan_immutable(self):
        """Test that route plans are immutable."""
        plan = RoutePlan(route_id="route-001", partition_count=1)
        with pytest.raises(Exception):  # FrozenInstanceError
            plan.route_id = "route-002"
    
    def test_route_plan_validation_valid(self):
        """Test validation of valid route plan."""
        nodes = (
            RouteNode(partition_id="p0", node_index=0),
            RouteNode(partition_id="p1", node_index=1),
        )
        
        plan = RoutePlan(
            route_id="route-001",
            nodes=nodes,
            partition_count=2,
        )
        
        is_valid, errors = plan.validate()
        assert is_valid
        assert len(errors) == 0
    
    def test_route_plan_validation_empty_id(self):
        """Test validation fails with empty route_id."""
        plan = RoutePlan(route_id="", partition_count=1)
        is_valid, errors = plan.validate()
        assert not is_valid
        assert "route_id cannot be empty" in errors[0]
    
    def test_route_plan_validation_partition_mismatch(self):
        """Test validation fails when node count doesn't match partition count."""
        nodes = (RouteNode(partition_id="p0", node_index=0),)
        plan = RoutePlan(
            route_id="route-001",
            nodes=nodes,
            partition_count=2,
        )
        
        is_valid, errors = plan.validate()
        assert not is_valid
        assert any("partition_count" in e for e in errors)
    
    def test_route_plan_validation_node_ordering(self):
        """Test validation fails with incorrect node ordering."""
        nodes = (
            RouteNode(partition_id="p0", node_index=1),  # Wrong index
            RouteNode(partition_id="p1", node_index=0),
        )
        
        plan = RoutePlan(
            route_id="route-001",
            nodes=nodes,
            partition_count=2,
        )
        
        is_valid, errors = plan.validate()
        assert not is_valid
        assert any("index" in e.lower() for e in errors)
    
    def test_route_plan_canonical_dict(self):
        """Test canonical dict generation."""
        nodes = (RouteNode(partition_id="p0", node_index=0),)
        plan = RoutePlan(
            route_id="route-001",
            nodes=nodes,
            persona_ir={"type": "default"},
            scena_ir={"type": "linear"},
            partition_count=1,
        )
        
        canonical = plan.to_canonical_dict()
        assert canonical["route_id"] == "route-001"
        assert canonical["partition_count"] == 1
        assert len(canonical["nodes"]) == 1
    
    def test_route_plan_deterministic_hash(self):
        """Test deterministic hashing."""
        nodes1 = (RouteNode(partition_id="p0", node_index=0),)
        nodes2 = (RouteNode(partition_id="p0", node_index=0),)
        
        plan1 = RoutePlan(route_id="route-001", nodes=nodes1, partition_count=1)
        plan2 = RoutePlan(route_id="route-001", nodes=nodes2, partition_count=1)
        
        assert plan1.canonical_hash() == plan2.canonical_hash()
    
    def test_route_plan_hash_changes_with_content(self):
        """Test that hash changes when content changes."""
        nodes1 = (RouteNode(partition_id="p0", node_index=0),)
        nodes2 = (RouteNode(partition_id="p1", node_index=0),)
        
        plan1 = RoutePlan(route_id="route-001", nodes=nodes1, partition_count=1)
        plan2 = RoutePlan(route_id="route-001", nodes=nodes2, partition_count=1)
        
        assert plan1.canonical_hash() != plan2.canonical_hash()


class TestRoutePlanBuilder:
    """Tests for RoutePlanBuilder."""
    
    def test_builder_basic(self):
        """Test basic builder usage."""
        builder = RoutePlanBuilder()
        plan = (
            builder
            .with_route_id("route-001")
            .with_partition_count(2)
            .add_node("p0", frozenset(["read"]))
            .add_node("p1", frozenset(["write"]))
            .build()
        )
        
        assert plan.route_id == "route-001"
        assert len(plan.nodes) == 2
        assert plan.partition_count == 2
    
    def test_builder_with_ir(self):
        """Test builder with IR specs."""
        builder = RoutePlanBuilder()
        plan = (
            builder
            .with_route_id("route-001")
            .with_persona_ir({"persona_id": "test"})
            .with_scena_ir({"scena_id": "test"})
            .with_partition_count(1)
            .add_node("p0", frozenset())
            .build()
        )
        
        assert plan.persona_ir["persona_id"] == "test"
        assert plan.scena_ir["scena_id"] == "test"
    
    def test_builder_with_constraints(self):
        """Test builder with constraints."""
        builder = RoutePlanBuilder()
        plan = (
            builder
            .with_route_id("route-001")
            .add_governance_constraint("require_all_approved")
            .add_provenance_constraint("require_all_lineages_identical")
            .add_registry_constraint("consistency_level:strong")
            .with_partition_count(1)
            .add_node("p0", frozenset())
            .build()
        )
        
        assert "require_all_approved" in plan.governance_constraints
        assert "require_all_lineages_identical" in plan.provenance_constraints
        assert "consistency_level:strong" in plan.registry_constraints
    
    def test_builder_node_ordering(self):
        """Test that nodes are added in order."""
        builder = RoutePlanBuilder()
        plan = (
            builder
            .with_route_id("route-001")
            .with_partition_count(3)
            .add_node("p0", frozenset())
            .add_node("p1", frozenset())
            .add_node("p2", frozenset())
            .build()
        )
        
        for i, node in enumerate(plan.nodes):
            assert node.node_index == i
    
    def test_builder_topology(self):
        """Test builder with cluster topology."""
        topology = {"type": "flat", "capacity": 256}
        builder = RoutePlanBuilder()
        plan = (
            builder
            .with_route_id("route-001")
            .with_cluster_topology(topology)
            .with_partition_count(1)
            .add_node("p0", frozenset())
            .build()
        )
        
        assert plan.cluster_topology["type"] == "flat"
        assert plan.cluster_topology["capacity"] == 256


class TestBuildRoutePlan:
    """Tests for build_route_plan function."""
    
    def test_build_route_plan_basic(self):
        """Test basic route plan building."""
        scena_ir = {"type": "linear"}
        persona_ir = {"type": "default"}
        cluster_state = {
            "nodes": {
                "p0": {"capabilities": ["read", "write"]},
            },
            "topology": {"type": "flat"},
        }
        registry_state = {}
        
        plan = build_route_plan(
            scena_ir=scena_ir,
            persona_ir=persona_ir,
            cluster_state=cluster_state,
            registry_state=registry_state,
            partition_count=1,
        )
        
        assert plan.scena_ir == scena_ir
        assert plan.persona_ir == persona_ir
        assert len(plan.nodes) == 1
    
    def test_build_route_plan_multi_partition(self):
        """Test multi-partition route plan building."""
        cluster_state = {
            "nodes": {
                "p0": {"capabilities": ["read"]},
                "p1": {"capabilities": ["write"]},
                "p2": {"capabilities": ["compute"]},
            },
            "topology": {"type": "flat"},
        }
        
        plan = build_route_plan(
            scena_ir={},
            persona_ir={},
            cluster_state=cluster_state,
            registry_state={},
            partition_count=3,
        )
        
        assert len(plan.nodes) == 3
        assert plan.partition_count == 3
    
    def test_build_route_plan_with_constraints(self):
        """Test route plan building with constraints."""
        registry_state = {
            "governance_constraints": ["require_all_approved"],
            "provenance_constraints": ["require_all_lineages_identical"],
            "consistency_constraints": ["consistency_level:strong"],
        }
        cluster_state = {
            "nodes": {"p0": {}},
            "topology": {},
        }
        
        plan = build_route_plan(
            scena_ir={},
            persona_ir={},
            cluster_state=cluster_state,
            registry_state=registry_state,
            partition_count=1,
        )
        
        assert "require_all_approved" in plan.governance_constraints
        assert "require_all_lineages_identical" in plan.provenance_constraints
        assert "consistency_level:strong" in plan.registry_constraints
    
    def test_build_route_plan_node_projections(self):
        """Test route plan with registry node projections."""
        registry_state = {
            "node_projections": {
                "p0": {"trust_rank": 0.95},
                "p1": {"trust_rank": 0.90},
            },
        }
        cluster_state = {
            "nodes": {
                "p0": {"capabilities": []},
                "p1": {"capabilities": []},
            },
            "topology": {},
        }
        
        plan = build_route_plan(
            scena_ir={},
            persona_ir={},
            cluster_state=cluster_state,
            registry_state=registry_state,
            partition_count=2,
        )
        
        assert plan.nodes[0].registry_projection.get("trust_rank") == 0.95
        assert plan.nodes[1].registry_projection.get("trust_rank") == 0.90
    
    def test_build_route_plan_deterministic_id(self):
        """Test that route ID is deterministic."""
        cluster_state = {"nodes": {"p0": {}}, "topology": {}}
        scena_ir = {"type": "linear"}
        persona_ir = {"persona_id": "test"}
        
        plan1 = build_route_plan(
            scena_ir=scena_ir,
            persona_ir=persona_ir,
            cluster_state=cluster_state,
            registry_state={},
            partition_count=1,
        )
        
        plan2 = build_route_plan(
            scena_ir=scena_ir,
            persona_ir=persona_ir,
            cluster_state=cluster_state,
            registry_state={},
            partition_count=1,
        )
        
        assert plan1.route_id == plan2.route_id


class TestRoutePlanCanonical:
    """Tests for canonical ordering and hashing."""
    
    def test_nodes_canonical_ordering(self):
        """Test that nodes maintain canonical ordering."""
        builder = RoutePlanBuilder()
        plan = (
            builder
            .with_route_id("route-001")
            .with_partition_count(5)
            .add_node("p0", frozenset())
            .add_node("p1", frozenset())
            .add_node("p2", frozenset())
            .add_node("p3", frozenset())
            .add_node("p4", frozenset())
            .build()
        )
        
        # Indices should be sequential 0-4
        indices = [node.node_index for node in plan.nodes]
        assert indices == list(range(5))
    
    def test_constraints_sorted(self):
        """Test that constraints are sorted for canonicalization."""
        builder = RoutePlanBuilder()
        plan = (
            builder
            .with_route_id("route-001")
            .add_governance_constraint("z_constraint")
            .add_governance_constraint("a_constraint")
            .add_governance_constraint("m_constraint")
            .with_partition_count(1)
            .add_node("p0", frozenset())
            .build()
        )
        
        # Constraints should be sorted
        constraints = list(plan.governance_constraints)
        assert constraints == sorted(constraints)
    
    def test_capabilities_sorted_in_hash(self):
        """Test that capabilities are sorted in canonical hash."""
        node1 = RouteNode(
            partition_id="p0",
            node_index=0,
            capabilities=frozenset(["z", "a", "m"]),
        )
        node2 = RouteNode(
            partition_id="p0",
            node_index=0,
            capabilities=frozenset(["a", "m", "z"]),
        )
        
        # Different frozensets but same canonical hash
        assert node1.canonical_hash() == node2.canonical_hash()


class TestRoutePlanEdgeCases:
    """Tests for edge cases."""
    
    def test_empty_partition_count(self):
        """Test handling of zero partition count."""
        plan = RoutePlan(route_id="route-001", partition_count=0)
        is_valid, errors = plan.validate()
        assert not is_valid
        assert any("partition_count" in e for e in errors)
    
    def test_large_partition_count(self):
        """Test handling of large partition count."""
        nodes = tuple(
            RouteNode(partition_id=f"p{i}", node_index=i)
            for i in range(256)
        )
        plan = RoutePlan(
            route_id="route-001",
            nodes=nodes,
            partition_count=256,
        )
        
        is_valid, errors = plan.validate()
        assert is_valid
    
    def test_very_long_route_id(self):
        """Test handling of very long route ID."""
        long_id = "x" * 1000
        plan = RoutePlan(
            route_id=long_id,
            nodes=(RouteNode(partition_id="p0", node_index=0),),
            partition_count=1,
        )
        
        is_valid, errors = plan.validate()
        assert is_valid
        assert plan.canonical_hash()  # Should compute hash without error
    
    def test_unicode_in_partition_id(self):
        """Test handling of unicode characters."""
        node = RouteNode(
            partition_id="partition-🚀",
            node_index=0,
        )
        
        assert node.canonical_hash()  # Should handle unicode
    
    def test_empty_capabilities(self):
        """Test nodes with no capabilities."""
        node = RouteNode(
            partition_id="p0",
            node_index=0,
            capabilities=frozenset(),
        )
        
        plan = RoutePlan(
            route_id="route-001",
            nodes=(node,),
            partition_count=1,
        )
        
        is_valid, errors = plan.validate()
        assert is_valid
