from __future__ import annotations

import json

from chorais.cli.main import main
from chorais.observability.trace_viewer_v1 import TraceViewerV1


def _trace_envelope(events: list[dict[str, object]]) -> dict[str, object]:
    return {
        "envelope_type": "trace",
        "schema_version": "1.0",
        "events": events,
        "cursor": {"position": 0},
        "metadata": {},
        "determinism": {},
        "replay": {},
        "distributed": {},
    }


def test_trace_viewer_minimal_envelope_is_deterministic() -> None:
    tool = TraceViewerV1()
    envelope = _trace_envelope(
        [
            {
                "timestamp": 1,
                "domain": "runtime",
                "index": 1,
                "kind": "tick",
                "message": "ok",
            }
        ]
    )

    first = tool.analyze(envelope)
    second = tool.analyze(envelope)

    assert first == second
    assert first["status"] == "ok"
    assert first["summary"]["event_count"] == 1
    assert first["rows"][0]["domain"] == "runtime"
    assert first["view"] == "timeline"


def test_trace_viewer_timeline_order_is_timestamp_domain_index() -> None:
    tool = TraceViewerV1()
    envelope = _trace_envelope(
        [
            {"timestamp": 2, "domain": "runtime", "index": 1, "kind": "run", "message": "r"},
            {"timestamp": 1, "domain": "runtime", "index": 5, "kind": "run", "message": "r5"},
            {"timestamp": 1, "domain": "evaluator", "index": 9, "kind": "eval", "message": "e9"},
            {"timestamp": 1, "domain": "runtime", "index": 1, "kind": "run", "message": "r1"},
            {"timestamp": 1, "domain": "scena", "index": 4, "kind": "stage", "message": "s4"},
        ]
    )

    result = tool.analyze(envelope)
    rows = result["rows"]

    assert [(row["timestamp"], row["domain"], row["index"]) for row in rows] == [
        (1, "scena", 4),
        (1, "evaluator", 9),
        (1, "runtime", 1),
        (1, "runtime", 5),
        (2, "runtime", 1),
    ]


def test_trace_viewer_subcommand_views_are_deterministic() -> None:
    tool = TraceViewerV1()
    envelope = _trace_envelope(
        [
            {
                "timestamp": 1,
                "domain": "runtime",
                "index": 1,
                "kind": "tick",
                "message": "ok",
                "stage_id": "stage-a",
                "source_identity": "runtime.loop",
                "severity": "info",
                "lane_marker": "partition",
                "metadata": {"path": {"value": "x"}},
            }
        ]
    )

    timeline = tool.analyze(envelope, filters={"view": "timeline"})
    stream = tool.analyze(envelope, filters={"view": "stream"})
    inspect = tool.analyze(envelope, filters={"view": "inspect"})
    filtered = tool.analyze(
        envelope,
        filters={"view": "filter", "severity": ["info"], "metadata_path": "path.value", "metadata_value": "x"},
    )

    assert timeline["view"] == "timeline"
    assert stream["view"] == "stream"
    assert inspect["view"] == "inspect"
    assert filtered["view"] == "filter"
    assert stream["rows"][0]["source_identity"] == "runtime.loop"
    assert inspect["rows"][0]["field"] == "envelope_type"
    assert len(filtered["rows"]) == 1


def test_trace_viewer_cli_subcommands_execute() -> None:
    envelope = json.dumps(
        _trace_envelope(
            [
                {
                    "timestamp": 1,
                    "domain": "runtime",
                    "index": 1,
                    "kind": "tick",
                    "message": "ok",
                    "stage_id": "a",
                    "source_identity": "runtime.loop",
                    "severity": "info",
                    "lane_marker": "partition",
                }
            ]
        )
    )

    assert main(["trace", "timeline", envelope, "--format", "json"]) == 0
    assert main(["trace", "stream", envelope, "--format", "json"]) == 0
    assert main(["trace", "inspect", envelope, "--format", "json"]) == 0
    assert main(["trace", "filter", envelope, "--severity", "info", "--format", "json"]) == 0


def test_trace_viewer_cli_direct_form_defaults_to_timeline() -> None:
    envelope = json.dumps(
        _trace_envelope(
            [
                {
                    "timestamp": 1,
                    "domain": "runtime",
                    "index": 1,
                    "kind": "tick",
                    "message": "ok",
                }
            ]
        )
    )

    assert main(["trace", envelope, "--format", "json"]) == 0


def test_trace_viewer_render_json_table_ndjson_are_deterministic() -> None:
    tool = TraceViewerV1()
    envelope = _trace_envelope(
        [
            {
                "timestamp": 1,
                "domain": "runtime",
                "index": 1,
                "kind": "tick",
                "message": "ok",
            },
            {
                "timestamp": 2,
                "domain": "error",
                "index": 2,
                "kind": "fail",
                "message": "boom",
                "error": True,
            },
        ]
    )

    json_first = tool.render(envelope, fmt="json")
    json_second = tool.render(envelope, fmt="json")
    table_first = tool.render(envelope, fmt="table")
    table_second = tool.render(envelope, fmt="table")
    ndjson_first = tool.render(envelope, fmt="ndjson")
    ndjson_second = tool.render(envelope, fmt="ndjson")

    assert json_first == json_second
    assert table_first == table_second
    assert ndjson_first == ndjson_second
    assert json.loads(json_first)["tool"] == "trace_viewer_v1"
    assert table_first.splitlines()[0] == "position | timestamp | domain | index | kind | name | message | error"
    assert json.loads(ndjson_first)["summary"]["error_count"] == 1


def test_trace_viewer_valid_edge_case_empty_events_is_stable() -> None:
    tool = TraceViewerV1()

    result = tool.analyze(_trace_envelope([]))

    assert result["status"] == "ok"
    assert result["rows"] == []
    assert result["groups"] == []
    assert result["summary"]["event_count"] == 0


def test_trace_viewer_inspection_envelope_type_defaults_to_trace() -> None:
    tool = TraceViewerV1()
    envelope = _trace_envelope(
        [
            {
                "timestamp": 1,
                "domain": "runtime",
                "index": 1,
                "kind": "tick",
                "message": "ok",
            }
        ]
    )

    result = tool.analyze(envelope, filters={"view": "inspect"})

    assert result["inspection"]["envelope_type"] == "trace"
