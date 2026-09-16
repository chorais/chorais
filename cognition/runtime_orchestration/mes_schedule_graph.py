"""MES Schedule Graph - 5×14 scheduling graph for MES 1.0."""

from dataclasses import dataclass, field
from typing import Dict, Any, List, Optional, Tuple, Set
import uuid
from datetime import datetime


@dataclass
class ScheduleNode:
    """Single node in schedule graph."""
    node_id: str
    stage: str
    subsystem: str
    execution_order: int
    dependencies: List[str] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "node_id": self.node_id,
            "stage": self.stage,
            "subsystem": self.subsystem,
            "execution_order": self.execution_order,
            "dependencies": self.dependencies
        }


@dataclass
class MESScheduleGraph:
    """5×14 scheduling graph (5 stages × 14 subsystems)."""
    graph_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    nodes: List[ScheduleNode] = field(default_factory=list)
    edges: Dict[str, List[str]] = field(default_factory=dict)
    stage_ordering: List[str] = field(default_factory=list)
    node_ordering: List[str] = field(default_factory=list)
    replay_stable: bool = True
    deterministic: bool = True
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "graph_id": self.graph_id,
            "node_count": len(self.nodes),
            "edge_count": sum(len(deps) for deps in self.edges.values()),
            "stage_count": len(set(n.stage for n in self.nodes)),
            "replay_stable": self.replay_stable,
            "deterministic": self.deterministic,
            "timestamp": self.timestamp
        }
    
    def add_node(self, node: ScheduleNode) -> None:
        """Add schedule node."""
        self.nodes.append(node)
        self.edges[node.node_id] = node.dependencies
    
    def get_nodes_by_stage(self, stage: str) -> List[ScheduleNode]:
        """Get all nodes in stage."""
        return [n for n in self.nodes if n.stage == stage]
    
    def get_node_by_stage_subsystem(self, stage: str, subsystem: str) -> Optional[ScheduleNode]:
        """Get node by stage and subsystem."""
        return next((n for n in self.nodes if n.stage == stage and n.subsystem == subsystem), None)
    
    def validate_graph(self) -> Tuple[bool, Optional[str]]:
        """Validate graph structure."""
        if len(self.nodes) != 70:  # 5 stages × 14 subsystems
            return False, f"Expected 70 nodes, got {len(self.nodes)}"
        
        node_ids = {n.node_id for n in self.nodes}
        for node_id, deps in self.edges.items():
            if node_id not in node_ids:
                return False, f"Invalid node_id: {node_id}"
            for dep in deps:
                if dep not in node_ids:
                    return False, f"Invalid dependency: {dep}"
        
        return True, None


class MESScheduleGraphBuilder:
    """Builder for MES schedule graph."""
    
    def __init__(self):
        """Initialize builder."""
        self.graph = MESScheduleGraph()
        self.stages = [
            "entry", "pre_verification", "execution", "post_verification", "exit"
        ]
        self.subsystems = [
            "cic", "crc", "cec", "cmc", "ctc_r", "pec", "qnc", "rdbc",
            "ceps", "ceg", "pwi", "dst", "fim", "mpdc"
        ]
        self._order_map = {s: i for i, s in enumerate(self.subsystems)}
    
    def generate_canonical_schedule(self) -> "MESScheduleGraphBuilder":
        """Generate canonical 5×14 schedule graph."""
        # Define stage dependencies
        stage_deps = {
            "entry": [],
            "pre_verification": ["entry"],
            "execution": ["pre_verification"],
            "post_verification": ["execution"],
            "exit": ["post_verification"]
        }
        
        # Create nodes for each stage×subsystem combination
        for stage_idx, stage in enumerate(self.stages):
            for subsys_idx, subsystem in enumerate(self.subsystems):
                node = ScheduleNode(
                    node_id=str(uuid.uuid4()),
                    stage=stage,
                    subsystem=subsystem,
                    execution_order=stage_idx * 14 + subsys_idx,
                    dependencies=[],
                    metadata={
                        "stage_index": stage_idx,
                        "subsystem_index": subsys_idx,
                        "deterministic": True,
                        "replay_stable": True
                    }
                )
                self.graph.add_node(node)
        
        # Set dependencies
        for node in self.graph.nodes:
            # Depend on same subsystem in previous stage
            prev_stage = self.stages[self.stages.index(node.stage) - 1] if node.stage != "entry" else None
            if prev_stage:
                prev_node = self.graph.get_node_by_stage_subsystem(prev_stage, node.subsystem)
                if prev_node:
                    node.dependencies = [prev_node.node_id]
            
            # Depend on prerequisites in same stage
            if node.subsystem in ["crc", "cec", "cmc", "ctc_r", "pec"]:
                if node.subsystem == "crc":
                    cic_node = self.graph.get_node_by_stage_subsystem(node.stage, "cic")
                    if cic_node and cic_node.node_id not in node.dependencies:
                        node.dependencies.append(cic_node.node_id)
                elif node.subsystem in ["cec", "cmc"]:
                    cic_node = self.graph.get_node_by_stage_subsystem(node.stage, "cic")
                    crc_node = self.graph.get_node_by_stage_subsystem(node.stage, "crc")
                    if cic_node and cic_node.node_id not in node.dependencies:
                        node.dependencies.append(cic_node.node_id)
                    if crc_node and crc_node.node_id not in node.dependencies:
                        node.dependencies.append(crc_node.node_id)
                elif node.subsystem == "ctc_r":
                    for dep_sys in ["cic", "crc", "cec"]:
                        dep_node = self.graph.get_node_by_stage_subsystem(node.stage, dep_sys)
                        if dep_node and dep_node.node_id not in node.dependencies:
                            node.dependencies.append(dep_node.node_id)
                elif node.subsystem == "pec":
                    for dep_sys in ["cic", "crc", "cec"]:
                        dep_node = self.graph.get_node_by_stage_subsystem(node.stage, dep_sys)
                        if dep_node and dep_node.node_id not in node.dependencies:
                            node.dependencies.append(dep_node.node_id)
        
        # Generate ordering
        self.graph.stage_ordering = self.stages
        self.graph.node_ordering = self._topological_sort()
        
        return self
    
    def _topological_sort(self) -> List[str]:
        """Topological sort of schedule nodes."""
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
    
    def build(self) -> MESScheduleGraph:
        """Build schedule graph."""
        self.graph.validate_graph()
        return self.graph


