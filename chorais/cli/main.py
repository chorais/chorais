from __future__ import annotations

import argparse
import json
import os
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
from chorais.cli.cognition_integration import register_cognition_subcommand
from chorais.cli.error_formatter import format_cli_error_output, format_cli_error_dict
from chorais.cli.debug_cli import run_debug_cli
from chorais.execution.admission import RuntimeRegistryHubBuilder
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


def _result_last_error_code(result_dict: Mapping[str, Any]) -> str | None:
    """Attributable diagnostic code for unresolved declared outputs.

    Permitted diagnostics only — never a prohibited value (OUT-BLOCK-6).
    The canonical runtime result records execution failures in several
    shapes: top-level ``last_error``, ``accumulated_outputs.__last_error__``
    (present when the terminal output stage itself failed), and
    ``canonical_errors`` entries.
    """
    last_error = result_dict.get("last_error")
    if isinstance(last_error, Mapping) and last_error.get("code"):
        return str(last_error["code"])
    accumulated = result_dict.get("accumulated_outputs")
    if isinstance(accumulated, Mapping):
        stage_last_error = accumulated.get("__last_error__")
        if isinstance(stage_last_error, Mapping) and stage_last_error.get("code"):
            return str(stage_last_error["code"])
    canonical_errors = result_dict.get("canonical_errors")
    if isinstance(canonical_errors, list):
        for entry in reversed(canonical_errors):
            code = (
                entry.get("code")
                if isinstance(entry, Mapping)
                else getattr(entry, "code", None)
            )
            if code:
                return str(code)
    return None


def _envelope_declared_outputs(
    path: str,
    encoding: str,
    result_dict: Mapping[str, Any],
) -> dict[str, Any] | None:
    """Derive declared scena outputs for the run envelope (WS3-D D5).

    Addendum WS3-D-OUTPUT-01 §5/§7: declared names are derived READ-ONLY from
    the source's first declared ``output``/``outputs`` block (authored order
    preserved); when parsing is unavailable, they fall back to the resolved
    terminal-stage keys. Values come only from the canonical resolved runtime
    result — never re-resolved. Synthesized memory-write bindings
    (``_<name>_memory_write``) are never presented as outputs. Returns None
    when the composition declares no outputs (existing envelope unchanged;
    OB-15). Failures degrade to no outputs carriage — this never alters run
    behaviour, exit status or the frozen ``runtime_result`` shape.
    """
    declared: list[str] | None = None
    declared_is_authored = False
    accumulated = result_dict.get("accumulated_outputs")
    stage_outputs = (
        accumulated.get("stage_ScenaOutputs")
        if isinstance(accumulated, Mapping)
        else None
    )
    try:
        from chord.ir.builder import IRBuilder
        from chord.parser.ast import parse_chord_text

        source_text = Path(path).read_text(encoding=encoding)
        file_ir = IRBuilder().build_file_ir(
            parse_chord_text(source_text, filename=str(path))
        )
        for scena in file_ir.scenas.values():
            outputs = getattr(scena, "outputs", None)
            if outputs:
                declared = [str(name) for name in outputs.keys()]
                declared_is_authored = True
                break
    except Exception:
        declared = None
    if declared is None and isinstance(stage_outputs, Mapping):
        # Fallback: the synthesized terminal stage publishes exactly the
        # declared names plus synthesized memory-write bindings.
        declared = sorted(
            str(key)
            for key in stage_outputs.keys()
            if not str(key).startswith("_")
        )
    if not declared:
        return None

    resolved: dict[str, Any] = {}
    for name in declared:
        if isinstance(stage_outputs, Mapping) and name in stage_outputs:
            resolved[name] = stage_outputs[name]
    failures: dict[str, Any] = {}
    if len(resolved) < len(declared):
        last_error_code = _result_last_error_code(result_dict)
        for name in declared:
            if name not in resolved:
                reason = (
                    "terminal output stage 'stage_ScenaOutputs' published no bindings"
                    if stage_outputs is None
                    else "output not resolved by the terminal output stage"
                )
                failures[name] = {"reason": reason, "last_error_code": last_error_code}
    return {
        "names": declared,
        "authored": declared_is_authored,
        "resolved": resolved,
        "failures": failures,
    }


