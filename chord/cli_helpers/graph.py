from __future__ import annotations

from typing import Any


def build_scena_transition_graph_text(effective_ir: Any) -> str:
    """Build deterministic text-only scena transition graph."""

    stages = sorted(
        effective_ir.stages.values(),
        key=lambda stage: (stage.source_order, stage.name, stage.id),
    )
    id_to_name = {stage.id: stage.name for stage in stages}

    lines: list[str] = [
        f"scena: {effective_ir.name}@{effective_ir.version}",
        f"entry_stage: {id_to_name.get(effective_ir.entry_stage or '', effective_ir.entry_stage or '<none>')}",
        "stages:",
    ]

    for stage in stages:
        lines.append(f"- {stage.name}")

    lines.append("transitions:")
    edges: list[str] = []
    for stage in stages:
        ordered = sorted(
            stage.transitions,
            key=lambda transition: (transition.source_order, transition.kind, transition.target_stage),
        )
        for transition in ordered:
            target_name = id_to_name.get(transition.target_stage, transition.target_stage)
            predicate = transition.predicate if transition.predicate is not None else ""
            descriptor = f"{stage.name} -> {target_name} [{transition.kind}]"
            if predicate:
                descriptor += f" when {predicate}"
            edges.append(descriptor)

    if not edges:
        lines.append("- <none>")
    else:
        for edge in sorted(edges):
            lines.append(f"- {edge}")

    return "\n".join(lines) + "\n"
