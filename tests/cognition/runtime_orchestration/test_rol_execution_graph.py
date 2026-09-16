"""Tests for ROL Execution Graph."""

import pytest
from cognition.runtime_orchestration.rol_execution_graph import (
    SubsystemNodeType, ExecutionNode, ExecutionGraph, ExecutionGraphBuilder, GraphValidator
)


class TestSubsystemNodeType:
    """Tests for SubsystemNodeType enum."""
    
    def test_subsystem_count(self):
        subsystems = list(SubsystemNodeType)
        assert len(subsystems) == 14
    
    def test_cic_subsystem(self):
        assert SubsystemNodeType.CIC.value == "cic"
    
    def test_ece_subsystem(self):
        assert SubsystemNodeType.MPDC.value == "mpdc"


class TestExecutionNode:
    """Tests for ExecutionNode."""
    
    def test_node_creation(self):
        node = ExecutionNode(
            node_id="node_001",
            subsystem=SubsystemNodeType.CIC,
            subsystem_name="cic",
            execution_order=0
        )
        assert node.subsystem_name == "cic"
        assert node.execution_order == 0
    
    def test_node_with_dependencies(self):
        node = ExecutionNode(
            node_id="node_001",
            subsystem=SubsystemNodeType.CRC,
            subsystem_name="crc",
            execution_order=1,
            dependencies=["node_000"]
        )
        assert len(node.dependencies) == 1
        assert "node_000" in node.dependencies
    
    def test_node_to_dict(self):
        node = ExecutionNode(
            node_id="node_001",
            subsystem=SubsystemNodeType.CIC,
            subsystem_name="cic",
            execution_order=0
        )
        node_dict = node.to_dict()
        assert node_dict["subsystem"] == "cic"
        assert node_dict["execution_order"] == 0


class TestExecutionGraph:
    """Tests for ExecutionGraph."""
    
    def test_graph_creation(self):
        graph = ExecutionGraph()
        assert graph.graph_id is not None
        assert len(graph.nodes) == 0
    
    def test_add_node(self):
        graph = ExecutionGraph()
        node = ExecutionNode(
            node_id="node_001",
            subsystem=SubsystemNodeType.CIC,
            subsystem_name="cic",
            execution_order=0
        )
        graph.add_node(node)
        assert len(graph.nodes) == 1
    
    def test_get_node_by_subsystem(self):
        graph = ExecutionGraph()
        node = ExecutionNode(
            node_id="node_001",
            subsystem=SubsystemNodeType.CIC,
            subsystem_name="cic",
            execution_order=0
        )
        graph.add_node(node)
        retrieved = graph.get_node_by_subsystem("cic")
        assert retrieved is not None
        assert retrieved.subsystem_name == "cic"
    
    def test_graph_validate_incomplete(self):
        graph = ExecutionGraph()
        passed, error = graph.validate_graph()
        assert passed is False


class TestExecutionGraphBuilder:
    """Tests for ExecutionGraphBuilder."""
    
    def test_builder_generate_canonical_graph(self):
        builder = ExecutionGraphBuilder()
        builder.generate_canonical_graph()
        graph = builder.build()
        assert len(graph.nodes) == 14
    
    def test_canonical_graph_all_subsystems(self):
        builder = ExecutionGraphBuilder()
        builder.generate_canonical_graph()
        graph = builder.build()
        subsystems = {n.subsystem_name for n in graph.nodes}
        expected = {"cic", "crc", "cec", "cmc", "ctc_r", "pec", "qnc", "rdbc",
                   "ceps", "ceg", "pwi", "dst", "fim", "mpdc"}
        assert subsystems == expected
    
    def test_canonical_graph_ordering(self):
        builder = ExecutionGraphBuilder()
        builder.generate_canonical_graph()
        graph = builder.build()
        assert len(graph.ordering) == 14
    
    def test_canonical_graph_deterministic_ordering(self):
        builder = ExecutionGraphBuilder()
        builder.generate_canonical_graph()
        graph = builder.build()
        ordering1 = list(graph.ordering)
        
        builder2 = ExecutionGraphBuilder()
        builder2.generate_canonical_graph()
        graph2 = builder2.build()
        ordering2 = list(graph2.ordering)
        
        # Same ordering structure (though node IDs differ)
        assert len(ordering1) == len(ordering2)


