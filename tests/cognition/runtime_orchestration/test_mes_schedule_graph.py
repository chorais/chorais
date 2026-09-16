"""Test suite for MES schedule graph."""

import pytest
from cognition.runtime_orchestration.mes_schedule_graph import (
    ScheduleNode, MESScheduleGraph, MESScheduleGraphBuilder, ScheduleGraphValidator
)


class TestScheduleNode:
    """Test schedule node."""
    
    def test_node_creation(self):
        node = ScheduleNode(
            node_id="node1",
            stage="entry",
            subsystem="cic",
            execution_order=0
        )
        assert node.node_id == "node1"
        assert node.stage == "entry"
        assert node.subsystem == "cic"
    
    def test_node_with_dependencies(self):
        node = ScheduleNode(
            node_id="node2",
            stage="pre_verification",
            subsystem="crc",
            execution_order=1,
            dependencies=["node1"]
        )
        assert len(node.dependencies) == 1
        assert node.dependencies[0] == "node1"
    
    def test_node_to_dict(self):
        node = ScheduleNode(
            node_id="node1",
            stage="entry",
            subsystem="cic",
            execution_order=0
        )
        d = node.to_dict()
        assert d["node_id"] == "node1"
        assert d["stage"] == "entry"
        assert d["subsystem"] == "cic"


class TestMESScheduleGraph:
    """Test MES schedule graph."""
    
    def test_graph_creation(self):
        graph = MESScheduleGraph()
        assert graph.replay_stable is True
        assert graph.deterministic is True
    
    def test_graph_add_node(self):
        graph = MESScheduleGraph()
        node = ScheduleNode(
            node_id="node1",
            stage="entry",
            subsystem="cic",
            execution_order=0
        )
        graph.add_node(node)
        assert len(graph.nodes) == 1
    
    def test_graph_get_nodes_by_stage(self):
        graph = MESScheduleGraph()
        node1 = ScheduleNode(
            node_id="node1",
            stage="entry",
            subsystem="cic",
            execution_order=0
        )
        node2 = ScheduleNode(
            node_id="node2",
            stage="entry",
            subsystem="crc",
            execution_order=1
        )
        graph.add_node(node1)
        graph.add_node(node2)
        
        entry_nodes = graph.get_nodes_by_stage("entry")
        assert len(entry_nodes) == 2
    
    def test_graph_get_node_by_stage_subsystem(self):
        graph = MESScheduleGraph()
        node = ScheduleNode(
            node_id="node1",
            stage="entry",
            subsystem="cic",
            execution_order=0
        )
        graph.add_node(node)
        
        found = graph.get_node_by_stage_subsystem("entry", "cic")
        assert found is not None
        assert found.node_id == "node1"
    
    def test_graph_to_dict(self):
        graph = MESScheduleGraph()
        d = graph.to_dict()
        assert "graph_id" in d
        assert d["node_count"] == 0
        assert d["replay_stable"] is True


class TestMESScheduleGraphBuilder:
    """Test schedule graph builder."""
    
    def test_builder_initialization(self):
        builder = MESScheduleGraphBuilder()
        assert len(builder.stages) == 5
        assert len(builder.subsystems) == 14
    
    def test_generate_canonical_schedule(self):
        builder = MESScheduleGraphBuilder()
        builder.generate_canonical_schedule()
        graph = builder.build()
        
        assert len(graph.nodes) == 70  # 5 stages × 14 subsystems
        assert len(graph.stage_ordering) == 5
    
    def test_canonical_graph_stages(self):
        builder = MESScheduleGraphBuilder()
        builder.generate_canonical_schedule()
        graph = builder.build()
        
        stages = {n.stage for n in graph.nodes}
        assert len(stages) == 5
        assert "entry" in stages
        assert "exit" in stages
    
    def test_canonical_graph_subsystems(self):
        builder = MESScheduleGraphBuilder()
        builder.generate_canonical_schedule()
        graph = builder.build()
        
        subsystems = {n.subsystem for n in graph.nodes}
        assert len(subsystems) == 14
        assert "cic" in subsystems
        assert "mpdc" in subsystems
    
    def test_canonical_graph_deterministic_ordering(self):
        builder = MESScheduleGraphBuilder()
        builder.generate_canonical_schedule()
        graph = builder.build()
        
        assert len(graph.node_ordering) == 70
        assert len(set(graph.node_ordering)) == 70  # All unique


