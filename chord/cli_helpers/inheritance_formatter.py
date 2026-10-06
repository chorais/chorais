"""
CLI Formatting Utilities for Inheritance Inspection (H.3.4)

Formats inheritance inspection results for console output in:
- Text (default): Human-readable tables with colors
- JSON: Sorted keys for deterministic diffing
- YAML: Alternative structured format

Output is deterministic across runs.
"""

from __future__ import annotations

import json
import sys
from typing import Dict, List, Any, Optional
from chord.lowering.inheritance_inspector import InheritanceInspectionResult, GovernanceInspector
from chord.ir.types import ScenaEffectiveIR, AssemblyEffectiveIR


class InheritanceFormatterError(Exception):
    pass


class InheritanceOutputFormatter:
    """Formats inheritance inspection results for CLI output."""
    
    def __init__(self, no_color: bool = False):
        self.no_color = no_color
        self.color_enabled = not no_color and sys.stdout.isatty()
    
    # ===== Text Output (Default) =====
    
    def format_origins_text(self, effective_ir: ScenaEffectiveIR | AssemblyEffectiveIR) -> str:
        """Format origins as human-readable text."""
        inspector = GovernanceInspector()
        origins = inspector.inspect_scena_origins(effective_ir) if hasattr(effective_ir, 'name') else {}
        
        lines = []
        lines.append(f"Scena: {effective_ir.name}{f' (extends {effective_ir.extends})' if getattr(effective_ir, 'extends', None) else ''}")
        lines.append("")
        lines.append("Origins:")
        
        if not origins:
            lines.append("  (none)")
        else:
            # Group by section
            sections = {}
            for key, origin in sorted(origins.items()):
                section = key.split('.')[0]
                if section not in sections:
                    sections[section] = []
                sections[section].append((key, origin))
            
            for section in sorted(sections.keys()):
                for key, origin in sections[section]:
                    display_key = key.split('.', 1)[1] if '.' in key else key
                    inherited = " [inherited]" if origin.startswith("extends:") else ""
                    lines.append(f"  {key:<30} → {origin}{inherited}")
        
        return "\n".join(lines)
    
    def format_inheritance_text(self, effective_ir: ScenaEffectiveIR | AssemblyEffectiveIR) -> str:
        """Format inheritance chain + merge report as text."""
        inspector = GovernanceInspector()
        inspection = inspector.inspect_scena_inheritance(effective_ir)
        
        lines = []
        lines.append(f"Scena: {effective_ir.name}")
        lines.append("")
        
        if inspection.parent_chain:
            lines.append("Inheritance Chain:")
            for i, parent in enumerate(inspection.parent_chain, 1):
                prefix = "  " + ("└─" if i == len(inspection.parent_chain) else "├─")
                is_root = i == 1
                is_current = i == len(inspection.parent_chain)
                marker = " (root)" if is_root else " (current)" if is_current else ""
                lines.append(f"{prefix} {parent}{marker}")
        
        lines.append("")
        
        if inspection.fragment_order:
            lines.append(f"Fragment Merge Order ({len(inspection.fragment_order)} fragments):")
            for idx, frag in enumerate(inspection.fragment_order, 1):
                lines.append(f"  [{idx}] {frag}")
        
        lines.append("")
        
        if inspection.merge_report:
            lines.append("Merge Report:")
            report = inspection.merge_report
            lines.append(f"  Total merged:        {report.get('total_merged', 0)} elements")
            lines.append(f"  Overrides applied:   {report.get('overrides', 0)}")
            lines.append(f"  New elements:        {report.get('new_elements', 0)}")
            lines.append(f"  Inherited unchanged: {report.get('inherited', 0)}")
        
        return "\n".join(lines)
    
    def format_conflicts_text(self, effective_ir: ScenaEffectiveIR | AssemblyEffectiveIR) -> str:
        """Format conflicts as text."""
        inspector = GovernanceInspector()
        conflicts = inspector.inspect_scena_conflicts(effective_ir)
        
        lines = []
        lines.append(f"Scena: {effective_ir.name}")
        lines.append("")
        
        if not conflicts:
            lines.append("Conflicts Detected: 0")
            lines.append("")
            lines.append("✓ No inheritance conflicts")
        else:
            lines.append(f"Conflicts Detected: {len(conflicts)}")
            lines.append("")
            
            for i, conflict in enumerate(conflicts, 1):
                severity = conflict.get('severity', 'error').upper()
                code = conflict.get('code', 'UNKNOWN')
                lines.append(f"[{severity}] {code} (#{i})")
                lines.append(f"  Location: {conflict.get('location', '?')}")
                lines.append(f"  Message:  {conflict.get('message', '?')}")
                if conflict.get('details'):
                    for k, v in conflict['details'].items():
                        lines.append(f"  {k}: {v}")
                lines.append("")
        
        return "\n".join(lines)
    
    def format_traces_text(self, effective_ir: ScenaEffectiveIR | AssemblyEffectiveIR) -> str:
        """Format inheritance traces as text."""
        inspector = GovernanceInspector()
        traces = inspector.inspect_scena_traces(effective_ir)
        
        lines = []
        lines.append(f"Scena: {effective_ir.name}")
        lines.append("")
        
        if not traces:
            lines.append("Inheritance Traces: 0")
        else:
            lines.append(f"Inheritance Traces ({len(traces)} events):")
            lines.append("")
            
            for i, trace in enumerate(traces, 1):
                kind = trace.get('kind', '?')
                from_path = trace.get('from_path', '?')
                to_path = trace.get('to_path', '?')
                reason = trace.get('reason', '?')
                
                lines.append(f"[{i}] {kind}")
                lines.append(f"    From: {from_path}")
                lines.append(f"    To:   {to_path}")
                lines.append(f"    Reason: {reason}")
                lines.append("")
        
        return "\n".join(lines)
    
    def format_round_trip_text(
        self,
        status: str,
        original_name: str,
        original_stages: int,
        reconstructed_stages: int,
        issues: List[str] = None
    ) -> str:
        """Format round-trip determinism check as text."""
        lines = []
        lines.append(f"Round-Trip Determinism Check: {original_name}")
        lines.append("")
        lines.append("Stages:")
        lines.append(f"  Original:      {original_stages} stages")
        lines.append(f"  Reconstructed: {reconstructed_stages} stages")
        lines.append("")
        
        if status == "pass":
            lines.append("Status: PASS ✓")
            lines.append("  → Deterministic round-trip confirmed")
        else:
            lines.append("Status: FAIL ✗")
            if issues:
                lines.append("")
                lines.append("Issues:")
                for issue in issues:
                    lines.append(f"  - {issue}")
        
        return "\n".join(lines)
    
    # ===== JSON Output =====
    
    def format_origins_json(self, effective_ir: ScenaEffectiveIR | AssemblyEffectiveIR) -> str:
        """Format origins as JSON."""
        inspector = GovernanceInspector()
        origins = inspector.inspect_scena_origins(effective_ir)
        
        result = {
            "scena": effective_ir.name,
            "extends": getattr(effective_ir, 'extends', None),
            "origins": dict(sorted(origins.items()))
        }
        
        return json.dumps(result, indent=2, sort_keys=True)
    
    def format_inheritance_json(self, effective_ir: ScenaEffectiveIR | AssemblyEffectiveIR) -> str:
        """Format inheritance as JSON."""
        inspector = GovernanceInspector()
        inspection = inspector.inspect_scena_inheritance(effective_ir)
        
        result = inspection.to_json()
        return json.dumps(result, indent=2, sort_keys=True)
    
    def format_conflicts_json(self, effective_ir: ScenaEffectiveIR | AssemblyEffectiveIR) -> str:
        """Format conflicts as JSON."""
        inspector = GovernanceInspector()
        conflicts = inspector.inspect_scena_conflicts(effective_ir)
        
        result = {
            "scena": effective_ir.name,
            "conflict_count": len(conflicts),
            "conflicts": conflicts
        }
        
        return json.dumps(result, indent=2, sort_keys=True)
    
    def format_traces_json(self, effective_ir: ScenaEffectiveIR | AssemblyEffectiveIR) -> str:
        """Format traces as JSON."""
        inspector = GovernanceInspector()
        traces = inspector.inspect_scena_traces(effective_ir)
        
        result = {
            "scena": effective_ir.name,
            "trace_count": len(traces),
            "traces": traces
        }
        
        return json.dumps(result, indent=2, sort_keys=True)
    
    def format_round_trip_json(
        self,
        status: str,
        original_name: str,
        original_stages: int,
        reconstructed_stages: int,
        issues: List[str] = None
    ) -> str:
        """Format round-trip determinism as JSON."""
        result = {
            "scena": original_name,
            "status": status,
            "original_stages": original_stages,
            "reconstructed_stages": reconstructed_stages,
            "deterministic": status == "pass",
            "issues": issues or []
        }
        
        return json.dumps(result, indent=2, sort_keys=True)
    
    # ===== YAML Output (Simple) =====
    
    def format_origins_yaml(self, effective_ir: ScenaEffectiveIR | AssemblyEffectiveIR) -> str:
        """Format origins as YAML."""
        # Simple YAML format (no external dependency)
        inspector = GovernanceInspector()
        origins = inspector.inspect_scena_origins(effective_ir)
        
        lines = []
        lines.append(f"scena: {effective_ir.name}")
        lines.append(f"extends: {getattr(effective_ir, 'extends', None) or 'null'}")
        lines.append("origins:")
        
        for key in sorted(origins.keys()):
            lines.append(f"  {key}: {origins[key]}")
        
        return "\n".join(lines)
    
    def format_inheritance_yaml(self, effective_ir: ScenaEffectiveIR | AssemblyEffectiveIR) -> str:
        """Format inheritance as YAML."""
        inspector = GovernanceInspector()
        inspection = inspector.inspect_scena_inheritance(effective_ir)
        
        lines = []
        lines.append(f"scena: {inspection.scena_name}")
        lines.append(f"extends: {inspection.extends or 'null'}")
        lines.append("parent_chain:")
        for parent in inspection.parent_chain:
            lines.append(f"  - {parent}")
        lines.append("fragment_order:")
        for frag in inspection.fragment_order:
            lines.append(f"  - {frag}")
        
        return "\n".join(lines)
