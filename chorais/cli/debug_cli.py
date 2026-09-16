from __future__ import annotations

import hashlib
import json
import shlex
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Mapping, Sequence

from chord.bootstrap.chord_to_scena import chord_to_scena
from chord.bootstrap.run_chord import run_chord_source
from chord.pipeline_v2 import compile_scena_ir_v2
from chorais.runtime.runtime_classes import RuntimeTraceEvent, to_canonical_dict
from chorais.runtime.runtime_debugger_v1 import (
    Breakpoint,
    BreakpointHit,
    DebuggerPaneBundle,
    EnvelopeDiffEntry,
    EnvelopeInspectionReport,
    ReplayAlignmentReport,
    RuntimeDebuggerSessionV1,
    SnapshotRecord,
)


_CANONICAL_LANE_ORDER: tuple[str, ...] = (
    "partition",
    "lease",
    "commit",
    "reconcile",
    "replay_collector",
    "distributed_error_reconcile",
)


def _canonical(value: object) -> object:
    if isinstance(value, Mapping):
        return to_canonical_dict({"value": dict(value)})["value"]
    return to_canonical_dict({"value": value})["value"]


def _stable_json(value: object) -> str:
    return json.dumps(_canonical(value), sort_keys=True, indent=2)


def _stable_digest(value: object) -> str:
    canonical = _canonical(value)
    raw = json.dumps(canonical, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


@dataclass(slots=True)
class RenderConfig:
    fmt: str = "table"


class OutputRenderer:
    def __init__(self, config: RenderConfig) -> None:
        self._config = config

    def set_format(self, fmt: str) -> None:
        self._config.fmt = fmt

    def render(self, rows: Sequence[Mapping[str, object]] | Mapping[str, object], *, title: str | None = None) -> str:
        if isinstance(rows, Mapping):
            payload = _canonical(rows)
            if self._config.fmt == "json":
                return json.dumps(payload, sort_keys=True, indent=2)
            if self._config.fmt == "ndjson":
                return json.dumps(payload, sort_keys=True)
            return self._render_kv_table(payload if isinstance(payload, Mapping) else {"value": payload}, title=title)

        canonical_rows = [_canonical(item) for item in rows]
        if self._config.fmt == "json":
            return json.dumps(canonical_rows, sort_keys=True, indent=2)
        if self._config.fmt == "ndjson":
            return "\n".join(json.dumps(item, sort_keys=True) for item in canonical_rows)
        return self._render_rows_table(canonical_rows, title=title)

    def _render_rows_table(self, rows: Sequence[object], *, title: str | None = None) -> str:
        dict_rows = [item for item in rows if isinstance(item, Mapping)]
        if not dict_rows:
            return (title + "\n" if title else "") + "<empty>"

        columns = sorted({str(key) for row in dict_rows for key in row.keys()})
        widths = {col: len(col) for col in columns}
        normalized: list[dict[str, str]] = []

        for row in dict_rows:
            text_row: dict[str, str] = {}
            for col in columns:
                value = row.get(col)
                text = self._cell(value)
                text_row[col] = text
                widths[col] = max(widths[col], len(text))
            normalized.append(text_row)

        header = " | ".join(col.ljust(widths[col]) for col in columns)
        divider = "-+-".join("-" * widths[col] for col in columns)
        body = [" | ".join(item[col].ljust(widths[col]) for col in columns) for item in normalized]

        out: list[str] = []
        if title:
            out.append(title)
        out.append(header)
        out.append(divider)
        out.extend(body)
        return "\n".join(out)

    def _render_kv_table(self, payload: Mapping[str, object], *, title: str | None = None) -> str:
        rows = [{"field": key, "value": self._cell(payload[key])} for key in sorted(payload.keys())]
        return self._render_rows_table(rows, title=title)

    def _cell(self, value: object) -> str:
        if isinstance(value, (dict, list, tuple)):
            return json.dumps(_canonical(value), sort_keys=True)
        if value is None:
            return "null"
        return str(value)


@dataclass(slots=True)
class DebugCliSession:
    assembly: str
    session: RuntimeDebuggerSessionV1
    renderer: OutputRenderer
    format_config: RenderConfig
    latest_hits: list[BreakpointHit] = field(default_factory=list)


def build_debug_session(assembly_or_chorus: str, fmt: str) -> DebugCliSession:
    timeline, scena_envelope, runtime_envelope = _load_debug_artifacts(assembly_or_chorus)
    session = RuntimeDebuggerSessionV1(
        timeline=tuple(timeline),
        scena_evaluator_envelope=scena_envelope,
        evaluator_runtime_envelope=runtime_envelope,
    )
    session.dispatch("debug.start")
    cfg = RenderConfig(fmt=fmt)
    return DebugCliSession(
        assembly=assembly_or_chorus,
        session=session,
        renderer=OutputRenderer(cfg),
        format_config=cfg,
    )


def _save_trace_to_file(cli: DebugCliSession, trace_output: str) -> None:
    """Save trace from debugger session to file."""
    import sys
    from chorais.cli.envelope_io import EnvelopeIO
    
    try:
        # Extract trace events from session
        trace = cli.session.timeline if hasattr(cli.session, "timeline") else []
        
        if not trace:
            error_msg = f"No trace found in debug session"
            print(json.dumps({"error": error_msg}, indent=2), file=sys.stderr)
            return
        
        # Save trace as deterministic JSON
        trace_data = {
            "trace": trace,
            "source": cli.assembly,
            "execution_mode": "debug",
        }
        EnvelopeIO.save_envelope(trace_data, trace_output)
    except IOError as e:
        error_msg = f"Failed to save trace to {trace_output}: {e}"
        print(json.dumps({"error": error_msg}, indent=2), file=sys.stderr)


def run_debug_cli(
    *,
    assembly_or_chorus: str,
    fmt: str = "table",
    command: str | None = None,
    replay_trace: str | None = None,
    trace_output: str | None = None,
) -> int:
    if fmt not in {"table", "json", "ndjson"}:
        raise ValueError("debug format must be one of: table, json, ndjson")

    cli = build_debug_session(assembly_or_chorus, fmt)
    if replay_trace:
        _set_replay_trace(cli, replay_trace)

    if command:
        output = _dispatch_line(cli, command)
        if output:
            print(output)
        
        # Save trace if requested
        if trace_output:
            _save_trace_to_file(cli, trace_output)
        
        return 0

    print(_banner(cli))
    while True:
        try:
            line = input("debug> ").strip()
        except EOFError:
            line = "debug.quit"

        if not line:
            continue

        output = _dispatch_line(cli, line)
        if output:
            print(output)

        if line in {"debug.quit", "quit", "exit"}:
            break

    # Save trace if requested on exit
    if trace_output:
        _save_trace_to_file(cli, trace_output)

    return 0


def _banner(cli: DebugCliSession) -> str:
    payload = {
        "status": "active",
        "assembly": cli.assembly,
        "cursor_index": cli.session.cursor_index,
        "timeline_events": len(cli.session.timeline),
        "format": cli.format_config.fmt,
    }
    return cli.renderer.render(payload, title="Runtime Debugger CLI")


def _load_debug_artifacts(path_or_source: str) -> tuple[list[RuntimeTraceEvent], dict[str, object], dict[str, object]]:
    path = Path(path_or_source)

    if path.exists():
        if path.suffix == ".json":
            payload = json.loads(path.read_text(encoding="utf-8"))
            timeline, scena, runtime = _from_assembly_payload(payload)
            return timeline, scena, runtime

        source = path.read_text(encoding="utf-8")
        return _from_chord_source(source)

    return _from_chord_source(path_or_source)


def _from_chord_source(source: str) -> tuple[list[RuntimeTraceEvent], dict[str, object], dict[str, object]]:
    runtime = run_chord_source(source)
    timeline = [dict(event) for event in runtime.trace]
    try:
        scena_ir = chord_to_scena(source)
        compiled = compile_scena_ir_v2(scena_ir)
        return timeline, dict(compiled.scena_evaluator_envelope), dict(compiled.evaluator_runtime_envelope)
    except Exception:
        # Some chord inputs in examples do not include compiler-v2 metadata.
        # Fallback envelopes preserve deterministic debugger startup without mutating runtime semantics.
        return timeline, _fallback_scena_envelope(timeline), _fallback_runtime_envelope(timeline)


def _fallback_scena_envelope(timeline: Sequence[RuntimeTraceEvent]) -> dict[str, object]:
    stage_ids = sorted(
        {
            str(dict(event.get("metadata", {})).get("stage_id", ""))
            for event in timeline
            if str(dict(event.get("metadata", {})).get("stage_id", ""))
        }
    )
    return {
        "metadata": {
            "schema_version": "effective-ir-v2/unknown",
            "profile_id": "debug.cli.fallback",
            "routing_markers": {"entry_stage": stage_ids[0] if stage_ids else "runtime"},
            "determinism_markers": {"ordering_profile": "logical-time+event-id"},
            "persona": {"persona_id": "unknown", "scope": "runtime"},
            "capability": {"capability_id": "unknown", "provider_candidates": "unknown"},
            "distributed": {},
            "replay": {"schema": "replay-v2"},
        }
    }


def _fallback_runtime_envelope(timeline: Sequence[RuntimeTraceEvent]) -> dict[str, object]:
    distributed_keys = {
        "partition_key": "",
        "lease_key": "",
        "commit_key": "",
        "reconcile_key": "",
        "replay_collector": "",
    }
    for event in timeline:
        metadata = dict(event.get("metadata", {}))
        for key in sorted(distributed_keys.keys()):
            if not distributed_keys[key] and str(metadata.get(key, "")).strip():
                distributed_keys[key] = str(metadata.get(key, "")).strip()
    return {
        "metadata": {
            "determinism_profile": {
                "profile_id": "debug.cli.fallback",
                "ordering_profile": "logical-time+event-id",
                "canonicalization_version": "1.0",
                "semantic_digest": "fallback",
                "metadata_digest": "fallback",
            },
            "persona": {"persona_id": "unknown", "scope": "runtime"},
            "capability": {"capability_id": "unknown", "provider_candidates": "unknown"},
            "distributed": distributed_keys,
            "replay": {
                "schema": "replay-v2",
                "semantic_digest": "fallback",
                "ordering_digest": "fallback",
                "transition_vector_digest": "fallback",
            },
        },
        "execution_intent": {"transition_vector": []},
    }


def _from_assembly_payload(payload: object) -> tuple[list[RuntimeTraceEvent], dict[str, object], dict[str, object]]:
    if not isinstance(payload, Mapping):
        raise ValueError("debug assembly payload must be a mapping")

    timeline_raw = payload.get("timeline")
    scena_raw = payload.get("scena_evaluator_envelope")
    runtime_raw = payload.get("evaluator_runtime_envelope")

    if not isinstance(timeline_raw, list):
        raise ValueError("debug assembly payload missing list field: timeline")
    if not isinstance(scena_raw, Mapping):
        raise ValueError("debug assembly payload missing mapping field: scena_evaluator_envelope")
    if not isinstance(runtime_raw, Mapping):
        raise ValueError("debug assembly payload missing mapping field: evaluator_runtime_envelope")

    timeline: list[RuntimeTraceEvent] = []
    for item in timeline_raw:
        if not isinstance(item, Mapping):
            continue
        timeline.append(
            {
                "event_id": str(item.get("event_id", "")),
                "event_kind": str(item.get("event_kind", "")),
                "source": str(item.get("source", "runtime_loop")),
                "logical_time": int(item.get("logical_time", 0)),
                "metadata": dict(item.get("metadata", {})),
            }
        )
    if not timeline:
        raise ValueError("debug assembly timeline is empty")
    return timeline, dict(scena_raw), dict(runtime_raw)


def _dispatch_line(cli: DebugCliSession, line: str) -> str:
    tokens = shlex.split(line)
    if not tokens:
        return ""

    head = tokens[0]
    if head in {"help", "?"}:
        return _help(tokens[1:] if len(tokens) > 1 else [])
    if head in {"commands", "introspect"}:
        return _commands(cli)
    if head == "format":
        return _set_format(cli, tokens[1:] if len(tokens) > 1 else [])

    if head in {"quit", "exit", "debug.quit"}:
        cli.session.dispatch("debug.stop")
        return cli.renderer.render({"status": "terminated", "cursor_index": cli.session.cursor_index})
    if head == "debug.attach":
        return cli.renderer.render({"status": "attached", "session": _session_id(cli)})
    if head == "debug.detach":
        return cli.renderer.render({"status": "detached", "session": _session_id(cli)})

    if head in {"step", "step-in", "step-out", "step-over", "step-to-evaluator", "step-to-runtime", "step-to-distributed", "step-to-error"}:
        return _step(cli, head, tokens[1:])

    if head == "break":
        return _breakpoint_command(cli, tokens[1:])

    if head == "snapshot":
        return _snapshot_command(cli, tokens[1:])

    if head == "replay":
        return _replay_command(cli, tokens[1:])

    if head == "determinism":
        return _determinism_command(cli, tokens[1:])

    if head == "distributed":
        return _distributed_command(cli, tokens[1:])

    if head == "inspect":
        return _inspect_command(cli, tokens[1:])

    if head == "debug.start":
        idx = cli.session.dispatch("debug.start")
        return cli.renderer.render({"status": "active", "cursor_index": idx})

    return cli.renderer.render(
        {
            "code": "debug.cli.unknown_command",
            "message": f"Unknown command: {head}",
            "hint": "Type 'help' for available commands.",
        }
    )


def _session_id(cli: DebugCliSession) -> str:
    seed = {
        "assembly": cli.assembly,
        "timeline_events": len(cli.session.timeline),
        "cursor_index": cli.session.cursor_index,
        "replay_cursor": cli.session.replay_cursor,
        "format": cli.format_config.fmt,
    }
    return _stable_digest(seed)


def _help(args: Sequence[str]) -> str:
    command = args[0] if args else ""
    help_map = {
        "": {
            "usage": "step | break | snapshot | replay | determinism show | distributed | inspect | debug.quit",
            "note": "All command outputs are deterministic and format-aware.",
        },
        "step": {
            "usage": "step|step-in|step-out|step-over|step-to-evaluator|step-to-runtime|step-to-distributed|step-to-error [--allow-cross-mismatch]",
        },
        "break": {
            "usage": "break add <location> | break add --metadata k=v | break add --conditional k=v[,k=v] | break remove <id> | break list | break clear",
        },
        "snapshot": {"usage": "snapshot | snapshot show <id> | snapshot diff <id1> <id2>"},
        "replay": {"usage": "replay align <trace.json> | replay diff | replay drift"},
        "distributed": {"usage": "distributed lanes | distributed next | distributed diff"},
        "inspect": {"usage": "inspect envelope|evaluator|runtime|distributed|error"},
    }
    payload = help_map.get(command, {"usage": f"No help for command: {command}"})
    return _stable_json(payload)


def _commands(cli: DebugCliSession) -> str:
    rows = [
        {"command": "step", "kind": "stepping"},
        {"command": "step-in", "kind": "stepping"},
        {"command": "step-out", "kind": "stepping"},
        {"command": "step-over", "kind": "stepping"},
        {"command": "step-to-evaluator", "kind": "stepping"},
        {"command": "step-to-runtime", "kind": "stepping"},
        {"command": "step-to-distributed", "kind": "stepping"},
        {"command": "step-to-error", "kind": "stepping"},
        {"command": "break", "kind": "breakpoint"},
        {"command": "snapshot", "kind": "snapshot"},
        {"command": "replay", "kind": "replay"},
        {"command": "determinism show", "kind": "determinism"},
        {"command": "distributed", "kind": "distributed"},
        {"command": "inspect", "kind": "inspection"},
        {"command": "debug.attach", "kind": "session"},
        {"command": "debug.detach", "kind": "session"},
        {"command": "debug.quit", "kind": "session"},
    ]
    rows.sort(key=lambda item: (item["kind"], item["command"]))
    return cli.renderer.render(rows, title="Commands")


def _set_format(cli: DebugCliSession, args: Sequence[str]) -> str:
    if not args:
        return cli.renderer.render({"format": cli.format_config.fmt})
    fmt = args[0]
    if fmt not in {"table", "json", "ndjson"}:
        raise ValueError("format must be one of: table, json, ndjson")
    cli.format_config.fmt = fmt
    cli.renderer.set_format(fmt)
    return cli.renderer.render({"format": fmt})


def _step(cli: DebugCliSession, head: str, args: Sequence[str]) -> str:
    allow_cross = "--allow-cross-mismatch" in set(args)
    command_map = {
        "step": "debug.stepIn",
        "step-in": "debug.stepIn",
        "step-out": "debug.stepOut",
        "step-over": "debug.stepOver",
        "step-to-evaluator": "debug.stepToEvaluatorCall",
        "step-to-runtime": "debug.stepToRuntimeTransition",
        "step-to-distributed": "debug.stepToDistributedEvent",
        "step-to-error": "debug.stepToError",
    }
    index = int(cli.session.dispatch(command_map[head], {"allow_cross_mismatch": allow_cross}))
    event = cli.session.timeline[index]
    hits = list(cli.session.breakpoint_engine.matching_hits(event, index))
    cli.latest_hits = hits

    payload = {
        "cursor_index": index,
        "event_id": str(event.get("event_id", "")),
        "event_kind": str(event.get("event_kind", "")),
        "stage_id": str(dict(event.get("metadata", {})).get("stage_id", "")),
        "layer": str(dict(event.get("metadata", {})).get("layer", "")),
        "replay_cursor": cli.session.replay_cursor,
        "blocked_by_mismatch": bool(
            cli.session.blocked_mismatch_indices and (index + 1) in cli.session.blocked_mismatch_indices
        ),
        "breakpoint_hits": [hit.breakpoint_id for hit in hits],
    }
    return cli.renderer.render(payload, title="Step")


def _breakpoint_command(cli: DebugCliSession, args: Sequence[str]) -> str:
    if not args:
        raise ValueError("break command requires a subcommand")

    op = args[0]
    if op == "list":
        rows = []
        for bp in cli.session.breakpoint_engine.list():
            rows.append(
                {
                    "breakpoint_id": bp.breakpoint_id,
                    "kind": bp.kind,
                    "enabled": bp.enabled,
                    "selector": _breakpoint_selector(bp),
                }
            )
        rows.sort(key=lambda item: (item["kind"], item["breakpoint_id"]))
        return cli.renderer.render(rows, title="Breakpoints")

    if op == "clear":
        for bp in list(cli.session.breakpoint_engine.list()):
            cli.session.breakpoint_engine.remove(bp.breakpoint_id)
        return cli.renderer.render({"status": "cleared"})

    if op == "remove":
        if len(args) < 2:
            raise ValueError("break remove requires breakpoint id")
        cli.session.dispatch("debug.removeBreakpoint", {"breakpoint_id": args[1]})
        return cli.renderer.render({"status": "removed", "breakpoint_id": args[1]})

    if op == "add":
        payload = _parse_break_add_args(args[1:], cli)
        bp = cli.session.dispatch("debug.addBreakpoint", payload)
        if not isinstance(bp, Breakpoint):
            raise ValueError("failed to create breakpoint")
        return cli.renderer.render(
            {
                "status": "added",
                "breakpoint_id": bp.breakpoint_id,
                "kind": bp.kind,
                "selector": _breakpoint_selector(bp),
            }
        )

    raise ValueError(f"unsupported break subcommand: {op}")


def _parse_break_add_args(args: Sequence[str], cli: DebugCliSession) -> dict[str, object]:
    base: dict[str, object] = {
        "breakpoint_id": f"bp-{len(cli.session.breakpoint_engine.list()) + 1:03d}",
    }

    if not args:
        raise ValueError("break add requires a location or selector flag")

    if args[0] == "--metadata":
        if len(args) < 2 or "=" not in args[1]:
            raise ValueError("break add --metadata requires key=value")
        key, value = args[1].split("=", 1)
        base.update({"kind": "metadata", "metadata_path": key, "expected_value": value})
        return base

    if args[0] == "--conditional":
        if len(args) < 2:
            raise ValueError("break add --conditional requires expression")
        condition: dict[str, object] = {}
        for clause in args[1].split(","):
            if "=" not in clause:
                raise ValueError("conditional expression must be key=value pairs")
            key, value = clause.split("=", 1)
            condition[key] = value
        base.update({"kind": "conditional", "condition": condition})
        return base

    location = args[0]
    kind, stage_id, event_kind, error_family, error_code = _parse_break_location(location)
    base["kind"] = kind
    if stage_id:
        base["stage_id"] = stage_id
    if event_kind:
        base["event_kind"] = event_kind
    if error_family:
        base["error_family"] = error_family
    if error_code:
        base["error_code"] = error_code
    return base


def _parse_break_location(location: str) -> tuple[str, str | None, str | None, str | None, str | None]:
    kind = "runtime"
    stage_id: str | None = None
    event_kind: str | None = None
    error_family: str | None = None
    error_code: str | None = None

    prefix, _, remainder = location.partition(":")
    if prefix in {"scena", "ir", "effective", "evaluator", "runtime", "distributed", "error"}:
        if prefix == "effective":
            kind = "effective_ir"
        elif prefix == "error":
            kind = "error"
        else:
            kind = prefix
    else:
        remainder = location

    if kind in {"scena", "ir", "effective_ir"} and remainder:
        stage_id = remainder
    elif kind in {"evaluator", "runtime", "distributed"} and remainder:
        event_kind = remainder
    elif kind == "error" and remainder:
        if remainder.startswith("E-") and remainder.count("-") >= 2:
            error_code = remainder
        else:
            error_family = remainder

    return kind, stage_id, event_kind, error_family, error_code


def _breakpoint_selector(bp: Breakpoint) -> str:
    if bp.kind == "metadata":
        return f"{bp.metadata_path}={bp.expected_value}"
    if bp.kind == "conditional":
        pairs = [f"{k}={bp.condition[k]}" for k in sorted(bp.condition.keys())]
        return ",".join(pairs)
    if bp.kind == "error":
        return bp.error_code or bp.error_family or "error"
    if bp.stage_id:
        return bp.stage_id
    if bp.event_kind:
        return bp.event_kind
    return bp.kind


def _snapshot_command(cli: DebugCliSession, args: Sequence[str]) -> str:
    if not args:
        records = cli.session.dispatch("debug.captureSnapshot")
        if not isinstance(records, tuple):
            raise ValueError("snapshot capture failed")
        rows = [_snapshot_row(item) for item in records if isinstance(item, SnapshotRecord)]
        return cli.renderer.render(rows, title="Snapshots")

    op = args[0]
    if op == "show":
        if len(args) < 2:
            raise ValueError("snapshot show requires snapshot id")
        target = _find_snapshot(cli, args[1])
        return cli.renderer.render(_snapshot_row(target), title="Snapshot")

    if op == "diff":
        if len(args) < 3:
            raise ValueError("snapshot diff requires two snapshot ids")
        left = _find_snapshot(cli, args[1])
        right = _find_snapshot(cli, args[2])
        diffs = cli.session.replay_alignment_engine.diff_envelopes(
            left.payload if isinstance(left.payload, Mapping) else {"value": left.payload},
            right.payload if isinstance(right.payload, Mapping) else {"value": right.payload},
        )
        rows = [{"path": item.path, "left": item.left, "right": item.right} for item in diffs]
        return cli.renderer.render(rows, title="Snapshot Diff")

    raise ValueError(f"unsupported snapshot subcommand: {op}")


def _find_snapshot(cli: DebugCliSession, snapshot_id: str) -> SnapshotRecord:
    for item in cli.session.snapshots:
        if item.snapshot_id == snapshot_id:
            return item
    raise ValueError(f"snapshot not found: {snapshot_id}")


def _snapshot_row(item: SnapshotRecord) -> dict[str, object]:
    return {
        "snapshot_id": item.snapshot_id,
        "domain": item.domain,
        "event_index": item.event_index,
        "checkpoint_kind": item.checkpoint_kind,
        "digest": item.digest,
    }


def _replay_command(cli: DebugCliSession, args: Sequence[str]) -> str:
    if not args:
        raise ValueError("replay command requires a subcommand")

    op = args[0]
    if op == "align":
        if len(args) < 2:
            raise ValueError("replay align requires trace JSON path")
        _set_replay_trace(cli, args[1])
        report = cli.session.dispatch("debug.compareReplay")
        if not isinstance(report, ReplayAlignmentReport):
            raise ValueError("replay alignment failed")
        return cli.renderer.render(_replay_report_row(report), title="Replay Alignment")

    if op == "diff":
        diffs = cli.session.dispatch("debug.diffEnvelope")
        if not isinstance(diffs, tuple):
            raise ValueError("replay diff failed")
        rows = [{"path": item.path, "left": item.left, "right": item.right} for item in diffs if isinstance(item, EnvelopeDiffEntry)]
        return cli.renderer.render(rows, title="Replay Envelope Diff")

    if op == "drift":
        report = cli.session.dispatch("debug.compareReplay")
        if not isinstance(report, ReplayAlignmentReport):
            raise ValueError("replay drift failed")
        payload = {
            "ordering_drift": "ordering" in report.mismatch_domains,
            "metadata_drift": "metadata" in report.mismatch_domains,
            "replay_cursor_drift": "replay_cursor" in report.mismatch_domains,
            "distributed_drift": "distributed" in report.mismatch_domains,
            "error_chain_drift": "error_chain" in report.mismatch_domains,
            "mismatch_domains": list(report.mismatch_domains),
            "blocked_mismatch_indices": sorted(cli.session.blocked_mismatch_indices),
        }
        return cli.renderer.render(payload, title="Replay Drift")

    raise ValueError(f"unsupported replay subcommand: {op}")


def _set_replay_trace(cli: DebugCliSession, trace_path: str) -> None:
    payload = json.loads(Path(trace_path).read_text(encoding="utf-8"))
    if not isinstance(payload, list):
        raise ValueError("replay trace payload must be a JSON list")
    chain: list[dict[str, object]] = []
    for item in payload:
        if not isinstance(item, Mapping):
            continue
        chain.append(
            {
                "event_id": str(item.get("event_id", "")),
                "event_kind": str(item.get("event_kind", "")),
                "logical_time": int(item.get("logical_time", 0)),
                "metadata": dict(item.get("metadata", {})),
            }
        )
    cli.session.replay_event_chain = tuple(chain)


def _replay_report_row(report: ReplayAlignmentReport) -> dict[str, object]:
    return {
        "aligned_cursor": report.aligned_cursor,
        "mismatch_domains": list(report.mismatch_domains),
        "digest_equal": report.digest_equal,
        "digest_surfaces": dict(report.digest_surfaces),
    }


def _determinism_command(cli: DebugCliSession, args: Sequence[str]) -> str:
    if not args or args[0] != "show":
        raise ValueError("determinism command supports: determinism show")
    surfaces = cli.session.replay_alignment_engine.digest_surfaces(cli.session.evaluator_runtime_envelope)
    payload = {
        "semantic_digest": surfaces.get("semantic_digest", ""),
        "ordering_digest": surfaces.get("ordering_digest", ""),
        "metadata_digest": surfaces.get("metadata_digest", ""),
        "transition_vector_digest": surfaces.get("transition_vector_digest", ""),
        "all_present": all(bool(value) for value in surfaces.values()),
    }
    return cli.renderer.render(payload, title="Determinism")


def _distributed_command(cli: DebugCliSession, args: Sequence[str]) -> str:
    if not args:
        raise ValueError("distributed command requires a subcommand")

    op = args[0]
    if op == "lanes":
        pane = cli.session.pane_bundle()
        rows: list[dict[str, object]] = []
        for lane in _CANONICAL_LANE_ORDER:
            events = pane.distributed.lanes.get(lane, ())
            for event in events:
                rows.append(
                    {
                        "lane": lane,
                        "event_id": event.event_id,
                        "logical_time": event.logical_time,
                        "event_index": event.event_index,
                    }
                )
        return cli.renderer.render(rows, title="Distributed Lanes")

    if op == "next":
        idx = int(cli.session.dispatch("debug.stepToDistributedEvent"))
        event = cli.session.timeline[idx]
        metadata = dict(event.get("metadata", {}))
        lane = str(metadata.get("kind", ""))
        return cli.renderer.render(
            {
                "cursor_index": idx,
                "event_id": str(event.get("event_id", "")),
                "event_kind": str(event.get("event_kind", "")),
                "lane": lane,
                "lane_rank": _CANONICAL_LANE_ORDER.index(lane) if lane in _CANONICAL_LANE_ORDER else -1,
                "metadata": metadata,
            },
            title="Distributed Next",
        )

    if op == "diff":
        aligned = cli.session.distributed_engine.distributed_replay_alignment(
            cli.session.timeline,
            cli.session.replay_event_chain,
        )
        timeline_lanes = cli.session.distributed_engine.build_lineage_lanes(cli.session.timeline)
        replay_lanes = cli.session.distributed_engine.build_lineage_lanes(
            [
                {
                    "event_id": str(item.get("event_id", "")),
                    "event_kind": str(item.get("event_kind", "")),
                    "source": "runtime_loop",
                    "logical_time": int(item.get("logical_time", 0)),
                    "metadata": dict(item.get("metadata", {})),
                }
                for item in cli.session.replay_event_chain
            ]
        )

        rows: list[dict[str, object]] = []
        for lane in _CANONICAL_LANE_ORDER:
            left = [item.event_id for item in timeline_lanes.get(lane, ())]
            right = [item.event_id for item in replay_lanes.get(lane, ())]
            rows.append({"lane": lane, "runtime_event_ids": left, "replay_event_ids": right, "equal": left == right})

        return cli.renderer.render(
            {
                "aligned": aligned,
                "lanes": rows,
            },
            title="Distributed Diff",
        )

    raise ValueError(f"unsupported distributed subcommand: {op}")


def _inspect_command(cli: DebugCliSession, args: Sequence[str]) -> str:
    if not args:
        raise ValueError("inspect command requires a target")

    target = args[0]
    pane: DebuggerPaneBundle = cli.session.pane_bundle()

    if target == "envelope":
        payload = {
            "scena_evaluator": _inspection_row(pane.envelope.scena_evaluator),
            "evaluator_runtime": _inspection_row(pane.envelope.evaluator_runtime),
        }
        return cli.renderer.render(payload, title="Envelope Inspection")

    if target == "evaluator":
        return cli.renderer.render(_inspection_row(pane.envelope.scena_evaluator), title="Scena Evaluator Inspection")

    if target == "runtime":
        return cli.renderer.render(_inspection_row(pane.envelope.evaluator_runtime), title="Evaluator Runtime Inspection")

    if target == "distributed":
        idx = cli.session.cursor_index
        event = cli.session.timeline[idx]
        metadata = dict(event.get("metadata", {}))
        payload = {
            "cursor_index": idx,
            "event_id": str(event.get("event_id", "")),
            "distributed_metadata": {
                key: metadata.get(key)
                for key in sorted(metadata.keys())
                if key in {"partition_key", "lease_key", "commit_key", "reconcile_key", "replay_collector", "kind"}
            },
            "lanes": {
                lane: [item.event_id for item in pane.distributed.lanes.get(lane, ())]
                for lane in sorted(pane.distributed.lanes.keys())
            },
        }
        return cli.renderer.render(payload, title="Distributed Inspection")

    if target == "error":
        idx = cli.session.cursor_index
        event = cli.session.timeline[idx]
        metadata = dict(event.get("metadata", {}))
        envelope = {
            "code": str(metadata.get("error_code", "")),
            "message": str(metadata.get("message", "")),
            "origin_phase": str(metadata.get("origin_phase", "")),
            "transition_id": str(metadata.get("transition_id", "")),
            "route_id": str(metadata.get("route_id", "")),
            "determinism_profile_id": str(metadata.get("determinism_profile_id", "")),
            "metadata": metadata,
        }
        report = cli.session.envelope_engine.inspect_error_envelope(envelope)
        payload = {
            "inspection": _inspection_row(report),
            "event": {
                "event_id": str(event.get("event_id", "")),
                "event_kind": str(event.get("event_kind", "")),
            },
        }
        return cli.renderer.render(payload, title="Error Inspection")

    raise ValueError(f"unsupported inspect target: {target}")


def _inspection_row(report: EnvelopeInspectionReport) -> dict[str, object]:
    return {
        "envelope_type": report.envelope_type,
        "required_fields_present": report.required_fields_present,
        "missing_fields": list(report.missing_fields),
        "sections": dict(report.sections),
    }
