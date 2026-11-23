"""Mermaid diagram generator for Chord scena/IR/runtime JSON artifacts.

Generates deterministic Mermaid diagrams from various Chord intermediate representations.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from chord.bootstrap.chord_to_scena import _generate_default_scena
from chord.errors import ChordIngestionError
from chord.ir.builder import IRBuilder
from chord.ir.effective_builder import EffectiveIRBuilder
from chord.parser.ast import parse_chord_text


class MermaidDiagramGenerator:
    """Generate Mermaid diagrams from Chord artifacts."""

    def __init__(self) -> None:
        """Initialize the diagram generator."""
        pass

    def generate_from_scena(self, scena_data: dict[str, Any]) -> str:
        """Generate a Mermaid diagram from scena JSON.
        
        Args:
            scena_data: The scena JSON data structure.
            
        Returns:
            A Mermaid diagram string.
        """
        lines = ["graph LR"]
        lines.append("    %% Scena Visualization")

        # Extract nodes and transitions from scena
        if "nodes" in scena_data:
            for node_id, node_data in scena_data["nodes"].items():
                node_label = self._escape_mermaid_label(str(node_id))
                lines.append(f"    {node_id}[\"{node_label}\"]")

        # Extract transitions
        if "transitions" in scena_data:
            for transition in scena_data["transitions"]:
                from_node = transition.get("from", "")
                to_node = transition.get("to", "")
                label = transition.get("label", "")
                if label:
                    label = self._escape_mermaid_label(label)
                    lines.append(f"    {from_node} -->|{label}| {to_node}")
                else:
                    lines.append(f"    {from_node} --> {to_node}")

        return "\n".join(lines)

    def generate_from_ir(self, ir_data: dict[str, Any]) -> str:
        """Generate a Mermaid diagram from IR JSON.
        
        Args:
            ir_data: The IR JSON data structure.
            
        Returns:
            A Mermaid diagram string.
        """
        lines = ["graph LR"]
        lines.append("    %% IR Visualization")

        # Extract scenas from IR
        if "scenas" in ir_data:
            for idx, scena in enumerate(ir_data["scenas"]):
                scena_label = self._escape_mermaid_label(f"Scena {idx}")
                lines.append(f"    scena_{idx}[\"{scena_label}\"]")

        # Extract relationships
        if "dependencies" in ir_data:
            for dep in ir_data["dependencies"]:
                from_scena = dep.get("from", "")
                to_scena = dep.get("to", "")
                lines.append(f"    scena_{from_scena} --> scena_{to_scena}")

        return "\n".join(lines)

    def generate_from_runtime(self, runtime_data: dict[str, Any]) -> str:
        """Generate a Mermaid diagram from runtime JSON.
        
        Args:
            runtime_data: The runtime JSON data structure.
            
        Returns:
            A Mermaid diagram string.
        """
        lines = ["graph LR"]
        lines.append("    %% Runtime Visualization")

        # Extract execution stages
        if "stages" in runtime_data:
            for idx, stage in enumerate(runtime_data["stages"]):
                stage_name = stage.get("name", f"Stage {idx}")
                stage_label = self._escape_mermaid_label(stage_name)
                status = stage.get("status", "unknown")
                
                # Add styling based on status
                if status == "passed":
                    lines.append(f"    stage_{idx}[\"{stage_label}\"]:::success")
                elif status == "failed":
                    lines.append(f"    stage_{idx}[\"{stage_label}\"]:::error")
                else:
                    lines.append(f"    stage_{idx}[\"{stage_label}\"]")
                
                # Add transition to next stage
                if idx < len(runtime_data["stages"]) - 1:
                    lines.append(f"    stage_{idx} --> stage_{idx + 1}")

        # Add style definitions
        lines.append("    classDef success fill:#90EE90,stroke:#228B22,stroke-width:2px")
        lines.append("    classDef error fill:#FFB6C6,stroke:#DC143C,stroke-width:2px")

        return "\n".join(lines)

    def generate_from_json_file(self, json_path: Path, artifact_type: str = "auto") -> str:
        """Generate a Mermaid diagram from a JSON file.
        
        Args:
            json_path: Path to the JSON file.
            artifact_type: Type of artifact ("scena", "ir", "runtime", or "auto").
            
        Returns:
            A Mermaid diagram string.
        """
        with open(json_path, "r", encoding="utf-8") as f:
            data = json.load(f)

        # Auto-detect artifact type if needed
        if artifact_type == "auto":
            artifact_type = self._detect_artifact_type(data)

        if artifact_type == "scena":
            return self.generate_from_scena(data)
        elif artifact_type == "ir":
            return self.generate_from_ir(data)
        elif artifact_type == "runtime":
            return self.generate_from_runtime(data)
        else:
            raise ValueError(f"Unknown artifact type: {artifact_type}")

    def _detect_artifact_type(self, data: dict[str, Any]) -> str:
        """Auto-detect the artifact type based on structure."""
        if "scenas" in data:
            return "ir"
        elif "stages" in data:
            return "runtime"
        elif "nodes" in data or "transitions" in data:
            return "scena"
        else:
            return "runtime"  # Default fallback

    @staticmethod
    def _escape_mermaid_label(label: str) -> str:
        """Escape special characters for Mermaid diagram labels."""
        # Escape quotes and other special characters
        label = label.replace('"', '\\"')
        label = label.replace("\n", "\\n")
        return label


def generate_mermaid_from_json(json_path: Path, artifact_type: str = "auto") -> str:
    """Generate a Mermaid diagram from a JSON file.
    
    Args:
        json_path: Path to the JSON file.
        artifact_type: Type of artifact ("scena", "ir", "runtime", or "auto").
        
    Returns:
        A Mermaid diagram string.
    """
    generator = MermaidDiagramGenerator()
    return generator.generate_from_json_file(json_path, artifact_type)


def generate_mermaid_from_chord(chord_path: Path) -> str:
    """Generate a Mermaid scena-transition diagram directly from a .chord file.

    Parses the Chord source through the frozen ingestion contracts (the same
    parse chain as ``lint_chord_source``), builds the scena effective IR, and
    renders its stages and transitions as a scena-shaped Mermaid diagram via
    the existing generator — no execution, no export intermediate (ALPHA-DEMO:2
    Priority 4: ``chord visualise`` no longer refuses the input it advertises).
    """
    source = chord_path.read_text(encoding="utf-8")
    ast = parse_chord_text(source, filename=str(chord_path))
    file_ir = IRBuilder().build_file_ir(ast)

    if not file_ir.scenas:
        # Backward compatibility: default scena when none declared (same
        # contract as the lint path).
        scena_ir = _generate_default_scena(file_ir)
    else:
        scena_ir = next(iter(file_ir.scenas.values()))

    effective_ir = EffectiveIRBuilder(file_ir).build_scena_effective_ir(
        scena_ir, _ChordVisualiseRegistry(dict(file_ir.choruses))
    )

    stages = sorted(
        effective_ir.stages.values(),
        key=lambda stage: (stage.source_order, stage.name, stage.id),
    )
    id_to_name = {stage.id: stage.name for stage in stages}

    transitions: list[dict[str, str]] = []
    for stage in stages:
        ordered = sorted(
            stage.transitions,
            key=lambda transition: (transition.source_order, transition.kind, transition.target_stage),
        )
        for transition in ordered:
            label = transition.kind
            if transition.predicate is not None and transition.predicate:
                label = f"{transition.kind} when {transition.predicate}"
            transitions.append(
                {
                    "from": stage.name,
                    "to": id_to_name.get(transition.target_stage, transition.target_stage),
                    "label": label,
                }
            )

    scena_data = {
        "nodes": {stage.name: {"id": stage.id} for stage in stages},
        "transitions": transitions,
    }
    return MermaidDiagramGenerator().generate_from_scena(scena_data)


class _ChordVisualiseRegistry:
    """Registry shim for EffectiveIRBuilder (mirrors the lint-path shim)."""

    def __init__(self, choruses: dict[str, object]) -> None:
        self._choruses = choruses

    def get_chorus(self, key: str) -> object | None:
        return self._choruses.get(key)

    def merged_registry_entries(self) -> dict[str, Any]:
        return {}