class TestScheduleGraphValidator:
    """Test schedule graph validator."""
    
    def test_validate_node_count_pass(self):
        builder = MESScheduleGraphBuilder()
        builder.generate_canonical_schedule()
        graph = builder.build()
        
        passed, error = ScheduleGraphValidator.validate_node_count(graph)
        assert passed is True
    
    def test_validate_node_count_fail(self):
        graph = MESScheduleGraph()
        passed, error = ScheduleGraphValidator.validate_node_count(graph)
        assert passed is False
    
    def test_validate_stage_coverage_pass(self):
        builder = MESScheduleGraphBuilder()
        builder.generate_canonical_schedule()
        graph = builder.build()
        
        passed, error = ScheduleGraphValidator.validate_stage_coverage(graph)
        assert passed is True
    
    def test_validate_subsystem_coverage_pass(self):
        builder = MESScheduleGraphBuilder()
        builder.generate_canonical_schedule()
        graph = builder.build()
        
        passed, error = ScheduleGraphValidator.validate_subsystem_coverage(graph)
        assert passed is True
    
    def test_validate_deterministic_ordering_pass(self):
        builder = MESScheduleGraphBuilder()
        builder.generate_canonical_schedule()
        graph = builder.build()
        
        passed, error = ScheduleGraphValidator.validate_deterministic_ordering(graph)
        assert passed is True
    
    def test_validate_replay_stable_pass(self):
        builder = MESScheduleGraphBuilder()
        builder.generate_canonical_schedule()
        graph = builder.build()
        
        passed, error = ScheduleGraphValidator.validate_replay_stable(graph)
        assert passed is True
    
    def test_validate_replay_stable_fail(self):
        graph = MESScheduleGraph()
        graph.replay_stable = False
        
        passed, error = ScheduleGraphValidator.validate_replay_stable(graph)
        assert passed is False
    
    def test_graph_validate_internal(self):
        builder = MESScheduleGraphBuilder()
        builder.generate_canonical_schedule()
        graph = builder.build()
        
        passed, error = graph.validate_graph()
        assert passed is True
    
    def test_all_subsystems_in_each_stage(self):
        builder = MESScheduleGraphBuilder()
        builder.generate_canonical_schedule()
        graph = builder.build()
        
        expected_subsystems = {
            "cic", "crc", "cec", "cmc", "ctc_r", "pec", "qnc", "rdbc",
            "ceps", "ceg", "pwi", "dst", "fim", "mpdc"
        }
        
        stages = {"entry", "pre_verification", "execution", "post_verification", "exit"}
        for stage in stages:
            stage_nodes = graph.get_nodes_by_stage(stage)
            stage_subsystems = {n.subsystem for n in stage_nodes}
            assert stage_subsystems == expected_subsystems
    
    def test_node_execution_order_deterministic(self):
        builder = MESScheduleGraphBuilder()
        builder.generate_canonical_schedule()
        graph = builder.build()
        
        for i, node_id in enumerate(graph.node_ordering):
            node = next((n for n in graph.nodes if n.node_id == node_id), None)
            assert node is not None
    
    def test_schedule_graph_edges_valid(self):
        builder = MESScheduleGraphBuilder()
        builder.generate_canonical_schedule()
        graph = builder.build()
        
        all_node_ids = {n.node_id for n in graph.nodes}
        for node_id, deps in graph.edges.items():
            assert node_id in all_node_ids
            for dep in deps:
                assert dep in all_node_ids
    
    def test_stage_ordering_complete(self):
        builder = MESScheduleGraphBuilder()
        builder.generate_canonical_schedule()
        graph = builder.build()
        
        expected_stages = ["entry", "pre_verification", "execution", "post_verification", "exit"]
        assert graph.stage_ordering == expected_stages
    
    def test_canonical_graph_deterministic_property(self):
        builder = MESScheduleGraphBuilder()
        builder.generate_canonical_schedule()
        graph = builder.build()
        
        assert graph.deterministic is True
        assert graph.replay_stable is True
    
    def test_multiple_stage_instances_idempotent(self):
        builder1 = MESScheduleGraphBuilder()
        builder1.generate_canonical_schedule()
        graph1 = builder1.build()
        
        builder2 = MESScheduleGraphBuilder()
        builder2.generate_canonical_schedule()
        graph2 = builder2.build()
        
        assert len(graph1.nodes) == len(graph2.nodes)
        assert len(graph1.node_ordering) == len(graph2.node_ordering)
    
    def test_schedule_node_with_subsystem_and_stage(self):
        node = ScheduleNode(node_id="test_node", stage="entry", subsystem="cic", execution_order=0)
        
        assert node.node_id == "test_node"
        assert node.stage == "entry"
        assert node.subsystem == "cic"
        assert node.execution_order == 0
    
    def test_stage_ordering_always_five_stages(self):
        builder1 = MESScheduleGraphBuilder()
        builder1.generate_canonical_schedule()
        graph1 = builder1.build()
        
        builder2 = MESScheduleGraphBuilder()
        builder2.generate_canonical_schedule()
        graph2 = builder2.build()
        
        assert len(graph1.stage_ordering) == 5
        assert len(graph2.stage_ordering) == 5
        assert graph1.stage_ordering == graph2.stage_ordering
    
    def test_all_stage_names_present_in_ordering(self):
        builder = MESScheduleGraphBuilder()
        builder.generate_canonical_schedule()
        graph = builder.build()
        
        stage_names_in_ordering = set()
        for node_id in graph.node_ordering:
            for node in graph.nodes:
                if node.node_id == node_id:
                    stage_names_in_ordering.add(node.stage)
                    break
        
        expected_stages = {"entry", "pre_verification", "execution", "post_verification", "exit"}
        assert stage_names_in_ordering == expected_stages
    
    def test_edges_no_self_loops(self):
        builder = MESScheduleGraphBuilder()
        builder.generate_canonical_schedule()
        graph = builder.build()
        
        for node_id, deps in graph.edges.items():
            for dep in deps:
                assert node_id != dep
    
    def test_canonical_graph_has_all_nodes(self):
        builder = MESScheduleGraphBuilder()
        builder.generate_canonical_schedule()
        graph = builder.build()
        
        node_ids = {node.node_id for node in graph.nodes}
        assert len(node_ids) == 70
    
    def test_schedule_graph_structure_consistency(self):
        builders = [MESScheduleGraphBuilder() for _ in range(3)]
        
        for builder in builders:
            builder.generate_canonical_schedule()
        
        graphs = [builder.build() for builder in builders]
        
        # All graphs should have same structure
        for graph in graphs:
            assert len(graph.nodes) == 70
            assert len(graph.stage_ordering) == 5
            assert graph.deterministic is True
            assert graph.replay_stable is True
