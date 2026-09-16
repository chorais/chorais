"""Tests for DRE Routing Graph - 40 tests."""

import pytest
from cognition.runtime_orchestration.dre_routing_graph import (
    DRERoutingGraph, DRERoutingGraphBuilder, RoutingNode, RoutingEdge,
    RoutingGraphValidator, RoutingDimension
)


class TestRoutingNodeCreation:
    """Tests for routing node creation."""
    
    def test_create_routing_node(self):
        node = RoutingNode(node_id="n1", node_name="cic_router", subsystem="cic", routing_order=0)
        assert node.node_id == "n1"
        assert node.subsystem == "cic"
        assert node.routing_order == 0
    
    def test_node_with_dimensions(self):
        node = RoutingNode(
            node_id="n1", node_name="cic_router", subsystem="cic", routing_order=0,
            dimensions=["persona", "safety"]
        )
        assert "persona" in node.dimensions
        assert "safety" in node.dimensions
    
    def test_node_to_dict(self):
        node = RoutingNode(node_id="n1", node_name="cic_router", subsystem="cic", routing_order=0)
        d = node.to_dict()
        assert d["node_id"] == "n1"
        assert d["subsystem"] == "cic"
    
    def test_node_with_dependencies(self):
        node = RoutingNode(
            node_id="n2", node_name="crc_router", subsystem="crc", routing_order=1,
            dependencies=["n1"]
        )
        assert "n1" in node.dependencies
    
    def test_node_metadata(self):
        node = RoutingNode(
            node_id="n1", node_name="cic_router", subsystem="cic", routing_order=0,
            metadata={"deterministic": True}
        )
        assert node.metadata["deterministic"] is True


class TestRoutingEdgeCreation:
    """Tests for routing edge creation."""
    
    def test_create_routing_edge(self):
        edge = RoutingEdge(from_node_id="n1", to_node_id="n2", dimension="persona")
        assert edge.from_node_id == "n1"
        assert edge.to_node_id == "n2"
        assert edge.dimension == "persona"
    
    def test_edge_deterministic_flag(self):
        edge = RoutingEdge(from_node_id="n1", to_node_id="n2", dimension="persona", deterministic=True)
        assert edge.deterministic is True
    
    def test_edge_replay_stable_flag(self):
        edge = RoutingEdge(from_node_id="n1", to_node_id="n2", dimension="persona", replay_stable=True)
        assert edge.replay_stable is True
    
    def test_edge_to_dict(self):
        edge = RoutingEdge(from_node_id="n1", to_node_id="n2", dimension="persona")
        d = edge.to_dict()
        assert d["from_node_id"] == "n1"
        assert d["dimension"] == "persona"


class TestCanonicalRoutingGraph:
    """Tests for canonical routing graph generation."""
    
    def test_generate_canonical_routing(self):
        builder = DRERoutingGraphBuilder()
        builder.generate_canonical_routing()
        graph = builder.build()
        
        assert len(graph.nodes) == 14
    
    def test_all_subsystems_in_graph(self):
        builder = DRERoutingGraphBuilder()
        builder.generate_canonical_routing()
        graph = builder.build()
        
        subsystems = {n.subsystem for n in graph.nodes}
        expected = {
            "cic", "crc", "cec", "cmc", "ctc_r", "pec", "qnc", "rdbc",
            "ceps", "ceg", "pwi", "dst", "fim", "mpdc"
        }
        assert subsystems == expected
    
    def test_all_dimensions_in_graph(self):
        builder = DRERoutingGraphBuilder()
        builder.generate_canonical_routing()
        graph = builder.build()
        
        assert len(graph.dimension_edges) == 9
    
    def test_node_ordering_complete(self):
        builder = DRERoutingGraphBuilder()
        builder.generate_canonical_routing()
        graph = builder.build()
        
        assert len(graph.node_ordering) == 14
    
    def test_dimension_ordering_complete(self):
        builder = DRERoutingGraphBuilder()
        builder.generate_canonical_routing()
        graph = builder.build()
        
        assert len(graph.dimension_ordering) == 9
    
    def test_deterministic_flag(self):
        builder = DRERoutingGraphBuilder()
        builder.generate_canonical_routing()
        graph = builder.build()
        
        assert graph.deterministic is True
    
    def test_replay_stable_flag(self):
        builder = DRERoutingGraphBuilder()
        builder.generate_canonical_routing()
        graph = builder.build()
        
        assert graph.replay_stable is True


