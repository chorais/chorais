"""
Unit tests for registry inspector and dependency graph.
"""

import pytest
from chorais.cli.registry_inspector import (
    RegistryEntry,
    RegistryPartitionInfo,
    DistributedRegistryTopology,
    RegistryInspector,
)
from chorais.cli.dependency_graph import (
    DependencyNode,
    DependencyGraph,
    DependencyGraphBuilder,
    DependencyAnalyzer,
)


# ============================================================================
# Registry Inspector Tests
# ============================================================================

class TestRegistryEntry:
    """Tests for registry entry."""
    
    def test_entry_creation(self):
        """Test entry creation."""
        entry = RegistryEntry(
            key="test_key",
            partition_id="p0",
            value={"data": "value"},
        )
        assert entry.key == "test_key"
        assert entry.partition_id == "p0"
    
    def test_entry_to_dict(self):
        """Test entry conversion to dict."""
        entry = RegistryEntry(
            key="test_key",
            partition_id="p0",
            value={"data": "value"},
        )
        d = entry.to_dict()
        assert d["key"] == "test_key"
        assert d["partition_id"] == "p0"


class TestRegistryPartitionInfo:
    """Tests for registry partition info."""
    
    def test_partition_creation(self):
        """Test partition creation."""
        partition = RegistryPartitionInfo(partition_id="p0", entry_count=5)
        assert partition.partition_id == "p0"
        assert partition.entry_count == 5
    
    def test_partition_to_dict(self):
        """Test partition conversion to dict."""
        partition = RegistryPartitionInfo(
            partition_id="p0",
            entry_count=5,
            consistency_status="consistent",
        )
        d = partition.to_dict()
        assert d["partition_id"] == "p0"
        assert d["entry_count"] == 5


class TestDistributedRegistryTopology:
    """Tests for distributed registry topology."""
    
    def test_topology_creation(self):
        """Test topology creation."""
        topology = DistributedRegistryTopology(
            node_id="node1",
            peer_nodes=["node2", "node3"],
        )
        assert topology.node_id == "node1"
        assert len(topology.peer_nodes) == 2
    
    def test_topology_to_dict(self):
        """Test topology conversion to dict."""
        topology = DistributedRegistryTopology(
            node_id="node1",
            replication_factor=3,
        )
        d = topology.to_dict()
        assert d["node_id"] == "node1"
        assert d["replication_factor"] == 3


class TestRegistryInspector:
    """Tests for registry inspector."""
    
    def test_inspector_creation(self):
        """Test inspector creation."""
        inspector = RegistryInspector()
        assert inspector is not None
    
    def test_inspect_local_registry_empty(self):
        """Test inspecting empty local registry."""
        inspector = RegistryInspector({})
        result = inspector.inspect_local_registry()
        assert result["partition_count"] == 0
        assert result["total_entries"] == 0
    
    def test_inspect_local_registry_with_data(self):
        """Test inspecting local registry with data."""
        registry_state = {
            "partitions": {
                "p0": {
                    "entries": {
                        "key1": {"value": "val1"},
                    },
                    "consistency_status": "consistent",
                }
            }
        }
        inspector = RegistryInspector(registry_state)
        result = inspector.inspect_local_registry()
        assert result["partition_count"] == 1
        assert result["total_entries"] == 1
    
    def test_inspect_distributed_registry(self):
        """Test inspecting distributed registry."""
        inspector = RegistryInspector({})
        result = inspector.inspect_distributed_registry()
        assert "registry_type" in result
        assert result["registry_type"] == "distributed"
    
    def test_check_consistency(self):
        """Test consistency checking."""
        inspector = RegistryInspector({})
        result = inspector.check_consistency()
        assert "is_consistent" in result
        assert result["is_consistent"] == True
    
    def test_show_trust_ranks(self):
        """Test trust rank reporting."""
        inspector = RegistryInspector({})
        result = inspector.show_trust_ranks()
        assert "min_trust" in result
        assert "avg_trust" in result
        assert "max_trust" in result
    
    def test_show_governance_postures(self):
        """Test governance posture reporting."""
        inspector = RegistryInspector({})
        result = inspector.show_governance_postures()
        assert "by_posture" in result
    
    def test_show_conflict_strategies(self):
        """Test conflict strategy reporting."""
        inspector = RegistryInspector({})
        result = inspector.show_conflict_strategies()
        assert "by_strategy" in result


# ============================================================================
# Dependency Graph Tests
# ============================================================================

class TestDependencyNode:
    """Tests for dependency node."""
    
    def test_node_creation(self):
        """Test node creation."""
        node = DependencyNode(
            node_id="node1",
            node_type="cluster",
        )
        assert node.node_id == "node1"
        assert node.node_type == "cluster"
    
    def test_node_to_dict(self):
        """Test node conversion to dict."""
        node = DependencyNode(
            node_id="node1",
            node_type="cluster",
            dependencies={"node2", "node3"},
        )
        d = node.to_dict()
        assert d["node_id"] == "node1"
        assert d["node_type"] == "cluster"
        assert len(d["dependencies"]) == 2