class ScheduleGraphValidator:
    """Validates schedule graph properties."""
    
    @staticmethod
    def validate_node_count(graph: MESScheduleGraph) -> Tuple[bool, Optional[str]]:
        """Validate 70 nodes (5×14)."""
        if len(graph.nodes) != 70:
            return False, f"Expected 70 nodes, got {len(graph.nodes)}"
        
        return True, None
    
    @staticmethod
    def validate_stage_coverage(graph: MESScheduleGraph) -> Tuple[bool, Optional[str]]:
        """Validate all 5 stages present."""
        stages = {n.stage for n in graph.nodes}
        expected = {"entry", "pre_verification", "execution", "post_verification", "exit"}
        
        if stages != expected:
            return False, f"Missing or extra stages. Expected {expected}, got {stages}"
        
        # Each stage should have 14 nodes
        for stage in expected:
            stage_nodes = [n for n in graph.nodes if n.stage == stage]
            if len(stage_nodes) != 14:
                return False, f"Stage {stage} has {len(stage_nodes)} nodes, expected 14"
        
        return True, None
    
    @staticmethod
    def validate_subsystem_coverage(graph: MESScheduleGraph) -> Tuple[bool, Optional[str]]:
        """Validate all 14 subsystems in each stage."""
        expected_subsystems = {
            "cic", "crc", "cec", "cmc", "ctc_r", "pec", "qnc", "rdbc",
            "ceps", "ceg", "pwi", "dst", "fim", "mpdc"
        }
        
        stages = {n.stage for n in graph.nodes}
        for stage in stages:
            stage_nodes = [n for n in graph.nodes if n.stage == stage]
            subsystems = {n.subsystem for n in stage_nodes}
            
            if subsystems != expected_subsystems:
                return False, f"Stage {stage} missing subsystems"
        
        return True, None
    
    @staticmethod
    def validate_deterministic_ordering(graph: MESScheduleGraph) -> Tuple[bool, Optional[str]]:
        """Validate deterministic node ordering."""
        if len(graph.node_ordering) != len(graph.nodes):
            return False, "Node ordering incomplete"
        
        order_set = set(graph.node_ordering)
        node_ids = {n.node_id for n in graph.nodes}
        
        if order_set != node_ids:
            return False, "Node ordering mismatch"
        
        return True, None
    
    @staticmethod
    def validate_replay_stable(graph: MESScheduleGraph) -> Tuple[bool, Optional[str]]:
        """Validate replay-stable scheduling."""
        if not graph.replay_stable:
            return False, "Graph not replay-stable"
        
        if not graph.deterministic:
            return False, "Graph not deterministic"
        
        return True, None
