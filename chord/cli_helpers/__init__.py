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
from .pipeline import build_pipeline_artifacts

__all__ = [
    "build_pipeline_artifacts",
    "build_scena_transition_graph_text",
    "CliOutputFormatter",
    "format_chord_source",
    "inspect_scena_metadata",
    "is_global_no_color",
    "lint_chord_source",
    "set_global_no_color",
    "style_text",
]
