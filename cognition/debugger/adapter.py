from __future__ import annotations

import hashlib
import json
from typing import Any

from chorais.runtime.runtime_classes import RuntimeTraceEvent
from cognition.trace.model import TraceModel


_EVENT_KIND_MAP = {
    "persona_executed": "stage_execution_end",
    "cluster_executed": "stage_execution_end",
    "governance_passed": "stage_execution_end",
    "validated": "stage_execution_end",
}

_SOURCE_MAP = {
    "hooks": "runtime",
    "memory": "memory_adapter",
    "behaviour": "runtime_loop",
    "persona": "stage_executor",
    "epistemic": "stage_executor",
    "weights": "stage_executor",
    "consensus": "router",
    "metadata": "runtime",
    "cluster": "stage_executor",
    "governance": "policy_violation_handler",
    "io_validator": "runtime",
}


def _canonical_event_token(execution_id: str, event_index: int, body: dict[str, Any]) -> str:
    digest_input = {
        "execution_id": execution_id,
        "event_index": event_index,
        "body": body,
    }
    encoded = json.dumps(digest_input, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()[:16]


def _normalize_event_kind(event_type: str) -> str:
    if event_type in _EVENT_KIND_MAP:
        return _EVENT_KIND_MAP[event_type]
    if "error" in event_type:
        return "error_raised"
    if "start" in event_type:
        return "stage_execution_start"
    if "end" in event_type:
        return "stage_execution_end"
    return "stage_execution_start"


def _normalize_source(subsystem: str) -> str:
    return _SOURCE_MAP.get(subsystem, "runtime")


def convert_trace_to_debugger_events(trace: TraceModel) -> list[RuntimeTraceEvent]:
    traces = trace.list_traces()
    if not traces:
        return []

    selected = traces[0]
    debugger_events: list[RuntimeTraceEvent] = []
    for event in sorted(selected.events, key=lambda candidate: candidate.event_index):
        payload = dict(event.payload)
        body = {
            "stage": event.stage,
            "subsystem": event.subsystem,
            "event_type": event.event_type,
            "payload": payload,
        }
        token = _canonical_event_token(
            execution_id=selected.execution_id,
            event_index=event.event_index,
            body=body,
        )
        debugger_events.append(
            RuntimeTraceEvent(
                event_id=f"cognition-{event.event_index:06d}-{token}",
                event_kind=_normalize_event_kind(event.event_type),
                source=_normalize_source(event.subsystem),
                logical_time=event.event_index,
                metadata={
                    "layer": "runtime",
                    "stage_id": event.stage,
                    "subsystem": event.subsystem,
                    "event_type": event.event_type,
                    "payload": payload,
                    "determinism_hash": event.determinism_hash,
                    "execution_id": selected.execution_id,
                },
            )
        )

    return sorted(debugger_events, key=lambda item: int(item["logical_time"]))
