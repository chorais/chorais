from __future__ import annotations

import io
import json
from contextlib import redirect_stderr, redirect_stdout

import pytest

from chorais.cli.main import main
from chorais.observability.replay_inspector_v1 import ReplayInspectorV1


def test_replay_inspector_replay_drift_is_deterministic() -> None:
    tool = ReplayInspectorV1()
    envelope = {
        "replay_chain": [
            {"position": 0, "domain": "runtime", "actual": "a", "expected": "b"},
            {"position": 1, "domain": "runtime", "actual": "c", "expected": "d"},
        ]
    }

    result = tool.analyze(envelope)

    assert result["summary"]["drift_count"] == 2
    assert all(row["status"] == "drift" for row in result["rows"])


def test_replay_inspector_invalid_mismatch_domain_maps_deterministically() -> None:
    tool = ReplayInspectorV1()
    envelope = {"replay_chain": [{"position": 0, "domain": "runtime", "actual": "x", "expected": "y", "mismatch_domain": "not_real"}]}

    result = tool.analyze(envelope)

    assert result["rows"][0]["mismatch_domain"] == "not_real"


def test_replay_inspector_malformed_position_raises_deterministically() -> None:
    tool = ReplayInspectorV1()
    with pytest.raises(ValueError):
        tool.analyze({"replay_chain": [{"position": "invalid", "actual": "x", "expected": "y"}]})


def test_replay_inspector_cli_invalid_json_returns_error_envelope() -> None:
    out = io.StringIO()
    with redirect_stdout(out):
        code = main(["replay", "{broken", "--format", "json"])
    payload = json.loads(out.getvalue())

    assert code == 1
    assert payload["status"] == "error"
    assert payload["tool"] == "replay_v1"
    assert payload["details"]["error_code"] == "chorais.observability.invalid_envelope"


def test_replay_inspector_cli_invalid_flag_is_deterministic() -> None:
    stderr = io.StringIO()
    with redirect_stderr(stderr), pytest.raises(SystemExit) as exc:
        main(["replay", "{}", "--invalid-flag"])

    assert exc.value.code == 2
    assert "unrecognized arguments: --invalid-flag" in stderr.getvalue()