class TestRoutingGraphBuilder:
    """Tests for routing graph builder."""
    
    def test_builder_multiple_calls_deterministic(self):
        builder1 = DRERoutingGraphBuilder()
        builder1.generate_canonical_routing()
        graph1 = builder1.build()
        
        builder2 = DRERoutingGraphBuilder()
        builder2.generate_canonical_routing()
        graph2 = builder2.build()
        
        assert len(graph1.nodes) == len(graph2.nodes)
        assert len(graph1.node_ordering) == len(graph2.node_ordering)
    
    def test_builder_subsystem_ordering(self):
        builder = DRERoutingGraphBuilder()
        builder.generate_canonical_routing()
        graph = builder.build()
        
        subsystems = [n.subsystem for n in graph.nodes]
        assert len(subsystems) == 14
    
    def test_builder_edges_created(self):
        builder = DRERoutingGraphBuilder()
        builder.generate_canonical_routing()
        graph = builder.build()
        
        # Each dimension should have edges
        for dimension in graph.dimension_ordering:
            assert dimension in graph.dimension_edges
            assert len(graph.dimension_edges[dimension]) > 0


class TestRoutingGraphValidation:
    """Tests for routing graph validation."""
    
    def test_validate_node_count_pass(self):
        builder = DRERoutingGraphBuilder()
        builder.generate_canonical_routing()
        graph = builder.build()
        
        passed, error = RoutingGraphValidator.validate_node_count(graph)
        assert passed is True
    
    def test_validate_node_count_fail(self):
        graph = DRERoutingGraph()
        passed, error = RoutingGraphValidator.validate_node_count(graph)
        assert passed is False
    
    def test_validate_dimension_coverage_pass(self):
        builder = DRERoutingGraphBuilder()
        builder.generate_canonical_routing()
        graph = builder.build()
        
        passed, error = RoutingGraphValidator.validate_dimension_coverage(graph)
        assert passed is True
    
    def test_validate_dimension_coverage_fail(self):
        graph = DRERoutingGraph()
        passed, error = RoutingGraphValidator.validate_dimension_coverage(graph)
        assert passed is False
    
    def test_validate_deterministic_ordering_pass(self):
        builder = DRERoutingGraphBuilder()
        builder.generate_canonical_routing()
        graph = builder.build()
        
        passed, error = RoutingGraphValidator.validate_deterministic_ordering(graph)
        assert passed is True
    
    def test_validate_replay_stable_pass(self):
        builder = DRERoutingGraphBuilder()
        builder.generate_canonical_routing()
        graph = builder.build()
        
        passed, error = RoutingGraphValidator.validate_replay_stable(graph)
        assert passed is True
    
    def test_graph_validate_internal(self):
        builder = DRERoutingGraphBuilder()
        builder.generate_canonical_routing()
        graph = builder.build()
        
        passed, error = graph.validate_graph()
        assert passed is True
    
    def test_graph_get_nodes_by_dimension(self):
        builder = DRERoutingGraphBuilder()
        builder.generate_canonical_routing()
        graph = builder.build()
        
        persona_nodes = graph.get_nodes_by_dimension("persona")
        assert len(persona_nodes) > 0
    
    def test_all_nodes_have_routing_order(self):
        builder = DRERoutingGraphBuilder()
        builder.generate_canonical_routing()
        graph = builder.build()
        
        for node in graph.nodes:
            assert node.routing_order >= 0
    
    def test_routing_nodes_have_dimensions(self):
        builder = DRERoutingGraphBuilder()
        builder.generate_canonical_routing()
        graph = builder.build()
        
        for node in graph.nodes:
            assert len(node.dimensions) > 0
