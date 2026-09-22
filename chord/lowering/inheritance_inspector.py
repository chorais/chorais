"""
Governance Inspection Utilities (H.3.4)

Provides structured access to inheritance metadata for governance envelopes,
HITL review, and governance inspection tools.

Inspects:
- parent_chain: Full inheritance chain (root → child)
- fragment_order: Fragment merge order
- override_map: What was overridden and by whom
- origins: Where each element came from
- conflicts: Structured conflict list
- inheritance_traces: Deterministic inheritance events
"""

from __future__ import annotations

from dataclasses import dataclass, asdict
from typing import Dict, List, Optional, Any
from chord.ir.types import ScenaEffectiveIR, EffectiveAssemblyIR


@dataclass
class InheritanceInspectionResult:
    """Result of inheritance inspection."""
    scena_name: str
    extends: Optional[str]
    parent_chain: List[str]
    fragment_order: List[str]
    override_map: Dict[str, str]
    origins: Dict[str, str]
    conflicts: List[Dict[str, Any]]
    inheritance_traces: List[Dict[str, Any]]
    merge_report: Dict[str, Any]
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary for serialization."""
        return asdict(self)
    
    def to_json(self) -> Dict[str, Any]:
        """Convert to JSON-compatible dict (sorted keys)."""
        result = {}
        for key in sorted(self.__dataclass_fields__.keys()):
            value = getattr(self, key)
            if isinstance(value, dict):
                result[key] = dict(sorted(value.items()))
            elif isinstance(value, list):
                result[key] = value
            else:
                result[key] = value
        return result


class GovernanceInspector:
    """Inspects inheritance and governance metadata from EffectiveIR."""
    
    @staticmethod
    def inspect_scena_inheritance(effective_ir: ScenaEffectiveIR) -> InheritanceInspectionResult:
        """
        Inspect full inheritance semantics of a scena.
        
        Args:
            effective_ir: The ScenaEffectiveIR to inspect
        
        Returns:
            Structured inheritance inspection result
        """
        extends = getattr(effective_ir, 'extends', None)
        parent_chain = getattr(effective_ir, 'parent_chain', [])
        fragment_order = getattr(effective_ir, 'fragment_order', [])
        override_map = getattr(effective_ir, 'override_map', {})
        origins = getattr(effective_ir, 'origins', {})
        conflicts = getattr(effective_ir, 'conflicts', [])
        inheritance_traces = getattr(effective_ir, 'inheritance_traces', [])
        merge_report = getattr(effective_ir, 'merge_report', {})
        
        return InheritanceInspectionResult(
            scena_name=effective_ir.name,
            extends=extends,
            parent_chain=parent_chain or [],
            fragment_order=fragment_order or [],
            override_map=override_map or {},
            origins=origins or {},
            conflicts=conflicts or [],
            inheritance_traces=inheritance_traces or [],
            merge_report=merge_report or {}
        )
    
    @staticmethod
    def inspect_scena_origins(effective_ir: ScenaEffectiveIR) -> Dict[str, str]:
        """
        Get origin map for all elements in a scena.
        
        Returns dict mapping "section.key" to "source_location"
        Example:
          {
            "metadata.owner": "fragment:0",
            "providers.llm": "extends:BaseFlow@1.0",
            "stages.Start": "extends:BaseFlow@1.0"
          }
        """
        return dict(getattr(effective_ir, 'origins', {}))
    
    @staticmethod
    def inspect_scena_conflicts(effective_ir: ScenaEffectiveIR) -> List[Dict[str, Any]]:
        """
        Get all inheritance conflicts in a scena.
        
        Returns list of conflict dicts with:
          - code: error code (SCENA_INHERITANCE_*)
          - message: human-readable message
          - location: what caused conflict
          - severity: "error" or "warning"
        """
        return list(getattr(effective_ir, 'conflicts', []))
    
    @staticmethod
    def inspect_scena_traces(effective_ir: ScenaEffectiveIR) -> List[Dict[str, Any]]:
        """
        Get inheritance trace events for a scena.
        
        Returns list of trace dicts with:
          - kind: "INHERIT", "OVERRIDE", "MERGE"
          - from_path: origin location
          - to_path: target location
          - reason: description
        """
        return list(getattr(effective_ir, 'inheritance_traces', []))
    
    @staticmethod
    def inspect_scena_parent_chain(effective_ir: ScenaEffectiveIR) -> List[str]:
        """
        Get inheritance chain (root → child).
        
        Example: ["BaseFlow@1.0", "IntermediateFlow@1.0", "MyFlow@1.0"]
        """
        return list(getattr(effective_ir, 'parent_chain', []))
    
    @staticmethod
    def inspect_scena_merge_report(effective_ir: ScenaEffectiveIR) -> Dict[str, Any]:
        """
        Get merge report with statistics.
        
        Returns dict with:
          - total_merged: count of all merged elements
          - overrides: count of overrides
          - new_elements: count of newly added elements
          - inherited: count of unchanged inherited elements
          - fragment_order: list of fragment locations
        """
        report = dict(getattr(effective_ir, 'merge_report', {}))
        return report
    
    @staticmethod
    def inspect_assembly_inheritance(effective_ir: EffectiveAssemblyIR) -> InheritanceInspectionResult:
        """Inspect assembly inheritance (same interface as scena)."""
        extends = getattr(effective_ir, 'extends', None)
        parent_chain = getattr(effective_ir, 'parent_chain', [])
        fragment_order = getattr(effective_ir, 'fragment_order', [])
        override_map = getattr(effective_ir, 'override_map', {})
        origins = getattr(effective_ir, 'origins', {})
        conflicts = getattr(effective_ir, 'conflicts', [])
        inheritance_traces = getattr(effective_ir, 'inheritance_traces', [])
        merge_report = getattr(effective_ir, 'merge_report', {})
        
        return InheritanceInspectionResult(
            scena_name=effective_ir.name,  # Actually assembly name, but reusing type
            extends=extends,
            parent_chain=parent_chain or [],
            fragment_order=fragment_order or [],
            override_map=override_map or {},
            origins=origins or {},
            conflicts=conflicts or [],
            inheritance_traces=inheritance_traces or [],
            merge_report=merge_report or {}
        )
