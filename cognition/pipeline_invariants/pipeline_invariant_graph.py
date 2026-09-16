"""
PWI 1.0: Pipeline-Wide Invariants - Pipeline Invariant Graph

Implements the Pipeline Invariant Graph (PIG) as a DAG across CEIT-2.5.x subsystems.
"""

from typing import Dict, List, Set, Optional, Tuple
from dataclasses import dataclass, field


@dataclass
class PipelineStage:
    """Represents a stage in the pipeline invariant graph."""
    name: str
    stage_id: str
    dependencies: List[str] = field(default_factory=list)
    
    def to_dict(self) -> Dict:
        """Convert to dictionary."""
        return {
            "name": self.name,
            "stage_id": self.stage_id,
            "dependencies": self.dependencies
        }


class PipelineInvariantGraph:
    """Implements the Pipeline Invariant Graph (PIG)."""
    
    # Define the canonical pipeline stages
    CANONICAL_STAGES = {
        "CIC": PipelineStage("Canonical Identity Contract", "CIC", []),
        "CRC": PipelineStage("Canonical Routing Contract", "CRC", ["CIC"]),
        "CEC": PipelineStage("Canonical Execution Contract", "CEC", ["CRC"]),
        "CMC": PipelineStage("Canonical Memory Contract", "CMC", ["CEC"]),
        "CTC-R": PipelineStage("Canonical Tool Contract - Runtime", "CTC-R", ["CMC"]),
        "PEC": PipelineStage("Persona Execution Contract", "PEC", ["CTC-R"]),
        "QNC": PipelineStage("Query Normalization Contract", "QNC", ["PEC"]),
        "RDBC": PipelineStage("Replay Determinism Byte Contract", "RDBC", ["QNC"]),
        "CEPS": PipelineStage("Cognition Engine Pipeline State", "CEPS", ["RDBC"]),
        "CEG": PipelineStage("Contract Evolution Guard", "CEG", ["CEPS"])
    }
    
    def __init__(self):
        """Initialize the pipeline invariant graph."""
        self.stages: Dict[str, PipelineStage] = dict(self.CANONICAL_STAGES)
        self._validate_dag()
    
    def _validate_dag(self) -> Tuple[bool, Optional[str]]:
        """
        Validate that the graph is acyclic (DAG).
        Returns (is_valid, error_message).
        """
        visited = set()
        rec_stack = set()
        
        def has_cycle(node: str) -> bool:
            visited.add(node)
            rec_stack.add(node)
            
            stage = self.stages.get(node)
            if stage:
                for dep in stage.dependencies:
                    if dep not in visited:
                        if has_cycle(dep):
                            return True
                    elif dep in rec_stack:
                        return True
            
            rec_stack.remove(node)
            return False
        
        for stage_id in self.stages:
            if stage_id not in visited:
                if has_cycle(stage_id):
                    return False, f"Cycle detected in pipeline graph at {stage_id}"
        
        return True, None
    
    def get_topological_order(self) -> List[str]:
        """
        Get topological ordering of pipeline stages.
        Returns stages in dependency order (dependencies first).
        """
        visited = set()
        order = []
        
        def visit(node: str):
            if node in visited:
                return
            visited.add(node)
            
            stage = self.stages.get(node)
            if stage:
                for dep in stage.dependencies:
                    visit(dep)
            
            order.append(node)
        
        for stage_id in self.stages:
            visit(stage_id)
        
        return order
    
    def get_reverse_topological_order(self) -> List[str]:
        """
        Get reverse topological order (for post-execution).
        Returns stages in reverse dependency order.
        """
        return list(reversed(self.get_topological_order()))
    
    def get_dependencies(self, stage_id: str) -> Optional[List[str]]:
        """Get direct dependencies of a stage."""
        stage = self.stages.get(stage_id)
        if stage is None:
            return None
        return stage.dependencies
    
    def get_dependents(self, stage_id: str) -> List[str]:
        """Get all stages that depend on this stage."""
        dependents = []
        for sid, stage in self.stages.items():
            if stage_id in stage.dependencies:
                dependents.append(sid)
        return dependents
    
    def get_transitive_dependencies(self, stage_id: str) -> Set[str]:
        """Get all transitive dependencies of a stage."""
        visited = set()
        stack = [stage_id]
        
        while stack:
            current = stack.pop()
            if current in visited:
                continue
            visited.add(current)
            
            stage = self.stages.get(current)
            if stage:
                for dep in stage.dependencies:
                    if dep not in visited:
                        stack.append(dep)
        
        visited.discard(stage_id)  # Don't include the stage itself
        return visited
    
    def get_transitive_dependents(self, stage_id: str) -> Set[str]:
        """Get all stages that transitively depend on this stage."""
        visited = set()
        stack = [stage_id]
        
        while stack:
            current = stack.pop()
            if current in visited:
                continue
            visited.add(current)
            
            dependents = self.get_dependents(current)
            for dep in dependents:
                if dep not in visited:
                    stack.append(dep)
        
        visited.discard(stage_id)  # Don't include the stage itself
        return visited
    
    def is_acyclic(self) -> bool:
        """Check if graph is acyclic."""
        is_valid, _ = self._validate_dag()
        return is_valid
    
    def get_stage(self, stage_id: str) -> Optional[PipelineStage]:
        """Get stage by ID."""
        return self.stages.get(stage_id)
    
    def get_all_stages(self) -> List[str]:
        """Get all stage IDs."""
        return list(self.stages.keys())
    
    def stage_count(self) -> int:
        """Get total number of stages."""
        return len(self.stages)
    
    def to_dict(self) -> Dict:
        """Convert graph to dictionary."""
        return {
            "stages": {sid: stage.to_dict() for sid, stage in self.stages.items()},
            "topological_order": self.get_topological_order(),
            "is_acyclic": self.is_acyclic()
        }


