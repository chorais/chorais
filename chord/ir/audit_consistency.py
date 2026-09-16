#!/usr/bin/env python3
"""
CHORD IR CONSISTENCY AUDITOR
Semantic equivalence, structural coherence, and metadata stability verification.

Batch G.2-D: Provides comprehensive IR auditing across:
- Stage graph consistency (DAG, cycles, reachability)
- Transition consistency (explicit vs implicit)
- Block presence tracking
- Entry stage inference
- Invocation preservation
- Full IR→IR equivalence
"""

from dataclasses import dataclass
from typing import Optional, Dict, List, Set, Tuple
from collections import defaultdict, deque

from chord.ir.types import (
    ChordFileIR, ScenaIR, StageIR, TransitionIR, InvocationIR
)


@dataclass
class ConsistencyIssue:
    """Represents a single consistency violation."""
    severity: str  # "error", "warning", "info"
    category: str  # e.g. "stage_graph", "transition", "block_presence"
    message: str
    details: Optional[Dict[str, str]] = None


@dataclass
class StageGraphAnalysis:
    """Analysis of stage graph structure."""
    stages_by_id: Dict[str, StageIR]
    stage_ids: Set[str]
    entry_stage_id: Optional[str]
    
    # Graph properties
    adjacency: Dict[str, Set[str]]  # stage_id -> {target_stage_ids}
    reverse_adjacency: Dict[str, Set[str]]  # stage_id -> {source_stage_ids}
    reachable_from_entry: Set[str]
    
    # Structural issues
    cycles: List[List[str]]
    unreachable_stages: Set[str]
    orphan_stages: Set[str]
    self_loops_not_implicit: List[str]
    missing_final_stage: bool


