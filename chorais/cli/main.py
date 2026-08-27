from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Mapping, Sequence

from chord.bootstrap.run_chord import run_chord_file
from chord.cli_helpers import (
    CliOutputFormatter,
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
from chorais.cli.debug_cli import run_debug_cli
from chorais.execution.discovery import RuntimeRegistryHubBuilder
from chorais.observability import (
    DeterminismVisualiserV1,
    DistributedVisualiserV1,
    LineageDebuggerV1,
    PLACEHOLDER_VERSION,
    ProfilerV1,
    ReplayInspectorV1,
    TraceViewerV1,
    canonical_json,
    error_result,
    normalize_text,
    render_result,
)
from chorais.runtime.runtime_classes import to_canonical_dict
from ensemble.workspace.loader import WorkspaceAssetLoader, WorkspaceAssetValidationError


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="chorais",
        description="Run Chorais local runtime tooling and observability commands.",
        epilog=(
            "Examples:\n"
            "  chorais run path/to/file.chord\n"
            "  chorais debug path/to/file.chord --cmd \"step-to-error\" --format json\n"
            "  chorais workspace-list --workspace-root .\n"
            "  chorais exec-scena path/to/scena.json"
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

    debug_parser = subparsers.add_parser(
        "debug",
        help="Run deterministic Runtime Debugger v1 CLI session.",
    )
    debug_parser.add_argument("assembly_or_chorus", help="Path to .chord/.json artifacts or raw chord source")
    debug_parser.add_argument(
        "--format",
        choices=("table", "json", "ndjson"),
        default="table",
        dest="debug_format",
        help="Debugger output format (default: table)",
    )
    debug_parser.add_argument(
        "--cmd",
        default=None,
        help="Run one debugger command and exit (non-interactive mode)",
    )
    debug_parser.add_argument(
        "--replay-trace",
        default=None,
        help="Path to replay trace JSON used for replay alignment surfaces",
    )

    def add_observability_parser(
        name: str,
        help_text: str,
        description: str,
    ) -> argparse.ArgumentParser:
        tool_parser = subparsers.add_parser(name, help=help_text, description=description)
        tool_parser.add_argument(
            "envelope",
            nargs="?",
            default="{}",
            help="Envelope payload as JSON string (default: '{}').",
        )
        tool_parser.add_argument(
            "--reference-envelope",
            default=None,
            help="Optional reference envelope JSON string for deterministic diffing.",
        )
        tool_parser.add_argument(
            "--domain",
            action="append",
            default=None,
            help="Filter by domain (repeatable).",
        )
        tool_parser.add_argument(
            "--kind",
            action="append",
            default=None,
            help="Filter by kind (repeatable).",
        )
        tool_parser.add_argument(
            "--name",
            action="append",
            default=None,
            help="Filter by name (repeatable).",
        )
        tool_parser.add_argument(
            "--lane",
            action="append",
            default=None,
            help="Filter by lane (repeatable).",
        )
        tool_parser.add_argument(
            "--mismatch-domain",
            action="append",
            default=None,
            dest="mismatch_domain",
            help="Filter by mismatch domain (repeatable).",
        )
        tool_parser.add_argument(
            "--error",
            action="store_true",
            help="Limit output to error/drift surfaces where available.",
        )
        tool_parser.add_argument(
            "--format",
            choices=("json", "table", "ndjson"),
            default="json",
            dest="output_format",
            help="Output format (default: json)",
        )
        return tool_parser

    def add_trace_filter_arguments(tool_parser: argparse.ArgumentParser) -> None:
        tool_parser.add_argument(
            "--domain",
            action="append",
            default=None,
            help="Filter by domain (repeatable).",
        )
        tool_parser.add_argument(
            "--kind",
            action="append",
            default=None,
            help="Filter by event kind (repeatable).",
        )
        tool_parser.add_argument(
            "--stage-id",
            action="append",
            default=None,
            dest="stage_id",
            help="Filter by stage id (repeatable).",
        )
        tool_parser.add_argument(
            "--source-identity",
            action="append",
            default=None,
            dest="source_identity",
            help="Filter by source identity (repeatable).",
        )
        tool_parser.add_argument(
            "--severity",
            action="append",
            default=None,
            help="Filter by severity (repeatable).",
        )
        tool_parser.add_argument(
            "--lane",
            action="append",
            default=None,
            help="Filter by lane marker (repeatable).",
        )
        tool_parser.add_argument(
            "--metadata-path",
            default=None,
            dest="metadata_path",
            help="Filter by metadata path (dot notation).",
        )
        tool_parser.add_argument(
            "--metadata-value",
            default=None,
            dest="metadata_value",
            help="Filter by metadata value for --metadata-path.",
        )
        tool_parser.add_argument(
            "--error",
            action="store_true",
            help="Limit output to error events.",
        )
        tool_parser.add_argument(
            "--format",
            choices=("json", "table", "ndjson"),
            default="json",
            dest="output_format",
            help="Output format (default: json)",
        )

    trace_parser = subparsers.add_parser(
        "trace",
        help="Run Trace Viewer v1 with deterministic timeline/stream/inspect/filter views.",
        description="Run Trace Viewer v1 using deterministic subcommands defined by B3.M1.",
    )
    trace_subparsers = trace_parser.add_subparsers(dest="trace_command", required=True)

    def add_trace_subcommand(name: str, help_text: str) -> None:
        subcommand = trace_subparsers.add_parser(name, help=help_text, description=help_text)
        subcommand.add_argument("envelope", help="Trace envelope payload as JSON object string.")
        subcommand.add_argument(
            "--reference-envelope",
            default=None,
            help="Optional reference envelope JSON string for deterministic diffing.",
        )
        add_trace_filter_arguments(subcommand)

    add_trace_subcommand("timeline", "Render deterministic trace timeline view.")
    add_trace_subcommand("stream", "Render deterministic trace event stream view.")
    add_trace_subcommand("inspect", "Render deterministic trace envelope inspection view.")
    add_trace_subcommand("filter", "Render deterministic trace filtered view.")

    add_observability_parser(
        "profile",
        "Run the Profiler v1 deterministic analyzer.",
        "Run the deterministic Profiler v1 implementation.",
    )
    add_observability_parser(
        "distributed",
        "Run the Distributed Execution Visualiser v1 deterministic analyzer.",
        "Run the deterministic Distributed Execution Visualiser v1 implementation.",
    )
    add_observability_parser(
        "replay",
        "Run the Replay Inspector v1 deterministic analyzer.",
        "Run the deterministic Replay Inspector v1 implementation.",
    )
    add_observability_parser(
        "determinism",
        "Run the Determinism Visualiser v1 deterministic analyzer.",
        "Run the deterministic Determinism Visualiser v1 implementation.",
    )
    add_observability_parser(
        "lineage",
        "Run the Lineage Debugger v1 deterministic analyzer.",
        "Run the deterministic Lineage Debugger v1 implementation.",
    )

    # New CEIT-2.8.0 CLI commands
    validate_parser = subparsers.add_parser(
        "validate",
        help="Validate a chord file for runtime compatibility.",
    )
    validate_parser.add_argument("path", help="Path to the .chord source file")
    validate_parser.add_argument("--encoding", default="utf-8", help="File encoding (default: utf-8)")
    validate_parser.add_argument("--verbose", action="store_true", help="Verbose output")

    registry_parser = subparsers.add_parser(
        "registry",
        help="Registry operations (inspect, check consistency, etc.)",
    )
    registry_subparsers = registry_parser.add_subparsers(dest="registry_command", required=True)

    registry_inspect = registry_subparsers.add_parser(
        "inspect",
        help="Inspect local registry state.",
    )

    registry_distributed = registry_subparsers.add_parser(
        "distributed-inspect",
        help="Inspect distributed registry topology.",
    )

    registry_deps = registry_subparsers.add_parser(
        "dependencies",
        help="Show registry dependencies for a chord file.",
    )
    registry_deps.add_argument("path", help="Path to the .chord source file")

    registry_consistency = registry_subparsers.add_parser(
        "check-consistency",
        help="Check registry consistency.",
    )

    governance_parser = subparsers.add_parser(
        "governance",
        help="Governance and security operations.",
    )
    governance_subparsers = governance_parser.add_subparsers(dest="governance_command", required=True)

    governance_analyze = governance_subparsers.add_parser(
        "analyze",
        help="Analyze governance and security posture.",
    )
    governance_analyze.add_argument("path", help="Path to the .chord source file")
    governance_analyze.add_argument("--verbose", action="store_true", help="Verbose output")

    sutarti_parser = subparsers.add_parser(
        "sutarti",
        help="Sutarti embedded runtime operations.",
    )
    sutarti_subparsers = sutarti_parser.add_subparsers(dest="sutarti_command", required=True)

    sutarti_start = sutarti_subparsers.add_parser(
        "start",
        help="Start Sutarti with embedded Chorais runtime.",
    )
    sutarti_start.add_argument("--host", default="localhost", help="Host to bind to (default: localhost)")
    sutarti_start.add_argument("--port", type=int, default=9999, help="Port to bind to (default: 9999)")
    sutarti_start.add_argument("--workers", type=int, default=4, help="Number of workers (default: 4)")

    # Web server command (CEIT-2.8.4)
    web_parser = subparsers.add_parser(
        "web",
        help="Start embedded web server for Chorais.",
    )
    web_parser.add_argument("--config", type=Path, help="Path to chorais.yaml config file")
    web_parser.add_argument("--host", default=None, help="Host to bind to (default: 0.0.0.0)")
    web_parser.add_argument("--port", type=int, default=None, help="Port to listen on (default: 8080)")
    web_parser.add_argument("--reload", action="store_true", help="Enable auto-reload for development")

    return parser


def _rewrite_trace_direct_form(argv: Sequence[str] | None) -> Sequence[str] | None:
    if argv is None:
        return None
    args = list(argv)
    if len(args) < 2:
        return args
    if args[0] != "trace":
        return args
    trace_subcommands = {"timeline", "stream", "inspect", "filter"}
    second = args[1]
    if second in trace_subcommands:
        return args
    if second.startswith("-"):
        return args
    # Direct form: chorais trace <trace-envelope> -> chorais trace timeline <trace-envelope>
    return ["trace", "timeline", *args[1:]]


def _read_source(path: str, encoding: str) -> str:
    with open(path, "r", encoding=encoding) as handle:
        return handle.read()


def _decode_observability_envelope(payload: str | None) -> Mapping[str, Any]:
    if payload is None:
        return {}
    text = payload.strip()
    if not text:
        return {}
    parsed = json.loads(text)
    if not isinstance(parsed, dict):
        raise ValueError("Observability envelope must be a JSON object.")
    return parsed


def _collect_observability_filters(args: argparse.Namespace) -> dict[str, Any]:
    filters: dict[str, Any] = {}
    for key in (
        "domain",
        "kind",
        "name",
        "lane",
        "mismatch_domain",
        "stage_id",
        "source_identity",
        "severity",
        "metadata_path",
        "metadata_value",
    ):
        value = getattr(args, key, None)
        if value:
            filters[key] = value
    if bool(getattr(args, "error", False)):
        filters["error"] = True
    return filters


def _run_observability_tool(tool: object, args: argparse.Namespace) -> int:
    envelope = _decode_observability_envelope(getattr(args, "envelope", "{}"))
    reference_envelope = _decode_observability_envelope(getattr(args, "reference_envelope", None))
    filters = _collect_observability_filters(args)
    result = tool.analyze(
        envelope=envelope,
        reference_envelope=reference_envelope,
        filters=filters,
    )
    print(render_result(result, fmt=str(args.output_format)))
    return 1 if normalize_text(result.get("status")).lower() == "error" else 0


def _render_observability_error(command: str, fmt: str, message: str, details: Mapping[str, Any] | None = None) -> str:
    payload = error_result(f"{command}_v1", message=message, details=details or {})
    if fmt == "table":
        rows = payload.get("rows", [])
        header = "field | value"
        lines = [header]
        for row in rows:
            lines.append(f"{row.get('field', '')} | {row.get('value', '')}")
        return "\n".join(lines)
    if fmt == "ndjson":
        return canonical_json(payload, pretty=False)
    return canonical_json(payload, pretty=True)


def main(argv: Sequence[str] | None = None) -> int:
    parser = _build_parser()
    raw_argv = list(argv) if argv is not None else sys.argv[1:]
    rewritten_argv = _rewrite_trace_direct_form(raw_argv)
    args = parser.parse_args(rewritten_argv)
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

        if args.command == "debug":
            return run_debug_cli(
                assembly_or_chorus=str(args.assembly_or_chorus),
                fmt=str(args.debug_format),
                command=args.cmd,
                replay_trace=args.replay_trace,
            )

        if args.command == "trace":
            trace_filters = _collect_observability_filters(args)
            trace_filters["view"] = str(args.trace_command)
            envelope = _decode_observability_envelope(getattr(args, "envelope", "{}"))
            reference_envelope = _decode_observability_envelope(getattr(args, "reference_envelope", None))
            result = TraceViewerV1().analyze(
                envelope,
                reference_envelope=reference_envelope,
                filters=trace_filters,
            )
            print(render_result(result, fmt=str(args.output_format)))
            return 1 if normalize_text(result.get("status")).lower() == "error" else 0

        if args.command == "profile":
            return _run_observability_tool(ProfilerV1(), args)

        if args.command == "distributed":
            return _run_observability_tool(DistributedVisualiserV1(), args)

        if args.command == "replay":
            return _run_observability_tool(ReplayInspectorV1(), args)

        if args.command == "determinism":
            return _run_observability_tool(DeterminismVisualiserV1(), args)

        if args.command == "lineage":
            return _run_observability_tool(LineageDebuggerV1(), args)

        # New CEIT-2.8.0 commands
        if args.command == "validate":
            from chorais.cli.chord_runner import ChordRunner
            runner = ChordRunner(verbose=bool(getattr(args, "verbose", False)))
            is_valid, error_msg = runner.validate(str(args.path))
            if is_valid:
                print(json.dumps({"status": "valid", "path": str(args.path)}, indent=2))
                return 0
            else:
                err.error(f"[chorais.validation_error] {error_msg}")
                return 1

        if args.command == "registry":
            from chorais.cli.registry_inspector import RegistryInspector
            inspector = RegistryInspector()
            
            if args.registry_command == "inspect":
                result = inspector.inspect_local_registry()
                print(json.dumps(result, indent=2, sort_keys=True))
                return 0
            
            if args.registry_command == "distributed-inspect":
                result = inspector.inspect_distributed_registry()
                print(json.dumps(result, indent=2, sort_keys=True))
                return 0
            
            if args.registry_command == "dependencies":
                from chorais.cli.dependency_graph import DependencyGraphBuilder, DependencyAnalyzer
                from chorais.cli.chord_runner import ChordRunner
                runner = ChordRunner()
                debug_info = runner.debug_plan(str(args.path))
                builder = DependencyGraphBuilder(debug_info["scena_ir"], debug_info["persona_ir"])
                graph = builder.build()
                analyzer = DependencyAnalyzer(graph)
                stats = analyzer.get_statistics()
                result = {
                    "graph": graph.to_dict(),
                    "statistics": stats,
                }
                print(json.dumps(result, indent=2, sort_keys=True))
                return 0
            
            if args.registry_command == "check-consistency":
                result = inspector.check_consistency()
                print(json.dumps(result, indent=2, sort_keys=True))
                return 0

        if args.command == "governance":
            from chorais.cli.security_analyzer import SecurityAnalyzer
            from chorais.cli.chord_runner import ChordRunner
            
            if args.governance_command == "analyze":
                runner = ChordRunner(profile=bool(getattr(args, "verbose", False)))
                result = runner.run(str(args.path))
                
                analyzer = SecurityAnalyzer()
                audit_report = analyzer.generate_audit_report()
                
                output = {
                    "status": result.status,
                    "security_audit": audit_report,
                    "execution_log": result.log.to_dict(),
                }
                print(json.dumps(output, indent=2, sort_keys=True))
                return 0 if result.status == "success" else 1

        if args.command == "sutarti":
            from chorais.cli.sutarti_launcher import SutartiLauncher, SutartiConfig, ChoraisEmbedConfig
            
            if args.sutarti_command == "start":
                sutarti_config = SutartiConfig(
                    host=str(getattr(args, "host", "localhost")),
                    port=int(getattr(args, "port", 9999)),
                    workers=int(getattr(args, "workers", 4)),
                )
                chorais_config = ChoraisEmbedConfig()
                launcher = SutartiLauncher(sutarti_config, chorais_config)
                
                if launcher.start():
                    status = launcher.get_status()
                    routes = launcher.get_routes()
                    output = {
                        "status": "started",
                        "instance": status,
                        "routes": routes,
                    }
                    print(json.dumps(output, indent=2, sort_keys=True))
                    return 0
                else:
                    err.error("[chorais.sutarti_error] Failed to start Sutarti")
                    return 1

        if args.command == "web":
            from chorais.web import run_embedded
            
            try:
                run_embedded(
                    config_path=args.config,
                    host=args.host,
                    port=args.port,
                    reload=args.reload,
                )
                return 0
            except KeyboardInterrupt:
                print("\nShutdown requested.")
                return 0
            except Exception as e:
                err.error(f"[chorais.web_error] {e}")
                return 1

        parser.print_help()
        return 2
    except (ChordIngestionError, ChordRuntimeError) as exc:
        err.error(f"[chorais.error] {exc}")
        return 1
    except ValueError as exc:
        if args.command in {"trace", "profile", "distributed", "replay", "determinism", "lineage"}:
            print(
                _render_observability_error(
                    command=str(args.command),
                    fmt=str(getattr(args, "output_format", "json")),
                    message=str(exc),
                    details={"error_code": "chorais.observability.invalid_envelope"},
                )
            )
            return 1
        err.error(f"[chorais.error] {exc}")
        return 1
    except WorkspaceAssetValidationError as exc:
        err.error(f"[chorais.workspace_error] {exc}")
        return 1
    except (ScenaIntegrationError, ChordValidationTransportError) as exc:
        err.error(f"[chorais.integration_error] {exc}")
        return 1
    except OSError as exc:
        err.error(f"[chorais.io_error] {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