class PipelineGraphValidator:
    """Validates pipeline graph properties."""
    
    @staticmethod
    def validate_graph_integrity(graph: PipelineInvariantGraph) -> Tuple[bool, Optional[str]]:
        """
        Validate overall graph integrity.
        Returns (valid, error_message).
        """
        # Check acyclic
        if not graph.is_acyclic():
            return False, "Pipeline graph is not acyclic"
        
        # Check all dependencies exist
        for stage_id, stage in graph.stages.items():
            for dep in stage.dependencies:
                if dep not in graph.stages:
                    return False, f"Stage {stage_id} depends on non-existent stage {dep}"
        
        return True, None
    
    @staticmethod
    def validate_stage_exists(graph: PipelineInvariantGraph, stage_id: str) -> Tuple[bool, Optional[str]]:
        """Check if stage exists in graph."""
        if stage_id not in graph.stages:
            return False, f"Stage {stage_id} does not exist in pipeline graph"
        return True, None
    
    @staticmethod
    def validate_deterministic_ordering(graph: PipelineInvariantGraph, order1: List[str], order2: List[str]) -> Tuple[bool, Optional[str]]:
        """
        Validate that two orderings are identical (deterministic).
        Returns (deterministic, error_message).
        """
        if order1 != order2:
            return False, "Pipeline ordering is not deterministic"
        return True, None


class PipelineInvariantOrdering:
    """Manages ordering of pipeline invariants."""
    
    def __init__(self, graph: PipelineInvariantGraph):
        """Initialize with a graph."""
        self.graph = graph
        self.pre_execution_order = graph.get_topological_order()
        self.post_execution_order = graph.get_reverse_topological_order()
    
    def get_pre_execution_order(self) -> List[str]:
        """Get stage order for pre-execution invariants."""
        return self.pre_execution_order
    
    def get_post_execution_order(self) -> List[str]:
        """Get stage order for post-execution invariants."""
        return self.post_execution_order
    
    def is_deterministic(self) -> bool:
        """Check if ordering is deterministic."""
        # Verify that re-computing ordering produces same result
        new_pre_order = self.graph.get_topological_order()
        new_post_order = self.graph.get_reverse_topological_order()
        
        return (new_pre_order == self.pre_execution_order and 
                new_post_order == self.post_execution_order)
    
    def to_dict(self) -> Dict:
        """Convert to dictionary."""
        return {
            "pre_execution_order": self.pre_execution_order,
            "post_execution_order": self.post_execution_order,
            "is_deterministic": self.is_deterministic()
        }