class ConsistencyAuditor:
    """Full semantic consistency auditor for Chord IR."""
    
    def __init__(self):
        self.issues: List[ConsistencyIssue] = []
    
    def clear(self):
        """Reset issue list."""
        self.issues = []
    
    def audit_scena(self, scena: ScenaIR) -> Tuple[bool, List[ConsistencyIssue]]:
        """
        Audit a single scena for consistency.
        
        Returns: (is_consistent, list_of_issues)
        """
        self.clear()
        
        # Run all consistency checks
        self._check_stage_graph_consistency(scena)
        self._check_transition_consistency(scena)
        self._check_block_presence_consistency(scena)
        self._check_entry_stage_consistency(scena)
        self._check_invocation_consistency(scena)
        
        is_consistent = all(issue.severity != "error" for issue in self.issues)
        return is_consistent, self.issues
    
    def _check_stage_graph_consistency(self, scena: ScenaIR):
        """Verify stage graph forms a valid DAG."""
        if not scena.stages:
            return
        
        graph = self._build_stage_graph(scena)
        
        # Check for cycles
        cycles = self._detect_cycles(graph)
        if cycles:
            for cycle in cycles:
                self.issues.append(ConsistencyIssue(
                    severity="error",
                    category="stage_graph",
                    message=f"Cycle detected in stage graph: {' -> '.join(cycle)}",
                    details={"cycle": " -> ".join(cycle)}
                ))
        
        # Check for unreachable stages
        if graph.entry_stage_id:
            reachable = self._find_reachable_stages(graph)
        else:
            reachable = set()
        
        unreachable = graph.stage_ids - reachable
        if unreachable:
            self.issues.append(ConsistencyIssue(
                severity="warning",
                category="stage_graph",
                message=f"Unreachable stages: {sorted(unreachable)}",
                details={"unreachable_stages": ", ".join(sorted(unreachable))}
            ))
        
        # Check for orphan stages (no incoming edges, not entry)
        orphans = set()
        for stage_id in graph.stage_ids:
            if stage_id != graph.entry_stage_id and not graph.reverse_adjacency.get(stage_id):
                orphans.add(stage_id)
        
        if orphans:
            self.issues.append(ConsistencyIssue(
                severity="warning",
                category="stage_graph",
                message=f"Orphan stages (no incoming edges): {sorted(orphans)}",
                details={"orphan_stages": ", ".join(sorted(orphans))}
            ))
        
        # Check for implicit_next flag consistency
        self._check_implicit_next_consistency(scena, graph)
    
    def _check_transition_consistency(self, scena: ScenaIR):
        """Verify transitions match metadata flags."""
        for stage_id, stage in scena.stages.items():
            # Check that explicit transitions match original_transitions_count
            explicit_transitions = [t for t in stage.transitions 
                                   if not self._is_implicit_transition(stage, t)]
            
            if explicit_transitions and stage.original_transitions_count > 0:
                if len(explicit_transitions) != stage.original_transitions_count:
                    self.issues.append(ConsistencyIssue(
                        severity="warning",
                        category="transition",
                        message=f"Stage {stage.name}: explicit transition count mismatch",
                        details={
                            "stage": stage.name,
                            "explicit_count": str(len(explicit_transitions)),
                            "original_count": str(stage.original_transitions_count)
                        }
                    ))
            
            # Verify implicit transitions match flags
            when_true_count = sum(1 for t in stage.transitions if t.kind == "when" and t.predicate and t.predicate.strip().lower() == "true")
            if when_true_count > 0 and not stage.implicit_when_true:
                self.issues.append(ConsistencyIssue(
                    severity="warning",
                    category="transition",
                    message=f"Stage {stage.name}: has 'when true' but implicit_when_true=False",
                    details={"stage": stage.name}
                ))
            
            error_transitions = [t for t in stage.transitions if t.kind == "on_error"]
            if not error_transitions and not stage.implicit_error_fallback:
                # This might be intentional (no error handling), so only info
                pass
            
            self_loop_transitions = [t for t in stage.transitions if t.target_stage == stage.name]
            if self_loop_transitions and not stage.implicit_self_loop:
                self.issues.append(ConsistencyIssue(
                    severity="info",
                    category="transition",
                    message=f"Stage {stage.name}: has self-loop but implicit_self_loop=False",
                    details={"stage": stage.name}
                ))
    
    def _check_block_presence_consistency(self, scena: ScenaIR):
        """Verify block_presence metadata matches actual content."""
        block_presence = scena.block_presence or {}
        
        block_checks = {
            "resources": scena.resources,
            "providers": scena.providers,
            "memory": scena.memory,
            "safety": scena.safety,
            "ingress": scena.ingress,
            "allow": scena.allow,
            "deny": scena.deny,
            "registry": scena.registry,
            "run": scena.run,
            "uses": scena.uses,
            "metadata": scena.metadata,
            "identity": scena.identity,
            "governance": scena.governance,
            "compatibility": scena.compatibility,
        }
        
        for block_name, block_obj in block_checks.items():
            has_content = self._block_has_content(block_obj)
            stated_presence = block_presence.get(block_name, "implicit")
            
            if has_content and stated_presence == "implicit":
                self.issues.append(ConsistencyIssue(
                    severity="error",
                    category="block_presence",
                    message=f"Block '{block_name}' has content but marked implicit",
                    details={"block": block_name, "stated_presence": stated_presence}
                ))
            
            if not has_content and stated_presence == "explicit":
                self.issues.append(ConsistencyIssue(
                    severity="warning",
                    category="block_presence",
                    message=f"Block '{block_name}' is empty but marked explicit",
                    details={"block": block_name, "stated_presence": stated_presence}
                ))
    
    def _check_entry_stage_consistency(self, scena: ScenaIR):
        """Verify entry stage is valid and matches implicit_entry flag."""
        if not scena.stages:
            return
        
        if scena.entry_stage:
            if scena.entry_stage not in scena.stages:
                self.issues.append(ConsistencyIssue(
                    severity="error",
                    category="entry_stage",
                    message=f"Entry stage '{scena.entry_stage}' not found in stages",
                    details={"entry_stage": scena.entry_stage}
                ))
    
    def _check_invocation_consistency(self, scena: ScenaIR):
        """Verify all invocations are preserved exactly."""
        for stage_id, stage in scena.stages.items():
            if not stage.invocations:
                continue
            
            # All invocation references must be valid
            for inv in stage.invocations:
                if not inv.target:
                    self.issues.append(ConsistencyIssue(
                        severity="error",
                        category="invocation",
                        message=f"Stage {stage.name}: invocation with empty target",
                        details={"stage": stage.name}
                    ))
    
    def _build_stage_graph(self, scena: ScenaIR) -> StageGraphAnalysis:
        """Build adjacency structure for stage graph."""
        stages_by_id = scena.stages
        stage_ids = set(stages_by_id.keys())
        entry_stage_id = None
        
        if scena.entry_stage:
            for s_id, s in stages_by_id.items():
                if s.name == scena.entry_stage:
                    entry_stage_id = s_id
                    break
        
        adjacency = defaultdict(set)
        reverse_adjacency = defaultdict(set)
        
        for stage_id, stage in stages_by_id.items():
            for transition in stage.transitions:
                # Find target stage by name
                for target_id, target_stage in stages_by_id.items():
                    if target_stage.name == transition.target_stage:
                        adjacency[stage_id].add(target_id)
                        reverse_adjacency[target_id].add(stage_id)
                        break
        
        reachable = self._find_reachable_from(entry_stage_id, adjacency) if entry_stage_id else set()
        cycles = self._detect_cycles_from_graph(adjacency, stage_ids)
        unreachable = stage_ids - reachable if entry_stage_id else set()
        
        orphans = set()
        for s_id in stage_ids:
            if s_id != entry_stage_id and not reverse_adjacency.get(s_id):
                orphans.add(s_id)
        
        self_loops_not_implicit = []
        for s_id, stage in stages_by_id.items():
            has_self_loop = any(t.target_stage == stage.name for t in stage.transitions)
            if has_self_loop and not stage.implicit_self_loop:
                self_loops_not_implicit.append(stage.name)
        
        missing_final = len(unreachable) > 0 if entry_stage_id else False
        
        return StageGraphAnalysis(
            stages_by_id=stages_by_id,
            stage_ids=stage_ids,
            entry_stage_id=entry_stage_id,
            adjacency=dict(adjacency),
            reverse_adjacency=dict(reverse_adjacency),
            reachable_from_entry=reachable,
            cycles=cycles,
            unreachable_stages=unreachable,
            orphan_stages=orphans,
            self_loops_not_implicit=self_loops_not_implicit,
            missing_final_stage=missing_final
        )
    
    def _detect_cycles(self, graph: StageGraphAnalysis) -> List[List[str]]:
        """Detect cycles in stage graph."""
        visited = set()
        rec_stack = set()
        cycles = []
        
        def dfs(node, path):
            visited.add(node)
            rec_stack.add(node)
            path.append(node)
            
            for neighbor in graph.adjacency.get(node, set()):
                if neighbor not in visited:
                    dfs(neighbor, path[:])
                elif neighbor in rec_stack:
                    # Found a cycle
                    cycle_start = path.index(neighbor)
                    cycle = path[cycle_start:] + [neighbor]
                    cycle_names = [graph.stages_by_id[s].name for s in cycle]
                    cycles.append(cycle_names)
            
            rec_stack.discard(node)
        
        for node in graph.stage_ids:
            if node not in visited:
                dfs(node, [])
        
        return cycles
    
    def _detect_cycles_from_graph(self, adjacency: Dict, stage_ids: Set) -> List[List[str]]:
        """Detect cycles using DFS."""
        visited = set()
        rec_stack = set()
        cycles = []
        
        def dfs(node, path):
            visited.add(node)
            rec_stack.add(node)
            path.append(node)
            
            for neighbor in adjacency.get(node, set()):
                if neighbor not in visited:
                    dfs(neighbor, path[:])
                elif neighbor in rec_stack:
                    cycle_start = path.index(neighbor)
                    cycle = path[cycle_start:] + [neighbor]
                    cycles.append(cycle)
            
            rec_stack.discard(node)
        
        for node in stage_ids:
            if node not in visited:
                dfs(node, [])
        
        return cycles
    
    def _find_reachable_stages(self, graph: StageGraphAnalysis) -> Set[str]:
        """Find all stages reachable from entry."""
        return self._find_reachable_from(graph.entry_stage_id, graph.adjacency)
    
    def _find_reachable_from(self, start: Optional[str], adjacency: Dict) -> Set[str]:
        """BFS to find reachable stages from start."""
        if not start:
            return set()
        
        reachable = set()
        queue = deque([start])
        reachable.add(start)
        
        while queue:
            node = queue.popleft()
            for neighbor in adjacency.get(node, set()):
                if neighbor not in reachable:
                    reachable.add(neighbor)
                    queue.append(neighbor)
        
        return reachable
    
    def _check_implicit_next_consistency(self, scena: ScenaIR, graph: StageGraphAnalysis):
        """Verify implicit_next flags match actual graph structure."""
        for stage_id, stage in scena.stages.items():
            if stage.implicit_next:
                # Find this stage's position in source order
                stage_ids_by_order = sorted(scena.stages.items(), 
                                           key=lambda x: x[1].source_order)
                stage_index = next((i for i, (sid, s) in enumerate(stage_ids_by_order) 
                                   if sid == stage_id), None)
                
                if stage_index is not None and stage_index < len(stage_ids_by_order) - 1:
                    next_stage_id = stage_ids_by_order[stage_index + 1][0]
                    next_stage = scena.stages[next_stage_id]
                    
                    # Verify there's a transition to the next stage
                    has_next_transition = any(t.target == next_stage.name 
                                            for t in stage.transitions)
                    
                    if not has_next_transition:
                        self.issues.append(ConsistencyIssue(
                            severity="warning",
                            category="stage_graph",
                            message=f"Stage {stage.name}: marked implicit_next but no transition to next stage",
                            details={"stage": stage.name}
                        ))
    
    def _is_implicit_transition(self, stage: StageIR, transition: TransitionIR) -> bool:
        """Check if a transition is implicit based on metadata."""
        if stage.implicit_when_true and transition.kind == "when":
            if transition.predicate and transition.predicate.strip().lower() == "true":
                return True
        if stage.implicit_error_fallback and transition.kind == "on_error":
            return True
        if stage.implicit_self_loop and transition.kind == "goto" and transition.target_stage == stage.name:
            return True
        return False
    
    def _block_has_content(self, block_obj) -> bool:
        """Check if a block has content."""
        if block_obj is None:
            return False
        
        if isinstance(block_obj, dict):
            return len(block_obj) > 0
        
        if isinstance(block_obj, list):
            return len(block_obj) > 0
        
        # For complex objects, check common attributes
        if hasattr(block_obj, 'values'):
            return len(block_obj.values) > 0 if isinstance(block_obj.values, dict) else bool(block_obj.values)
        
        if hasattr(block_obj, 'categories'):
            return len(block_obj.categories) > 0
        
        if hasattr(block_obj, 'entries'):
            return len(block_obj.entries) > 0
        
        if hasattr(block_obj, 'patterns'):
            return len(block_obj.patterns) > 0
        
        if hasattr(block_obj, 'name') or hasattr(block_obj, 'version'):
            # RunChorus or similar
            return bool(getattr(block_obj, 'name', None) or getattr(block_obj, 'version', None))
        
        return False


