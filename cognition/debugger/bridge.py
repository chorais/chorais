from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from chorais.runtime.runtime_debugger_v1 import RuntimeDebuggerSessionV1
from cognition.debugger.adapter import convert_trace_to_debugger_events
from cognition.trace.engine import TraceEngine
from cognition.trace.model import TraceModel


def _load_trace_payload(path: Path) -> dict[str, Any]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise ValueError("trace payload must be a JSON object")
    return payload


def _trace_model_from_path(path: Path) -> tuple[TraceModel, str]:
    payload = _load_trace_payload(path)
    execution_id = str(payload.get("execution_id") or "trace-execution")
    events = payload.get("events", [])
    if not isinstance(events, list):
        raise ValueError("trace payload field 'events' must be a list")

    engine = TraceEngine()
    for raw in events:
        if not isinstance(raw, dict):
            raise ValueError("trace event entries must be JSON objects")
        event_payload = raw.get("payload", {})
        if not isinstance(event_payload, dict):
            event_payload = {"value": event_payload}
        engine.record(
            stage=str(raw.get("stage") or "unknown_stage"),
            subsystem=str(raw.get("subsystem") or "unknown_subsystem"),
            event_type=str(raw.get("event_type") or "unknown_event"),
            payload=event_payload,
        )
    trace = engine.finalize(execution_id)

    model = TraceModel()
    for event in trace.events:
        model.add_entry(event)
    return model, execution_id


def load_trace_for_debugging(trace_path: str) -> RuntimeDebuggerSessionV1:
    path = Path(trace_path)
    model, execution_id = _trace_model_from_path(path)
    timeline = tuple(convert_trace_to_debugger_events(model))

    scena_envelope = {
        "surface": "cognition.trace",
        "trace_path": str(path),
        "execution_id": execution_id,
    }
    runtime_envelope = {
        "surface": "cognition.runtime",
        "execution_id": execution_id,
        "timeline_events": len(timeline),
    }

    return RuntimeDebuggerSessionV1(
        timeline=timeline,
        scena_evaluator_envelope=scena_envelope,
        evaluator_runtime_envelope=runtime_envelope,
        replay_event_chain=(),
        replay_equivalence_report=None,
    )
