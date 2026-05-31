from __future__ import annotations

import io
import json
from contextlib import redirect_stderr, redirect_stdout

import pytest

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


def test_trace_viewer_missing_required_fields_returns_deterministic_error() -> None:
    tool = TraceViewerV1()
    envelope = _trace_envelope(
        [
            {
                "timestamp": 1,
                "domain": "runtime",
                "kind": "tick",
                "message": "missing-index",
            }
        ]
    )

    result = tool.analyze(envelope)

    assert result["status"] == "error"
    assert result["tool"] == "trace_viewer_v1"
    assert result["details"]["error_code"] == "chorais.observability.trace.missing_required_fields"
    assert result["details"]["event_index"] == 0
    assert result["details"]["missing_fields"] == ["index"]


def test_trace_viewer_missing_required_envelope_fields_returns_deterministic_error() -> None:
    tool = TraceViewerV1()
    envelope = {
        "events": [
            {
                "timestamp": 1,
                "domain": "runtime",
                "index": 1,
                "kind": "tick",
                "message": "ok",
            }
        ]
    }

    result = tool.analyze(envelope)

    assert result["status"] == "error"
    assert result["tool"] == "trace_viewer_v1"
    assert result["details"]["error_code"] == "chorais.observability.trace.missing_required_envelope_fields"
    assert result["details"]["missing_fields"] == [
        "cursor",
        "determinism",
        "distributed",
        "envelope_type",
        "replay",
        "schema_version",
    ]


def test_trace_viewer_invalid_envelope_type_returns_deterministic_error() -> None:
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
    envelope["envelope_type"] = "profile"

    result = tool.analyze(envelope)

    assert result["status"] == "error"
    assert result["details"]["error_code"] == "chorais.observability.trace.missing_required_envelope_fields"
    assert result["details"]["missing_fields"] == ["envelope_type"]
    assert result["details"]["invalid_envelope_type"] == "profile"


def test_trace_viewer_cli_missing_required_fields_returns_error_exit() -> None:
    out = io.StringIO()
    envelope = json.dumps(
        _trace_envelope(
            [
                {
                    "timestamp": 1,
                    "domain": "runtime",
                    "kind": "tick",
                    "message": "missing-index",
                }
            ]
        )
    )
    with redirect_stdout(out):
        code = main(["trace", "timeline", envelope, "--format", "json"])
    payload = json.loads(out.getvalue())

    assert code == 1
    assert payload["status"] == "error"
    assert payload["tool"] == "trace_viewer_v1"
    assert payload["details"]["error_code"] == "chorais.observability.trace.missing_required_fields"


def test_trace_viewer_cli_direct_form_missing_required_envelope_fields_returns_error_exit() -> None:
    out = io.StringIO()
    envelope = json.dumps(
        {
            "events": [
                {
                    "timestamp": 1,
                    "domain": "runtime",
                    "index": 1,
                    "kind": "tick",
                    "message": "ok",
                }
            ]
        }
    )
    with redirect_stdout(out):
        code = main(["trace", envelope, "--format", "json"])
    payload = json.loads(out.getvalue())

    assert code == 1
    assert payload["status"] == "error"
    assert payload["details"]["error_code"] == "chorais.observability.trace.missing_required_envelope_fields"


def test_trace_viewer_envelope_type_mismatch_is_deterministic_for_inspect() -> None:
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
    envelope["envelope_type"] = "profile"

    result = tool.analyze(envelope, filters={"view": "inspect"})

    assert result["status"] == "error"
    assert result["details"]["error_code"] == "chorais.observability.trace.missing_required_envelope_fields"


def test_trace_viewer_cli_invalid_json_returns_deterministic_error_envelope() -> None:
    out = io.StringIO()
    code = None
    with redirect_stdout(out):
        code = main(["trace", "timeline", "{invalid-json", "--format", "json"])
    payload = json.loads(out.getvalue())

    assert code == 1
    assert payload["status"] == "error"
    assert payload["tool"] == "trace_v1"
    assert payload["details"]["error_code"] == "chorais.observability.invalid_envelope"
    assert [row["field"] for row in payload["rows"]] == ["tool", "status", "message", "details"]


def test_trace_viewer_cli_invalid_flag_is_deterministic() -> None:
    stderr = io.StringIO()
    with redirect_stderr(stderr), pytest.raises(SystemExit) as exc:
        main(["trace", "timeline", "{}", "--bad-flag"])

    assert exc.value.code == 2
    assert "unrecognized arguments: --bad-flag" in stderr.getvalue()


def test_trace_viewer_cli_requires_subcommand() -> None:
    stderr = io.StringIO()
    with redirect_stderr(stderr), pytest.raises(SystemExit) as exc:
        main(["trace"])

    assert exc.value.code == 2
    assert "the following arguments are required: trace_command" in stderr.getvalue()