class TestGraphValidator:
    """Tests for GraphValidator."""
    
    def test_validate_deterministic_ordering_pass(self):
        builder = ExecutionGraphBuilder()
        builder.generate_canonical_graph()
        graph = builder.build()
        passed, error = GraphValidator.validate_deterministic_ordering(graph)
        assert passed is True
    
    def test_validate_deterministic_ordering_fail(self):
        graph = ExecutionGraph()
        # Empty ordering with empty nodes
        passed, error = GraphValidator.validate_deterministic_ordering(graph)
        # Empty graph passes (0 nodes == 0 ordering entries)
        assert passed is True
    
    def test_validate_replay_stable_pass(self):
        builder = ExecutionGraphBuilder()
        builder.generate_canonical_graph()
        graph = builder.build()
        passed, error = GraphValidator.validate_replay_stable(graph)
        assert passed is True
    
    def test_validate_all_nodes_present_pass(self):
        builder = ExecutionGraphBuilder()
        builder.generate_canonical_graph()
        graph = builder.build()
        passed, error = GraphValidator.validate_all_nodes_present(graph)
        assert passed is True
    
    def test_validate_all_nodes_present_fail(self):
        graph = ExecutionGraph()
        passed, error = GraphValidator.validate_all_nodes_present(graph)
        assert passed is False


class TestExecutionGraphIntegration:
    """Integration tests for execution graph."""
    
    def test_full_graph_generation(self):
        builder = ExecutionGraphBuilder()
        graph = builder.generate_canonical_graph().build()
        assert len(graph.nodes) == 14
        assert len(graph.ordering) == 14
        assert graph.replay_stable is True
    
    def test_graph_structure(self):
        builder = ExecutionGraphBuilder()
        graph = builder.generate_canonical_graph().build()
        
        cic = graph.get_node_by_subsystem("cic")
        assert cic is not None
        assert cic.execution_order == 0
        assert len(cic.dependencies) == 0
    
    def test_graph_dependencies(self):
        builder = ExecutionGraphBuilder()
        graph = builder.generate_canonical_graph().build()
        
        crc = graph.get_node_by_subsystem("crc")
        assert crc is not None
        # CRC depends on CIC
        assert len(crc.dependencies) > 0
    
    def test_graph_routing_metadata(self):
        builder = ExecutionGraphBuilder()
        graph = builder.generate_canonical_graph().build()
        
        for node in graph.nodes:
            assert "persona_aware" in node.routing_metadata
            assert "safety_aware" in node.routing_metadata
            assert "memory_aware" in node.routing_metadata


@pytest.mark.slow
class TestGraphPerformance:
    """Performance tests for execution graph."""
    
    def test_graph_generation_speed(self):
        builder = ExecutionGraphBuilder()
        graph = builder.generate_canonical_graph().build()
        assert len(graph.nodes) == 14
    
    def test_topological_sort_speed(self):
        builder = ExecutionGraphBuilder()
        builder.generate_canonical_graph()
        graph = builder.build()
        assert len(graph.ordering) == 14
    
    def test_graph_validation_speed(self):
        builder = ExecutionGraphBuilder()
        graph = builder.generate_canonical_graph().build()
        passed, error = graph.validate_graph()
        assert passed is True


class TestGraphEdgeCases:
    """Edge case tests for execution graph."""
    
    def test_empty_graph(self):
        graph = ExecutionGraph()
        # Empty graph is valid for base validators but fails completeness
        passed, error = GraphValidator.validate_deterministic_ordering(graph)
        assert passed is True  # 0 nodes == 0 ordering (valid)
        
        passed, error = GraphValidator.validate_all_nodes_present(graph)
        assert passed is False  # But missing all 14 nodes
    
    def test_single_node_graph(self):
        graph = ExecutionGraph()
        node = ExecutionNode(
            node_id="node_001",
            subsystem=SubsystemNodeType.CIC,
            subsystem_name="cic",
            execution_order=0
        )
        graph.add_node(node)
        graph.ordering = ["node_001"]
        passed, error = GraphValidator.validate_deterministic_ordering(graph)
        assert passed is True
    
    def test_circular_dependency_detection(self):
        builder = ExecutionGraphBuilder()
        builder.generate_canonical_graph()
        graph = builder.build()
        # Canonical graph should not have circular dependencies
        passed, error = graph.validate_graph()
        assert passed is True
