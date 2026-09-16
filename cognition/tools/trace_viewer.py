from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from cognition.trace.engine import TraceEngine
from cognition.trace.model import Trace, TraceEntry, TraceModel


def _load_json(path: Path) -> dict[str, Any]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise ValueError("trace payload must be a JSON object")
    return payload


def _coerce_entry(raw: dict[str, Any], fallback_index: int) -> tuple[str, str, str, dict[str, Any], int]:
    stage = str(raw.get("stage") or "unknown_stage")
    subsystem = str(raw.get("subsystem") or "unknown_subsystem")
    event_type = str(raw.get("event_type") or "unknown_event")
    payload = raw.get("payload", {})
    if not isinstance(payload, dict):
        payload = {"value": payload}
    event_index = int(raw.get("event_index", fallback_index))
    return stage, subsystem, event_type, payload, event_index


def _materialize_trace(payload: dict[str, Any]) -> Trace:
    execution_id = str(payload.get("execution_id") or "trace-execution")
    raw_events = payload.get("events", [])
    if not isinstance(raw_events, list):
        raise ValueError("trace payload field 'events' must be a list")

    parsed_events: list[tuple[str, str, str, dict[str, Any], int]] = []
    for idx, raw in enumerate(raw_events):
        if not isinstance(raw, dict):
            raise ValueError("every trace event must be a JSON object")
        parsed_events.append(_coerce_entry(raw, fallback_index=idx))

    parsed_events.sort(key=lambda item: item[4])

    engine = TraceEngine()
    for stage, subsystem, event_type, event_payload, _ in parsed_events:
        engine.record(
            stage=stage,
            subsystem=subsystem,
            event_type=event_type,
            payload=event_payload,
        )
    return engine.finalize(execution_id=execution_id)


def load_trace_model(path: str) -> tuple[TraceModel, Trace]:
    payload = _load_json(Path(path))
    trace = _materialize_trace(payload)

    model = TraceModel()
    for event in trace.events:
        model.add_entry(event)

    return model, trace


def _matches(entry: TraceEntry, args: argparse.Namespace) -> bool:
    if args.stage and entry.stage not in args.stage:
        return False
    if args.subsystem and entry.subsystem not in args.subsystem:
        return False
    if args.event_type and entry.event_type not in args.event_type:
        return False
    return True


def render_trace(path: str, args: argparse.Namespace) -> dict[str, Any]:
    model, trace = load_trace_model(path)
    selected = [event for event in trace.events if _matches(event, args)]

    return {
        "execution_id": trace.execution_id,
        "canonical_hash": trace.canonical_hash,
        "trace_count": len(model.list_traces()),
        "event_count": len(selected),
        "events": [
            {
                "event_index": event.event_index,
                "stage": event.stage,
                "subsystem": event.subsystem,
                "event_type": event.event_type,
                "determinism_hash": event.determinism_hash,
                "payload": dict(event.payload),
            }
            for event in selected
        ],
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Inspect cognition trace files")
    parser.add_argument("trace", help="Path to trace JSON file")
    parser.add_argument("--stage", action="append", default=[], help="Filter by stage")
    parser.add_argument("--subsystem", action="append", default=[], help="Filter by subsystem")
    parser.add_argument("--event-type", action="append", default=[], help="Filter by event type")
    parser.add_argument("--json", action="store_true", dest="as_json", help="Emit compact JSON")
    parser.add_argument("--pretty", action="store_true", help="Emit indented JSON")
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    payload = render_trace(args.trace, args)

    if args.as_json:
        print(json.dumps(payload, sort_keys=True, separators=(",", ":")))
        return 0

    if args.pretty:
        print(json.dumps(payload, sort_keys=True, indent=2))
        return 0

    print(f"execution_id={payload['execution_id']}")
    print(f"canonical_hash={payload['canonical_hash']}")
    print(f"event_count={payload['event_count']}")
    for event in payload["events"]:
        print(
            f"[{event['event_index']}] {event['stage']}::{event['subsystem']}::{event['event_type']}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
