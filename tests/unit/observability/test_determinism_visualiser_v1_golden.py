from __future__ import annotations

import json

from chorais.observability.determinism_visualiser_v1 import DeterminismVisualiserV1


def test_determinism_visualiser_no_mismatch_domains_is_deterministic() -> None:
    tool = DeterminismVisualiserV1()
    envelope = {
        "domains": [
            {"domain": "runtime", "observed": "a", "reference": "a", "digest": "d1"},
            {"domain": "evaluator", "observed": "b", "reference": "b", "digest": "d2"},
        ]
    }

    first = tool.analyze(envelope)
    second = tool.analyze(envelope)

    assert first == second
    assert first["summary"]["drift_count"] == 0
    assert all(row["stable"] for row in first["rows"])


def test_determinism_visualiser_domain_ordering_is_canonical() -> None:
    tool = DeterminismVisualiserV1()
    envelope = {
        "domains": [
            {"domain": "distributed", "observed": "a", "reference": "a", "digest": "1"},
            {"domain": "scena", "observed": "a", "reference": "a", "digest": "2"},
            {"domain": "runtime", "observed": "a", "reference": "a", "digest": "3"},
        ]
    }

    result = tool.analyze(envelope)

    assert [row["domain"] for row in result["rows"]] == ["scena", "runtime", "distributed"]


def test_determinism_visualiser_reference_envelope_fill_is_deterministic() -> None:
    tool = DeterminismVisualiserV1()
    envelope = {"domains": [{"domain": "runtime", "observed": "x", "digest": "r1"}]}
    reference = {"domains": [{"domain": "runtime", "observed": "x", "digest": "r2"}]}

    result = tool.analyze(envelope, reference_envelope=reference)

    assert result["rows"][0]["reference"] == "x"
    assert result["rows"][0]["stable"] is True


def test_determinism_visualiser_render_json_table_ndjson_are_deterministic() -> None:
    tool = DeterminismVisualiserV1()
    envelope = {"domains": [{"domain": "runtime", "observed": "x", "reference": "x", "digest": "r1"}]}

    json_first = tool.render(envelope, fmt="json")
    table_first = tool.render(envelope, fmt="table")
    ndjson_first = tool.render(envelope, fmt="ndjson")

    assert json_first == tool.render(envelope, fmt="json")
    assert table_first == tool.render(envelope, fmt="table")
    assert ndjson_first == tool.render(envelope, fmt="ndjson")
    assert json.loads(json_first)["tool"] == "determinism_visualiser_v1"
    assert table_first.splitlines()[0] == "domain | status | stable | observed | reference | digest"
