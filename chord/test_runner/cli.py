"""CLI and pipeline orchestrator for the Chord test-runner scaffold."""

from __future__ import annotations

import hashlib
import json

import argparse
import sys
from typing import Mapping, Sequence

from chorais.runtime.runtime_classes import to_canonical_dict

from .diagnostics import collect_effective_ir_dump
from .diagnostics import collect_explain_summary
from .diagnostics import collect_ir_dump
from .diagnostics import collect_scena_dump
from .diagnostics import DiagnosticsReporter

from . import effective_ir_adapter
from . import evidence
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
    output_format: str | None = None,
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
        output_format: Run-mode presentation format (text/json/yaml). Only
            consumed for declared scena outputs (WS3-D addendum
            WS3-D-OUTPUT-01); undeclared-output runs render as before.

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
            # Replay assertion wiring (ALPHA-DEMO:2 Priority 4): when a golden
            # file already exists (and this run is not generating/updating
            # it), the recorded payload's canonical digest is the expected
            # digest — the replay stage then performs a real assertion
            # instead of only computing a hash. First-run and
            # --generate-golden runs pass no expected digest and the validator
            # reports honestly that no assertion was performed.
            expected_digest: str | None = None
            if not (update_golden or generate_golden):
                golden_path = golden_file.golden_path_for_source(loaded.path)
                if golden_path.exists():
                    try:
                        recorded = json.loads(golden_path.read_text(encoding="utf-8"))
                        expected_digest = hashlib.sha256(
                            json.dumps(recorded, sort_keys=True, separators=(",", ":")).encode("utf-8")
                        ).hexdigest()
                    except (OSError, ValueError):
                        expected_digest = None
            replay = replay_validator.validate_replay(runtime_result, expected_digest=expected_digest)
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
            # WS3-D D5 (addendum WS3-D-OUTPUT-01): declared scena outputs are
            # carried from the post-lowering canonical scena metadata into the
            # run-mode presentation. Values originate only from the canonical
            # resolved runtime result; exit logic below keeps consuming the
            # unmodified canonical payload.
            scena_outputs = None
            # Tolerant read: the pipeline may present a scena-shaped object
            # without canonical metadata carriage (e.g. stubbed adapters);
            # absence of declared outputs then preserves the pre-D5 path.
            canonical_metadata = getattr(canonical_scena, "metadata", None)
            if canonical_metadata is not None:
                scena_outputs = canonical_metadata.values.get("scena_outputs")
            reporter.report_run_result(
                canonical_runtime,
                scena_outputs=scena_outputs,
                output_format=output_format,
            )
            # Run-evidence persistence (AL3-WP-3 Stream B): chord run now
            # terminates in persisted evidence, not stdout alone. Silent
            # side-channel file — the stdout determinism contract is locked;
            # evidence of a failed run is still evidence, so persistence is
            # attempted before the status-based exit decision.
            try:
                evidence.persist_run_evidence(runtime_result, source_path=loaded.path)
            except Exception as evidence_error:
                print(
                    f"warning: run evidence could not be persisted: {evidence_error}",
                    file=sys.stderr,
                )
            # Truthful run-mode exit (ALPHA-DEMO:4 FAT-1): a runtime result
            # whose status is error must fail the command, not exit 0.
            # execute_runtime may return either the RuntimeResult mapping or
            # an execution envelope wrapping it under "runtime_result".
            runtime_payload = canonical_runtime.get("runtime_result")
            if not isinstance(runtime_payload, Mapping):
                runtime_payload = canonical_runtime
            if str(runtime_payload.get("status") or "") == "error":
                return 1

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
    origins: bool = False,
    inheritance: bool = False,
    conflicts: bool = False,
    traces: bool = False,
    round_trip: bool = False,
    output_format: str | None = None,
    quiet: bool = False,
) -> int:
    """Run diagnostics command entrypoint through adapter wrappers.

    Supports H.3.4 inheritance inspection flags:
    - origins: Show origin map
    - inheritance: Show parent chain + merge report
    - conflicts: Show inheritance conflicts
    - traces: Show inheritance traces
    - round_trip: Verify deterministic round-trip
    """
    from chord.cli_helpers.inspector import (
        inspect_scena_origins,
        inspect_scena_inheritance,
        inspect_scena_conflicts,
        inspect_scena_traces,
        inspect_assembly_origins,
        inspect_assembly_inheritance,
        inspect_assembly_conflicts,
        inspect_assembly_traces,
    )
    
    reporter = DiagnosticsReporter(no_color=no_color)
    try:
        if command == "explain":
            payload = collect_explain_summary(path, encoding=encoding)
            reporter.report_explain(payload)
            return 0

        if command != "inspect":
            reporter.error(f"unsupported diagnostics command: {command}")
            return 1

        # H.3.4: Handle inheritance inspection flags
        if target in ("scena", "assembly") and any([origins, inheritance, conflicts, traces, round_trip]):
            # Build effective IR object directly (not dict)
            loaded = loader.load_chord_file(path, encoding=encoding)
            ir_artifacts = ir_adapter.build_ir(loaded.source, filename=loaded.filename)
            effective_artifacts = effective_ir_adapter.build_effective_ir(ir_artifacts.file_ir)
            effective_ir = effective_artifacts.effective_ir
            
            if not effective_ir:
                reporter.error(f"Failed to build EffectiveIR for {target}")
                return 1
            
            output_format = output_format or "text"
            
            # Build output based on requested flags
            outputs = []
            
            if quiet:
                # In quiet mode, only show conflicts
                if target == "scena":
                    outputs.append(inspect_scena_conflicts(effective_ir, output_format, no_color))
                else:
                    outputs.append(inspect_assembly_conflicts(effective_ir, output_format, no_color))
            else:
                # Show all requested sections
                if origins or not any([inheritance, conflicts, traces, round_trip]):
                    if target == "scena":
                        outputs.append(inspect_scena_origins(effective_ir, output_format, no_color))
                    else:
                        outputs.append(inspect_assembly_origins(effective_ir, output_format, no_color))
                
                if inheritance:
                    if target == "scena":
                        outputs.append(inspect_scena_inheritance(effective_ir, output_format, no_color))
                    else:
                        outputs.append(inspect_assembly_inheritance(effective_ir, output_format, no_color))
                
                if conflicts:
                    if target == "scena":
                        outputs.append(inspect_scena_conflicts(effective_ir, output_format, no_color))
                    else:
                        outputs.append(inspect_assembly_conflicts(effective_ir, output_format, no_color))
                
                if traces:
                    if target == "scena":
                        outputs.append(inspect_scena_traces(effective_ir, output_format, no_color))
                    else:
                        outputs.append(inspect_assembly_traces(effective_ir, output_format, no_color))
            
            # Print outputs
            output_str = "\n\n".join(outputs) if output_format == "text" else "\n".join(outputs)
            print(output_str)
            return 0

        # Standard inspect targets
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

        if target == "assembly":
            payload = collect_effective_ir_dump(path, encoding=encoding)  # Same collection for now
            reporter.report_inspect("assembly", payload)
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
