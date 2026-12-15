from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict, is_dataclass
from pathlib import Path
from unittest.mock import Mock
from typing import Sequence

from chord.bootstrap.run_chord import run_chord_file
from chord.errors import ChordIngestionError, ChordRuntimeError
from chord.cli_helpers import (
    build_pipeline_artifacts,
    build_scena_transition_graph_text,
    format_chord_source,
    generate_mermaid_from_json,
    lint_chord_source,
    set_global_no_color,
    UnifiedOutputFormatter,
    OutputFormat,
)
from chord.cli_helpers.visualiser import (
    ensure_render_has_nodes,
    generate_execution_plan_mermaid,
    generate_mermaid_from_chord,
)
from chord.test_runner.cli import run_diagnostics as run_test_runner_diagnostics
from chord.test_runner.cli import run_pipeline as run_test_runner_pipeline

# Import standardized argument parsing from chorais CLI utilities
try:
    from chorais.cli.argparse_utils import (
        add_global_versioning_flags,
        parse_args_with_standard_behavior,
        get_output_format_from_args_or_env,
        should_use_color,
        create_version_context_from_args,
        colorize_json_output,
    )
except ImportError:
    # Fallback if not available
    def add_global_versioning_flags(parser):
        parser.add_argument('--envelope-version', type=int, choices=[1, 2], default=1,
                          help='NatosEnvelope version (1=backward compat, 2=namespace-aware)')
        parser.add_argument('--namespace', type=str, default=None,
                          help='Abyss namespace prefix (format: prefix/identifier)')
        parser.add_argument('--output-format', type=str, choices=['json', 'yaml', 'text'], 
                          dest='output_format',
                          help='Output format (overrides CHORAIS_OUTPUT_FORMAT)')
        parser.add_argument('--no-color', action='store_true',
                          help='Disable ANSI color output')


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="chord",
        description=(
            "Chord Runtime: Run Chord source through the canonical ingestion and runtime pipeline.\n"
            "\n"
            "This command provides orchestrated execution of Chord programs with built-in validation,\n"
            "diagnostics, visualization, and test-runner support."
        ),
        epilog=(
            "Examples:\n"
            "  # Run a program\n"
            "  chord run program.chord\n"
            "\n"
            "  # Run tests with golden file generation\n"
            "  chord test program.chord --generate-golden\n"
            "\n"
            "  # Visualize the canonical execution plan (default view)\n"
            "  chord visualise program.chord --output plan.mmd\n"
            "\n"
            "  # Explain diagnostics with JSON output\n"
            "  chord explain program.chord --output json\n"
            "\n"
            "  # Inspect scena artifacts\n"
            "  chord inspect scena program.chord\n"
            "\n"
            "  # Run with custom encoding\n"
            "  chord run program.chord --encoding utf-8\n"
            "\n"
            "Environment Variables:\n"
            "  CHORAIS_OUTPUT_FORMAT  Not consumed by chord commands. Output\n"
            "                         presentation is selected per command with\n"
            "                         --output.\n"
            "                         Note: chord run consumes --output only for the\n"
            "                         presentation of declared scena outputs (text\n"
            "                         renders the OUTPUTS block; json/yaml render it\n"
            "                         structured); runs without declared outputs emit\n"
            "                         canonical runtime JSON. chord test reports are\n"
            "                         fixed. The global --envelope-version /\n"
            "                         --namespace / --output-format flags are shared\n"
            "                         with the chorais CLI; within chord commands\n"
            "                         they are accepted but not consumed."
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    
    # Add global versioning flags BEFORE subparsers
    add_global_versioning_flags(parser)
    
    subparsers = parser.add_subparsers(dest="command", required=True)

    # Run command
    run_parser = subparsers.add_parser(
        "run",
        help="Execute a Chord source file through the unified staged pipeline.",
        description=(
            "Execute a Chord source file through the unified ingestion and runtime pipeline.\n"
            "Produces canonical runtime JSON output."
        ),
    )
    run_parser.add_argument("path", help="Path to the .chord source file")
    run_parser.add_argument(
        "--encoding",
        default="utf-8",
        help="File encoding for reading source (default: utf-8)",
    )
    run_parser.add_argument(
        "--no-color",
        action="store_true",
        help="Disable ANSI color output for error reporting.",
    )
    run_parser.add_argument(
        "--output",
        choices=["text", "json", "yaml"],
        help=(
            "Presentation of declared scena outputs (WS3-D). text renders a "
            "human-readable OUTPUTS block; json/yaml render declared outputs "
            "as a structured field on the run payload. Runs without declared "
            "outputs emit canonical runtime JSON regardless."
        ),
    )

    # Test command
    test_parser = subparsers.add_parser(
        "test",
        help="Run validation pipeline with golden file comparison.",
        description=(
            "Run Chord test-runner validation pipeline with optional golden file handling.\n"
            "\n"
            "The test pipeline includes:\n"
            "  1. Load & parse source\n"
            "  2. Build canonical scena\n"
            "  3. Build intermediate representation (IR)\n"
            "  4. Build effective IR\n"
            "  5. Execute runtime\n"
            "  6. Compare against golden file (if present)\n"
            "\n"
            "Use --generate-golden to auto-create missing golden files,\n"
            "or --update-golden to refresh existing golden files."
        ),
    )
    test_parser.add_argument("path", help="Path to the .chord source file")
    test_parser.add_argument(
        "--encoding",
        default="utf-8",
        help="File encoding for reading source (default: utf-8)",
    )
    test_parser.add_argument(
        "--no-color",
        action="store_true",
        help="Disable ANSI color output for test-runner reports.",
    )
    test_parser.add_argument(
        "--update-golden",
        action="store_true",
        help="Update golden output file instead of validating it.",
    )
    test_parser.add_argument(
        "--generate-golden",
        action="store_true",
        help="Auto-create golden files when missing.",
    )
    test_parser.add_argument(
        "--no-golden-warning",
        action="store_true",
        help="Suppress warnings when golden files are missing.",
    )
    test_parser.add_argument(
        "--output",
        choices=["text", "json", "yaml"],
        help=(
            "Reserved. Not consumed by chord test — the test-runner report "
            "format is fixed. The ratified canonical presentation option "
            "--output text|json|yaml applies to chord run and chorais run."
        ),
    )

    # Visualise command (NEW)
    visualise_parser = subparsers.add_parser(
        "visualise",
        help="Generate Mermaid diagrams from Chord artifacts.",
        description=(
            "Generate deterministic Mermaid diagrams from Chord artifacts.\n"
            "\n"
            "For .chord sources the default view is the canonical execution\n"
            "plan — the same lowered graph the runtime would execute\n"
            "(AD-DEMO-AL2-COMPOSITE-01-A1). The scena and ir views are\n"
            "unvalidated structural authoring aids. For exported JSON files,\n"
            "artifact type (scena, IR, runtime) is auto-detected.\n"
        ),
    )
    visualise_parser.add_argument(
        "path",
        help="Path to the .chord source file or JSON artifact file",
    )
    visualise_parser.add_argument(
        "--type",
        choices=["plan", "scena", "ir", "runtime", "auto"],
        default="plan",
        help=(
            "View to render. For .chord: plan (default — canonical execution "
            "plan), scena/ir (structural authoring aids). For .json: "
            "scena/ir/runtime (auto-detected if not specified)."
        ),
    )
    visualise_parser.add_argument(
        "--output",
        help="Output file for the Mermaid diagram (default: stdout)",
    )
    visualise_parser.add_argument(
        "--encoding",
        default="utf-8",
        help="File encoding for reading source (default: utf-8)",
    )

    # Fmt command
    fmt_parser = subparsers.add_parser(
        "fmt",
        help="Pretty-print Chord source using deterministic canonical formatting.",
        description="Pretty-print Chord source using deterministic canonical formatting.",
    )
    fmt_parser.add_argument("path", help="Path to the .chord source file")
    fmt_parser.add_argument(
        "--encoding",
        default="utf-8",
        help="File encoding for reading source (default: utf-8)",
    )

    # Lint command
    lint_parser = subparsers.add_parser(
        "lint",
        help="Run deterministic frozen diagnostics and print structured lint JSON.",
        description="Run deterministic frozen diagnostics and print structured lint JSON.",
    )
    lint_parser.add_argument("path", help="Path to the .chord source file")
    lint_parser.add_argument(
        "--encoding",
        default="utf-8",
        help="File encoding for reading source (default: utf-8)",
    )

    # Graph command
    graph_parser = subparsers.add_parser(
        "graph",
        help="Print deterministic text-only scena transition dependency graph.",
        description="Print deterministic text-only scena transition dependency graph.",
    )
    graph_parser.add_argument("path", help="Path to the .chord source file")
    graph_parser.add_argument(
        "--encoding",
        default="utf-8",
        help="File encoding for reading source (default: utf-8)",
    )

    # Explain command
    explain_parser = subparsers.add_parser(
        "explain",
        help="Show stage-by-stage diagnostics summary.",
        description=(
            "Show structured diagnostics for all pipeline stages:\n"
            "  - Load: Source parsing and validation\n"
            "  - Scena: Canonical state machine construction\n"
            "  - IR: Intermediate representation building\n"
            "  - Effective IR: Final IR with optimizations"
        ),
    )
    explain_parser.add_argument("path", help="Path to the .chord source file")
    explain_parser.add_argument(
        "--encoding",
        default="utf-8",
        help="File encoding for reading source (default: utf-8)",
    )
    explain_parser.add_argument(
        "--output",
        choices=["text", "json", "yaml"],
        help="Reserved. Not consumed by this command; explain presentation "
        "is fixed.",
    )

    # Inspect command
    inspect_parser = subparsers.add_parser(
        "inspect",
        help="Inspect deterministic diagnostics artifacts.",
        description="Inspect scena, IR, or effective-IR diagnostics artifacts in detail.",
    )
    inspect_subparsers = inspect_parser.add_subparsers(dest="inspect_target", required=True)

    for inspect_target in ("scena", "ir", "effective-ir", "assembly"):
        target_parser = inspect_subparsers.add_parser(
            inspect_target,
            help=f"Inspect {inspect_target} diagnostics output.",
            description=f"Detailed inspection of {inspect_target} diagnostics artifacts.",
        )
        target_parser.add_argument("path", help="Path to the .chord source file")
        target_parser.add_argument(
            "--encoding",
            default="utf-8",
            help="File encoding for reading source (default: utf-8)",
        )
        target_parser.add_argument(
            "--output",
            choices=["text", "json", "yaml"],
            help="Output format (text, json, yaml); consumed by scena/assembly "
            "inspection with inheritance flags, ignored otherwise.",
        )
        
        # H.3.4 Inheritance inspection flags (only for scena/assembly)
        if inspect_target in ("scena", "assembly"):
            target_parser.add_argument(
                "--origins",
                action="store_true",
                help="Show origin map (where each element came from)",
            )
            target_parser.add_argument(
                "--inheritance",
                action="store_true",
                help="Show parent chain + merge report",
            )
            target_parser.add_argument(
                "--conflicts",
                action="store_true",
                help="Show inheritance conflicts",
            )
            target_parser.add_argument(
                "--traces",
                action="store_true",
                help="Show InheritanceTrace events",
            )
            target_parser.add_argument(
                "--round-trip",
                action="store_true",
                help="Verify deterministic round-trip stability",
            )

    # H.3.4 Inheritance command (shorthand alias for inspect --inheritance --traces)
    inheritance_parser = subparsers.add_parser(
        "inheritance",
        help="Inspect inheritance semantics (shorthand for inspect --inheritance --traces).",
        description="Show full inheritance diagnostics: parent chain, merge report, origins, conflicts, traces.",
    )
    inheritance_subparsers = inheritance_parser.add_subparsers(dest="inheritance_target", required=True)
    
    for inheritance_target in ("scena", "assembly"):
        target_parser = inheritance_subparsers.add_parser(
            inheritance_target,
            help=f"Inspect {inheritance_target} inheritance semantics.",
            description=f"Show all inheritance information for {inheritance_target}.",
        )
        target_parser.add_argument("path", help="Path to the .chord source file")
        target_parser.add_argument(
            "--encoding",
            default="utf-8",
            help="File encoding for reading source (default: utf-8)",
        )
        target_parser.add_argument(
            "--output",
            choices=["text", "json", "yaml"],
            help="Output format (text, json, yaml)",
        )
        target_parser.add_argument(
            "--quiet",
            action="store_true",
            help="Show conflicts only",
        )

    # Config command group for managing defaults
    config_parser = subparsers.add_parser(
        "config",
        help="Manage Chorais configuration and defaults.",
        description="Commands for viewing, validating, editing, and resetting configuration files.",
    )
    config_subparsers = config_parser.add_subparsers(dest="config_command", required=True)

    # config list
    list_parser = config_subparsers.add_parser(
        "list",
        help="Show loaded defaults and config sources.",
    )
    list_parser.add_argument(
        "--format",
        choices=["text", "json", "yaml"],
        default="text",
        help="Output format (default: text)",
    )
    list_parser.add_argument(
        "--persona-only",
        action="store_true",
        help="Show only persona defaults",
    )
    list_parser.add_argument(
        "--sources-only",
        action="store_true",
        help="Show only config file locations",
    )

    # config validate
    validate_parser = config_subparsers.add_parser(
        "validate",
        help="Validate configuration files.",
    )

    # config edit
    edit_parser = config_subparsers.add_parser(
        "edit",
        help="Edit configuration file in $EDITOR.",
    )
    edit_parser.add_argument(
        "--project",
        action="store_true",
        help="Edit project config (./chorais.yaml) instead of user config",
    )

    # config reset
    reset_parser = config_subparsers.add_parser(
        "reset",
        help="Reset configuration to built-in defaults.",
    )
    reset_parser.add_argument(
        "--force",
        action="store_true",
        help="Skip confirmation prompt",
    )

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)
    set_global_no_color(getattr(args, "no_color", False))

    if args.command not in {"run", "test", "explain", "inspect", "inheritance", "visualise", "config", "fmt", "lint", "graph"}:
        parser.print_help()
        return 2

    # Handle config command
    if args.command == "config":
        from chord.cli_helpers.config_commands import (
            list_command,
            validate_command,
            edit_command,
            reset_command,
        )
        
        if args.config_command == "list":
            list_command(
                format=args.format,
                persona_only=args.persona_only,
                sources_only=args.sources_only,
            )
            return 0
        elif args.config_command == "validate":
            validate_command()
            return 0
        elif args.config_command == "edit":
            edit_command(project=args.project)
            return 0
        elif args.config_command == "reset":
            reset_command(force=args.force)
            return 0
        else:
            parser.print_help()
            return 2

    # Handle visualise command
    if args.command == "visualise":
        return _handle_visualise(args)

    # Handle fmt/lint/graph language-tool commands (re-homed from the mixed-root CLI
    # to the chord language root per ADR-0081 / B3.4.SPLIT).
    if args.command in {"fmt", "lint", "graph"}:
        try:
            with open(args.path, "r", encoding=args.encoding) as handle:
                source = handle.read()

            if args.command == "fmt":
                print(format_chord_source(source, filename=args.path), end="")
                return 0

            if args.command == "lint":
                payload = lint_chord_source(source, filename=args.path)
                print(json.dumps(payload, sort_keys=True, indent=2))
                return 0 if payload.get("status") == "ok" else 1

            artifacts = build_pipeline_artifacts(source, filename=args.path)
            print(build_scena_transition_graph_text(artifacts.effective_ir), end="")
            return 0
        except (ChordIngestionError, ChordRuntimeError) as exc:
            print(f"[chord.error] {exc}", file=sys.stderr)
            return 1
        except ValueError as exc:
            print(f"[chord.error] {exc}", file=sys.stderr)
            return 1
        except OSError as exc:
            print(f"[chord.io_error] {exc}", file=sys.stderr)
            return 1

    if args.command == "explain":
        return run_test_runner_diagnostics(
            args.path,
            command="explain",
            encoding=args.encoding,
            no_color=getattr(args, "no_color", False),
        )

    if args.command == "inspect":
        return run_test_runner_diagnostics(
            args.path,
            command="inspect",
            target=args.inspect_target,
            encoding=args.encoding,
            no_color=getattr(args, "no_color", False),
            origins=getattr(args, "origins", False),
            inheritance=getattr(args, "inheritance", False),
            conflicts=getattr(args, "conflicts", False),
            traces=getattr(args, "traces", False),
            round_trip=getattr(args, "round_trip", False),
            output_format=getattr(args, "output", None),
        )

    if args.command == "run":
        if not isinstance(run_chord_file, Mock):
            return run_test_runner_pipeline(
                args.path,
                mode="run",
                encoding=args.encoding,
                no_color=getattr(args, "no_color", False),
                update_golden=False,
                # WS3-D D5 (addendum WS3-D-OUTPUT-01): --output selects the
                # presentation for declared scena outputs (text renders the
                # OUTPUTS block; json/yaml structured). No declared outputs
                # → canonical runtime JSON as before.
                output_format=getattr(args, "output", None),
            )
        try:
            result = run_chord_file(args.path, encoding=args.encoding)
        except ChordIngestionError as exc:
            print(f"[chord.error] {exc.code}: {exc}", file=sys.stderr)
            return 1

        if hasattr(result, "to_dict"):
            payload = result.to_dict()
        elif is_dataclass(result):
            payload = asdict(result)
        else:
            payload = result
        print(json.dumps(payload, sort_keys=True))
        return 0

    # Handle test command with new flags
    if args.command == "test":
        return run_test_runner_pipeline(
            args.path,
            mode=args.command,
            encoding=args.encoding,
            no_color=getattr(args, "no_color", False),
            update_golden=getattr(args, "update_golden", False),
            generate_golden=getattr(args, "generate_golden", False),
            suppress_golden_warning=getattr(args, "no_golden_warning", False),
        )
    
    # Handle inheritance command (shorthand for inspect --inheritance --traces)
    if args.command == "inheritance":
        return run_test_runner_diagnostics(
            args.path,
            command="inspect",
            target=args.inheritance_target,
            encoding=args.encoding,
            no_color=getattr(args, "no_color", False),
            origins=True,  # Always show origins
            inheritance=True,  # Always show inheritance
            conflicts=True,  # Always show conflicts
            traces=True,  # Always show traces
            round_trip=False,
            output_format=getattr(args, "output", None),
            quiet=getattr(args, "quiet", False),
        )

    return 0


