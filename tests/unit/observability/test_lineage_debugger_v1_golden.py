from __future__ import annotations

import json

from chorais.observability.lineage_debugger_v1 import LineageDebuggerV1


def test_lineage_debugger_multi_node_graph_is_deterministic() -> None:
    tool = LineageDebuggerV1()
    envelope = {
        "nodes": [
            {"id": "n2", "domain": "runtime", "name": "run"},
            {"id": "n1", "domain": "scena", "name": "stage"},
        ],
        "edges": [{"id": "e1", "source": "n1", "target": "n2", "kind": "flow"}],
    }

    first = tool.analyze(envelope)
    second = tool.analyze(envelope)

    assert first == second
    assert [row["record_type"] for row in first["rows"]] == ["node", "node", "edge"]
    assert [row["id"] for row in first["rows"][:2]] == ["n1", "n2"]


def test_lineage_debugger_diff_model_is_deterministic() -> None:
    tool = LineageDebuggerV1()
    envelope = {"nodes": [{"id": "n1"}], "edges": [{"id": "e1", "source": "n1", "target": "n2"}]}
    reference = {"nodes": [{"id": "n1"}], "edges": []}

    result = tool.analyze(envelope, reference_envelope=reference)

    assert len(result["diff"]) == 1
    assert result["diff"][0]["record_type"] == "edge"
    assert result["diff"][0]["state"] == "missing_from_reference"


def test_lineage_debugger_filtering_is_deterministic() -> None:
    tool = LineageDebuggerV1()
    envelope = {
        "nodes": [{"id": "n1", "domain": "scena", "name": "stage"}],
        "edges": [{"id": "e1", "source": "n1", "target": "n2", "kind": "flow"}],
    }

    result = tool.analyze(envelope, filters={"kind": ["flow"]})

    assert result["summary"]["edge_count"] == 1
    assert result["summary"]["node_count"] == 1


def test_lineage_debugger_render_json_table_ndjson_are_deterministic() -> None:
    tool = LineageDebuggerV1()
    envelope = {
        "nodes": [{"id": "n1", "domain": "scena", "name": "stage"}],
        "edges": [{"id": "e1", "source": "n1", "target": "n2", "kind": "flow"}],
    }

    json_first = tool.render(envelope, fmt="json")
    table_first = tool.render(envelope, fmt="table")
    ndjson_first = tool.render(envelope, fmt="ndjson")

    assert json_first == tool.render(envelope, fmt="json")
    assert table_first == tool.render(envelope, fmt="table")
    assert ndjson_first == tool.render(envelope, fmt="ndjson")
    assert json.loads(json_first)["tool"] == "lineage_debugger_v1"
    assert table_first.splitlines()[0] == "record_type | id | domain | name | source | target | kind"