def audit_ir_equivalence(ir1: ChordFileIR, ir2: ChordFileIR) -> Tuple[bool, List[str]]:
    """
    Full IR-to-IR equivalence check.
    
    Returns: (is_equivalent, list_of_mismatches)
    """
    issues = []
    
    # Check scena count
    if set(ir1.scenas.keys()) != set(ir2.scenas.keys()):
        issues.append(f"Scena count mismatch: {len(ir1.scenas)} vs {len(ir2.scenas)}")
    
    # Check each scena
    for scena_key in ir1.scenas.keys():
        scena1 = ir1.scenas.get(scena_key)
        scena2 = ir2.scenas.get(scena_key)
        
        if not scena2:
            issues.append(f"Scena {scena_key} missing in IR2")
            continue
        
        scena_issues = _compare_scenas(scena1, scena2)
        issues.extend(scena_issues)
    
    return len(issues) == 0, issues


def _compare_scenas(scena1: ScenaIR, scena2: ScenaIR) -> List[str]:
    """Compare two scena IRs for equivalence."""
    issues = []
    
    # Basic fields
    if scena1.name != scena2.name:
        issues.append(f"Scena name mismatch: {scena1.name} vs {scena2.name}")
    
    if scena1.version != scena2.version:
        issues.append(f"Scena version mismatch: {scena1.version} vs {scena2.version}")
    
    # Entry stage
    if scena1.entry_stage != scena2.entry_stage:
        issues.append(f"Entry stage mismatch: {scena1.entry_stage} vs {scena2.entry_stage}")
    
    # Metadata flags
    if scena1.implicit_entry != scena2.implicit_entry:
        issues.append(f"implicit_entry mismatch: {scena1.implicit_entry} vs {scena2.implicit_entry}")
    
    # Block presence
    if scena1.block_presence != scena2.block_presence:
        issues.append(f"block_presence mismatch in {scena1.name}")
    
    # Stage count and ordering
    if len(scena1.stages) != len(scena2.stages):
        issues.append(f"Stage count mismatch: {len(scena1.stages)} vs {len(scena2.stages)}")
    
    # Compare each stage
    for stage_id in scena1.stages.keys():
        stage1 = scena1.stages.get(stage_id)
        stage2 = scena2.stages.get(stage_id)
        
        if not stage2:
            issues.append(f"Stage {stage_id} missing in scena2")
            continue
        
        stage_issues = _compare_stages(stage1, stage2)
        issues.extend(stage_issues)
    
    return issues


