from __future__ import annotations

import json

from chorais.observability.replay_inspector_v1 import ReplayInspectorV1


def test_replay_inspector_replay_chain_no_drift_is_deterministic() -> None:
    tool = ReplayInspectorV1()
    envelope = {
        "replay_chain": [
            {"position": 0, "domain": "runtime", "expected": "a", "actual": "a"},
            {"position": 1, "domain": "runtime", "expected": "b", "actual": "b"},
        ]
    }

    first = tool.analyze(envelope)
    second = tool.analyze(envelope)

    assert first == second
    assert first["summary"]["drift_count"] == 0
    assert all(row["status"] == "aligned" for row in first["rows"])


def test_replay_inspector_mismatch_ordering_is_deterministic() -> None:
    tool = ReplayInspectorV1()
    envelope = {
        "replay_chain": [
            {"position": 1, "domain": "runtime", "actual": "x", "expected": "y", "mismatch_domain": "semantic"},
            {"position": 0, "domain": "runtime", "actual": "x", "expected": "y", "mismatch_domain": "order"},
            {"position": 2, "domain": "runtime", "actual": "x", "expected": "y", "mismatch_domain": "error"},
        ]
    }

    result = tool.analyze(envelope)

    assert [row["mismatch_domain"] for row in result["rows"]] == ["order", "semantic", "error"]


def test_replay_inspector_reference_alignment_and_diff() -> None:
    tool = ReplayInspectorV1()
    envelope = {"replay_chain": [{"position": 0, "domain": "runtime", "actual": "a"}]}
    reference = {"replay_chain": [{"position": 0, "domain": "runtime", "actual": "b", "mismatch_domain": "metadata"}]}

    result = tool.analyze(envelope, reference_envelope=reference)

    assert result["rows"][0]["status"] == "drift"
    assert result["rows"][0]["expected"] == "b"
    assert result["rows"][0]["actual"] == "a"


def test_replay_inspector_render_json_table_ndjson_are_deterministic() -> None:
    tool = ReplayInspectorV1()
    envelope = {"replay_chain": [{"position": 0, "domain": "runtime", "expected": "a", "actual": "a"}]}

    json_first = tool.render(envelope, fmt="json")
    table_first = tool.render(envelope, fmt="table")
    ndjson_first = tool.render(envelope, fmt="ndjson")

    assert json_first == tool.render(envelope, fmt="json")
    assert table_first == tool.render(envelope, fmt="table")
    assert ndjson_first == tool.render(envelope, fmt="ndjson")
    assert json.loads(json_first)["tool"] == "replay_inspector_v1"
    assert table_first.splitlines()[0] == "position | domain | mismatch_domain | status | expected | actual"
