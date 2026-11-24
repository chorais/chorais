"""Additive CLI helper modules for X.10.4 command surfaces."""

from .formatter import (
    CliOutputFormatter,
    format_chord_source,
    is_global_no_color,
    set_global_no_color,
    style_text,
)
from .graph import build_scena_transition_graph_text
from .inspector import inspect_scena_metadata
from .linting import lint_chord_source
from .output_system import (
    OutputFormat,
    UnifiedOutputFormatter,
)
from .pipeline import build_pipeline_artifacts
from .trace import (
    ExecutionTrace,
    StepThroughDebugger,
    TraceCollector,
    TraceEntry,
)
from .visualiser import (
    generate_execution_plan_mermaid,
    generate_mermaid_from_json,
    MermaidDiagramGenerator,
)

__all__ = [
    "build_pipeline_artifacts",
    "build_scena_transition_graph_text",
    "CliOutputFormatter",
    "ExecutionTrace",
    "format_chord_source",
    "generate_execution_plan_mermaid",
    "generate_mermaid_from_json",
    "inspect_scena_metadata",
    "is_global_no_color",
    "lint_chord_source",
    "MermaidDiagramGenerator",
    "OutputFormat",
    "set_global_no_color",
    "StepThroughDebugger",
    "style_text",
    "TraceCollector",
    "TraceEntry",
    "UnifiedOutputFormatter",
]
