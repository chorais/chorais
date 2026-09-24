from __future__ import annotations

import argparse
import io
import json
import os
import sys
from pathlib import Path

from chord.cli_helpers.output_system import OutputFormat, UnifiedOutputFormatter
from cognition.ui.cluster_viewer import render_cluster_view
from cognition.ui.persona_viewer import render_persona_view
from cognition.ui.trace_timeline import render_trace_timeline


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Cognition terminal visualisation tools")
    parser.add_argument("--persona", default="", help="Persona bundle reference or path")
    parser.add_argument("--cluster", default="", help="Cluster fixture reference or path")
    parser.add_argument("--trace", default="", help="Trace JSON file path")

    parser.add_argument("--timeline", action="store_true", help="Render timeline output for traces")
    parser.add_argument("--summary", action="store_true", help="Render summary tables")

    parser.add_argument("--query", default="Visual inspection dry run")
    parser.add_argument("--subsystem", default="")
    parser.add_argument("--stage", default="")
    parser.add_argument("--no-color", action="store_true")
    
    # Batch A integration: output formatting
    parser.add_argument(
        "--output",
        choices=["text", "json", "yaml"],
        default="text",
        help="Output format (text, json, yaml)",
    )
    
    return parser


def _output_with_flush(text: str, file=None) -> None:
    """Output text to file with explicit flushing.
    
    Ensures all data is written before process exit.
    """
    if file is None:
        file = sys.stdout

    file.write(text)
    file.write("\n")
    file.flush()

    # Force OS-level sync if possible
    try:
        if hasattr(file, "fileno"):
            os.fsync(file.fileno())
    except (AttributeError, OSError):
        pass


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    repo_root = Path(__file__).resolve().parents[2]
    use_color = not args.no_color
    output_format = OutputFormat.from_string(args.output)

    rendered: list[str] = []

    try:
        if args.persona:
            try:
                rendered.append(
                    render_persona_view(
                        persona_ref=args.persona,
                        query=args.query,
                        repo_root=repo_root,
                        with_prompt_preview=not args.summary,
                        color=use_color,
                    )
                )
            except Exception as exc:
                if args.summary:
                    # In summary mode, graceful error handling
                    rendered.append(f"Error loading persona: {exc}")
                else:
                    raise

        if args.cluster:
            try:
                rendered.append(
                    render_cluster_view(
                        cluster_ref=args.cluster,
                        query=args.query,
                        repo_root=repo_root,
                        with_prompt_preview=not args.summary,
                        color=use_color,
                    )
                )
            except Exception as exc:
                if args.summary:
                    # In summary mode, graceful error handling
                    rendered.append(f"Error loading cluster: {exc}")
                else:
                    raise

        if args.trace:
            try:
                rendered.append(
                    render_trace_timeline(
                        trace_ref=args.trace,
                        persona=args.persona,
                        subsystem=args.subsystem,
                        stage=args.stage,
                        timeline=args.timeline or not args.summary,
                        summary=args.summary or not args.timeline,
                        color=use_color,
                    )
                )
            except Exception as exc:
                if args.summary:
                    # In summary mode, graceful error handling
                    rendered.append(f"Error loading trace: {exc}")
                else:
                    raise

        if not rendered:
            build_parser().print_help()
            return 2

        output_text = "\n\n".join(rendered)

        # Use unified output formatter: emit via .output(), never .format
        # (format holds the OutputFormat selection, not a callable).
        stream = io.StringIO()
        formatter = UnifiedOutputFormatter(
            output_format=output_format,
            no_color=not use_color,
            stream=stream,
        )
        formatter.output(output_text)

        # Output with explicit flushing
        _output_with_flush(stream.getvalue().rstrip("\n"))
        return 0

    except Exception as e:
        error_text = f"Error: {e}"
        print(error_text, file=sys.stderr)
        sys.stderr.flush()
        return 1
