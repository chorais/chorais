from __future__ import annotations

import json

from chorais.observability.distributed_visualiser_v1 import DistributedVisualiserV1


def test_distributed_visualiser_minimal_envelope_is_deterministic() -> None:
    tool = DistributedVisualiserV1()
    envelope = {"events": [{"lane": "partition", "event_id": "p1", "timestamp": 1}]}

    first = tool.analyze(envelope)
    second = tool.analyze(envelope)

    assert first == second
    assert first["status"] == "ok"
    assert first["summary"]["lane_count"] == 1


def test_distributed_visualiser_canonical_lane_order_and_timeline() -> None:
    tool = DistributedVisualiserV1()
    envelope = {
        "events": [
            {"lane": "commit", "event_id": "c2", "timestamp": 2},
            {"lane": "partition", "event_id": "p1", "timestamp": 1},
            {"lane": "lease", "event_id": "l1", "timestamp": 1},
        ]
    }

    result = tool.analyze(envelope)

    assert [row["lane"] for row in result["rows"]] == ["partition", "lease", "commit"]
    assert result["lane_timelines"][0]["events"][0]["event_id"] == "p1"


def test_distributed_visualiser_diff_model_is_deterministic() -> None:
    tool = DistributedVisualiserV1()
    envelope = {"events": [{"lane": "partition", "event_id": "p1", "timestamp": 1}]}
    reference = {"events": [{"lane": "partition", "event_id": "p2", "timestamp": 1}]}

    result = tool.analyze(envelope, reference_envelope=reference)

    assert len(result["lane_diffs"]) == 1
    assert result["lane_diffs"][0]["status"] == "diff"
    assert result["lane_diffs"][0]["current_events"] == ["p1"]


def test_distributed_visualiser_render_json_table_ndjson_are_deterministic() -> None:
    tool = DistributedVisualiserV1()
    envelope = {"events": [{"lane": "partition", "event_id": "p1", "timestamp": 1}]}

    json_first = tool.render(envelope, fmt="json")
    table_first = tool.render(envelope, fmt="table")
    ndjson_first = tool.render(envelope, fmt="ndjson")

    assert json_first == tool.render(envelope, fmt="json")
    assert table_first == tool.render(envelope, fmt="table")
    assert ndjson_first == tool.render(envelope, fmt="ndjson")
    assert json.loads(json_first)["tool"] == "distributed_visualiser_v1"
    assert table_first.splitlines()[0] == "lane | count | first_timestamp | last_timestamp | diff_state"
