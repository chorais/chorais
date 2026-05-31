from __future__ import annotations

import io
import json
from contextlib import redirect_stderr, redirect_stdout

import pytest

from chorais.cli.main import main
from chorais.observability.lineage_debugger_v1 import LineageDebuggerV1


def test_lineage_debugger_graph_inconsistency_is_deterministic() -> None:
    tool = LineageDebuggerV1()
    envelope = {"nodes": [{"id": "n1"}], "edges": [{"id": "e1", "source": "n1", "target": "missing"}]}
    reference = {"nodes": [{"id": "n1"}], "edges": []}

    result = tool.analyze(envelope, reference_envelope=reference)

    assert result["diff"][0]["record_type"] == "edge"
    assert result["diff"][0]["state"] == "missing_from_reference"


def test_lineage_debugger_missing_fields_are_stable_defaults() -> None:
    tool = LineageDebuggerV1()
    result = tool.analyze({"nodes": [{}], "edges": [{}]})

    assert result["graph"]["nodes"][0]["id"] == "node-0"
    assert result["graph"]["edges"][0]["id"] == "edge-0"


def test_lineage_debugger_envelope_type_mismatch_is_deterministic() -> None:
    tool = LineageDebuggerV1()
    result = tool.analyze({"envelope_type": "trace", "nodes": [{"id": "n1"}]})

    assert result["status"] == "ok"
    assert result["summary"]["node_count"] == 1


def test_lineage_debugger_cli_invalid_json_returns_error_envelope() -> None:
    out = io.StringIO()
    with redirect_stdout(out):
        code = main(["lineage", "{bad", "--format", "json"])
    payload = json.loads(out.getvalue())

    assert code == 1
    assert payload["status"] == "error"
    assert payload["tool"] == "lineage_v1"
    assert payload["details"]["error_code"] == "chorais.observability.invalid_envelope"


def test_lineage_debugger_cli_invalid_flag_is_deterministic() -> None:
    stderr = io.StringIO()
    with redirect_stderr(stderr), pytest.raises(SystemExit) as exc:
        main(["lineage", "{}", "--invalid"])

    assert exc.value.code == 2
    assert "unrecognized arguments: --invalid" in stderr.getvalue()
