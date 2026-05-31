from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Sequence

from ensemble.cli.onboard import run_onboarding
from ensemble.docs.site_builder import build_site
from ensemble.examples import load_gallery_index
from ensemble.workspace.loader import WorkspaceAssetLoader, WorkspaceAssetValidationError


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ensemble",
        description="Manage ecosystem-level Ensemble surfaces.",
        epilog=(
            "Examples:\n"
            "  ensemble onboard --example example1_basic\n"
            "  ensemble examples\n"
            "  ensemble docs --output-dir ./site\n"
            "  ensemble bundle\n"
            "  ensemble publish"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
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


def main(argv: Sequence[str] | None = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)

    try:
        if args.command == "onboard":
            print(run_onboarding(example=args.example, show_commands=bool(args.show_commands)), end="")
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
            print(json.dumps(payload, sort_keys=True, indent=2))
            return 0

        if args.command == "docs":
            result = build_site(
                project_root=args.project_root,
                output_dir=Path(args.output_dir).resolve() if args.output_dir else None,
            )
            print(json.dumps(result, sort_keys=True, indent=2))
            return 0

        if args.command == "bundle":
            print("[ensemble.info] bundle command is reserved for a future tranche")
            return 0

        if args.command == "publish":
            print("[ensemble.info] publish command is reserved for a future tranche")
            return 0

        if args.command == "workspace":
            loader = WorkspaceAssetLoader(workspace_roots=[Path(args.workspace_root).resolve()])
            loader.load()
            payload = loader.to_summary()
            if bool(args.onboard):
                payload["onboarding_hint"] = (
                    "Use chord workspace-overlays --workspace-root <path> to verify runtime overlay materialization"
                )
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
