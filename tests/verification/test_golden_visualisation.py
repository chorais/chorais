from __future__ import annotations

import json

import pytest

from tests.verification._helpers import run_module


pytestmark = pytest.mark.integration


def test_golden_visualisation_persona_output_stable() -> None:
    run_a = run_module("-m", "cognition.ui", "--persona", "analyst_core", "--no-color")
    run_b = run_module("-m", "cognition.ui", "--persona", "analyst_core", "--no-color")

    assert run_a.returncode == 0, run_a.stderr
    assert run_b.returncode == 0, run_b.stderr
    assert run_a.stdout == run_b.stdout
    assert "Prompt Preview (dry-run)" in run_a.stdout


def test_golden_visualisation_trace_timeline_stable(tmp_path) -> None:
    trace = {
        "execution_id": "golden-visualisation-trace",
        "events": [
            {
                "event_index": 0,
                "stage": "validate_input",
                "subsystem": "io_validator",
                "event_type": "validated",
                "payload": {"execution_id": "golden-visualisation-trace"},
            },
            {
                "event_index": 4,
                "stage": "run_pre_hooks",
                "subsystem": "hooks",
                "event_type": "cluster_before",
                "payload": {"execution_id": "golden-visualisation-trace"},
            },
        ],
    }
    trace_path = tmp_path / "trace.json"
    trace_path.write_text(json.dumps(trace), encoding="utf-8")

    run_a = run_module("-m", "cognition.ui", "--trace", str(trace_path), "--timeline", "--no-color")
    run_b = run_module("-m", "cognition.ui", "--trace", str(trace_path), "--timeline", "--no-color")

    assert run_a.returncode == 0, run_a.stderr
    assert run_b.returncode == 0, run_b.stderr
    assert run_a.stdout == run_b.stdout
    assert "[00:00.004] run_pre_hooks -> hooks" in run_a.stdout
