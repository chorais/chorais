"""Mermaid diagram generator for Chord scena/IR/runtime JSON artifacts.

Generates deterministic Mermaid diagrams from various Chord intermediate representations.
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

from chord.bootstrap.chord_to_scena import _generate_default_scena, chord_to_scena
from chord.errors import ChordIngestionError
from chord.ir.builder import IRBuilder
from chord.ir.effective_builder import EffectiveIRBuilder
from chord.parser.ast import parse_chord_text


class ChordVisualiseError(Exception):
    """Raised when a renderable diagram cannot be truthfully produced.

    E-3A (AD-DEMO-AL2-COMPOSITE-01-A1): inability to construct a renderable
    graph is a loud error (P3/AC-E3A-3), never an apparently successful
    empty diagram.
    """


def ensure_render_has_nodes(diagram: str, context: str) -> str:
    """Guard: refuse zero-node successful renders (P2 / AC-E3A-3).

    Every successful render must contain at least one executable node.
    Zero-node output is impossible to produce successfully through the
    visualiser entry points.
    """
    if not re.search(r"\w+\[\"", diagram):
        raise ChordVisualiseError(
            f"{context}: rendered diagram contains no nodes; refusing "
            "zero-node output (P2/AC-E3A-3)"
        )
    return diagram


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


def _stage_provenance_label(stage: Any) -> tuple[str, str | None]:
    """Return ``(mermaid label suffix, css class)`` for a canonical stage (P4).

    Author-authored, lowered, and synthesised stages must not be
    indistinguishable (AD-DEMO-AL2-COMPOSITE-01-A1 P4).
    """
    origin = stage.origin
    source_type = getattr(origin, "source_type", "") or ""
    source_name = getattr(origin, "source_name", None) or ""
    if source_name == "assembly_lowering":
        return "[synthesised scaffold]", "synthesised"
    if source_type == "bootstrap_default":
        return "[synthesised default]", "synthesised"
    if source_type == "expansion":
        return "[lowered]", "lowered"
    if source_type == "ast":
        return "[authored]", "authored"
    return f"[origin: {source_type}]", "authored"


def _mermaid_node_id(raw_id: str) -> str:
    """Sanitise a stage id into a Mermaid-safe node identifier."""
    return re.sub(r"\W+", "_", raw_id)


def generate_execution_plan_mermaid(chord_path: Path) -> str:
    """Render the canonical execution plan for a .chord file (E-3A W1).

    Single-sourced from the execution pathway: the rendered graph is the
    output of ``chord_to_scena`` — the same frozen lowering and synthesis
    chain ``run_chord_source`` consumes — plus the identical host-style
    default-synthesis condition and implementation imported from
    ``chord.bootstrap.run_chord``. This module contains no lowering logic of
    its own (P1 / AC-E3A-5): any drift between shown and executed becomes a
    loud pin break, not a silent lie.

    The diagram represents the plan that WOULD execute — it is not an
    execution record and makes no success claim (DA-P1).

    P2/AC-E3A-3: a successful zero-node render is impossible — an empty plan
    raises :class:`ChordVisualiseError`.

    P4: synthesised, lowered, and authored stages are labelled and styled
    distinctly.
    """
    from chord.bootstrap.run_chord import _synthesize_default_stages

    source = chord_path.read_text(encoding="utf-8")
    canonical = chord_to_scena(source, filename=str(chord_path))

    # Same backward-compatibility condition as run_chord_source: host-style
    # scenas (no stages) execute via synthesised default stages.
    if not canonical.stages:
        canonical = _synthesize_default_stages(canonical)

    stages = sorted(canonical.stages, key=lambda stage: stage.index)
    if not stages:
        raise ChordVisualiseError(
            f"{chord_path}: canonical execution plan contains no stages; "
            "refusing to render an empty plan (P2/AC-E3A-3)"
        )

    id_to_name = {stage.id: stage.name for stage in stages}

    lines = [
        "graph LR",
        "    %% Execution Plan (canonical, via chord_to_scena lowering) — plan only, not an execution record",
    ]

    for stage in stages:
        suffix, css_class = _stage_provenance_label(stage)
        label = MermaidDiagramGenerator._escape_mermaid_label(f"{stage.name} {suffix}")
        node_id = _mermaid_node_id(stage.id)
        styled = f":::{css_class}" if css_class else ""
        lines.append(f'    {node_id}["{label}"]{styled}')

    for transition in sorted(canonical.transitions, key=lambda t: t.index):
        from_id = _mermaid_node_id(transition.from_)
        to_id = _mermaid_node_id(transition.to)
        edge_label = "" if transition.type == "default" else transition.type
        if edge_label:
            lines.append(f"    {from_id} -->|{edge_label}| {to_id}")
        else:
            lines.append(f"    {from_id} --> {to_id}")

    lines.append("    classDef lowered fill:#E8F5E9,stroke:#2E7D32,stroke-width:2px")
    lines.append("    classDef synthesised fill:#F5F5F5,stroke:#9E9E9E,stroke-dasharray: 5 5")
    lines.append("    classDef authored fill:#E3F2FD,stroke:#1565C0,stroke-width:2px")

    diagram = "\n".join(lines)
    return ensure_render_has_nodes(diagram, str(chord_path))


def generate_mermaid_from_chord(chord_path: Path) -> str:
    """Generate the structural scena view directly from a .chord file.

    E-3A W2 (AD-DEMO-AL2-COMPOSITE-01-A1): this is the unvalidated
    authoring-aid view — it renders the scena effective IR only. It is
    explicitly NOT the execution plan and is labelled as such; the default
    .chord view is :func:`generate_execution_plan_mermaid`.

    Parses the Chord source through the frozen ingestion contracts (the same
    parse chain as ``lint_chord_source``), builds the scena effective IR, and
    renders its stages and transitions as a scena-shaped Mermaid diagram via
    the existing generator — no execution, no export intermediate.

    P2/AC-E3A-3: a scena with no stages produces a loud
    :class:`ChordVisualiseError`, never a successful empty diagram (the
    original show-without-prove defect).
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
    if not stages:
        # E-3A: assembly-shaped scenas carry their stage graph in the assembly
        # graph (rendered by generate_execution_plan_mermaid); the structural
        # scena view is empty for them. A successful empty render is the
        # show-without-prove defect — fail loudly instead (P3/AC-E3A-3).
        raise ChordVisualiseError(
            f"{chord_path}: scena effective IR contains no stages. If this "
            "source uses an assembly graph, the execution-plan view (default "
            "--type plan) renders the graph that would execute.",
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
    diagram = MermaidDiagramGenerator().generate_from_scena(scena_data)
    # Relabel: this is the structural scena view, not the execution plan
    # (E-3A W2 — views must be distinct).
    diagram = diagram.replace(
        "%% Scena Visualization", "%% Scena View (effective IR, structural — not the execution plan)"
    )
    return ensure_render_has_nodes(diagram, str(chord_path))


class _ChordVisualiseRegistry:
    """Registry shim for EffectiveIRBuilder (mirrors the lint-path shim)."""

    def __init__(self, choruses: dict[str, object]) -> None:
        self._choruses = choruses

    def get_chorus(self, key: str) -> object | None:
        return self._choruses.get(key)

    def merged_registry_entries(self) -> dict[str, Any]:
        return {}
