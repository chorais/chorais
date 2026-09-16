"""CLI and pipeline orchestrator for the Chord test-runner scaffold."""

from __future__ import annotations

import argparse
import sys
from typing import Sequence

from chorais.runtime.runtime_classes import to_canonical_dict

from .diagnostics import collect_effective_ir_dump
from .diagnostics import collect_explain_summary
from .diagnostics import collect_ir_dump
from .diagnostics import collect_scena_dump
from .diagnostics import DiagnosticsReporter

from . import effective_ir_adapter
from . import golden_file
from . import ir_adapter
from . import loader
from . import replay_validator
from . import runtime_adapter
from . import scena_adapter
from .errors import StageExecutionError
from .reporter import Reporter


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="chord-test-runner",
        description=(
            "Chord test-runner scaffold "
            "(load -> scena -> IR -> effective IR -> runtime -> replay -> golden)."
        ),
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    for command in ("test", "run"):
        cmd = subparsers.add_parser(command, help=f"Run scaffold pipeline in '{command}' mode")
        cmd.add_argument("path", help="Path to the .chord source file")
        cmd.add_argument("--encoding", default="utf-8", help="File encoding (default: utf-8)")
        cmd.add_argument("--no-color", action="store_true", help="Disable ANSI color output")
        cmd.add_argument(
            "--update-golden",
            action="store_true",
            help="Update golden output file instead of validating it",
        )

    return parser


def run_pipeline(
    path: str,
    *,
    mode: str,
    encoding: str = "utf-8",
    no_color: bool = False,
    update_golden: bool = False,
    generate_golden: bool = False,
    suppress_golden_warning: bool = False,
) -> int:
    """Run the staged test-runner pipeline.

    Args:
        path: Path to the .chord source file.
        mode: Execution mode ("test" or "run").
        encoding: File encoding (default: utf-8).
        no_color: Disable ANSI color output.
        update_golden: Update golden output file instead of validating.
        generate_golden: Auto-create golden files when missing.
        suppress_golden_warning: Suppress warnings when golden files are missing.

    TODO: Add machine-readable stage telemetry output mode.
    """
    reporter = Reporter(no_color=no_color)
    is_test_mode = mode == "test"
    is_run_mode = mode == "run"
    is_diagnostics_mode = mode == "diagnostics"

    if not is_test_mode and not is_run_mode and not is_diagnostics_mode:
        reporter.error(f"unsupported mode: {mode}")
        return 1

    if is_diagnostics_mode:
        reporter.error("diagnostics mode requires the dedicated diagnostics entrypoint")
        return 1

    try:
        if is_test_mode:
            reporter.stage("load")
        loaded = loader.load_chord_file(path, encoding=encoding)
        if is_test_mode:
            reporter.info(f"loaded source: {loaded.filename}")
            reporter.info(f"stdlib records discovered: {len(loaded.stdlib_records)}")

        if is_test_mode:
            reporter.stage("scena_adapter")
        canonical_scena = scena_adapter.build_scena(loaded.source, filename=loaded.filename)
        if is_test_mode:
            reporter.success("canonical scena built")

        if is_test_mode:
            reporter.stage("ir_adapter")
        ir_artifacts = ir_adapter.build_ir(loaded.source, filename=loaded.filename)
        if is_test_mode:
            reporter.success(f"file IR built (scenas={len(ir_artifacts.file_ir.scenas)})")

        if is_test_mode:
            reporter.stage("effective_ir_adapter")
        effective_ir_adapter.build_effective_ir(ir_artifacts.file_ir)
        if is_test_mode:
            reporter.success("effective IR built")

        if is_test_mode:
            reporter.stage("runtime_adapter")
        runtime_result = runtime_adapter.execute_runtime(
            loaded.source,
            canonical_scena=canonical_scena,
            filename=loaded.filename,
            mode=mode,
        )

        canonical_runtime = to_canonical_dict(runtime_result)

        if is_test_mode:
            reporter.success("runtime execution completed")

            reporter.stage("replay")
            replay = replay_validator.validate_replay(runtime_result)
            if replay.is_valid:
                reporter.success(f"replay hash: {replay.digest}")
            else:
                raise StageExecutionError("replay", replay.message)

            reporter.stage("golden")
            golden = golden_file.compare_golden(
                source_path=loaded.path,
                actual_payload=canonical_runtime,
                update=update_golden,
                generate=generate_golden,
                suppress_warning=suppress_golden_warning,
            )
            if golden.matched:
                if golden.exists:
                    reporter.success(f"{golden.message}: {golden.path}")
                else:
                    if not suppress_golden_warning:
                        reporter.warn(f"{golden.message}: {golden.path}")
                    else:
                        reporter.info(f"{golden.message}: {golden.path}")
            else:
                raise StageExecutionError("golden", f"{golden.message}: {golden.path}")

            reporter.success("pipeline completed")
        else:
            reporter.report_run_result(canonical_runtime)

        return 0
    except Exception as exc:
        reporter.error(str(exc))
        return 1


def run_diagnostics(
    path: str,
    *,
    command: str,
    target: str | None = None,
    encoding: str = "utf-8",
    no_color: bool = False,
) -> int:
    """Run diagnostics command entrypoint through adapter wrappers.

    TODO: Add explicit diagnostics schema-version selection when versioned payloads are introduced.
    """
    reporter = DiagnosticsReporter(no_color=no_color)
    try:
        if command == "explain":
            payload = collect_explain_summary(path, encoding=encoding)
            reporter.report_explain(payload)
            return 0

        if command != "inspect":
            reporter.error(f"unsupported diagnostics command: {command}")
            return 1

        if target == "scena":
            payload = collect_scena_dump(path, encoding=encoding)
            reporter.report_inspect("scena", payload)
            return 0

        if target == "ir":
            payload = collect_ir_dump(path, encoding=encoding)
            reporter.report_inspect("ir", payload)
            return 0

        if target == "effective-ir":
            payload = collect_effective_ir_dump(path, encoding=encoding)
            reporter.report_inspect("effective-ir", payload)
            return 0

        reporter.error(f"unsupported inspect target: {target}")
        return 1
    except Exception as exc:
        reporter.error(str(exc))
        return 1


def main(argv: Sequence[str] | None = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)
    return run_pipeline(
        args.path,
        mode=args.command,
        encoding=args.encoding,
        no_color=args.no_color,
        update_golden=args.update_golden,
    )


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
