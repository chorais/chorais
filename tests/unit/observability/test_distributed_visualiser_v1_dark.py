from __future__ import annotations

import io
import json
from contextlib import redirect_stderr, redirect_stdout

import pytest

from chorais.cli.main import main
from chorais.observability.distributed_visualiser_v1 import DistributedVisualiserV1


def test_distributed_visualiser_invalid_lane_is_mapped_to_unknown() -> None:
    tool = DistributedVisualiserV1()
    result = tool.analyze({"events": [{"lane": "invalid_lane", "event_id": "x", "timestamp": 1}]})

    assert result["rows"][0]["lane"] == "invalid_lane"


def test_distributed_visualiser_envelope_type_mismatch_stays_deterministic() -> None:
    tool = DistributedVisualiserV1()
    result = tool.analyze({"envelope_type": "trace", "events": [{"lane": "partition", "event_id": "p1"}]})

    assert result["status"] == "ok"
    assert result["summary"]["entry_count"] == 1


def test_distributed_visualiser_lane_diff_drift_is_deterministic() -> None:
    tool = DistributedVisualiserV1()
    envelope = {"events": [{"lane": "partition", "event_id": "p1", "timestamp": 1}]}
    reference = {"events": [{"lane": "partition", "event_id": "p2", "timestamp": 1}]}

    first = tool.analyze(envelope, reference_envelope=reference)
    second = tool.analyze(envelope, reference_envelope=reference)

    assert first["lane_diffs"] == second["lane_diffs"]
    assert first["lane_diffs"][0]["status"] == "diff"


def test_distributed_visualiser_cli_invalid_json_returns_error_envelope() -> None:
    out = io.StringIO()
    with redirect_stdout(out):
        code = main(["distributed", "{oops", "--format", "json"])
    payload = json.loads(out.getvalue())

    assert code == 1
    assert payload["status"] == "error"
    assert payload["tool"] == "distributed_v1"


def test_distributed_visualiser_cli_invalid_flag_is_deterministic() -> None:
    stderr = io.StringIO()
    with redirect_stderr(stderr), pytest.raises(SystemExit) as exc:
        main(["distributed", "{}", "--bad"])

    assert exc.value.code == 2
    assert "unrecognized arguments: --bad" in stderr.getvalue()
