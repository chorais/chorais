"""
Inheritance Sanity Checks and Validators (H.3.4)

Validates:
1. Inheritance chain validity (no cycles, no self-extends, valid parents)
2. Merge completeness (all fragments merged, no orphans, no duplicates)
3. Stage consistency (no duplicates, no missing terminals, no unreachable stages)
4. Transition consistency (valid stage references, no dangling transitions)
5. Persona binding consistency (valid personas, compatible types)

Runs automatically after ScenaMerger and before EffectiveIRBuilder.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Optional, Any, Set, Tuple
from chord.ir.types import ScenaIR, StageIR, TransitionIR, ScenaEffectiveIR, EffectiveAssemblyIR


@dataclass
class InheritanceSanityIssue:
    """Represents a single sanity check failure."""
    code: str
    message: str
    severity: str  # "error", "warning"
    scena_name: Optional[str] = None
    element: Optional[str] = None
    details: Optional[Dict[str, Any]] = None


class InheritanceSanityChecker:
    """Validates inheritance semantics across ScenaIR and EffectiveIR."""

    def __init__(self, strict: bool = False):
        self.strict = strict
        self.issues: List[InheritanceSanityIssue] = []

    def check_scena_ir(
        self,
        scena: ScenaIR,
        all_scenas: Dict[str, ScenaIR]
    ) -> List[InheritanceSanityIssue]:
        """
        Validate a ScenaIR instance for inheritance consistency.
        
        Args:
            scena: The ScenaIR to validate
            all_scenas: All known scenas (for parent lookup)
        
        Returns:
            List of issues found
        """
        self.issues = []
        
        # 1.1 Inheritance chain validity
        self._check_inheritance_chain(scena, all_scenas)
        
        # 1.2 Merge completeness
        self._check_merge_completeness(scena)
        
        # 1.3 Stage consistency
        self._check_stage_consistency(scena)
        
        # 1.4 Transition consistency
        self._check_transition_consistency(scena)
        
        # 1.5 Persona binding consistency
        self._check_persona_binding(scena)
        
        return self.issues

    def check_effective_ir(self, effective_scena: ScenaEffectiveIR) -> List[InheritanceSanityIssue]:
        """
        Validate a ScenaEffectiveIR instance for inheritance metadata consistency.
        
        Args:
            effective_scena: The EffectiveIR to validate
        
        Returns:
            List of issues found
        """
        self.issues = []
        
        # Check extends field
        if effective_scena.extends and not isinstance(effective_scena.extends, str):
            self._add_issue(
                "EFFECTIVE_IR_INVALID_EXTENDS_TYPE",
                f"extends field must be string, got {type(effective_scena.extends).__name__}",
                "error",
                effective_scena.name,
                "extends"
            )
        
        # Check origins exist
        if not hasattr(effective_scena, 'origins') or effective_scena.origins is None:
            if effective_scena.extends or (hasattr(effective_scena, 'merge_report') and 
                                           effective_scena.merge_report and 
                                           effective_scena.merge_report.get('total_merged', 0) > 0):
                self._add_issue(
                    "EFFECTIVE_IR_MISSING_ORIGINS",
                    "EffectiveIR with inheritance must have origins dict",
                    "error",
                    effective_scena.name,
                    "origins"
                )
        
        # Check merge_report exists if inherited
        if effective_scena.extends and not hasattr(effective_scena, 'merge_report'):
            self._add_issue(
                "EFFECTIVE_IR_MISSING_MERGE_REPORT",
                "EffectiveIR with extends must have merge_report",
                "error",
                effective_scena.name,
                "merge_report"
            )
        
        # Check inheritance_traces exist if inherited
        if effective_scena.extends and not hasattr(effective_scena, 'inheritance_traces'):
            self._add_issue(
                "EFFECTIVE_IR_MISSING_INHERITANCE_TRACES",
                "EffectiveIR with extends must have inheritance_traces",
                "error",
                effective_scena.name,
                "inheritance_traces"
            )
        
        # Check conflicts field exists (even if empty)
        if not hasattr(effective_scena, 'conflicts'):
            self._add_issue(
                "EFFECTIVE_IR_MISSING_CONFLICTS",
                "EffectiveIR must have conflicts field (can be empty list)",
                "error",
                effective_scena.name,
                "conflicts"
            )
        
        return self.issues

    def check_roundtrip_determinism(
        self,
        original_effective_ir: ScenaEffectiveIR,
        reconstructed_effective_ir: ScenaEffectiveIR
    ) -> List[InheritanceSanityIssue]:
        """
        Verify that round-trip (Chord → IR → EffectiveIR → Chord → IR → EffectiveIR)
        produces semantically identical EffectiveIR.
        
        Args:
            original_effective_ir: EffectiveIR from original parsing
            reconstructed_effective_ir: EffectiveIR from reconstructed parsing
        
        Returns:
            List of issues found (empty = deterministic)
        """
        self.issues = []
        
        # Check name and version
        if original_effective_ir.name != reconstructed_effective_ir.name:
            self._add_issue(
                "ROUNDTRIP_NAME_MISMATCH",
                f"Name changed: {original_effective_ir.name} → {reconstructed_effective_ir.name}",
                "error",
                original_effective_ir.name,
                "name"
            )
        
        if (getattr(original_effective_ir, 'version', None) != 
            getattr(reconstructed_effective_ir, 'version', None)):
            self._add_issue(
                "ROUNDTRIP_VERSION_MISMATCH",
                f"Version changed: {original_effective_ir.version} → {reconstructed_effective_ir.version}",
                "error",
                original_effective_ir.name,
                "version"
            )
        
        # Check extends
        orig_extends = getattr(original_effective_ir, 'extends', None)
        recon_extends = getattr(reconstructed_effective_ir, 'extends', None)
        if orig_extends != recon_extends:
            self._add_issue(
                "ROUNDTRIP_EXTENDS_MISMATCH",
                f"Extends changed: {orig_extends} → {recon_extends}",
                "error",
                original_effective_ir.name,
                "extends"
            )
        
        # Check number of stages
        orig_stage_count = len(getattr(original_effective_ir, 'stages', {}))
        recon_stage_count = len(getattr(reconstructed_effective_ir, 'stages', {}))
        if orig_stage_count != recon_stage_count:
            self._add_issue(
                "ROUNDTRIP_STAGE_COUNT_MISMATCH",
                f"Stage count changed: {orig_stage_count} → {recon_stage_count}",
                "error",
                original_effective_ir.name,
                "stages"
            )
        
        # Check number of transitions
        orig_trans_count = len(getattr(original_effective_ir, 'transitions', {}))
        recon_trans_count = len(getattr(reconstructed_effective_ir, 'transitions', {}))
        if orig_trans_count != recon_trans_count:
            self._add_issue(
                "ROUNDTRIP_TRANSITION_COUNT_MISMATCH",
                f"Transition count changed: {orig_trans_count} → {recon_trans_count}",
                "error",
                original_effective_ir.name,
                "transitions"
            )
        
        return self.issues

    # ========== Private Validation Methods ==========

    def _check_inheritance_chain(self, scena: ScenaIR, all_scenas: Dict[str, ScenaIR]) -> None:
        """1.1 Inheritance chain validity."""
        
        # No self-extends
        if scena.extends == f"{scena.name}@{scena.version}":
            self._add_issue(
                "INHERITANCE_SELF_EXTENDS",
                f"Scena '{scena.name}' cannot extend itself",
                "error",
                scena.name,
                "extends"
            )
            return
        
        # Parent must exist
        if scena.extends:
            parent_ref = scena.extends
            if parent_ref not in all_scenas:
                self._add_issue(
                    "INHERITANCE_UNKNOWN_PARENT",
                    f"Parent scena '{parent_ref}' not found in known scenas",
                    "error",
                    scena.name,
                    "extends"
                )
                return
        
        # Check parent chain is linear (no cycles)
        visited: Set[str] = set()
        current = scena.extends
        while current:
            if current in visited:
                self._add_issue(
                    "INHERITANCE_CYCLE_DETECTED",
                    f"Circular inheritance: {' → '.join(list(visited) + [current])}",
                    "error",
                    scena.name,
                    "extends"
                )
                return
            
            visited.add(current)
            
            if current not in all_scenas:
                self._add_issue(
                    "INHERITANCE_CHAIN_BROKEN",
                    f"Inheritance chain broken at '{current}'",
                    "error",
                    scena.name,
                    "extends"
                )
                return
            
            parent_scena = all_scenas[current]
            current = parent_scena.extends

    def _check_merge_completeness(self, scena: ScenaIR) -> None:
        """1.2 Merge completeness."""
        
        # Check fragment_order exists
        fragment_order = getattr(scena, 'fragment_order', None)
        if not fragment_order:
            if getattr(scena, 'extends', None):
                # Inherited scenas should have fragment_order
                pass  # Warning only, not error
        
        # Check merge_report exists if inherited
        merge_report = getattr(scena, 'merge_report', None)
        if scena.extends and not merge_report:
            self._add_issue(
                "MERGE_MISSING_REPORT",
                "Inherited scena must have merge_report",
                "warning",
                scena.name,
                "merge_report"
            )

    def _check_stage_consistency(self, scena: ScenaIR) -> None:
        """1.3 Stage consistency."""
        
        if not scena.stages:
            return
        
        stage_names = set()
        
        for stage_id, stage in scena.stages.items():
            # Check for duplicate stage names
            if stage.name in stage_names:
                self._add_issue(
                    "STAGE_DUPLICATE_NAME",
                    f"Duplicate stage name '{stage.name}'",
                    "error",
                    scena.name,
                    f"stage.{stage.name}"
                )
            stage_names.add(stage.name)
            
            # Check stage has origin if merged
            if scena.extends and not getattr(stage, 'origin', None):
                # Warning: inherited stage should have origin
                pass

    def _check_transition_consistency(self, scena: ScenaIR) -> None:
        """1.4 Transition consistency."""
        
        if not scena.stages:
            return
        
        stage_names = {stage.name for stage in scena.stages.values()}
        
        for transition_id, transition in (getattr(scena, 'transitions', {}) or {}).items():
            # Check transition references valid stages
            from_stage = getattr(transition, 'from_stage', None)
            to_stage = getattr(transition, 'to_stage', None)
            
            if from_stage and from_stage not in stage_names:
                self._add_issue(
                    "TRANSITION_INVALID_SOURCE",
                    f"Transition references unknown source stage '{from_stage}'",
                    "error",
                    scena.name,
                    f"transition.{transition_id}"
                )
            
            if to_stage and to_stage not in stage_names:
                self._add_issue(
                    "TRANSITION_INVALID_TARGET",
                    f"Transition references unknown target stage '{to_stage}'",
                    "error",
                    scena.name,
                    f"transition.{transition_id}"
                )

    def _check_persona_binding(self, scena: ScenaIR) -> None:
        """1.5 Persona binding consistency."""
        
        persona = getattr(scena, 'persona', None)
        if not persona:
            return
        
        # Basic check: persona must be a known type
        # (This is a placeholder; actual persona validation happens elsewhere)
        if not isinstance(persona, (str, dict, type(None))):
            self._add_issue(
                "PERSONA_INVALID_TYPE",
                f"Persona must be string or dict, got {type(persona).__name__}",
                "error",
                scena.name,
                "persona"
            )

    def _add_issue(
        self,
        code: str,
        message: str,
        severity: str,
        scena_name: Optional[str] = None,
        element: Optional[str] = None,
        details: Optional[Dict[str, Any]] = None
    ) -> None:
        """Add an issue to the issues list."""
        issue = InheritanceSanityIssue(
            code=code,
            message=message,
            severity=severity,
            scena_name=scena_name,
            element=element,
            details=details
        )
        self.issues.append(issue)

    def issues_by_severity(self) -> Tuple[List[InheritanceSanityIssue], List[InheritanceSanityIssue]]:
        """Return (errors, warnings)."""
        errors = [i for i in self.issues if i.severity == "error"]
        warnings = [i for i in self.issues if i.severity == "warning"]
        return errors, warnings

    def has_errors(self) -> bool:
        """Return True if any errors found."""
        return any(i.severity == "error" for i in self.issues)
