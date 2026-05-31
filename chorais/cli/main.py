from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Sequence

from chord.bootstrap.run_chord import run_chord_file
from chord.cli_helpers import (
    CliOutputFormatter,
    build_pipeline_artifacts,
    build_scena_transition_graph_text,
    format_chord_source,
    inspect_scena_metadata,
    lint_chord_source,
    set_global_no_color,
)
from chord.errors import ChordIngestionError, ChordRuntimeError
from chorais.cli.exec_scena import (
    ChordValidationTransportError,
    ScenaIntegrationError,
    build_integration_hub,
    execute_scena_transport,
    parse_scena_input,
    render_payload,
    validate_chord_transport,
)
from chorais.execution.discovery import RuntimeRegistryHubBuilder
from chorais.runtime.runtime_classes import to_canonical_dict
from ensemble.workspace.loader import WorkspaceAssetLoader, WorkspaceAssetValidationError


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="chord",
        description="Run Chord source through the canonical ingestion and runtime pipeline.",
        epilog=(
            "Examples:\n"
            "  chord run path/to/file.chord\n"
            "  chord fmt path/to/file.chord\n"
            "  chord lint path/to/file.chord\n"
            "  chord explain path/to/file.chord\n"
            "  chord inspect path/to/file.chord\n"
            "  chord graph path/to/file.chord"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "--no-color",
        action="store_true",
        help="Disable ANSI color output globally for this command invocation.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    run_parser = subparsers.add_parser(
        "run",
        help="Run a Chord source file and print canonical JSON output.",
        description="Run a Chord source file and print the canonical runtime result as JSON.",
    )
    run_parser.add_argument("path", help="Path to the .chord source file")
    run_parser.add_argument(
        "--encoding",
        default="utf-8",
        help="File encoding for reading source (default: utf-8)",
    )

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

    explain_parser = subparsers.add_parser(
        "explain",
        help="Explain the read-only lowering pipeline as structured JSON.",
        description="Explain AST -> IR -> effective IR -> scena AST -> canonical scena.",
    )
    explain_parser.add_argument("path", help="Path to the .chord source file")
    explain_parser.add_argument(
        "--encoding",
        default="utf-8",
        help="File encoding for reading source (default: utf-8)",
    )

    inspect_parser = subparsers.add_parser(
        "inspect",
        help="Inspect governance/profile/posture/scena metadata as structured JSON.",
        description="Inspect governance envelopes, profiles/postures, and scena metadata.",
    )
    inspect_parser.add_argument("path", help="Path to the .chord source file")
    inspect_parser.add_argument(
        "--encoding",
        default="utf-8",
        help="File encoding for reading source (default: utf-8)",
    )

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

    workspace_list = subparsers.add_parser(
        "workspace-list",
        help="List discovered workspace assets.",
    )
    workspace_list.add_argument("--workspace-root", default=".")

    workspace_validate = subparsers.add_parser(
        "workspace-validate",
        help="Validate workspace asset manifests.",
    )
    workspace_validate.add_argument("--workspace-root", default=".")

    workspace_overlays = subparsers.add_parser(
        "workspace-overlays",
        help="Show workspace overlays materialized into the runtime hub.",
    )
    workspace_overlays.add_argument("--workspace-root", default=".")

    exec_scena_parser = subparsers.add_parser(
        "exec-scena",
        help="Execute scena from run_id or JSON spec and print integration payload.",
    )
    exec_scena_parser.add_argument("scena", help="Run id or path to scena spec JSON file")
    exec_scena_parser.add_argument("--json", action="store_true", dest="as_json")
    exec_scena_parser.add_argument("--pretty", action="store_true")

    validate_chord_parser = subparsers.add_parser(
        "validate-chord",
        help="Transport chord validation payload for file/uri sources.",
    )
    validate_chord_parser.add_argument("source", help="Chord file path or file:// URI")
    validate_chord_parser.add_argument("--json", action="store_true", dest="as_json")
    validate_chord_parser.add_argument("--pretty", action="store_true")

    return parser


def _read_source(path: str, encoding: str) -> str:
    with open(path, "r", encoding=encoding) as handle:
        return handle.read()