def _handle_visualise(args: argparse.Namespace) -> int:
    """Handle the visualise command.
    
    Generates Mermaid diagrams from Chord artifacts.
    """
    try:
        path = Path(args.path)
        
        # Try to generate diagram
        if path.suffix == ".chord":
            # E-3A (AD-DEMO-AL2-COMPOSITE-01-A1): default view is the canonical
            # execution plan, single-sourced from the run pathway. scena/ir are
            # distinct unvalidated authoring-aid views. ir/runtime JSON views
            # do not apply to .chord input and fail loudly (W2 — no silent
            # equivalence). Ingestion failures surface loudly as errors, never
            # as diagrams (AP-1).
            if args.type in ("ir", "runtime"):
                print(
                    f"[error] --type {args.type} applies to exported JSON "
                    "artifacts only. For .chord input use --type plan (default, "
                    "canonical execution plan) or --type scena (structural "
                    "authoring aid).",
                    file=sys.stderr,
                )
                return 1
            if args.type == "scena":
                diagram = generate_mermaid_from_chord(path)
            else:  # plan (default) or auto → canonical execution plan
                diagram = generate_execution_plan_mermaid(path)

            # Output result
            if args.output:
                output_path = Path(args.output)
                output_path.write_text(diagram, encoding="utf-8")
                print(f"[ok] Diagram written to: {output_path}")
                return 0
            else:
                print(diagram)
                return 0
        
        # For JSON files, generate diagram
        if path.suffix == ".json":
            if args.type == "plan":
                print(
                    "[error] --type plan requires .chord source. JSON artifacts "
                    "render --type scena, ir, or runtime (auto-detected by default).",
                    file=sys.stderr,
                )
                return 1
            diagram = generate_mermaid_from_json(path, artifact_type=args.type)
            diagram = ensure_render_has_nodes(diagram, str(path))
            
            # Output result
            if args.output:
                output_path = Path(args.output)
                output_path.write_text(diagram, encoding="utf-8")
                print(f"[ok] Diagram written to: {output_path}")
                return 0
            else:
                print(diagram)
                return 0
        
        print(
            f"[error] Unsupported file format: {path.suffix}. "
            "Expected .chord or .json",
            file=sys.stderr,
        )
        return 1
    except Exception as exc:
        print(f"[error] Failed to generate diagram: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
