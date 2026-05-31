from __future__ import annotations

import json

from chorais.observability.profiler_v1 import ProfilerV1


def test_profiler_minimal_envelope_is_deterministic() -> None:
    tool = ProfilerV1()
    envelope = {"samples": [{"domain": "runtime", "name": "run", "cost": 3.0}]}

    first = tool.analyze(envelope)
    second = tool.analyze(envelope)

    assert first == second
    assert first["status"] == "ok"
    assert first["summary"]["entry_count"] == 1


def test_profiler_hotspot_call_graph_and_aggregation_are_deterministic() -> None:
    tool = ProfilerV1()
    envelope = {
        "samples": [
            {"domain": "runtime", "name": "run", "cost": 3.0, "parent": ""},
            {"domain": "evaluator", "name": "eval", "cost": 5.0, "parent": "run"},
            {"domain": "evaluator", "name": "eval", "cost": 2.0, "parent": "run"},
        ]
    }

    result = tool.analyze(envelope)

    assert result["rows"][0]["name"] == "eval"
    assert result["rows"][0]["cost"] == 7.0
    assert result["call_graph"]["edges"] == [{"source": "run", "target": "eval", "weight": 7.0}]
    assert result["step_aggregation"][0]["domain"] in {"evaluator", "runtime"}


def test_profiler_render_json_table_ndjson_are_deterministic() -> None:
    tool = ProfilerV1()
    envelope = {
        "samples": [
            {"domain": "runtime", "name": "run", "cost": 3.0},
            {"domain": "evaluator", "name": "eval", "cost": 5.0},
        ]
    }

    json_first = tool.render(envelope, fmt="json")
    table_first = tool.render(envelope, fmt="table")
    ndjson_first = tool.render(envelope, fmt="ndjson")

    assert json_first == tool.render(envelope, fmt="json")
    assert table_first == tool.render(envelope, fmt="table")
    assert ndjson_first == tool.render(envelope, fmt="ndjson")
    assert json.loads(json_first)["tool"] == "profiler_v1"
    assert table_first.splitlines()[0] == "name | domain | kind | cost | count | parent"


def test_profiler_filtering_is_deterministic() -> None:
    tool = ProfilerV1()
    envelope = {
        "samples": [
            {"domain": "runtime", "name": "run", "cost": 3.0},
            {"domain": "evaluator", "name": "eval", "cost": 5.0},
        ]
    }

    result = tool.analyze(envelope, filters={"domain": ["evaluator"]})

    assert len(result["rows"]) == 1
    assert result["rows"][0]["domain"] == "evaluator"
