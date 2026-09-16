from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path
from typing import Sequence
from uuid import uuid4

from ensemble.cli.onboard import run_onboarding
from ensemble.docs.site_builder import build_site
from ensemble.examples import load_gallery_index
from ensemble.workspace.loader import WorkspaceAssetLoader, WorkspaceAssetValidationError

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
    # Fallback if not available (for standalone mode)
    def add_global_versioning_flags(parser):
        parser.add_argument('--envelope-version', type=int, choices=[1, 2], default=1)
        parser.add_argument('--namespace', type=str, default=None)
        parser.add_argument('--output-format', type=str, choices=['json', 'yaml', 'text'])
        parser.add_argument('--no-color', action='store_true')


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="chord",
        description="Manage ecosystem-level Chord/Ensemble surfaces.",
        epilog=(
            "Examples:\n"
            "  chord onboard --example example1_basic\n"
            "  chord examples\n"
            "  chord docs --output-dir ./site\n"
            "  chord bundle\n"
            "  chord publish"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    
    # Add global versioning flags before subparsers
    add_global_versioning_flags(parser)
    
    subparsers = parser.add_subparsers(dest="command", required=True)

    onboard_parser = subparsers.add_parser(
        "onboard",
        help="Print deterministic first-run onboarding walkthrough.",
    )
    onboard_parser.add_argument("--example", default=None)
    onboard_parser.add_argument("--show-commands", action="store_true")

    examples_parser = subparsers.add_parser(
        "examples",
        help="Print deterministic example gallery metadata.",
    )
    examples_parser.add_argument("--project-root", default=None)

    docs_parser = subparsers.add_parser(
        "docs",
        help="Build deterministic ecosystem docs site.",
    )
    docs_parser.add_argument("--project-root", default=None)
    docs_parser.add_argument("--output-dir", default=None)

    subparsers.add_parser(
        "bundle",
        help="Reserved ecosystem bundle command (future surface).",
    )
    subparsers.add_parser(
        "publish",
        help="Reserved ecosystem publish command (future surface).",
    )

    workspace_parser = subparsers.add_parser(
        "workspace",
        help="Inspect workspace asset ingestion for ensemble loaders.",
    )
    workspace_parser.add_argument("--workspace-root", default=".")
    workspace_parser.add_argument("--onboard", action="store_true")

    return parser


def _wrap_in_natos_envelope(
    payload: dict,
    envelope_type: str,
    args: argparse.Namespace,
) -> dict:
    """Wrap output in NatosEnvelope."""
    from uuid import uuid4
    
    envelope_version = getattr(args, 'envelope_version', 1)
    namespace = getattr(args, 'namespace', None) or f"exec/{uuid4()}"
    
    return {
        "envelope_version": envelope_version,
        "envelope_type": envelope_type,
        "execution_id": str(uuid4()),
        "namespace": namespace,
        "trace_id": str(uuid4()),
        "runtime_result": payload,
        "metadata": {
            "version": envelope_version,
            "namespace": namespace,
        }
    }


def main(argv: Sequence[str] | None = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)
    
    # Determine output format and color settings
    output_format = get_output_format_from_args_or_env(args) if 'get_output_format_from_args_or_env' in dir() else 'json'
    use_color = should_use_color(args) if 'should_use_color' in dir() else not getattr(args, 'no_color', False)

    try:
        if args.command == "onboard":
            result = run_onboarding(example=args.example, show_commands=bool(args.show_commands))
            print(result, end="")
            return 0

        if args.command == "examples":
            gallery = load_gallery_index(project_root=args.project_root)
            payload = {
                "gallery_id": gallery.gallery_id,
                "version": gallery.version,
                "domain_count": len(gallery.domains),
                "example_count": len(gallery.all_examples()),
                "example_ids": [item.example_id for item in gallery.all_examples()],
            }
            # Wrap in envelope
            envelope = _wrap_in_natos_envelope(payload, "ensemble.examples", args)
            output = json.dumps(envelope, sort_keys=True, indent=2)
            if use_color and 'colorize_json_output' in dir():
                output = colorize_json_output(output, use_color=True)
            print(output)
            return 0

        if args.command == "docs":
            result = build_site(
                project_root=args.project_root,
                output_dir=Path(args.output_dir).resolve() if args.output_dir else None,
            )
            # Wrap in envelope
            envelope = _wrap_in_natos_envelope(result, "ensemble.docs", args)
            output = json.dumps(envelope, sort_keys=True, indent=2)
            if use_color and 'colorize_json_output' in dir():
                output = colorize_json_output(output, use_color=True)
            print(output)
            return 0

        if args.command == "bundle":
            print("[chord.info] bundle command is reserved for a future tranche")
            return 0

        if args.command == "publish":
            print("[chord.info] publish command is reserved for a future tranche")
            return 0

        if args.command == "workspace":
            loader = WorkspaceAssetLoader(workspace_roots=[Path(args.workspace_root).resolve()])
            loader.load()
            payload = loader.to_summary()
            if bool(args.onboard):
                payload["onboarding_hint"] = (
                    "Use chord workspace-overlays --workspace-root <path> to verify runtime overlay materialization"
                )
            # Don't wrap workspace in envelope - it's a utility command
            print(json.dumps(payload, sort_keys=True, indent=2))
            return 0

        parser.print_help()
        return 2
    except ValueError as exc:
        print(f"[ensemble.error] {exc}", file=sys.stderr)
        return 1
    except WorkspaceAssetValidationError as exc:
        print(f"[ensemble.workspace_error] {exc}", file=sys.stderr)
        return 1
    except OSError as exc:
        print(f"[ensemble.io_error] {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
