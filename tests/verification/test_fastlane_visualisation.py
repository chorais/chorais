from __future__ import annotations

import json

import pytest

from tests.verification._helpers import timed_run_module


pytestmark = pytest.mark.integration


def test_fastlane_visualisation_trace_summary_under_two_seconds(tmp_path) -> None:
    trace = {
        "execution_id": "fastlane-trace",
        "events": [
            {
                "event_index": 0,
                "stage": "validate_input",
                "subsystem": "io_validator",
                "event_type": "validated",
                "payload": {"execution_id": "fastlane-trace"},
            }
        ],
    }
    trace_path = tmp_path / "trace.json"
    trace_path.write_text(json.dumps(trace), encoding="utf-8")

    result, elapsed = timed_run_module("-m", "cognition.ui", "--trace", str(trace_path), "--summary", "--no-color")
    assert result.returncode == 0, result.stderr
    assert elapsed < 2.0
