from __future__ import annotations

import pytest

from cognition.debugger.adapter import convert_trace_to_debugger_events
from cognition.trace.model import TraceEntry, TraceModel


pytestmark = pytest.mark.integration


def test_convert_trace_to_debugger_events_preserves_order() -> None:
    model = TraceModel()
    model.add_entry(
        TraceEntry(
            event_index=2,
            stage="execute_cluster",
            subsystem="cluster",
            event_type="cluster_executed",
            payload={"execution_id": "integration-exec-001", "value": 2},
            determinism_hash="hash-2",
        )
    )
    model.add_entry(
        TraceEntry(
            event_index=0,
            stage="validate_input",
            subsystem="io_validator",
            event_type="validated",
            payload={"execution_id": "integration-exec-001", "value": 0},
            determinism_hash="hash-0",
        )
    )
    model.add_entry(
        TraceEntry(
            event_index=1,
            stage="execute_personas",
            subsystem="persona",
            event_type="persona_executed",
            payload={"execution_id": "integration-exec-001", "value": 1},
            determinism_hash="hash-1",
        )
    )

    events = convert_trace_to_debugger_events(model)

    assert [event["logical_time"] for event in events] == [0, 1, 2]
    assert events[0]["event_kind"] == "stage_execution_end"
    assert events[1]["source"] == "stage_executor"
    assert events[2]["metadata"]["execution_id"] == "integration-exec-001"
