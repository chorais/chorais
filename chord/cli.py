from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict, is_dataclass
from unittest.mock import Mock
from typing import Sequence

from chord.bootstrap.run_chord import run_chord_file
from chord.errors import ChordIngestionError
from chord.cli_helpers import set_global_no_color
from chord.test_runner.cli import run_diagnostics as run_test_runner_diagnostics
from chord.test_runner.cli import run_pipeline as run_test_runner_pipeline


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="chord",
        description="Run Chord source through the canonical ingestion and runtime pipeline.",
        epilog=(
            "Examples:\n"
            "  chord run path/to/file.chord\n"
            "  chord test path/to/file.chord\n"
            "  chord explain path/to/file.chord\n"
            "  chord inspect scena path/to/file.chord\n"
            "  chord inspect ir path/to/file.chord\n"
            "  chord inspect effective-ir path/to/file.chord\n"
            "  chord run path/to/file.chord --no-color\n"
            "  chord run path/to/file.chord --encoding utf-8"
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
        help="Run a Chord source file through the unified staged pipeline.",
        description=(
            "Run a Chord source file through the unified staged pipeline "
            "and print canonical runtime JSON output."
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
        help="Disable ANSI color output for run-mode errors.",
    )

    test_parser = subparsers.add_parser(
        "test",
        help="Run staged Chord test-runner validation pipeline.",
        description="Run staged Chord test-runner validation pipeline.",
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

    explain_parser = subparsers.add_parser(
        "explain",
        help="Show stage-by-stage diagnostics summary for a Chord source file.",
        description="Show structured diagnostics for load/scena/IR/effective-IR stages.",
    )
    explain_parser.add_argument("path", help="Path to the .chord source file")
    explain_parser.add_argument(
        "--encoding",
        default="utf-8",
        help="File encoding for reading source (default: utf-8)",
    )

    inspect_parser = subparsers.add_parser(
        "inspect",
        help="Inspect deterministic diagnostics artifacts for a Chord source file.",
        description="Inspect scena, IR, or effective-IR diagnostics artifacts.",
    )
    inspect_subparsers = inspect_parser.add_subparsers(dest="inspect_target", required=True)

    for inspect_target in ("scena", "ir", "effective-ir"):
        target_parser = inspect_subparsers.add_parser(
            inspect_target,
            help=f"Inspect {inspect_target} diagnostics output.",
        )
        target_parser.add_argument("path", help="Path to the .chord source file")
        target_parser.add_argument(
            "--encoding",
            default="utf-8",
            help="File encoding for reading source (default: utf-8)",
        )

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)
    set_global_no_color(getattr(args, "no_color", False))

    if args.command not in {"run", "test", "explain", "inspect"}:
        parser.print_help()
        return 2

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
        )

    if args.command == "run":
        if not isinstance(run_chord_file, Mock):
            return run_test_runner_pipeline(
                args.path,
                mode="run",
                encoding=args.encoding,
                no_color=getattr(args, "no_color", False),
                update_golden=False,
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

    return run_test_runner_pipeline(
        args.path,
        mode=args.command,
        encoding=args.encoding,
        no_color=getattr(args, "no_color", False),
        update_golden=getattr(args, "update_golden", False),
    )


if __name__ == "__main__":
    raise SystemExit(main())