def _envelope_replay_metadata(
    path: str,
    encoding: str,
    result_dict: Mapping[str, Any],
    execution_id: str,
) -> dict[str, Any]:
    """Derive replay-envelope metadata from actual accepted execution evidence.

    MVP-R1 (commission AUTHORITY-CHORAIS-MVP-ER-01-MVP-R1-CLI-RECORDED-REPLAY-
    CONTRACT-RECONCILIATION-AND-IMPLEMENTATION-COMMISSION-01, CON01..CON05):
    the saved ``chorais run --envelope-out`` envelope carries the sixteen
    replay-eligibility metadata keys (EM01..EM16) FLAT at the top level, so
    the byte-unchanged eligibility validator accepts it. Every field is
    derived from the executed runtime result or the authored source IR — no
    field is fabricated, defaulted, or invented; no seventeenth key exists.

    Honest-absence rule: when a field cannot be derived from available
    evidence (e.g. the source cannot be parsed), the key is OMITTED so replay
    eligibility rejects the envelope explicitly rather than replaying
    placeholder values.
    """
    import hashlib

    from chorais.runtime.replay_contract import canonical_hash

    metadata: dict[str, Any] = {}

    # --- authored source identity (read-only parse, same pattern as
    # ``_envelope_declared_outputs``; failures degrade to omitted keys).
    source_digest: str | None = None
    scena_name: str | None = None
    scena_version: str | None = None
    authored_extends: str | None = None
    authored_conflicts: list[Any] | None = None
    authored_origins: dict[str, Any] | None = None
    authored_inheritance: list[Any] | None = None
    try:
        from chord.ir.builder import IRBuilder
        from chord.parser.ast import parse_chord_text

        source_text = Path(path).read_text(encoding=encoding)
        source_digest = hashlib.sha256(source_text.encode("utf-8")).hexdigest()
        file_ir = IRBuilder().build_file_ir(
            parse_chord_text(source_text, filename=str(path))
        )
        for scena in file_ir.scenas.values():
            scena_name = str(scena.name) if scena.name else None
            scena_version = str(scena.version) if scena.version else None
            authored_extends = (
                str(scena.extends) if getattr(scena, "extends", None) else None
            )
            raw_conflicts = getattr(scena, "conflicts", None)
            authored_conflicts = list(raw_conflicts) if raw_conflicts else []
            raw_origins = getattr(scena, "origins", None)
            authored_origins = dict(raw_origins) if raw_origins else {}
            raw_inheritance = getattr(scena, "inheritance_traces", None)
            authored_inheritance = list(raw_inheritance) if raw_inheritance else []
            break
    except Exception:
        # Degrade to omitted keys — never fabricate authored identity.
        pass

    # --- executed evidence extraction
    accumulated = result_dict.get("accumulated_outputs")
    accumulated = accumulated if isinstance(accumulated, Mapping) else {}
    provider_metadata: dict[str, Any] = {}
    for stage_id in sorted(str(k) for k in accumulated.keys()):
        stage_record = accumulated.get(stage_id)
        if isinstance(stage_record, Mapping):
            pm = stage_record.get("provider_metadata")
            if isinstance(pm, Mapping):
                provider_metadata[stage_id] = dict(pm)

    persona_provenance: list[dict[str, Any]] = []
    stage_governance: set[str] = set()
    trace = result_dict.get("trace")
    if isinstance(trace, Sequence) and not isinstance(trace, (str, bytes)):
        for entry in trace:
            if not isinstance(entry, Mapping):
                continue
            entry_metadata = entry.get("metadata")
            if not isinstance(entry_metadata, Mapping):
                continue
            provenance = entry_metadata.get("persona_provenance")
            if isinstance(provenance, Mapping):
                persona_provenance.append(dict(provenance))
                governance = provenance.get("governance")
                if isinstance(governance, str) and governance:
                    stage_governance.add(governance)

    observability = result_dict.get("observability_report")
    observability = observability if isinstance(observability, Mapping) else {}
    policy_violations = observability.get("policy_violations")

    memory_deltas = result_dict.get("memory_deltas")
    memory_deltas = dict(memory_deltas) if isinstance(memory_deltas, Mapping) else {}

    snapshot = result_dict.get("state_transition_snapshot")
    snapshot = snapshot if isinstance(snapshot, Mapping) else {}
    transition_records = snapshot.get("records")
    transition_records = list(transition_records) if isinstance(transition_records, Sequence) else []
    transition_digests = snapshot.get("transition_digests")
    transition_digests = list(transition_digests) if isinstance(transition_digests, Sequence) else []

    canonical_errors = result_dict.get("canonical_errors")
    canonical_errors = list(canonical_errors) if isinstance(canonical_errors, Sequence) and not isinstance(canonical_errors, (str, bytes)) else []

    # --- EM hashes: each binds actual executed evidence (CON05)
    provider_resolution_hash = canonical_hash(provider_metadata)
    persona_resolution_hash = canonical_hash(persona_provenance)
    safety_resolution_hash = canonical_hash(
        {
            "policy_violations": policy_violations,
            "stage_governance": sorted(stage_governance),
        }
    )
    resource_resolution_hash = canonical_hash(
        {k: memory_deltas[k] for k in sorted(memory_deltas)}
    )
    transition_graph_hash = canonical_hash(
        {"records": transition_records, "digests": transition_digests}
    )
    envelope_construction_hash = canonical_hash(
        {
            "provider": provider_resolution_hash,
            "persona": persona_resolution_hash,
            "safety": safety_resolution_hash,
            "resource": resource_resolution_hash,
            "transition": transition_graph_hash,
        }
    )
    result_digest = hashlib.sha256(
        json.dumps(result_dict, sort_keys=True, default=str).encode("utf-8")
    ).hexdigest()
    envelope_determinism_hash = canonical_hash(
        {"result_digest": result_digest, "envelope_construction_hash": envelope_construction_hash}
    )

    # --- EM01/EM02/EM03 + additive run_id: actual execution and authored identity
    if execution_id:
        metadata["envelope_id"] = str(execution_id)
        metadata["run_id"] = str(execution_id)
    if scena_name:
        metadata["scena_name"] = scena_name
    if scena_version:
        metadata["scena_version"] = scena_version

    # --- EM04..EM10
    metadata["provider_resolution_hash"] = provider_resolution_hash
    metadata["persona_resolution_hash"] = persona_resolution_hash
    metadata["safety_resolution_hash"] = safety_resolution_hash
    metadata["resource_resolution_hash"] = resource_resolution_hash
    metadata["transition_graph_hash"] = transition_graph_hash
    metadata["envelope_construction_hash"] = envelope_construction_hash
    metadata["envelope_determinism_hash"] = envelope_determinism_hash

    # --- EM11..EM15: lineage and provenance from authored + executed evidence
    lineage_inputs: dict[str, Any] = {}
    if source_digest:
        lineage_inputs["source_digest"] = source_digest
    if scena_name:
        lineage_inputs["scena_name"] = scena_name
    if scena_version:
        lineage_inputs["scena_version"] = scena_version
    if lineage_inputs:
        metadata["lineage_id"] = canonical_hash(lineage_inputs)
    if authored_extends:
        metadata["lineage_chain"] = [authored_extends]
    else:
        metadata["lineage_chain"] = []
    origins: dict[str, Any] = {"source": str(path)}
    if source_digest:
        origins["source_digest"] = source_digest
    if scena_name:
        origins["scena"] = (
            f"{scena_name}@{scena_version}" if scena_version else scena_name
        )
    if authored_origins:
        origins["authored_fragments"] = authored_origins
    metadata["origins"] = origins
    error_conflicts = [
        entry
        for entry in canonical_errors
        if isinstance(entry, Mapping)
        and "conflict" in str(entry.get("code", "")).lower()
    ]
    metadata["conflicts"] = list(authored_conflicts or []) + error_conflicts
    metadata["inheritance_traces"] = list(authored_inheritance or [])

    # --- EM16: actual executed governance evidence (the runtime's own posture
    # resolution stays inside run_chord.py; this records what executed).
    metadata["governance_posture"] = {
        "stage_governance": sorted(stage_governance),
        "policy_violations": policy_violations,
    }
    return metadata


def _render_text_value(value: Any, indent: int = 2) -> list[str]:
    """Render one resolved output value for the text block.

    Mirrors the accepted ``chord run`` reporter style (WS3-D-H4 gate H4-3,
    ratification Q3): strings render as-is; null/booleans render literally
    (explicit absence stays distinguishable from a missing output); lists
    render as ``-`` items; mappings render as canonical JSON (type- and
    structure-preserving — structured values are never lossily stringified).
    """
    pad = " " * indent
    if isinstance(value, str):
        return [f"{pad}{value}"]
    if value is None:
        return [f"{pad}null"]
    if isinstance(value, bool):
        return [f"{pad}{'true' if value else 'false'}"]
    if isinstance(value, list):
        if not value:
            return [f"{pad}[]"]
        lines = []
        for item in value:
            if isinstance(item, str):
                lines.append(f"{pad}- {item}")
            elif isinstance(item, (list, dict)):
                nested = _render_text_value(item, indent + 2)
                lines.append(f"{pad}-")
                lines.extend(nested)
            else:
                lines.append(f"{pad}- {json.dumps(item)}")
        return lines
    if isinstance(value, dict):
        return [f"{pad}{json.dumps(value, sort_keys=True)}"]
    return [f"{pad}{json.dumps(value)}"]


def _print_run_text(
    envelope_output: Mapping[str, Any],
    presentation: Mapping[str, Any],
    runtime_status: str,
) -> None:
    """T2 human-readable presentation for ``chorais run`` (ratification Q3).

    Consumes the canonical resolved composition output carried on the run
    envelope — the CLI never independently resolves references. Renders the
    expanded OUTPUTS block (declared names, authored order; failures marked
    explicitly; refused values never disclosed — OUT-BLOCK-5/6) followed by a
    concise envelope summary retaining execution status, execution identity
    and attributable failure information. Where the composition declares no
    outputs, the OUTPUTS block is omitted (OUT-BLOCK-4). Independent of trace,
    debug and verbosity settings; the full structured envelope remains
    available through json/yaml.
    """
    names = [str(name) for name in (presentation.get("names") or [])]
    resolved = presentation.get("resolved") or {}
    failures = presentation.get("failures") or {}
    if names:
        lines = ["OUTPUTS", "======="]
        for name in names:
            lines.append("")
            lines.append(f"{name}:")
            if name in resolved:
                lines.extend(_render_text_value(resolved[name]))
            else:
                failure = failures.get(name) or {}
                detail = str(failure.get("reason") or "not resolved")
                code = failure.get("last_error_code")
                if code:
                    detail = f"{detail} (last_error: {code})"
                lines.append(f"  [not resolved] {detail}")
        print("\n".join(lines))

    lines = ["EXECUTION", "========="]
    lines.append(f"  status:      {envelope_output.get('envelope_type')}")
    lines.append(f"  execution:   {envelope_output.get('execution_id')}")
    lines.append(f"  trace_id:    {envelope_output.get('trace_id')}")
    lines.append(f"  source:      {envelope_output.get('source_file')}")
    if runtime_status == "error":
        last_error = envelope_output.get("runtime_result", {}).get("last_error")
        if isinstance(last_error, Mapping):
            code = last_error.get("code")
            message = last_error.get("message")
            detail = str(code or "runtime error")
            if message:
                detail = f"{detail}: {message}"
            lines.append(f"  failure:     {detail}")
        else:
            lines.append("  failure:     runtime error (see canonical result for detail)")
    print("\n".join(lines))


