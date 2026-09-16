#!/usr/bin/env python3
"""
BATCH G.2 AUDIT HARNESS
Stage, Action, Transition Semantics + IR Visibility Enforcement

Purpose:
  Audit all 31 multi-stage scenas + transition testfiles for:
  1. Stage semantics (all Chord stages appear in IR)
  2. Action semantics (all Chord actions appear in IR)
  3. Transition semantics (all Chord transitions appear in IR)
  4. IR visibility issues (empty objects, missing entries, misclassifications)

Output:
  - JSON report: /tmp/batch_g2_audit.json
  - Console: Stage/action/transition counts by testfile
  - Console: IR visibility issues + blockers
"""

import json
import sys
from pathlib import Path
from dataclasses import dataclass, asdict
from typing import Any, Dict, List, Optional, Tuple

# Imports from chord infrastructure
sys.path.insert(0, str(Path(__file__).parent.parent))

from chord.parser.ast import parse_chord_file
from chord.ir.builder import IRBuilder
from chord.ir.types import (
    ChordFileIR, ScenaIR, StageIR, InvocationIR, TransitionIR,
    ChorusIR, PersonaIR, AssemblyIR, ProfileDefinitionIR, ExpansionIR, ClusterIR
)
from chord.ir.audit_consistency import ConsistencyAuditor


@dataclass
class StageAudit:
    """Stage-level audit results"""
    name: str
    chord_count: int
    ir_count: int
    source_order_matches: bool
    invocations_preserved: int
    transitions_preserved: int
    issues: List[str]


@dataclass
class ActionAudit:
    """Action-level audit results"""
    action_type: str  # "tool", "scena", "message", etc.
    chord_count: int
    ir_count: int
    misclassified: int
    dropped: int
    issues: List[str]


@dataclass
class TransitionAudit:
    """Transition-level audit results"""
    kind: str  # "goto", "when", "on_error"
    chord_count: int
    ir_count: int
    dropped: int
    normalized_incorrectly: int
    issues: List[str]


@dataclass
class GotoElisionAnalysis:
    """Goto-elision candidate analysis"""
    goto_to_next_count: int
    total_goto_count: int
    candidates: List[Dict[str, str]]  # List of {stage, target, reason}
    goto_to_next_percentage: float = 0.0


@dataclass
class StageGraphAnalysis:
    """Stage transition graph analysis"""
    cycles: List[List[str]]
    reachable_count: int
    unreachable_stages: List[str]
    has_cycles: bool


@dataclass
class ScenaAuditResult:
    """Complete audit for one scena"""
    scena_name: str
    chord_file: str
    parse_ok: bool
    ir_ok: bool
    stage_audits: List[StageAudit]
    action_audits: List[ActionAudit]
    transition_audits: List[TransitionAudit]
    goto_elision_analysis: GotoElisionAnalysis
    stage_graph_analysis: Optional[StageGraphAnalysis] = None
    ir_visibility_issues: List[str] = None
    consistency_issues: List[str] = None  # G.2-D: Consistency auditor issues
    overall_pass: bool = False
    
    def __post_init__(self):
        if self.ir_visibility_issues is None:
            self.ir_visibility_issues = []
        if self.consistency_issues is None:
            self.consistency_issues = []


def extract_stages_from_ast(ast: Dict[str, Any], scena_name: str) -> Dict[str, Dict[str, Any]]:
    """Extract all stages from AST for a specific scena"""
    stages = {}
    if not ast or ast.get("type") != "chord_file":
        return stages
    
    for decl in ast.get("declarations", []):
        if decl.get("type") == "scena":
            decl_name = decl.get("name", {}).get("name")
            if decl_name != scena_name:
                continue
            
            # Extract stages from body
            body = decl.get("body", [])
            for body_item in body:
                if "stages" in body_item:
                    for stage in body_item["stages"]:
                        stage_name = stage.get("name")
                        stages[stage_name] = {
                            "name": stage_name,
                            "invocation_count": len(stage.get("invocations", [])),
                            "transition_count": len(stage.get("transitions", [])),
                            "invocations": stage.get("invocations", []),
                            "transitions": stage.get("transitions", []),
                        }
    return stages