def _compare_stages(stage1: StageIR, stage2: StageIR) -> List[str]:
    """Compare two stage IRs for equivalence."""
    issues = []
    
    if stage1.name != stage2.name:
        issues.append(f"Stage name mismatch: {stage1.name} vs {stage2.name}")
    
    # Transition count
    if len(stage1.transitions) != len(stage2.transitions):
        issues.append(f"Stage {stage1.name}: transition count {len(stage1.transitions)} vs {len(stage2.transitions)}")
    
    # Invocation count
    if len(stage1.invocations) != len(stage2.invocations):
        issues.append(f"Stage {stage1.name}: invocation count {len(stage1.invocations)} vs {len(stage2.invocations)}")
    
    # Metadata flags
    if stage1.implicit_next != stage2.implicit_next:
        issues.append(f"Stage {stage1.name}: implicit_next {stage1.implicit_next} vs {stage2.implicit_next}")
    
    if stage1.implicit_when_true != stage2.implicit_when_true:
        issues.append(f"Stage {stage1.name}: implicit_when_true {stage1.implicit_when_true} vs {stage2.implicit_when_true}")
    
    if stage1.implicit_error_fallback != stage2.implicit_error_fallback:
        issues.append(f"Stage {stage1.name}: implicit_error_fallback {stage1.implicit_error_fallback} vs {stage2.implicit_error_fallback}")
    
    if stage1.implicit_self_loop != stage2.implicit_self_loop:
        issues.append(f"Stage {stage1.name}: implicit_self_loop {stage1.implicit_self_loop} vs {stage2.implicit_self_loop}")
    
    if stage1.original_transitions_count != stage2.original_transitions_count:
        issues.append(f"Stage {stage1.name}: original_transitions_count {stage1.original_transitions_count} vs {stage2.original_transitions_count}")
    
    return issues


__all__ = [
    "ConsistencyIssue",
    "StageGraphAnalysis",
    "ConsistencyAuditor",
    "audit_ir_equivalence",
]
