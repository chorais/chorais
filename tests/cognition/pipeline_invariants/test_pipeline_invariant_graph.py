"""Test suite for pipeline_invariant_graph.py - PWI 1.0 graph."""

import pytest
from cognition.pipeline_invariants.pipeline_invariant_graph import (
    PipelineStage, PipelineInvariantGraph, PipelineGraphValidator, PipelineInvariantOrdering
)


class TestPipelineStage:
    """Test pipeline stage class."""
    
    def test_stage_creation(self):
        stage = PipelineStage("Test Stage", "TEST", [])
        assert stage.name == "Test Stage"
        assert stage.stage_id == "TEST"
        assert stage.dependencies == []
    
    def test_stage_with_dependencies(self):
        stage = PipelineStage("Test Stage", "TEST", ["DEP1", "DEP2"])
        assert len(stage.dependencies) == 2
        assert "DEP1" in stage.dependencies


class TestPipelineInvariantGraph:
    """Test pipeline invariant graph."""
    
    def test_graph_creation(self):
        graph = PipelineInvariantGraph()
        assert graph.stage_count() == 10
    
    def test_graph_contains_canonical_stages(self):
        graph = PipelineInvariantGraph()
        expected_stages = ["CIC", "CRC", "CEC", "CMC", "CTC-R", "PEC", "QNC", "RDBC", "CEPS", "CEG"]
        
        for stage_id in expected_stages:
            assert stage_id in graph.stages
    
    def test_graph_is_acyclic(self):
        graph = PipelineInvariantGraph()
        assert graph.is_acyclic() is True
    
    def test_topological_order(self):
        graph = PipelineInvariantGraph()
        order = graph.get_topological_order()
        
        # CIC should come before CRC
        assert order.index("CIC") < order.index("CRC")
        # CRC should come before CEC
        assert order.index("CRC") < order.index("CEC")
        # CEG should be last
        assert order[-1] == "CEG"
    
    def test_reverse_topological_order(self):
        graph = PipelineInvariantGraph()
        reverse_order = graph.get_reverse_topological_order()
        
        # CEG should be first
        assert reverse_order[0] == "CEG"
        # CIC should be last
        assert reverse_order[-1] == "CIC"
    
    def test_get_dependencies(self):
        graph = PipelineInvariantGraph()
        deps = graph.get_dependencies("CRC")
        
        assert deps is not None
        assert "CIC" in deps
    
    def test_get_dependents(self):
        graph = PipelineInvariantGraph()
        dependents = graph.get_dependents("CIC")
        
        assert "CRC" in dependents
    
    def test_transitive_dependencies(self):
        graph = PipelineInvariantGraph()
        trans_deps = graph.get_transitive_dependencies("CEPS")
        
        # CEPS depends on everything before it
        assert "CIC" in trans_deps
        assert "CRC" in trans_deps
        assert "RDBC" in trans_deps
    
    def test_transitive_dependents(self):
        graph = PipelineInvariantGraph()
        trans_dependents = graph.get_transitive_dependents("CIC")
        
        # Everything except CIC depends on CIC transitively
        assert len(trans_dependents) == 9
        assert "CEG" in trans_dependents


class TestPipelineGraphValidator:
    """Test graph validator."""
    
    def test_validate_graph_integrity(self):
        graph = PipelineInvariantGraph()
        valid, error = PipelineGraphValidator.validate_graph_integrity(graph)
        
        assert valid is True
        assert error is None
    
    def test_validate_stage_exists(self):
        graph = PipelineInvariantGraph()
        valid, error = PipelineGraphValidator.validate_stage_exists(graph, "CIC")
        
        assert valid is True
    
    def test_validate_stage_not_exists(self):
        graph = PipelineInvariantGraph()
        valid, error = PipelineGraphValidator.validate_stage_exists(graph, "INVALID")
        
        assert valid is False
        assert error is not None


class TestPipelineInvariantOrdering:
    """Test invariant ordering."""
    
    def test_ordering_creation(self):
        graph = PipelineInvariantGraph()
        ordering = PipelineInvariantOrdering(graph)
        
        assert ordering.pre_execution_order is not None
        assert ordering.post_execution_order is not None
    
    def test_ordering_is_deterministic(self):
        graph = PipelineInvariantGraph()
        ordering = PipelineInvariantOrdering(graph)
        
        assert ordering.is_deterministic() is True
    
    def test_pre_post_ordering_inverse(self):
        graph = PipelineInvariantGraph()
        ordering = PipelineInvariantOrdering(graph)
        
        pre = ordering.get_pre_execution_order()
        post = ordering.get_post_execution_order()
        
        # Pre order reversed should equal post order
        assert list(reversed(pre)) == post


@pytest.mark.slow
class TestPipelineInvariantGraphIntegration:
    """Integration tests for pipeline graph."""
    
    def test_graph_full_pipeline_path(self):
        graph = PipelineInvariantGraph()
        
        # Verify full pipeline path: CIC -> ... -> CEG
        order = graph.get_topological_order()
        
        assert order[0] == "CIC"
        assert order[-1] == "CEG"
        assert len(order) == 10
    
    def test_multiple_graph_instances_deterministic(self):
        graph1 = PipelineInvariantGraph()
        graph2 = PipelineInvariantGraph()
        
        order1 = graph1.get_topological_order()
        order2 = graph2.get_topological_order()
        
        assert order1 == order2
    
    def test_graph_stage_dependency_chain(self):
        graph = PipelineInvariantGraph()
        
        # Verify each stage depends only on immediately preceding stages
        expected_chain = [
            ("CIC", []),
            ("CRC", ["CIC"]),
            ("CEC", ["CRC"]),
            ("CMC", ["CEC"]),
            ("CTC-R", ["CMC"]),
            ("PEC", ["CTC-R"]),
            ("QNC", ["PEC"]),
            ("RDBC", ["QNC"]),
            ("CEPS", ["RDBC"]),
            ("CEG", ["CEPS"])
        ]
        
        for stage_id, expected_deps in expected_chain:
            deps = graph.get_dependencies(stage_id)
            assert deps == expected_deps