def extract_stages_from_ir(ir: ChordFileIR, scena_name: str) -> Dict[str, StageIR]:
    """Extract all stages from IR for a specific scena, keyed by stage name"""
    stages = {}
    if not ir or not ir.scenas:
        return stages
    
    # Find matching scena in IR
    for key, scena_ir in ir.scenas.items():
        if scena_ir.name == scena_name:
            # Convert from ID-keyed dict to name-keyed dict for audit comparison
            for stage_id, stage_ir in (scena_ir.stages or {}).items():
                stages[stage_ir.name] = stage_ir
            break
    
    return stages


def extract_actions_from_ast(ast: Dict[str, Any], scena_name: str) -> List[Dict[str, Any]]:
    """Extract detailed action info from AST"""
    actions = []
    if not ast or ast.get("type") != "chord_file":
        return actions
    
    for decl in ast.get("declarations", []):
        if decl.get("type") == "scena":
            decl_name = decl.get("name", {}).get("name")
            if decl_name != scena_name:
                continue
            
            body = decl.get("body", [])
            for body_item in body:
                if "stages" in body_item:
                    for stage_idx, stage in enumerate(body_item["stages"]):
                        for inv_idx, invocation in enumerate(stage.get("invocations", [])):
                            actions.append({
                                "stage": stage.get("name"),
                                "stage_order": stage_idx,
                                "action_order": inv_idx,
                                "kind": invocation.get("kind"),
                                "target": invocation.get("target"),
                                "provider_id": invocation.get("provider_id"),
                            })
    
    return actions


def extract_actions_from_ir(ir: ChordFileIR, scena_name: str) -> List[Dict[str, Any]]:
    """Extract detailed action info from IR"""
    actions = []
    if not ir or not ir.scenas:
        return actions
    
    for key, scena_ir in ir.scenas.items():
        if scena_ir.name == scena_name:
            stage_order = 0
            for stage_id, stage_ir in (scena_ir.stages or {}).items():
                for inv_idx, invocation in enumerate(stage_ir.invocations or []):
                    actions.append({
                        "stage": stage_ir.name,  # Use actual stage name, not ID
                        "stage_order": stage_order,
                        "action_order": inv_idx,
                        "kind": getattr(invocation, 'kind', 'unknown'),
                        "target": getattr(invocation, 'target', None),
                        "provider_id": getattr(invocation, 'provider_id', None),
                    })
                stage_order += 1
    
    return actions


def extract_transitions_from_ast(ast: Dict[str, Any], scena_name: str) -> List[Dict[str, Any]]:
    """Extract detailed transition info from AST with goto-elision analysis"""
    transitions = []
    if not ast or ast.get("type") != "chord_file":
        return transitions
    
    for decl in ast.get("declarations", []):
        if decl.get("type") == "scena":
            decl_name = decl.get("name", {}).get("name")
            if decl_name != scena_name:
                continue
            
            body = decl.get("body", [])
            for body_item in body:
                if "stages" in body_item:
                    stage_order = 0
                    stages_list = body_item["stages"]
                    for stage in stages_list:
                        for trans_idx, transition in enumerate(stage.get("transitions", [])):
                            # Determine if goto targets next stage (goto-elision candidate)
                            next_stage = stages_list[stage_order + 1].get("name") if stage_order + 1 < len(stages_list) else None
                            is_goto_to_next = (transition.get("kind") == "goto" and 
                                              transition.get("target_stage") == next_stage)
                            
                            transitions.append({
                                "stage": stage.get("name"),
                                "stage_order": stage_order,
                                "trans_order": trans_idx,
                                "kind": transition.get("kind"),
                                "target_stage": transition.get("target_stage"),
                                "goto_to_next": is_goto_to_next,
                            })
                        stage_order += 1
    
    return transitions


