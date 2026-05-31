from __future__ import annotations

import argparse
from typing import Sequence


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="sutarti",
        description="Sutarti Distributed Runtime CLI (placeholder).",
        epilog=(
            "This command group is reserved for the distributed runtime.\n"
            "Features will be added in Release v1.0 Path B (Lane B4/B5)."
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    subparsers = parser.add_subparsers(dest="command")

    subparsers.add_parser(
        "info",
        help="Show deterministic placeholder information.",
        description="Show deterministic placeholder information for the reserved Sutarti CLI root.",
    )
    return parser


def _placeholder_lines() -> list[str]:
    return [
        "Sutarti Distributed Runtime (placeholder)",
        "This command group is reserved for the distributed runtime.",
        "Features will be added in Release v1.0 Path B (Lane B4/B5).",
    ]


def main(argv: Sequence[str] | None = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)

    if args.command in (None, "info"):
        print("\n".join(_placeholder_lines()))
        return 0

    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
