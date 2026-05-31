from __future__ import annotations

import argparse
import json
import sys
from typing import Sequence

from chord.bootstrap.run_chord import run_chord_file
from chord.errors import ChordIngestionError, ChordRuntimeError
from chorais.runtime.runtime_classes import to_canonical_dict


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="chord",
        description="Run Chord source through the canonical ingestion and runtime pipeline.",
        epilog=(
            "Examples:\n"
            "  chord run path/to/file.chord\n"
            "  chord run path/to/file.chord --encoding utf-8"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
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

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)

    if args.command != "run":
        parser.print_help()
        return 2

    try:
        result = run_chord_file(args.path, encoding=args.encoding)
        print(json.dumps(to_canonical_dict(result), sort_keys=True, indent=2))
        return 0
    except (ChordIngestionError, ChordRuntimeError) as exc:
        print(f"[chord.error] {exc}", file=sys.stderr)
        return 1
    except OSError as exc:
        print(f"[chord.io_error] {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
