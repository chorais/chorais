from __future__ import annotations

import argparse
import json
import os
import sys
from dataclasses import asdict, is_dataclass
from typing import Any

from cognition.debugger.bridge import load_trace_for_debugging


_COMMAND_MAP = {
    "step-in": "debug.stepIn",
    "step-out": "debug.stepOut",
    "step-over": "debug.stepOver",
    "step-to-evaluator": "debug.stepToEvaluatorCall",
    "step-to-runtime": "debug.stepToRuntimeTransition",
    "step-to-distributed": "debug.stepToDistributedEvent",
    "step-to-error": "debug.stepToError",
    "compare-replay": "debug.compareReplay",
    "capture-snapshot": "debug.captureSnapshot",
}


def _to_jsonable(value: Any) -> Any:
    if is_dataclass(value):
        return asdict(value)
    if isinstance(value, dict):
        return {str(key): _to_jsonable(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_to_jsonable(item) for item in value]
    return value


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Run cognition trace debugger bridge commands")
    subparsers = parser.add_subparsers(dest="surface", required=True)

    cognition = subparsers.add_parser(
        "cognition",
        help="Debug a cognition trace through RuntimeDebuggerSessionV1",
    )
    cognition.add_argument("--trace", required=True, help="Path to cognition trace JSON file")
    cognition.add_argument(
        "--format",
        choices=("table", "json", "ndjson"),
        default="table",
        help="Output format",
    )
    cognition.add_argument(
        "--cmd",
        choices=tuple(sorted(_COMMAND_MAP.keys())),
        default="",
        help="Optional single debugger command",
    )
    return parser


def _render(payload: dict[str, Any], fmt: str) -> str:
    """Render payload to formatted string with validation for JSON formats."""
    if fmt == "ndjson":
        lines = []
        for row in payload.get("events", []):
            json_str = json.dumps(row, sort_keys=True)
            lines.append(json_str)
        return "\n".join(lines)

    if fmt == "json":
        json_str = json.dumps(payload, sort_keys=True, indent=2)
        # Validate JSON is valid before returning
        try:
            json.loads(json_str)
        except json.JSONDecodeError as e:
            raise ValueError(f"Invalid JSON output generated: {e}")
        return json_str

    lines = [
        f"execution_id={payload.get('execution_id', '')}",
        f"cursor_index={payload.get('cursor_index', 0)}",
        f"active={payload.get('active', False)}",
        f"events={payload.get('event_count', 0)}",
    ]
    return "\n".join(lines)


def _output_with_flush(text: str, file=None) -> None:
    """Output text to file with explicit flushing and sync.
    
    Ensures all data is written before process exit.
    """
    if file is None:
        file = sys.stdout

    file.write(text)
    file.write("\n")
    file.flush()

    # Force OS-level sync if possible (file descriptor available)
    try:
        if hasattr(file, "fileno") and callable(file.fileno):
            fd = file.fileno()
            if isinstance(fd, int):
                os.fsync(fd)
    except (AttributeError, OSError, TypeError):
        # Not all file objects have fileno() or fsync may not work
        pass


def _session_payload(session: Any) -> dict[str, Any]:
    timeline = [_to_jsonable(event) for event in session.timeline]
    return {
        "execution_id": session.evaluator_runtime_envelope.get("execution_id", ""),
        "cursor_index": session.cursor_index,
        "active": session.active,
        "event_count": len(timeline),
        "events": timeline,
    }


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.surface != "cognition":
        parser.print_help()
        return 2

    try:
        session = load_trace_for_debugging(args.trace)
        session.dispatch("debug.start")

        command_output: Any = None
        if args.cmd:
            command_output = session.dispatch(_COMMAND_MAP[args.cmd])

        payload = _session_payload(session)
        if command_output is not None:
            payload["command"] = args.cmd
            payload["command_output"] = _to_jsonable(command_output)

        # Render with validation
        output_text = _render(payload, args.format)

        # Output with explicit flushing
        _output_with_flush(output_text)
        return 0

    except Exception as e:
        error_payload = {
            "error": str(e),
            "error_type": type(e).__name__,
        }
        try:
            error_output = json.dumps(error_payload, sort_keys=True, indent=2)
            _output_with_flush(error_output, file=sys.stderr)
        except Exception:
            print(f"Error: {e}", file=sys.stderr)
            sys.stderr.flush()
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