def _render_runtime_pipeline_text(output: Mapping[str, Any]) -> str:
    """Concise text summary for the runtime pipeline (replay/golden) path.

    Text mode on this pathway presents a genuine human-readable envelope
    summary (CLI-A02). No declared-output carriage exists on this hydration/
    validation pathway; the full structured envelope remains available
    through json/yaml (assessed in H4-D7).
    """
    envelope = output.get("envelope") or {}
    validation = output.get("validation") or {}
    drift = output.get("drift") or {}
    lines = [
        "EXECUTION",
        "=========",
        f"  mode:        {envelope.get('execution_mode', 'new')}",
        f"  envelope_id: {envelope.get('envelope_id')}",
        f"  scena:       {envelope.get('scena_name')}@{envelope.get('scena_version')}",
        f"  run_id:      {envelope.get('run_id')}",
        f"  lineage_id:  {envelope.get('lineage_id')}",
        f"  validation:  {validation.get('status')} "
        f"(errors: {validation.get('error_count')}, warnings: {validation.get('warning_count')})",
    ]
    if drift:
        lines.append(
            f"  drift:       detected={bool(drift.get('drift_detected'))} "
            f"(total: {drift.get('total_drifts')})"
        )
    return "\n".join(lines)


def _resolve_run_output_format(args: object) -> str:
    """Ratified precedence (CLI option C): per-command --output, then the
    global --output-format, then the json default."""
    run_output = getattr(args, "run_output", None)
    if run_output:
        return str(run_output)
    return str(getattr(args, "output_format", "json") or "json")