def main(argv: Sequence[str] | None = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)
    set_global_no_color(bool(getattr(args, "no_color", False)))
    err = CliOutputFormatter(no_color=bool(getattr(args, "no_color", False)), stream=sys.stderr)

    try:
        if args.command == "run":
            result = run_chord_file(args.path, encoding=args.encoding)
            print(json.dumps(to_canonical_dict(result), sort_keys=True, indent=2))
            return 0

        if args.command == "workspace-list":
            loader = WorkspaceAssetLoader(workspace_roots=[Path(args.workspace_root).resolve()])
            loader.load()
            print(json.dumps(loader.to_summary(), sort_keys=True, indent=2))
            return 0

        if args.command == "workspace-validate":
            loader = WorkspaceAssetLoader(workspace_roots=[Path(args.workspace_root).resolve()])
            loader.load()
            summary = loader.to_summary()
            summary["status"] = "ok"
            print(json.dumps(summary, sort_keys=True, indent=2))
            return 0

        if args.command == "workspace-overlays":
            hub = (
                RuntimeRegistryHubBuilder()
                .with_workspace_overlays(workspace_roots=[str(Path(args.workspace_root).resolve())])
                .build()
            )
            workspace_registry = hub.get_registry("workspace")
            snapshot = (
                workspace_registry.snapshot()
                if callable(getattr(workspace_registry, "snapshot", None))
                else {}
            )
            payload = {
                "categories": hub.categories(),
                "workspace_snapshot": snapshot,
            }
            print(json.dumps(payload, sort_keys=True, indent=2))
            return 0

        if args.command == "exec-scena":
            hub = build_integration_hub()
            scena_input, _ = parse_scena_input(str(args.scena))
            payload = execute_scena_transport(scena_input, hub=hub, initial_context={})
            print(render_payload(payload, pretty=bool(args.pretty), as_json=bool(args.as_json)))
            return 0

        if args.command == "validate-chord":
            source = str(args.source)
            if source.startswith("file://"):
                payload = validate_chord_transport(surface="file", uri=source)
            else:
                payload = validate_chord_transport(surface="file", file_path=source)
            print(render_payload(payload, pretty=bool(args.pretty), as_json=bool(args.as_json)))
            return 0

        source = _read_source(args.path, args.encoding)

        if args.command == "fmt":
            print(format_chord_source(source, filename=args.path), end="")
            return 0

        if args.command == "lint":
            payload = lint_chord_source(source, filename=args.path)
            print(json.dumps(payload, sort_keys=True, indent=2))
            return 0 if payload.get("status") == "ok" else 1

        if args.command == "explain":
            artifacts = build_pipeline_artifacts(source, filename=args.path)
            payload = {
                "ast": to_canonical_dict(artifacts.ast),
                "ir": to_canonical_dict(artifacts.file_ir),
                "effective_ir": to_canonical_dict(artifacts.effective_ir),
                "scena": to_canonical_dict(artifacts.scena_ast),
                "canonical_scena": to_canonical_dict(artifacts.canonical_scena),
            }
            print(json.dumps(payload, sort_keys=True, indent=2))
            return 0

        if args.command == "inspect":
            artifacts = build_pipeline_artifacts(source, filename=args.path)
            payload = inspect_scena_metadata(artifacts.file_ir, artifacts.effective_ir)
            print(json.dumps(payload, sort_keys=True, indent=2))
            return 0

        if args.command == "graph":
            artifacts = build_pipeline_artifacts(source, filename=args.path)
            print(build_scena_transition_graph_text(artifacts.effective_ir), end="")
            return 0

        parser.print_help()
        return 2
    except (ChordIngestionError, ChordRuntimeError) as exc:
        err.error(f"[chord.error] {exc}")
        return 1
    except ValueError as exc:
        err.error(f"[chord.error] {exc}")
        return 1
    except WorkspaceAssetValidationError as exc:
        err.error(f"[chord.workspace_error] {exc}")
        return 1
    except (ScenaIntegrationError, ChordValidationTransportError) as exc:
        err.error(f"[chord.integration_error] {exc}")
        return 1
    except OSError as exc:
        err.error(f"[chord.io_error] {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
