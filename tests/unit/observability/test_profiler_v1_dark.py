from __future__ import annotations

import io
import json
from contextlib import redirect_stderr, redirect_stdout

import pytest

from chorais.cli.main import main
from chorais.observability.profiler_v1 import ProfilerV1


def test_profiler_invalid_domain_is_mapped_to_unknown() -> None:
    tool = ProfilerV1()
    result = tool.analyze({"samples": [{"domain": "nonsense", "name": "x", "cost": 1.0}]})

    assert result["rows"][0]["domain"] == "unknown"


def test_profiler_missing_fields_are_deterministic_defaults() -> None:
    tool = ProfilerV1()
    result = tool.analyze({"samples": [{}, {}]})

    assert [row["name"] for row in result["rows"]] == ["entry-0", "entry-1"]
    assert all(row["cost"] == 0.0 for row in result["rows"])


def test_profiler_malformed_index_raises_deterministically() -> None:
    tool = ProfilerV1()
    with pytest.raises(ValueError):
        tool.analyze({"samples": [{"index": "bad-int", "name": "x"}]})


def test_profiler_cli_invalid_json_returns_error_envelope() -> None:
    out = io.StringIO()
    with redirect_stdout(out):
        code = main(["profile", "[1,2,3", "--format", "json"])
    payload = json.loads(out.getvalue())

    assert code == 1
    assert payload["status"] == "error"
    assert payload["details"]["error_code"] == "chorais.observability.invalid_envelope"


def test_profiler_cli_invalid_flag_is_deterministic() -> None:
    stderr = io.StringIO()
    with redirect_stderr(stderr), pytest.raises(SystemExit) as exc:
        main(["profile", "{}", "--not-real"])

    assert exc.value.code == 2
    assert "unrecognized arguments: --not-real" in stderr.getvalue()