def _ensure_stdlib_registry_available() -> None:
    """
    Ensure the stdlib registry is available by checking CHORAIS_STD_DIR env var
    or finding it in default locations.
    
    Raises helpful error message if stdlib not found.
    """
    # Check CHORAIS_STD_DIR environment variable
    if os.environ.get("CHORAIS_STD_DIR"):
        std_path = Path(os.environ["CHORAIS_STD_DIR"])
        if std_path.exists():
            return  # All good
    
    # Check cwd/standard_library
    if (Path.cwd() / "standard_library").exists():
        return  # All good
    
    # Check project root (parent directories)
    current = Path.cwd()
    for _ in range(5):  # Check up to 5 levels
        if (current / "standard_library").exists():
            # Set env var for subprocesses
            os.environ["CHORAIS_STD_DIR"] = str(current / "standard_library")
            return
        parent = current.parent
        if parent == current:
            break  # Reached root
        current = parent
    
    # Not found - provide helpful error message
    error_msg = (
        "Cannot find standard_library directory.\n"
        "  Checked:\n"
        "    - CHORAIS_STD_DIR environment variable\n"
        "    - {cwd}/standard_library\n"
        "    - parent directories\n"
        "\n"
        "Fix: Set CHORAIS_STD_DIR to point to the standard_library directory:\n"
        "  export CHORAIS_STD_DIR=/path/to/chorais/standard_library\n"
        "\n"
        "Or run this command from the Chorais project root."
    ).format(cwd=Path.cwd())
    
    print(json.dumps({"error": error_msg}, indent=2))
    sys.exit(1)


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
    
    # Phase 8B.6: Add versioning flags for NatosEnvelope support
    parser.add_argument(
        "--envelope-version",
        type=int,
        default=1,
        choices=[1, 2],
        metavar="<int>",
        help="Envelope version: 1 (default, backward compatible) or 2 (namespace-aware)",
    )
    
    parser.add_argument(
        "--namespace",
        type=str,
        default=None,
        metavar="<str>",
        help="Abyss namespace for versioned storage (default: exec/<execution_id>; required for v2)",
    )
    
    parser.add_argument(
        "--output-format",
        type=str,
        choices=["text", "json", "yaml"],
        default="json",
        metavar="<str>",
        help="Output format for structured commands: text, json, or yaml "
        "(default: json). For the run command, a per-command --output flag "
        "takes precedence over this global option (ratified CLI option C).",
    )
    
    subparsers = parser.add_subparsers(dest="command", required=True)

    run_parser = subparsers.add_parser(
        "run",
        help="Run a Chord source file and present the canonical result.",
        description="Run a Chord source file and present the canonical runtime "
                    "result. Default presentation is structured JSON. When the "
                    "composition declares outputs, an expanded OUTPUTS block is "
                    "always presented in text mode and included in json/yaml, "
                    "independent of trace, debug and verbosity settings. "
                    "Optionally save execution envelope to disk for debugging and replay.",
    )
    run_parser.add_argument("path", help="Path to the .chord source file")
    run_parser.add_argument(
        "--output",
        dest="run_output",
        choices=["text", "json", "yaml"],
        default=None,
        help="Presentation format for this run: text (human-readable OUTPUTS "
        "block plus envelope summary), json, or yaml (default: json). Takes "
        "precedence over the global --output-format.",
    )
    run_parser.add_argument(
        "--encoding",
        default="utf-8",
        help="File encoding for reading source (default: utf-8)",
    )
    run_parser.add_argument(
        "--envelope-out",
        help="Path to save execution envelope JSON (for debugging/replay)",
    )
    run_parser.add_argument(
        "--trace-output",
        help="Path to save execution trace as deterministic JSON (extracted from envelope)",
    )
    run_parser.add_argument(
        "--mode",
        choices=["new", "replay"],
        default="new",
        help="Execution mode: new (default) or replay (requires --envelope-in)",
    )
    run_parser.add_argument(
        "--envelope-in",
        help="Path to lineage envelope (required for replay mode)",
    )
    run_parser.add_argument(
        "--replay-golden-validate",
        action="store_true",
        help="Run replay-golden validation and surface the report",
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
    debug_parser.add_argument("assembly_or_chorus", help="Path to debugger assembly JSON payload")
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
    debug_parser.add_argument(
        "--trace-output",
        default=None,
        help="Path to save execution trace as deterministic JSON (extracted from debugger session)",
    )
    debug_parser.add_argument(
        "--hydration",
        action="store_true",
        help="Show runtime hydration logs",
    )
    debug_parser.add_argument(
        "--validation",
        action="store_true",
        help="Show runtime validation logs",
    )
    debug_parser.add_argument(
        "--envelope",
        action="store_true",
        help="Show runtime envelope logs",
    )
    debug_parser.add_argument(
        "--replay",
        action="store_true",
        help="Show replay reconstruction logs",
    )
    debug_parser.add_argument(
        "--drift",
        action="store_true",
        help="Show drift detection logs",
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
            help="Envelope payload as JSON string (default: '{}' - use --envelope-file to load from disk).",
        )
        tool_parser.add_argument(
            "--envelope-file",
            help="Load envelope from file instead of command line argument",
        )
        tool_parser.add_argument(
            "--reference-envelope",
            default=None,
            help="Optional reference envelope JSON string for deterministic diffing.",
        )
        tool_parser.add_argument(
            "--reference-envelope-file",
            help="Load reference envelope from file",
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
        description="Run Trace Viewer v1 using deterministic subcommands defined by B3.M1. "
                    "Inspect execution traces, events, and timelines. Load envelopes from disk with --envelope-file or pass JSON directly.",
        epilog="Examples:\n"
               "  chorais trace timeline '{{\"trace\": [...]}}' --format json\n"
               "  chorais trace inspect --envelope-file /tmp/execution.json\n"
               "  chorais trace stream '{{\"trace\": [...]}}' --domain my_domain\n"
               "See docs/user/debugging.md for complete guide.",
    )
    trace_subparsers = trace_parser.add_subparsers(dest="trace_command", required=True)

    def add_trace_subcommand(name: str, help_text: str) -> None:
        subcommand = trace_subparsers.add_parser(name, help=help_text, description=help_text)
        subcommand.add_argument("envelope", nargs="?", default="{}", help="Trace envelope payload as JSON object string (or '{}' to use --envelope-file).")
        subcommand.add_argument(
            "--envelope-file",
            help="Load envelope from file instead of command line",
        )
        subcommand.add_argument(
            "--reference-envelope",
            default=None,
            help="Optional reference envelope JSON string for deterministic diffing.",
        )
        subcommand.add_argument(
            "--reference-envelope-file",
            help="Load reference envelope from file",
        )
        subcommand.add_argument(
            "--hydration-events",
            action="store_true",
            help="Show runtime hydration events",
        )
        subcommand.add_argument(
            "--validation-events",
            action="store_true",
            help="Show runtime validation events",
        )
        subcommand.add_argument(
            "--envelope-events",
            action="store_true",
            help="Show runtime envelope events",
        )
        subcommand.add_argument(
            "--replay-events",
            action="store_true",
            help="Show replay events",
        )
        subcommand.add_argument(
            "--drift-events",
            action="store_true",
            help="Show drift events",
        )
        add_trace_filter_arguments(subcommand)

    add_trace_subcommand("timeline", "Render deterministic trace timeline view.")
    add_trace_subcommand("stream", "Render deterministic trace event stream view.")
    add_trace_subcommand("inspect", "Render deterministic trace envelope inspection view.")
    add_trace_subcommand("filter", "Render deterministic trace filtered view.")

    add_observability_parser(
        "profile",
        "Run the Profiler v1 analyzer for execution profiling.",
        "Analyze execution performance and resource usage. Shows function timings, memory usage, and CPU metrics. "
        "Load envelope from disk with --envelope-file or pass JSON directly. See docs/user/debugging.md for examples.",
    )
    add_observability_parser(
        "distributed",
        "Run the Distributed Execution Visualiser v1 analyzer.",
        "Visualize distributed execution across mesh nodes. Shows node coordination, message passing, and state synchronization. "
        "Deterministic JSON output for cross-node comparison. See docs/user/debugging.md for examples.",
    )
    add_observability_parser(
        "replay",
        "Run the Replay Inspector v1 for replay analysis.",
        "Replay and analyze recorded executions. Compare against reference envelopes to detect divergence or changes. "
        "Supports deterministic hash comparison for reproducibility verification. See docs/user/debugging.md for examples.",
    )
    add_observability_parser(
        "determinism",
        "Run the Determinism Visualiser v1 analyzer.",
        "Analyze determinism of execution by comparing trace hashes and event sequences. "
        "Detect non-deterministic behavior and identify sources of divergence. See docs/user/debugging.md for examples.",
    )
    add_observability_parser(
        "lineage",
        "Run the Lineage Debugger v1 for data flow analysis.",
        "Inspect data lineage and execution dependencies. Trace data flow through transformations and cross-module calls. "
        "Shows source inputs, intermediate steps, and final outputs. See docs/user/debugging.md for examples.",
    )

    # New CEIT-2.8.0 CLI commands
    validate_parser = subparsers.add_parser(
        "validate",
        help="Validate a chord file for runtime compatibility.",
    )
    validate_parser.add_argument("path", help="Path to the .chord source file")
    validate_parser.add_argument("--encoding", default="utf-8", help="File encoding (default: utf-8)")
    validate_parser.add_argument("--verbose", action="store_true", help="Verbose output")

    # Phase 8B.8: Abyss storage operations
    abyss_parser = subparsers.add_parser(
        "abyss",
        help="Abyss storage and versioning operations.",
        description="Store, retrieve, and manage versioned objects in Abyss distributed storage. "
                    "Support canonical AbyssRef URI format (abyss://namespace/folder/type/name@vN).",
    )
    abyss_subparsers = abyss_parser.add_subparsers(dest="abyss_command", required=True)

    abyss_store = abyss_subparsers.add_parser(
        "store",
        help="Store an object in Abyss storage.",
        description="Store a file or envelope object in Abyss storage with versioning. "
                    "Generates canonical AbyssRef URI for retrieval.",
    )
    abyss_store.add_argument(
        "file",
        help="Path to file or envelope to store",
    )
    abyss_store.add_argument(
        "--type",
        default="object",
        help="Object type classification (default: object)",
    )
    abyss_store.add_argument(
        "--namespace",
        required=True,
        help="Abyss namespace (format: prefix/identifier[/subpath]*)",
    )
    abyss_store.add_argument(
        "--name",
        help="Custom object name (default: filename)",
    )
    abyss_store.add_argument(
        "--folder",
        default="default",
        help="Storage folder within namespace (default: default)",
    )

    abyss_get = abyss_subparsers.add_parser(
        "get",
        help="Retrieve an object from Abyss storage.",
        description="Retrieve a versioned object from Abyss using canonical AbyssRef URI. "
                    "Supports version specification and automatic version negotiation.",
    )
    abyss_get.add_argument(
        "ref",
        help="AbyssRef URI (abyss://namespace/folder/type/name@vN or namespace/type/name)",
    )
    abyss_get.add_argument(
        "--version",
        help="Specific version to retrieve (default: latest)",
    )
    abyss_get.add_argument(
        "--output",
        help="Output file path (default: stdout)",
    )
    abyss_get.add_argument(
        "--envelope",
        action="store_true",
        help="Wrap output in NatosEnvelope",
    )

    abyss_list = abyss_subparsers.add_parser(
        "list",
        help="List objects in Abyss namespace.",
        description="List all versioned objects in an Abyss namespace with versions and metadata. "
                    "Supports filtering by type and folder.",
    )
    abyss_list.add_argument(
        "namespace",
        help="Abyss namespace to list",
    )
    abyss_list.add_argument(
        "--folder",
        help="Filter to specific folder (optional)",
    )
    abyss_list.add_argument(
        "--type",
        help="Filter by object type (optional)",
    )
    abyss_list.add_argument(
        "--recursive",
        action="store_true",
        help="Recursively list subfolders",
    )
    abyss_list.add_argument(
        "--format",
        choices=["json", "yaml", "text"],
        default="json",
        help="Output format",
    )

    registry_parser = subparsers.add_parser(
        "registry",
        help="Registry operations (inspect, check consistency, etc.)",
    )
    registry_subparsers = registry_parser.add_subparsers(dest="registry_command", required=True)

    registry_inspect = registry_subparsers.add_parser(
        "inspect",
        help="Inspect local registry state.",
        description="Inspect and display all registry entries from stdlib, workspace, and plugins. "
                    "Shows total entries, entries by namespace, and detailed entry metadata.",
        epilog="Examples:\n"
               "  chorais registry inspect\n"
               "    Display all registry entries with summary statistics.\n"
               "  chorais registry inspect | jq '.summary'\n"
               "    Show only the summary statistics.",
    )

    registry_distributed = registry_subparsers.add_parser(
        "distributed-inspect",
        help="Inspect distributed registry topology.",
        description="Inspect distributed registry state from a Sutarti runtime endpoint. "
                    "Supports standalone chorais-web, sutarti, and mesh deployments.",
    )
    registry_distributed.add_argument(
        "--endpoint",
        default="http://localhost:8080",
        help="Remote endpoint URL (default: http://localhost:8080)",
    )
    registry_distributed.add_argument(
        "--node",
        help="Specific node ID to inspect (optional)",
    )
    registry_distributed.add_argument(
        "--mesh",
        help="Mesh name to inspect (optional)",
    )

    registry_consistency = registry_subparsers.add_parser(
        "check-consistency",
        help="Check registry consistency.",
        description="Check registry consistency across namespaces (stdlib, workspace, plugins). "
                    "Validates namespace collisions, version conflicts, governance metadata, "
                    "stdlib immutability, and provenance chains.",
    )
    
    registry_query = registry_subparsers.add_parser(
        "query",
        help="Query registry entries with filters.",
        description="Query registry entries with support for pattern matching, namespace filtering, "
                    "type filtering, version filtering, governance metadata filtering, "
                    "and provenance filtering. Supports regex patterns with --regex flag.",
    )
    registry_query.add_argument(
        "pattern",
        nargs="?",
        default="",
        help="Pattern to match against entry keys (supports regex with --regex)",
    )
    registry_query.add_argument(
        "--namespace",
        help="Filter by namespace (stdlib, workspace, plugins)",
    )
    registry_query.add_argument(
        "--type",
        help="Filter by entry type (persona, pipe, cluster, etc.)",
    )
    registry_query.add_argument(
        "--version",
        help="Filter by version (e.g., 1.0.0)",
    )
    registry_query.add_argument(
        "--governance",
        help="Filter by governance posture or metadata",
    )
    registry_query.add_argument(
        "--provenance",
        help="Filter by provenance hash or chain",
    )
    registry_query.add_argument(
        "--regex",
        action="store_true",
        help="Use regex pattern matching (instead of substring match)",
    )

    governance_parser = subparsers.add_parser(
        "governance",
        help="Governance and security operations.",
        description="Inspect, analyze, and manage governance posture. View defaults, apply policies, and validate security.",
    )
    governance_subparsers = governance_parser.add_subparsers(dest="governance_command", required=True)

    governance_analyze = governance_subparsers.add_parser(
        "analyze",
        help="Analyze governance and security posture for a chord file.",
        description="Analyze governance metadata and security policies for a chord file. "
                    "Shows compliance with governance profiles and security constraints.",
    )
    governance_analyze.add_argument("path", help="Path to the .chord source file")
    governance_analyze.add_argument("--verbose", action="store_true", help="Verbose output")
    
    governance_summary = governance_subparsers.add_parser(
        "summary",
        help="Show current active governance posture and policies.",
        description="Display the active governance posture, policies, and provenance chain. "
                    "Deterministic JSON output shows current security context.",
    )
    
    governance_defaults = governance_subparsers.add_parser(
        "defaults",
        help="Show default governance profiles from registry.",
        description="Display default governance profiles for stdlib, workspace, and plugins. "
                    "Shows what governance postures are applied by default to each namespace.",
    )
    
    governance_inspect = governance_subparsers.add_parser(
        "inspect",
        help="Inspect a governance profile file.",
        description="Load and validate a governance profile file (YAML or JSON). "
                    "Shows posture, policies, and metadata from the profile.",
    )
    governance_inspect.add_argument(
        "path",
        help="Path to governance profile file (YAML or JSON)",
    )

    # New Phase 8B.8: Governance compliance, drift, SLO, and dashboard subcommands
    governance_compliance = governance_subparsers.add_parser(
        "compliance",
        help="Check compliance status against governance policies.",
        description="Analyze current execution against active governance policies. "
                    "Shows which policies are met, which are at risk, and provides remediation guidance.",
    )
    governance_compliance.add_argument(
        "--namespace",
        help="Specific namespace to check (default: all active namespaces)",
    )
    governance_compliance.add_argument(
        "--strict",
        action="store_true",
        help="Fail on any policy violation",
    )

    governance_drift = governance_subparsers.add_parser(
        "drift",
        help="Detect governance policy drift.",
        description="Compare current governance state against recorded baseline. "
                    "Identifies unintended changes to security policies and access controls.",
    )
    governance_drift.add_argument(
        "--baseline-envelope",
        help="Path to baseline governance envelope for comparison",
    )
    governance_drift.add_argument(
        "--output-diff",
        help="Save drift analysis as diff format",
    )

    governance_slo = governance_subparsers.add_parser(
        "slo",
        help="Display SLO (Service Level Objective) status.",
        description="Show SLO compliance for governance policies. "
                    "Displays error budgets, violation rates, and remediation status.",
    )
    governance_slo.add_argument(
        "--metric",
        choices=["policy_violations", "audit_lag", "remediation_time", "all"],
        default="all",
        help="Specific SLO metric to display",
    )

    governance_dashboard = governance_subparsers.add_parser(
        "dashboard",
        help="Show comprehensive governance dashboard.",
        description="Unified view of governance posture, compliance, drift, and SLO metrics. "
                    "Deterministic JSON output for monitoring integration.",
    )
    governance_dashboard.add_argument(
        "--format",
        choices=["json", "yaml", "text", "html"],
        default="json",
        help="Dashboard output format",
    )
    governance_dashboard.add_argument(
        "--include-trends",
        action="store_true",
        help="Include historical trend data in dashboard",
    )

    governance_runtime = governance_subparsers.add_parser(
        "runtime",
        help="Show runtime governance metadata from an execution envelope.",
        description="Load an execution envelope and show governance posture, requirements, "
                    "forbids, compatibility, and drift events.",
    )
    governance_runtime.add_argument(
        "envelope",
        help="Path to execution envelope JSON file",
    )
    governance_runtime.add_argument(
        "--posture",
        action="store_true",
        help="Show governance posture",
    )
    governance_runtime.add_argument(
        "--requirements",
        action="store_true",
        help="Show governance requirements",
    )
    governance_runtime.add_argument(
        "--forbids",
        action="store_true",
        help="Show governance forbids",
    )
    governance_runtime.add_argument(
        "--compatibility",
        action="store_true",
        help="Show governance compatibility",
    )
    governance_runtime.add_argument(
        "--drift",
        action="store_true",
        help="Show governance drift events",
    )

    # M.4 S7: ADR-0092 Mode B — Chorais Cognition Mode (R7/R8).
    register_cognition_subcommand(subparsers)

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

    # Standalone Presence Admin UI command (HITL-2)
    presence_parser = subparsers.add_parser(
        "presence",
        help="Start standalone Presence Admin UI with live observability dashboards.",
        description="Start a dedicated frontend webserver for Presence Admin UI with live data from Sutarti runtime.",
    )
    presence_parser.add_argument(
        "--endpoint",
        default="http://localhost:8080",
        help="Backend endpoint for Sutarti runtime (default: http://localhost:8080)",
    )
    presence_parser.add_argument(
        "--host",
        default="127.0.0.1",
        help="Host to bind presence admin UI to (default: 127.0.0.1)",
    )
    presence_parser.add_argument(
        "--port",
        type=int,
        default=5173,
        help="Port to listen on for presence UI (default: 5173)",
    )
    presence_parser.add_argument(
        "--mode",
        choices=["dev", "preview"],
        default="preview",
        help="UI server mode: dev (SvelteKit dev) or preview (static) (default: preview)",
    )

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
    from chorais.cli.envelope_io import EnvelopeIO
    
    # Load envelope from file if specified
    if getattr(args, "envelope_file", None):
        try:
            envelope = EnvelopeIO.load_envelope(args.envelope_file)
        except Exception as exc:
            print(json.dumps({"error": f"Failed to load envelope: {exc}"}, indent=2))
            return 1
    else:
        envelope = _decode_observability_envelope(getattr(args, "envelope", "{}"))
    
    # Load reference envelope if specified
    if getattr(args, "reference_envelope_file", None):
        try:
            reference_envelope = EnvelopeIO.load_envelope(args.reference_envelope_file)
        except Exception as exc:
            print(json.dumps({"error": f"Failed to load reference envelope: {exc}"}, indent=2))
            return 1
    else:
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

    # Phase 8B.6: Initialize versioning context
    from chorais.cli.versioning_integration import (
        CLIVersioningIntegration,
        CLIVersionedCommand,
    )
    from chorais.cli.versioning import CLIVersionContext
    from chorais.cli.cli_output_wrapper import CLIOutputWrapper
    
    version_context = CLIVersioningIntegration.create_version_context(args)
    output_wrapper = CLIVersioningIntegration.create_output_wrapper(args, cli_name="chorais")
    CLIVersioningIntegration.apply_color_settings(args)

    # Ensure stdlib registry is available for commands that need it
    commands_needing_stdlib = {
        "run", "debug", "registry", "governance", "trace", 
        "profile", "distributed", "replay", "determinism", "lineage"
    }
    if getattr(args, "command", None) in commands_needing_stdlib:
        _ensure_stdlib_registry_available()

    try:
        if args.command == "run":
            from chorais.cli.envelope_io import EnvelopeIO
            from chorais.natos.natos_envelope import NatosEnvelopeType
            
            # Phase I.5: Runtime hydration pipeline path (new/replay/golden).
            mode = getattr(args, "mode", "new")
            envelope_in = getattr(args, "envelope_in", None)
            replay_golden = bool(getattr(args, "replay_golden_validate", False))
            if mode == "replay" or envelope_in or replay_golden:
                from chorais.cli.runtime_cli import (
                    ReplayEligibilityError,
                    RuntimeCliError,
                    build_runtime_cli_output,
                    format_output,
                )
                from chorais.runtime.errors import TypedRuntimeError
                try:
                    output = build_runtime_cli_output(
                        str(args.path),
                        mode=mode,
                        envelope_in=envelope_in,
                        run_id=version_context.execution_id,
                        include_golden=replay_golden,
                    )
                except (RuntimeCliError, ReplayEligibilityError) as exc:
                    print(json.dumps({"error": str(exc)}, indent=2), file=sys.stderr)
                    return 1
                except TypedRuntimeError as exc:
                    # MVP-R1 (F31): typed hydration/validation failures surface
                    # as clean JSON errors on the replay pathway — no traceback
                    # leak; fail-closed classifications are preserved.
                    print(json.dumps({"error": str(exc)}, indent=2), file=sys.stderr)
                    return 1
                # Ratified precedence (CLI option C): per-command --output,
                # then the global --output-format, then the json default.
                output_format = _resolve_run_output_format(args)
                if output_format == "text":
                    # Concise genuine-text envelope summary; no declared-output
                    # carriage exists on this hydration/validation pathway (H4-D7).
                    print(_render_runtime_pipeline_text(output))
                else:
                    try:
                        print(format_output(output, output_format))
                    except (RuntimeError, ValueError) as exc:
                        # Fail-explicit (WS3-D-H4 gate H4-5): no silent format
                        # substitution on the replay pathway either.
                        print(json.dumps({"error": str(exc)}, indent=2), file=sys.stderr)
                        return 1
                if args.envelope_out:
                    EnvelopeIO.save_envelope(output["envelope"], args.envelope_out)
                return 0
            
            result = run_chord_file(args.path, encoding=args.encoding)
            result_dict = to_canonical_dict(result)

            # Truthful envelope classification (ALPHA-DEMO:4 FAT-1): a failed
            # runtime result must be labelled runtime.error and must fail the
            # command, not exit 0 under a runtime.success envelope.
            runtime_status = str(result_dict.get("status") or "")
            envelope_type = (
                NatosEnvelopeType.RUNTIME_SUCCESS
                if runtime_status != "error"
                else NatosEnvelopeType.RUNTIME_ERROR
            )

            # Phase 8B.6: Create NatosEnvelope output with versioning
            envelope_output = {
                "envelope_version": version_context.envelope_version,
                "envelope_type": envelope_type.value,
                "execution_id": version_context.execution_id,
                "namespace": version_context.namespace,
                "trace_id": version_context.trace_id,
                "runtime_result": result_dict,
                "source_file": str(args.path),
            }

            # WS3-D D5 (addendum WS3-D-OUTPUT-01): additive declared-outputs
            # carriage on the ENVELOPE — never inside the frozen
            # ``runtime_result``. Structured values preserve their types;
            # refused values are never disclosed (they cannot resolve).
            declared_presentation: dict[str, Any] | None = None
            envelope_outputs = _envelope_declared_outputs(
                str(args.path), args.encoding, result_dict
            )
            if envelope_outputs is not None:
                envelope_output["outputs"] = envelope_outputs["resolved"]
                if envelope_outputs["failures"]:
                    envelope_output["outputs_failures"] = envelope_outputs["failures"]
                declared_presentation = envelope_outputs

            # Print result — ratified precedence (CLI option C): per-command
            # --output, then the global --output-format, then the json default.
            output_format = _resolve_run_output_format(args)
            if output_format == 'text':
                # T2 (ratification Q3): expanded OUTPUTS block plus concise
                # envelope summary; summary-only when no outputs are declared
                # (OUT-BLOCK-4). Consumes the canonical resolved output — no
                # independent re-resolution.
                _print_run_text(
                    envelope_output,
                    declared_presentation or {"names": [], "resolved": {}, "failures": {}},
                    runtime_status,
                )
            elif output_format == 'yaml':
                try:
                    import yaml
                    print(yaml.dump(envelope_output, default_flow_style=False, sort_keys=True))
                except ImportError as exc:
                    # Fail-explicit (WS3-D-H4 gate H4-4 / CLI-A09): an
                    # explicitly requested format that cannot be produced must
                    # never silently substitute JSON.
                    print(
                        json.dumps(
                            {
                                "error": "YAML output requested but PyYAML is "
                                "not installed; install pyyaml or select a "
                                "supported output format"
                            },
                            indent=2,
                        ),
                        file=sys.stderr,
                    )
                    return 1
            else:
                print(json.dumps(envelope_output, sort_keys=True, indent=2))
            
            
            # Extract and save trace if requested
            if args.trace_output:
                try:
                    # Try to extract trace from result
                    trace = None
                    if isinstance(result, dict) and "trace" in result:
                        trace = result["trace"]
                    elif isinstance(result_dict, dict) and "trace" in result_dict:
                        trace = result_dict["trace"]
                    
                    if trace is None:
                        print(json.dumps({"error": f"No trace found in execution result"}, indent=2), file=sys.stderr)
                        return 1
                    
                    # Save trace as deterministic JSON
                    trace_data = {
                        "trace": trace,
                        "source": str(args.path),
                        "execution_mode": "run",
                    }
                    EnvelopeIO.save_envelope(trace_data, args.trace_output)
                except IOError as e:
                    error_msg = f"Failed to save trace to {args.trace_output}: {e}"
                    print(json.dumps({"error": error_msg}, indent=2), file=sys.stderr)
                    return 1
            
            # Save envelope if requested
            if args.envelope_out:
                # MVP-R1 (CON01..CON05): the saved envelope carries the
                # replay-eligibility metadata FLAT at the top level, derived
                # from actual accepted execution evidence — never fabricated.
                envelope: dict[str, Any] = {
                    "execution_result": result_dict,
                    "metadata": {
                        "source": args.path,
                        "execution_mode": "run",
                    }
                }
                envelope.update(
                    _envelope_replay_metadata(
                        str(args.path),
                        args.encoding,
                        result_dict,
                        version_context.execution_id,
                    )
                )
                EnvelopeIO.save_envelope(envelope, args.envelope_out)
            
            return 1 if runtime_status == "error" else 0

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
            runtime_flags = [
                bool(getattr(args, f, False))
                for f in ("hydration", "validation", "envelope", "replay", "drift")
            ]
            if any(runtime_flags):
                from chorais.cli.runtime_cli import (
                    RuntimeCliError,
                    build_debug_output,
                    format_output,
                    load_envelope_dict,
                )
                try:
                    envelope_dict = load_envelope_dict(str(args.assembly_or_chorus))
                except RuntimeCliError as exc:
                    print(json.dumps({"error": str(exc)}, indent=2), file=sys.stderr)
                    return 1
                output = build_debug_output(
                    envelope_dict,
                    hydration=bool(getattr(args, "hydration", False)),
                    validation=bool(getattr(args, "validation", False)),
                    envelope=bool(getattr(args, "envelope", False)),
                    replay=bool(getattr(args, "replay", False)),
                    drift=bool(getattr(args, "drift", False)),
                )
                print(format_output(output, getattr(args, "output_format", "json")))
                return 0
            try:
                return run_debug_cli(
                    assembly_or_chorus=str(args.assembly_or_chorus),
                    fmt=str(args.debug_format),
                    command=args.cmd,
                    replay_trace=args.replay_trace,
                    trace_output=getattr(args, "trace_output", None),
                )
            except (ValueError, FileNotFoundError, json.JSONDecodeError) as exc:
                print(json.dumps({"error": str(exc)}, indent=2), file=sys.stderr)
                return 1

        if args.command == "trace":
            from chorais.cli.envelope_io import EnvelopeIO
            
            event_flags = [
                bool(getattr(args, f, False))
                for f in (
                    "hydration_events",
                    "validation_events",
                    "envelope_events",
                    "replay_events",
                    "drift_events",
                )
            ]
            if any(event_flags):
                from chorais.cli.runtime_cli import (
                    RuntimeCliError,
                    build_trace_output,
                    format_output,
                    load_envelope_dict,
                )
                try:
                    if getattr(args, "envelope_file", None):
                        envelope_dict = load_envelope_dict(args.envelope_file)
                    else:
                        envelope_arg = getattr(args, "envelope", "{}")
                        if isinstance(envelope_arg, str) and Path(envelope_arg).exists():
                            envelope_dict = load_envelope_dict(envelope_arg)
                        else:
                            envelope_dict = _decode_observability_envelope(envelope_arg)
                except (RuntimeCliError, ValueError) as exc:
                    print(json.dumps({"error": str(exc)}, indent=2), file=sys.stderr)
                    return 1
                output = build_trace_output(
                    envelope_dict,
                    hydration_events=bool(getattr(args, "hydration_events", False)),
                    validation_events=bool(getattr(args, "validation_events", False)),
                    envelope_events=bool(getattr(args, "envelope_events", False)),
                    replay_events=bool(getattr(args, "replay_events", False)),
                    drift_events=bool(getattr(args, "drift_events", False)),
                )
                print(format_output(output, getattr(args, "output_format", "json")))
                return 0
            
            trace_filters = _collect_observability_filters(args)
            trace_filters["view"] = str(args.trace_command)
            
            # Load envelope from file if specified
            if getattr(args, "envelope_file", None):
                try:
                    envelope = EnvelopeIO.load_envelope(args.envelope_file)
                except Exception as exc:
                    print(json.dumps({"error": f"Failed to load envelope: {exc}"}, indent=2))
                    return 1
            else:
                envelope = _decode_observability_envelope(getattr(args, "envelope", "{}"))
            
            # Load reference envelope if specified
            if getattr(args, "reference_envelope_file", None):
                try:
                    reference_envelope = EnvelopeIO.load_envelope(args.reference_envelope_file)
                except Exception as exc:
                    print(json.dumps({"error": f"Failed to load reference envelope: {exc}"}, indent=2))
                    return 1
            else:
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
            from chorais.cli.registry_loader import load_registry
            
            if args.registry_command == "inspect":
                try:
                    # Load full registry (stdlib + workspace + plugins)
                    loader = load_registry(workspace_roots=[str(Path.cwd())])
                    
                    # Build inspection result
                    all_entries = loader.get_all_entries()
                    entries_by_namespace = {}
                    for namespace in {"stdlib", "workspace", "plugins"}:
                        ns_entries = loader.get_entries_by_namespace(namespace)
                        if ns_entries:
                            entries_by_namespace[namespace] = [e.to_dict() for e in ns_entries]
                    
                    result = {
                        "registry_type": "local",
                        "total_entries": len(all_entries),
                        "summary": loader.get_summary(),
                        "entries_by_namespace": entries_by_namespace,
                    }
                    print(json.dumps(result, indent=2, sort_keys=True))
                    return 0
                except Exception as exc:
                    result = {
                        "error": str(exc),
                        "status": "failed",
                        "registry_type": "local",
                    }
                    print(json.dumps(result, indent=2, sort_keys=True), file=sys.stderr)
                    return 1
            
            if args.registry_command == "distributed-inspect":
                # HTTP client is scoped to the distributed command; httpx is a
                # declared dependency (requests was undeclared and broke local
                # registry subcommands at import time).
                import httpx
                from urllib.parse import urljoin

                # Connect to remote endpoint and inspect distributed registry
                endpoint = args.endpoint or "http://localhost:8080"
                node_id = getattr(args, "node", None)
                mesh_name = getattr(args, "mesh", None)

                try:
                    # Try to get distributed registry info from endpoint
                    url = urljoin(endpoint, "/api/registry/distributed")
                    response = httpx.get(url, timeout=5)
                    response.raise_for_status()
                    result = response.json()
                    
                    # Add request parameters for context
                    result["requested_endpoint"] = endpoint
                    if node_id:
                        result["requested_node"] = node_id
                    if mesh_name:
                        result["requested_mesh"] = mesh_name
                    
                    print(json.dumps(result, indent=2, sort_keys=True))
                    return 0
                except Exception as exc:
                    result = {
                        "error": str(exc),
                        "endpoint": endpoint,
                        "status": "unreachable",
                    }
                    print(json.dumps(result, indent=2, sort_keys=True))
                    return 1
            
            if args.registry_command == "check-consistency":
                try:
                    # Load full registry and check consistency
                    loader = load_registry(workspace_roots=[str(Path.cwd())])
                    
                    # Run consistency checks
                    consistency_report = loader.validate_consistency()
                    
                    result = {
                        "registry_type": "local",
                        "consistency_report": consistency_report,
                        "summary": loader.get_summary(),
                    }
                    print(json.dumps(result, indent=2, sort_keys=True))
                    return 0 if consistency_report.get("is_consistent", False) else 1
                except Exception as exc:
                    result = {
                        "error": str(exc),
                        "status": "failed",
                        "registry_type": "local",
                    }
                    print(json.dumps(result, indent=2, sort_keys=True), file=sys.stderr)
                    return 1
            
            if args.registry_command == "query":
                try:
                    # Load full registry and query entries
                    loader = load_registry(workspace_roots=[str(Path.cwd())])
                    
                    # Get filter parameters
                    pattern = getattr(args, "pattern", "")
                    namespace = getattr(args, "namespace", None)
                    type_name = getattr(args, "type", None)
                    version = getattr(args, "version", None)
                    governance = getattr(args, "governance", None)
                    provenance = getattr(args, "provenance", None)
                    regex_mode = getattr(args, "regex", False)
                    
                    # Execute query
                    entries = loader.query(
                        pattern=pattern if pattern else None,
                        namespace=namespace,
                        type_name=type_name,
                        version=version,
                        governance=governance,
                        provenance=provenance,
                        regex=regex_mode,
                    )
                    
                    result = {
                        "query_params": {
                            "pattern": pattern,
                            "namespace": namespace,
                            "type": type_name,
                            "version": version,
                            "governance": governance,
                            "provenance": provenance,
                            "regex": regex_mode,
                        },
                        "total_results": len(entries),
                        "entries": [e.to_dict() for e in entries],
                    }
                    print(json.dumps(result, indent=2, sort_keys=True))
                    return 0
                except Exception as exc:
                    result = {
                        "error": str(exc),
                        "status": "failed",
                        "query_params": {
                            "pattern": getattr(args, "pattern", ""),
                            "namespace": getattr(args, "namespace", None),
                        },
                    }
                    print(json.dumps(result, indent=2, sort_keys=True), file=sys.stderr)
                    return 1

        if args.command == "governance":
            from chorais.cli.governance_utils import GovernanceInspector, GovernanceDefaults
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
            
            if args.governance_command == "summary":
                inspector = GovernanceInspector()
                summary = inspector.get_governance_summary()
                print(json.dumps(summary, indent=2, sort_keys=True))
                return 0
            
            if args.governance_command == "defaults":
                defaults = GovernanceDefaults.get_defaults()
                print(json.dumps(defaults, indent=2, sort_keys=True))
                return 0
            
            if args.governance_command == "inspect":
                inspector = GovernanceInspector()
                profile = inspector.get_governance_profile(args.path)
                print(json.dumps(profile, indent=2, sort_keys=True))
                return 0 if profile.get("status") == "loaded" else 1

            # Phase 8B.8: New governance subcommands
            if args.governance_command == "compliance":
                inspector = GovernanceInspector()
                compliance_report = inspector.check_compliance(
                    namespace=getattr(args, "namespace", None),
                    strict=bool(getattr(args, "strict", False)),
                )
                print(json.dumps(compliance_report, indent=2, sort_keys=True))
                return 0 if compliance_report.get("status") == "compliant" else 1
            
            if args.governance_command == "drift":
                inspector = GovernanceInspector()
                drift_report = inspector.detect_drift(
                    baseline_envelope=getattr(args, "baseline_envelope", None),
                    output_diff=getattr(args, "output_diff", None),
                )
                print(json.dumps(drift_report, indent=2, sort_keys=True))
                return 0 if not drift_report.get("has_drift", True) else 1
            
            if args.governance_command == "slo":
                inspector = GovernanceInspector()
                slo_status = inspector.get_slo_status(
                    metric=getattr(args, "metric", "all"),
                )
                print(json.dumps(slo_status, indent=2, sort_keys=True))
                return 0
            
            if args.governance_command == "dashboard":
                inspector = GovernanceInspector()
                dashboard = inspector.get_governance_dashboard(
                    format=getattr(args, "format", "json"),
                    include_trends=bool(getattr(args, "include_trends", False)),
                )
                if getattr(args, "format", "json") == "json":
                    print(json.dumps(dashboard, indent=2, sort_keys=True))
                else:
                    print(dashboard)
                return 0

            if args.governance_command == "runtime":
                from chorais.cli.runtime_cli import (
                    RuntimeCliError,
                    build_governance_output,
                    format_output,
                    load_envelope_dict,
                )
                try:
                    envelope_dict = load_envelope_dict(str(args.envelope))
                except RuntimeCliError as exc:
                    print(json.dumps({"error": str(exc)}, indent=2), file=sys.stderr)
                    return 1
                output = build_governance_output(
                    envelope_dict,
                    posture=bool(getattr(args, "posture", False)),
                    requirements=bool(getattr(args, "requirements", False)),
                    forbids=bool(getattr(args, "forbids", False)),
                    compatibility=bool(getattr(args, "compatibility", False)),
                    drift=bool(getattr(args, "drift", False)),
                )
                print(format_output(output, getattr(args, "output_format", "json")))
                return 0

        if args.command == "cognition":
            from chorais.cli.cognition_integration import handle_cognition_command

            return handle_cognition_command(args, version_context=version_context)

        if args.command == "abyss":
            from chorais.cli.abyss_client import AbyssClient, AbyssStorageError
            
            client = AbyssClient()
            
            if args.abyss_command == "store":
                try:
                    result = client.store_object(
                        file_path=str(args.file),
                        namespace=str(args.namespace),
                        object_type=str(getattr(args, "type", "object")),
                        name=getattr(args, "name", None),
                        folder=str(getattr(args, "folder", "default")),
                    )
                    print(json.dumps(result, indent=2, sort_keys=True))
                    return 0 if result.get("status") == "stored" else 1
                except AbyssStorageError as e:
                    print(json.dumps({"error": str(e), "status": "error"}, indent=2))
                    return 1
            
            if args.abyss_command == "get":
                try:
                    result = client.get_object(
                        ref=str(args.ref),
                        version=getattr(args, "version", None),
                        output_file=getattr(args, "output", None),
                        wrap_envelope=bool(getattr(args, "envelope", False)),
                    )
                    if getattr(args, "output", None):
                        print(json.dumps({"status": "retrieved", "file": getattr(args, "output")}, indent=2))
                    else:
                        print(result)
                    return 0 if result.get("status") == "retrieved" else 1
                except AbyssStorageError as e:
                    print(json.dumps({"error": str(e), "status": "error"}, indent=2))
                    return 1
            
            if args.abyss_command == "list":
                try:
                    results = client.list_objects(
                        namespace=str(args.namespace),
                        folder=getattr(args, "folder", None),
                        object_type=getattr(args, "type", None),
                        recursive=bool(getattr(args, "recursive", False)),
                        format=str(getattr(args, "format", "json")),
                    )
                    if isinstance(results, str):
                        print(results)
                    else:
                        print(json.dumps(results, indent=2, sort_keys=True))
                    return 0
                except AbyssStorageError as e:
                    print(json.dumps({"error": str(e), "status": "error"}, indent=2))
                    return 1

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
            from chorais.web import run_unified_web
            
            try:
                run_unified_web(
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

        if args.command == "presence":
            from chorais.cli.presence_runner import PresenceRunner
            
            try:
                runner = PresenceRunner(
                    endpoint=args.endpoint,
                    host=args.host,
                    port=args.port,
                    mode=args.mode,
                )
                runner.run()
                return 0
            except KeyboardInterrupt:
                print("\nShutdown requested.")
                return 0
            except Exception as e:
                err.error(f"[chorais.presence_error] {e}")
                return 1

        parser.print_help()
        return 2
    except (ChordIngestionError, ChordRuntimeError) as exc:
        # Output canonical MCP error JSON for runtime/ingestion errors
        error_json = format_cli_error_output(
            exc,
            stage_id="cli.chord_runtime",
            context={"error_type": type(exc).__name__}
        )
        print(error_json)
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
        # Output canonical MCP error JSON for value errors
        error_json = format_cli_error_output(
            exc,
            stage_id="cli.validation",
            context={"error_type": "ValueError"}
        )
        print(error_json)
        return 1
    except WorkspaceAssetValidationError as exc:
        # Output canonical MCP error JSON for workspace errors
        error_json = format_cli_error_output(
            exc,
            stage_id="cli.workspace_validation",
            context={"error_type": "WorkspaceAssetValidationError"}
        )
        print(error_json)
        return 1
    except (ScenaIntegrationError, ChordValidationTransportError) as exc:
        # Output canonical MCP error JSON for scena/chord errors
        error_json = format_cli_error_output(
            exc,
            stage_id="cli.scena_validation" if isinstance(exc, ScenaIntegrationError) else "cli.chord_validation",
            context={"error_type": type(exc).__name__}
        )
        print(error_json)
        return 1
    except OSError as exc:
        # Output canonical MCP error JSON for IO errors
        error_json = format_cli_error_output(
            exc,
            stage_id="cli.io",
            context={"error_type": "OSError"}
        )
        print(error_json)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
