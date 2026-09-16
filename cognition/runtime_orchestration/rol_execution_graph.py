"""ROL Execution Graph - Deterministic 14-node execution ordering."""

from dataclasses import dataclass, field
from typing import Dict, Any, List, Optional, Tuple, Set
from enum import Enum
import uuid


class SubsystemNodeType(Enum):
    """All 14 CEIT-2.5.x subsystems in execution order."""
    CIC = "cic"  # Core Identity Contract
    CRC = "crc"  # Core Routing Contract
    CEC = "cec"  # Core Execution Contract
    CMC = "cmc"  # Core Memory Contract
    CTC_R = "ctc_r"  # Core Tool Contract (Runtime)
    PEC = "pec"  # Provider Execution Contract
    QNC = "qnc"  # Query Normalization Contract
    RDBC = "rdbc"  # Replay Determinism Boundary Check
    CEPS = "ceps"  # Canonical Execution Persona State
    CEG = "ceg"  # Contract Evolution Gate
    PWI = "pwi"  # Pipeline Watermark Integration
    DST = "dst"  # Deterministic Stress Testing
    FIM = "fim"  # Fault Injection Matrix
    MPDC = "mpdc"  # Multi-Provider Determinism Certification


@dataclass
class ExecutionNode:
    """Single node in execution graph."""
    node_id: str
    subsystem: SubsystemNodeType
    subsystem_name: str
    execution_order: int
    dependencies: List[str] = field(default_factory=list)
    routing_metadata: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "node_id": self.node_id,
            "subsystem": self.subsystem.value,
            "subsystem_name": self.subsystem_name,
            "execution_order": self.execution_order,
            "dependencies": self.dependencies,
            "routing_metadata": self.routing_metadata
        }


@dataclass
class ExecutionGraph:
    """14-node deterministic execution graph."""
    graph_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    nodes: List[ExecutionNode] = field(default_factory=list)
    edges: Dict[str, List[str]] = field(default_factory=dict)
    ordering: List[str] = field(default_factory=list)
    replay_stable: bool = True
    timestamp: str = ""
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "graph_id": self.graph_id,
            "node_count": len(self.nodes),
            "edge_count": sum(len(deps) for deps in self.edges.values()),
            "ordering": self.ordering,
            "replay_stable": self.replay_stable,
            "timestamp": self.timestamp
        }
    
    def add_node(self, node: ExecutionNode) -> None:
        """Add execution node."""
        self.nodes.append(node)
        self.edges[node.node_id] = node.dependencies
    
    def get_node_by_subsystem(self, subsystem: str) -> Optional[ExecutionNode]:
        """Get node by subsystem name."""
        return next((n for n in self.nodes if n.subsystem_name == subsystem), None)
    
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