def extract_transitions_from_ir(ir: ChordFileIR, scena_name: str) -> List[Dict[str, Any]]:
    """Extract detailed transition info from IR"""
    transitions = []
    if not ir or not ir.scenas:
        return transitions
    
    for key, scena_ir in ir.scenas.items():
        if scena_ir.name == scena_name:
            stage_order = 0
            for stage_id, stage_ir in (scena_ir.stages or {}).items():
                for trans_idx, transition in enumerate(stage_ir.transitions or []):
                    transitions.append({
                        "stage": stage_ir.name,  # Use actual stage name, not ID
                        "stage_order": stage_order,
                        "trans_order": trans_idx,
                        "kind": getattr(transition, 'kind', 'unknown'),
                        "target_stage": getattr(transition, 'target_stage', None),
                    })
                stage_order += 1
    
    return transitions


def analyze_goto_elision_candidates(ast_transitions: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Analyze which gotos could be elided (go to next sequential stage)"""
    candidates = []
    for trans in ast_transitions:
        if trans.get("goto_to_next"):
            candidates.append({
                "stage": trans.get("stage"),
                "target": trans.get("target_stage"),
                "reason": "goto targets immediately next stage",
            })
    return candidates


def detect_stage_cycles(stages_list: List[str], transitions: List[Dict[str, Any]]) -> List[List[str]]:
    """Detect cycles in stage transition graph using DFS"""
    cycles = []
    
    # Build adjacency list
    graph = {stage: [] for stage in stages_list}
    for trans in transitions:
        if trans.get("target_stage") in graph:
            graph[trans["stage"]].append(trans["target_stage"])
    
    # DFS to detect cycles
    visited = set()
    rec_stack = set()
    path = []
    
    def dfs(node: str):
        visited.add(node)
        rec_stack.add(node)
        path.append(node)
        
        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                dfs(neighbor)
            elif neighbor in rec_stack:
                # Cycle detected
                cycle_start = path.index(neighbor)
                cycle = path[cycle_start:] + [neighbor]
                cycles.append(cycle)
        
        path.pop()
        rec_stack.remove(node)
    
    for stage in stages_list:
        if stage not in visited:
            dfs(stage)
    
    return cycles


def analyze_stage_reachability(stages_list: List[str], entry_stage: str, 
                               transitions: List[Dict[str, Any]]) -> Tuple[set, set]:
    """Analyze which stages are reachable from entry stage"""
    # Build adjacency list
    graph = {stage: [] for stage in stages_list}
    for trans in transitions:
        if trans.get("target_stage") in graph:
            graph[trans["stage"]].append(trans["target_stage"])
    
    # BFS from entry stage
    reachable = set()
    queue = [entry_stage]
    visited = set()
    
    while queue:
        current = queue.pop(0)
        if current in visited:
            continue
        visited.add(current)
        reachable.add(current)
        
        for neighbor in graph.get(current, []):
            if neighbor not in visited:
                queue.append(neighbor)
    
    unreachable = set(stages_list) - reachable
    return reachable, unreachable


def check_ir_visibility(ast: Dict[str, Any], ir: ChordFileIR, scena_name: str) -> Tuple[List[str], bool]:
    """
    Check for IR visibility issues:
    - Missing stages
    - Empty StageIR objects
    - Missing invocations
    - Missing transitions
    """
    issues = []
    visibility_ok = True
    
    if not ir or not ir.scenas:
        return ["No IR generated for scena"], False
    
    # Extract stages
    ast_stages = extract_stages_from_ast(ast, scena_name)
    ir_stages = extract_stages_from_ir(ir, scena_name)
    
    # Check: All AST stages appear in IR
    for stage_name in ast_stages:
        if stage_name not in ir_stages:
            issues.append(f"MISSING STAGE: {stage_name} (in AST but not in IR)")
            visibility_ok = False
        else:
            ir_stage = ir_stages[stage_name]
            # Check for empty StageIR
            if ir_stage.invocations is None or len(ir_stage.invocations) == 0:
                if ast_stages[stage_name]["invocation_count"] > 0:
                    issues.append(
                        f"EMPTY INVOCATIONS: {stage_name} has {ast_stages[stage_name]['invocation_count']} "
                        f"in AST but IR has 0"
                    )
                    visibility_ok = False
            
            # Check for empty transitions
            if ir_stage.transitions is None or len(ir_stage.transitions) == 0:
                if ast_stages[stage_name]["transition_count"] > 0:
                    issues.append(
                        f"EMPTY TRANSITIONS: {stage_name} has {ast_stages[stage_name]['transition_count']} "
                        f"in AST but IR has 0"
                    )
                    visibility_ok = False
    
    # Check: All AST actions appear in IR (count by kind)
    ast_actions = extract_actions_from_ast(ast, scena_name)
    ir_actions = extract_actions_from_ir(ir, scena_name)
    
    ast_action_counts = {}
    for action in ast_actions:
        kind = action.get("kind")
        ast_action_counts[kind] = ast_action_counts.get(kind, 0) + 1
    
    ir_action_counts = {}
    for action in ir_actions:
        kind = action.get("kind")
        ir_action_counts[kind] = ir_action_counts.get(kind, 0) + 1
    
    for action_type, ast_count in ast_action_counts.items():
        ir_count = ir_action_counts.get(action_type, 0)
        if ir_count < ast_count:
            issues.append(
                f"MISSING/DROPPED ACTIONS: {action_type} has {ast_count} in AST but {ir_count} in IR"
            )
            visibility_ok = False
    
    # Check: All AST transitions appear in IR (count by kind)
    ast_transitions = extract_transitions_from_ast(ast, scena_name)
    ir_transitions = extract_transitions_from_ir(ir, scena_name)
    
    ast_trans_counts = {}
    for trans in ast_transitions:
        kind = trans.get("kind")
        ast_trans_counts[kind] = ast_trans_counts.get(kind, 0) + 1
    
    ir_trans_counts = {}
    for trans in ir_transitions:
        kind = trans.get("kind")
        ir_trans_counts[kind] = ir_trans_counts.get(kind, 0) + 1
    
    for trans_type, ast_count in ast_trans_counts.items():
        ir_count = ir_trans_counts.get(trans_type, 0)
        if ir_count < ast_count:
            issues.append(
                f"MISSING/DROPPED TRANSITIONS: {trans_type} has {ast_count} in AST but {ir_count} in IR"
            )
            visibility_ok = False
    
    return issues, visibility_ok


def audit_scena(ast: Dict[str, Any], ir: ChordFileIR, 
                scena_name: str, chord_file: str) -> ScenaAuditResult:
    """Run complete audit for one scena"""
    
    parse_ok = ast is not None and ast.get("type") == "chord_file"
    ir_ok = ir is not None
    
    # Extract stages
    ast_stages = extract_stages_from_ast(ast, scena_name)
    ir_stages = extract_stages_from_ir(ir, scena_name) if ir_ok else {}
    
    stage_audits = []
    for stage_name, ast_stage in ast_stages.items():
        ir_stage = ir_stages.get(stage_name)
        issues = []
        
        if ir_stage is None:
            issues.append(f"Missing in IR")
        else:
            # Check source order
            ast_order = list(ast_stages.keys()).index(stage_name)
            ir_order = getattr(ir_stage, 'source_order', None)
            source_order_matches = (ir_order == ast_order) if ir_order is not None else False
            
            # Count preserved invocations
            invocations_preserved = len(ir_stage.invocations or [])
            if invocations_preserved != ast_stage["invocation_count"]:
                issues.append(
                    f"Invocation mismatch: AST={ast_stage['invocation_count']} IR={invocations_preserved}"
                )
            
            # Count preserved transitions
            transitions_preserved = len(ir_stage.transitions or [])
            if transitions_preserved != ast_stage["transition_count"]:
                issues.append(
                    f"Transition mismatch: AST={ast_stage['transition_count']} IR={transitions_preserved}"
                )
        
        stage_audits.append(StageAudit(
            name=stage_name,
            chord_count=1,
            ir_count=1 if ir_stage else 0,
            source_order_matches=source_order_matches if ir_stage else False,
            invocations_preserved=len(ir_stage.invocations or []) if ir_stage else 0,
            transitions_preserved=len(ir_stage.transitions or []) if ir_stage else 0,
            issues=issues
        ))
    
    # Extract actions (now detailed list)
    ast_actions = extract_actions_from_ast(ast, scena_name)
    ir_actions = extract_actions_from_ir(ir, scena_name) if ir_ok else []
    
    # Count actions by type
    ast_action_counts = {}
    for action in ast_actions:
        kind = action.get("kind")
        ast_action_counts[kind] = ast_action_counts.get(kind, 0) + 1
    
    ir_action_counts = {}
    for action in ir_actions:
        kind = action.get("kind")
        ir_action_counts[kind] = ir_action_counts.get(kind, 0) + 1
    
    action_audits = []
    for action_type in set(list(ast_action_counts.keys()) + list(ir_action_counts.keys())):
        ast_count = ast_action_counts.get(action_type, 0)
        ir_count = ir_action_counts.get(action_type, 0)
        issues = []
        if ir_count < ast_count:
            issues.append(f"Missing/dropped: AST={ast_count} IR={ir_count}")
        
        action_audits.append(ActionAudit(
            action_type=action_type,
            chord_count=ast_count,
            ir_count=ir_count,
            misclassified=0,
            dropped=max(0, ast_count - ir_count),
            issues=issues
        ))
    
    # Extract transitions (now detailed list with goto-elision info)
    ast_transitions = extract_transitions_from_ast(ast, scena_name)
    ir_transitions = extract_transitions_from_ir(ir, scena_name) if ir_ok else []
    
    # Analyze goto-elision candidates
    elision_candidates = analyze_goto_elision_candidates(ast_transitions)
    goto_to_next_count = len(elision_candidates)
    total_goto_count = len([t for t in ast_transitions if t.get("kind") == "goto"])
    goto_to_next_percentage = (goto_to_next_count / total_goto_count * 100) if total_goto_count > 0 else 0.0
    
    goto_elision_analysis = GotoElisionAnalysis(
        goto_to_next_count=goto_to_next_count,
        total_goto_count=total_goto_count,
        candidates=elision_candidates,
        goto_to_next_percentage=goto_to_next_percentage
    )
    
    # Analyze stage graph: cycles and reachability
    stage_graph_analysis = None
    if ast_stages:
        stages_list = list(ast_stages.keys())
        entry_stage = stages_list[0] if stages_list else None
        cycles = detect_stage_cycles(stages_list, ast_transitions)
        reachable, unreachable = analyze_stage_reachability(stages_list, entry_stage, ast_transitions)
        stage_graph_analysis = StageGraphAnalysis(
            cycles=cycles,
            reachable_count=len(reachable),
            unreachable_stages=list(unreachable),
            has_cycles=len(cycles) > 0
        )
    
    # Count transitions by type
    ast_trans_counts = {}
    for trans in ast_transitions:
        kind = trans.get("kind")
        ast_trans_counts[kind] = ast_trans_counts.get(kind, 0) + 1
    
    ir_trans_counts = {}
    for trans in ir_transitions:
        kind = trans.get("kind")
        ir_trans_counts[kind] = ir_trans_counts.get(kind, 0) + 1
    
    transition_audits = []
    for trans_type in set(list(ast_trans_counts.keys()) + list(ir_trans_counts.keys())):
        ast_count = ast_trans_counts.get(trans_type, 0)
        ir_count = ir_trans_counts.get(trans_type, 0)
        issues = []
        if ir_count < ast_count:
            issues.append(f"Missing/dropped: AST={ast_count} IR={ir_count}")
        
        transition_audits.append(TransitionAudit(
            kind=trans_type,
            chord_count=ast_count,
            ir_count=ir_count,
            dropped=max(0, ast_count - ir_count),
            normalized_incorrectly=0,
            issues=issues
        ))
    
    # Check IR visibility
    visibility_issues, visibility_ok = check_ir_visibility(ast, ir, scena_name) if (parse_ok and ir_ok) else ([], False)
    
    # G.2-D: Consistency audit (new in batch G.2-D)
    consistency_issues = []
    consistency_ok = True
    if ir_ok and ir.scenas:
        auditor = ConsistencyAuditor()
        for scena_key, scena_ir in ir.scenas.items():
            if scena_ir.name == scena_name:
                is_consistent, issues = auditor.audit_scena(scena_ir)
                consistency_ok = is_consistent
                consistency_issues = [f"{issue.category}: {issue.message}" for issue in issues]
                break
    
    # Overall pass: all stages present, all actions preserved, all transitions preserved, consistency ok
    overall_pass = (
        len(stage_audits) == len(ir_stages) and
        all(len(a.issues) == 0 for a in action_audits) and
        all(len(t.issues) == 0 for t in transition_audits) and
        visibility_ok and
        consistency_ok
    )
    
    return ScenaAuditResult(
        scena_name=scena_name,
        chord_file=chord_file,
        parse_ok=parse_ok,
        ir_ok=ir_ok,
        stage_audits=stage_audits,
        action_audits=action_audits,
        transition_audits=transition_audits,
        goto_elision_analysis=goto_elision_analysis,
        stage_graph_analysis=stage_graph_analysis,
        ir_visibility_issues=visibility_issues,
        consistency_issues=consistency_issues,
        overall_pass=overall_pass
    )


def find_scena_declarations(testfiles_dir: Path) -> List[Tuple[Path, str, bool]]:
    """Find all scena declarations + whether they have stage structure"""
    scenas = []
    files_checked = 0
    files_failed = 0
    first_error = None
    
    for chord_file in sorted(testfiles_dir.rglob("*.chord")):
        files_checked += 1
        try:
            # parse_chord_file expects a path STRING, not file contents!
            ast = parse_chord_file(str(chord_file))
            if not ast:
                files_failed += 1
                continue
            if ast.get("type") != "chord_file":
                files_failed += 1
                continue
            
            for decl in ast.get("declarations", []):
                if decl.get("type") == "scena":
                    scena_name = decl.get("name", {}).get("name")
                    
                    # Check if has stages
                    has_stages = False
                    for body_item in decl.get("body", []):
                        if "stages" in body_item:
                            has_stages = True
                            break
                    
                    scenas.append((chord_file, scena_name, has_stages))
        except Exception as e:
            files_failed += 1
            if first_error is None:
                first_error = str(e)
            continue
    
    if files_checked > 0:
        print(f"  (checked {files_checked} files, {files_failed} failed)")
        if first_error:
            print(f"  First error: {first_error[:100]}")
    return scenas


def main():
    """Main audit harness"""
    testfiles_dir = Path(__file__).parent  # tests/ directory
    
    print("=" * 80)
    print("BATCH G.2 AUDIT HARNESS — Stage, Action, Transition Semantics")
    print("=" * 80)
    print(f"Searching in: {testfiles_dir}")
    
    # Find all scena declarations
    print("\n[1] Discovering scena declarations...")
    scena_declarations = find_scena_declarations(testfiles_dir)
    print(f"Found {len(scena_declarations)} scena declarations")
    
    results = []
    
    # Audit each scena
    print("\n[2] Auditing stage/action/transition semantics...")
    for chord_file, scena_name, has_stages in scena_declarations[:50]:  # Limit to first 50
        stage_marker = "✓ stages" if has_stages else "  config"
        print(f"  • {stage_marker} | {chord_file.name} → {scena_name}...", end=" ", flush=True)
        print(f"  • {chord_file.name} → {scena_name}...", end=" ", flush=True)
        
        try:
            # Parse (pass path STRING, not file contents!)
            ast = parse_chord_file(str(chord_file))
            
            # Lower to IR
            ir_builder = IRBuilder()
            ir = ir_builder.build_file_ir(ast) if ast else None
            
            # Audit
            result = audit_scena(ast, ir, scena_name, str(chord_file))
            results.append(result)
            
            status = "✓ PASS" if result.overall_pass else "✗ FAIL"
            print(status)
        except Exception as e:
            print(f"✗ ERROR: {e}")
            results.append(ScenaAuditResult(
                scena_name=scena_name,
                chord_file=str(chord_file),
                parse_ok=False,
                ir_ok=False,
                stage_audits=[],
                action_audits=[],
                transition_audits=[],
                goto_elision_analysis=GotoElisionAnalysis(
                    goto_to_next_count=0,
                    total_goto_count=0,
                    candidates=[],
                ),
                ir_visibility_issues=[str(e)],
                overall_pass=False
            ))
    
    # Summary statistics
    print("\n[3] Summary Statistics")
    print("-" * 80)
    
    passed = sum(1 for r in results if r.overall_pass)
    failed = len(results) - passed
    
    print(f"Total scenas audited: {len(results)}")
    print(f"PASS: {passed} ({100*passed//len(results) if results else 0}%)")
    print(f"FAIL: {failed}")
    
    # Check for stage structure in any scena
    print(f"\n[3b] Stage Structure Detection")
    print("-" * 80)
    
    scenas_with_stages = 0
    scenas_without_stages = 0
    
    for chord_file, scena_name, has_stages in scena_declarations:
        if has_stages:
            scenas_with_stages += 1
        else:
            scenas_without_stages += 1
    
    print(f"Scenas with stage structure: {scenas_with_stages} ({100*scenas_with_stages//len(scena_declarations) if scena_declarations else 0}%)")
    print(f"Scenas without stage structure: {scenas_without_stages} ({100*scenas_without_stages//len(scena_declarations) if scena_declarations else 0}%)")
    print(f"Total scenas found: {len(scena_declarations)}")
    
    if scenas_with_stages > 0:
        print(f"\n✓ Found {scenas_with_stages} scenas WITH stage structure!")
        print("  Stage syntax IS supported and used in testfiles.")
    
    # Action distribution statistics
    print(f"\n[3c] Action Type Distribution")
    print("-" * 80)
    
    action_distribution = {}
    for result in results:
        for audit in result.action_audits:
            action_type = audit.action_type
            if action_type not in action_distribution:
                action_distribution[action_type] = {"chord": 0, "ir": 0, "dropped": 0}
            action_distribution[action_type]["chord"] += audit.chord_count
            action_distribution[action_type]["ir"] += audit.ir_count
            action_distribution[action_type]["dropped"] += audit.dropped
    
    if action_distribution:
        for action_type, stats in sorted(action_distribution.items()):
            print(f"  {action_type:12} | Chord: {stats['chord']:3d} | IR: {stats['ir']:3d} | Dropped: {stats['dropped']:3d}")
    
    # Transition distribution statistics
    print(f"\n[3d] Transition Type Distribution")
    print("-" * 80)
    
    transition_distribution = {}
    for result in results:
        for audit in result.transition_audits:
            trans_kind = audit.kind
            if trans_kind not in transition_distribution:
                transition_distribution[trans_kind] = {"chord": 0, "ir": 0, "dropped": 0}
            transition_distribution[trans_kind]["chord"] += audit.chord_count
            transition_distribution[trans_kind]["ir"] += audit.ir_count
            transition_distribution[trans_kind]["dropped"] += audit.dropped
    
    if transition_distribution:
        for trans_kind, stats in sorted(transition_distribution.items()):
            print(f"  {trans_kind:12} | Chord: {stats['chord']:3d} | IR: {stats['ir']:3d} | Dropped: {stats['dropped']:3d}")
    
    # Goto-elision summary
    print(f"\n[3e] Goto-Elision Analysis")
    print("-" * 80)
    
    total_goto_to_next = 0
    total_goto_overall = 0
    elision_scenas = 0
    
    for result in results:
        analysis = result.goto_elision_analysis
        if analysis and analysis.total_goto_count > 0:
            total_goto_to_next += analysis.goto_to_next_count
            total_goto_overall += analysis.total_goto_count
            if analysis.goto_to_next_count > 0:
                elision_scenas += 1
    
    if total_goto_overall > 0:
        elision_percentage = 100 * total_goto_to_next / total_goto_overall
        print(f"  Total gotos: {total_goto_overall}")
        print(f"  Gotos to next stage (elision candidates): {total_goto_to_next} ({elision_percentage:.1f}%)")
        print(f"  Scenas with elision candidates: {elision_scenas}")
    else:
        print("  No goto transitions found")
    
    # Stage graph analysis
    print(f"\n[3f] Stage Graph Analysis")
    print("-" * 80)
    
    scenas_with_cycles = 0
    scenas_with_unreachable = 0
    total_cycles = 0
    total_unreachable = 0
    
    for result in results:
        if result.stage_graph_analysis:
            graph = result.stage_graph_analysis
            if graph.has_cycles:
                scenas_with_cycles += 1
                total_cycles += len(graph.cycles)
            if graph.unreachable_stages:
                scenas_with_unreachable += 1
                total_unreachable += len(graph.unreachable_stages)
    
    print(f"  Scenas with cycles: {scenas_with_cycles}")
    print(f"  Total cycles detected: {total_cycles}")
    print(f"  Scenas with unreachable stages: {scenas_with_unreachable}")
    print(f"  Total unreachable stages: {total_unreachable}")
    
    if scenas_with_cycles > 0:
        print(f"  ⚠️  WARNING: Cycles detected (check for infinite loops or retry semantics)")
    if scenas_with_unreachable > 0:
        print(f"  ⚠️  WARNING: Unreachable stages found (dead code or missing transitions)")
    
    # IR visibility issues
    visibility_issues = []
    for result in results:
        visibility_issues.extend(result.ir_visibility_issues)
    
    if visibility_issues:
        print(f"\n[4] IR Visibility Issues: {len(visibility_issues)}")
        print("-" * 80)
        for issue in visibility_issues[:20]:  # Limit output
            print(f"  ✗ {issue}")
        if len(visibility_issues) > 20:
            print(f"  ... and {len(visibility_issues) - 20} more")
    else:
        print(f"\n[4] IR Visibility: ✓ ALL CLEAR")
    
    # Failed scenas
    if failed > 0:
        print(f"\n[5] Failed Scenas: {failed}")
        print("-" * 80)
        for result in results:
            if not result.overall_pass:
                print(f"  ✗ {result.scena_name} ({result.chord_file})")
                for issue in result.ir_visibility_issues[:3]:
                    print(f"    → {issue}")
    
    # G.2-D: Consistency audit summary
    consistency_issues_total = sum(len(r.consistency_issues) for r in results)
    if consistency_issues_total > 0:
        print(f"\n[5b] Consistency Issues (G.2-D): {consistency_issues_total}")
        print("-" * 80)
        for result in results:
            if result.consistency_issues:
                print(f"  ⚠️  {result.scena_name}:")
                for issue in result.consistency_issues[:3]:
                    print(f"    → {issue}")
                if len(result.consistency_issues) > 3:
                    print(f"    ... and {len(result.consistency_issues) - 3} more")
    else:
        print(f"\n[5b] Consistency Audit (G.2-D): ✓ ALL CLEAR")
    
    # Export JSON
    json_output = {
        "timestamp": "2026-09-10",
        "harness": "batch_g2_audit_harness_g2d",
        "results": [asdict(r) for r in results],
        "summary": {
            "total": len(results),
            "passed": passed,
            "failed": failed,
            "visibility_issues_count": len(visibility_issues),
            "consistency_issues_count": consistency_issues_total,
        }
    }
    
    output_file = Path("/tmp/batch_g2_audit.json")
    with open(output_file, "w") as f:
        json.dump(json_output, f, indent=2, default=str)
    
    print(f"\n✓ Audit report saved to {output_file}")
    
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
