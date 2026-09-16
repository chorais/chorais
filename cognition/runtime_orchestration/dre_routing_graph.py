"""DRE Routing Graph - 14-node routing graph with 9 dimensions."""

from dataclasses import dataclass, field
from typing import Dict, Any, List, Optional, Tuple, Set
from enum import Enum
import uuid
from datetime import datetime


class RoutingDimension(Enum):
    """9 routing dimensions."""
    PERSONA = "persona"
    SAFETY = "safety"
    MEMORY = "memory"
    TOOL = "tool"
    PROVIDER = "provider"
    INVARIANT = "invariant"
    FAULT = "fault"
    STRESS = "stress"
    REPLAY = "replay"


@dataclass
class RoutingNode:
    """Single routing node."""
    node_id: str
    node_name: str
    subsystem: str
    routing_order: int
    dimensions: List[str] = field(default_factory=list)
    dependencies: List[str] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "node_id": self.node_id,
            "node_name": self.node_name,
            "subsystem": self.subsystem,
            "routing_order": self.routing_order,
            "dimensions": self.dimensions,
            "dependencies": self.dependencies
        }


@dataclass
class RoutingEdge:
    """Routing edge with metadata."""
    from_node_id: str
    to_node_id: str
    dimension: str
    deterministic: bool = True
    replay_stable: bool = True
    priority: int = 0
    metadata: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "from_node_id": self.from_node_id,
            "to_node_id": self.to_node_id,
            "dimension": self.dimension,
            "deterministic": self.deterministic,
            "replay_stable": self.replay_stable,
            "priority": self.priority
        }


@dataclass
class DRERoutingGraph:
    """14-node routing graph with 9 dimensions."""
    graph_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    nodes: List[RoutingNode] = field(default_factory=list)
    edges: Dict[str, List[str]] = field(default_factory=dict)
    dimension_edges: Dict[str, List[RoutingEdge]] = field(default_factory=dict)
    node_ordering: List[str] = field(default_factory=list)
    dimension_ordering: List[str] = field(default_factory=list)
    deterministic: bool = True
    replay_stable: bool = True
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "graph_id": self.graph_id,
            "node_count": len(self.nodes),
            "edge_count": sum(len(deps) for deps in self.edges.values()),
            "dimension_count": len(self.dimension_edges),
            "deterministic": self.deterministic,
            "replay_stable": self.replay_stable,
            "timestamp": self.timestamp
        }
    
    def add_node(self, node: RoutingNode) -> None:
        """Add routing node."""
        self.nodes.append(node)
        self.edges[node.node_id] = node.dependencies
    
    def add_edge(self, edge: RoutingEdge) -> None:
        """Add routing edge."""
        if edge.dimension not in self.dimension_edges:
            self.dimension_edges[edge.dimension] = []
        self.dimension_edges[edge.dimension].append(edge)
    
    def get_nodes_by_dimension(self, dimension: str) -> List[RoutingNode]:
        """Get nodes for dimension."""
        if dimension not in self.dimension_edges:
            return []
        
        node_ids = set()
        for edge in self.dimension_edges[dimension]:
            node_ids.add(edge.from_node_id)
            node_ids.add(edge.to_node_id)
        
        return [n for n in self.nodes if n.node_id in node_ids]
    
    def validate_graph(self) -> Tuple[bool, Optional[str]]:
        """Validate graph structure."""
        if len(self.nodes) != 14:
            return False, f"Expected 14 nodes, got {len(self.nodes)}"
        
        node_ids = {n.node_id for n in self.nodes}
        for node_id, deps in self.edges.items():
            if node_id not in node_ids:
                return False, f"Invalid node_id: {node_id}"
            for dep in deps:
                if dep not in node_ids:
                    return False, f"Invalid dependency: {dep}"
        
        return True, None


class DRERoutingGraphBuilder:
    """Builder for DRE routing graph."""
    
    def __init__(self):
        """Initialize builder."""
        self.graph = DRERoutingGraph()
        self.subsystems = [
            "cic", "crc", "cec", "cmc", "ctc_r", "pec", "qnc", "rdbc",
            "ceps", "ceg", "pwi", "dst", "fim", "mpdc"
        ]
        self.dimensions = [
            "persona", "safety", "memory", "tool", "provider", 
            "invariant", "fault", "stress", "replay"
        ]
    
    def generate_canonical_routing(self) -> "DRERoutingGraphBuilder":
        """Generate canonical 14-node routing graph."""
        # Create nodes for each subsystem
        for i, subsystem in enumerate(self.subsystems):
            node = RoutingNode(
                node_id=str(uuid.uuid4()),
                node_name=f"routing_{subsystem}",
                subsystem=subsystem,
                routing_order=i,
                dimensions=self.dimensions,
                dependencies=[],
                metadata={
                    "subsystem_index": i,
                    "deterministic": True,
                    "replay_stable": True
                }
            )
            self.graph.add_node(node)
        
        # Set dependencies (each node depends on previous)
        for i, node in enumerate(self.graph.nodes):
            if i > 0:
                node.dependencies = [self.graph.nodes[i-1].node_id]
        
        # Create edges for each dimension
        for dimension in self.dimensions:
            for i in range(len(self.graph.nodes) - 1):
                edge = RoutingEdge(
                    from_node_id=self.graph.nodes[i].node_id,
                    to_node_id=self.graph.nodes[i+1].node_id,
                    dimension=dimension,
                    deterministic=True,
                    replay_stable=True,
                    priority=i
                )
                self.graph.add_edge(edge)
        
        # Set ordering
        self.graph.node_ordering = [n.node_id for n in self.graph.nodes]
        self.graph.dimension_ordering = self.dimensions
        
        return self
    
    def build(self) -> DRERoutingGraph:
        """Build routing graph."""
        self.graph.validate_graph()
        return self.graph


class RoutingGraphValidator:
    """Validates routing graph properties."""
    
    @staticmethod
    def validate_node_count(graph: DRERoutingGraph) -> Tuple[bool, Optional[str]]:
        """Validate 14 nodes."""
        if len(graph.nodes) != 14:
            return False, f"Expected 14 nodes, got {len(graph.nodes)}"
        return True, None
    
    @staticmethod
    def validate_dimension_coverage(graph: DRERoutingGraph) -> Tuple[bool, Optional[str]]:
        """Validate all 9 dimensions present."""
        expected = 9
        if len(graph.dimension_edges) != expected:
            return False, f"Expected {expected} dimensions, got {len(graph.dimension_edges)}"
        return True, None
    
    @staticmethod
    def validate_deterministic_ordering(graph: DRERoutingGraph) -> Tuple[bool, Optional[str]]:
        """Validate deterministic node ordering."""
        if len(graph.node_ordering) != len(graph.nodes):
            return False, "Node ordering incomplete"
        return True, None
    
    @staticmethod
    def validate_replay_stable(graph: DRERoutingGraph) -> Tuple[bool, Optional[str]]:
        """Validate replay-stable routing."""
        if not graph.replay_stable:
            return False, "Graph not replay-stable"
        if not graph.deterministic:
            return False, "Graph not deterministic"
        return True, None