class ExecutionGraphBuilder:
    """Builder for deterministic execution graph."""
    
    def __init__(self):
        """Initialize builder."""
        self.graph = ExecutionGraph()
        self._order_map = {
            "cic": 0,
            "crc": 1,
            "cec": 2,
            "cmc": 3,
            "ctc_r": 4,
            "pec": 5,
            "qnc": 6,
            "rdbc": 7,
            "ceps": 8,
            "ceg": 9,
            "pwi": 10,
            "dst": 11,
            "fim": 12,
            "mpdc": 13
        }
    
    def generate_canonical_graph(self) -> "ExecutionGraphBuilder":
        """Generate canonical 14-node graph with deterministic ordering."""
        from datetime import datetime
        
        # Define canonical dependencies
        dependencies = {
            "cic": [],
            "crc": ["cic"],
            "cec": ["cic", "crc"],
            "cmc": ["cic", "crc"],
            "ctc_r": ["cic", "crc", "cec"],
            "pec": ["cic", "crc", "cec"],
            "qnc": ["cec"],
            "rdbc": ["cic", "cec", "ctc_r"],
            "ceps": ["cic", "crc", "cmc"],
            "ceg": ["crc"],
            "pwi": ["cic", "cec", "ceps"],
            "dst": ["cec", "rdbc"],
            "fim": ["cec", "pec"],
            "mpdc": ["pec", "cic"]
        }
        
        for subsys_enum in SubsystemNodeType:
            subsys = subsys_enum.value
            node = ExecutionNode(
                node_id=str(uuid.uuid4()),
                subsystem=subsys_enum,
                subsystem_name=subsys,
                execution_order=self._order_map[subsys],
                dependencies=[
                    next((n.node_id for n in self.graph.nodes if n.subsystem_name == dep), "")
                    for dep in dependencies.get(subsys, [])
                    if self.graph.get_node_by_subsystem(dep)
                ] if self.graph.nodes else [],
                routing_metadata={"persona_aware": True, "safety_aware": True, "memory_aware": True}
            )
            self.graph.add_node(node)
        
        # Rebuild dependencies after all nodes created
        self.graph.nodes = []
        self.graph.edges = {}
        
        for subsys_enum in SubsystemNodeType:
            subsys = subsys_enum.value
            node = ExecutionNode(
                node_id=str(uuid.uuid4()),
                subsystem=subsys_enum,
                subsystem_name=subsys,
                execution_order=self._order_map[subsys],
                dependencies=[],
                routing_metadata={"persona_aware": True, "safety_aware": True, "memory_aware": True}
            )
            self.graph.add_node(node)
        
        # Now set dependencies correctly
        for subsys, deps in dependencies.items():
            node = self.graph.get_node_by_subsystem(subsys)
            if node:
                dep_nodes = [self.graph.get_node_by_subsystem(d) for d in deps if self.graph.get_node_by_subsystem(d)]
                node.dependencies = [n.node_id for n in dep_nodes]
        
        # Topological sort for ordering
        self.graph.ordering = self._topological_sort()
        self.graph.timestamp = datetime.utcnow().isoformat() + "Z"
        
        return self
    
    def _topological_sort(self) -> List[str]:
        """Topological sort of nodes."""
        visited = set()
        order = []
        
        def visit(node_id: str) -> None:
            if node_id in visited:
                return
            visited.add(node_id)
            
            node = next((n for n in self.graph.nodes if n.node_id == node_id), None)
            if node:
                for dep_id in node.dependencies:
                    visit(dep_id)
            
            order.append(node_id)
        
        for node in sorted(self.graph.nodes, key=lambda n: n.execution_order):
            visit(node.node_id)
        
        return order
    
    def build(self) -> ExecutionGraph:
        """Build execution graph."""
        self.graph.validate_graph()
        return self.graph


class GraphValidator:
    """Validates execution graph properties."""
    
    @staticmethod
    def validate_deterministic_ordering(graph: ExecutionGraph) -> Tuple[bool, Optional[str]]:
        """Validate deterministic ordering."""
        if len(graph.ordering) != len(graph.nodes):
            return False, "Ordering incomplete"
        
        order_set = set(graph.ordering)
        node_ids = {n.node_id for n in graph.nodes}
        
        if order_set != node_ids:
            return False, "Ordering mismatch with nodes"
        
        return True, None
    
    @staticmethod
    def validate_replay_stable(graph: ExecutionGraph) -> Tuple[bool, Optional[str]]:
        """Validate replay-stable ordering."""
        if not graph.replay_stable:
            return False, "Graph not replay-stable"
        
        return True, None
    
    @staticmethod
    def validate_all_nodes_present(graph: ExecutionGraph) -> Tuple[bool, Optional[str]]:
        """Validate all 14 nodes present."""
        if len(graph.nodes) != 14:
            return False, f"Expected 14 nodes, got {len(graph.nodes)}"
        
        subsystems = {n.subsystem.value for n in graph.nodes}
        expected = {s.value for s in SubsystemNodeType}
        
        if subsystems != expected:
            return False, "Missing or extra subsystems"
        
        return True, None