class TestDependencyGraph:
    """Tests for dependency graph."""
    
    def test_graph_creation(self):
        """Test graph creation."""
        graph = DependencyGraph()
        assert len(graph.nodes) == 0
    
    def test_add_node(self):
        """Test adding node."""
        graph = DependencyGraph()
        graph.add_node("node1", "cluster")
        assert "node1" in graph.nodes
    
    def test_add_edge(self):
        """Test adding edge."""
        graph = DependencyGraph()
        graph.add_node("node1", "cluster")
        graph.add_node("node2", "persona")
        graph.add_edge("node1", "node2")
        assert "node2" in graph.get_dependencies("node1")
    
    def test_get_dependencies(self):
        """Test getting dependencies."""
        graph = DependencyGraph()
        graph.add_node("node1", "cluster")
        graph.add_node("node2", "persona")
        graph.add_edge("node1", "node2")
        deps = graph.get_dependencies("node1")
        assert "node2" in deps
    
    def test_get_dependents(self):
        """Test getting dependents."""
        graph = DependencyGraph()
        graph.add_node("node1", "cluster")
        graph.add_node("node2", "persona")
        graph.add_edge("node1", "node2")
        dependents = graph.get_dependents("node2")
        assert "node1" in dependents
    
    def test_transitive_dependencies(self):
        """Test transitive dependency calculation."""
        graph = DependencyGraph()
        graph.add_node("a", "cluster")
        graph.add_node("b", "persona")
        graph.add_node("c", "scena")
        graph.add_edge("a", "b")
        graph.add_edge("b", "c")
        trans = graph.get_transitive_dependencies("a")
        assert "b" in trans
        assert "c" in trans
    
    def test_graph_to_dict(self):
        """Test graph conversion to dict."""
        graph = DependencyGraph()
        graph.add_node("node1", "cluster")
        d = graph.to_dict()
        assert "nodes" in d
        assert "edges" in d


class TestDependencyGraphBuilder:
    """Tests for dependency graph builder."""
    
    def test_builder_creation(self):
        """Test builder creation."""
        scena_ir = {"nodes": [], "clusters": []}
        persona_ir = {"personas": []}
        builder = DependencyGraphBuilder(scena_ir, persona_ir)
        assert builder is not None
    
    def test_build_empty_ir(self):
        """Test building from empty IR."""
        scena_ir = {}
        persona_ir = {}
        builder = DependencyGraphBuilder(scena_ir, persona_ir)
        graph = builder.build()
        assert graph is not None
    
    def test_build_with_clusters(self):
        """Test building with clusters."""
        scena_ir = {
            "clusters": [
                {"id": "cluster1", "topology": "flat", "node_count": 4}
            ]
        }
        persona_ir = {}
        builder = DependencyGraphBuilder(scena_ir, persona_ir)
        graph = builder.build()
        assert "cluster1" in graph.nodes
    
    def test_build_with_scena_nodes(self):
        """Test building with scena nodes."""
        scena_ir = {
            "nodes": [
                {"id": "node1", "type": "linear", "next": ["node2"]},
                {"id": "node2", "type": "terminal"},
            ]
        }
        persona_ir = {}
        builder = DependencyGraphBuilder(scena_ir, persona_ir)
        graph = builder.build()
        assert "node1" in graph.nodes
        assert "node2" in graph.nodes


class TestDependencyAnalyzer:
    """Tests for dependency analyzer."""
    
    def test_analyzer_creation(self):
        """Test analyzer creation."""
        graph = DependencyGraph()
        analyzer = DependencyAnalyzer(graph)
        assert analyzer is not None
    
    def test_find_critical_paths(self):
        """Test finding critical paths."""
        graph = DependencyGraph()
        graph.add_node("a", "cluster")
        graph.add_node("b", "persona")
        graph.add_node("c", "scena")
        graph.add_edge("a", "b")
        graph.add_edge("b", "c")
        analyzer = DependencyAnalyzer(graph)
        paths = analyzer.find_critical_paths()
        assert len(paths) > 0
    
    def test_find_circular_dependencies(self):
        """Test finding circular dependencies."""
        graph = DependencyGraph()
        graph.add_node("a", "cluster")
        graph.add_node("b", "persona")
        graph.add_edge("a", "b")
        analyzer = DependencyAnalyzer(graph)
        cycles = analyzer.find_circular_dependencies()
        # No cycles in this case
        assert cycles is not None
    
    def test_get_statistics(self):
        """Test getting statistics."""
        graph = DependencyGraph()
        graph.add_node("a", "cluster")
        graph.add_node("b", "persona")
        graph.add_edge("a", "b")
        analyzer = DependencyAnalyzer(graph)
        stats = analyzer.get_statistics()
        assert stats["node_count"] == 2
        assert stats["edge_count"] == 1
        assert "by_type" in stats
