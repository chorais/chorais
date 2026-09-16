from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest


pytestmark = pytest.mark.integration


ROOT = Path(__file__).resolve().parents[2]


def _run_module(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, *args],
        cwd=ROOT,
        check=False,
        text=True,
        capture_output=True,
    )


def test_ui_persona_and_cluster_views_execute() -> None:
    persona_result = _run_module("-m", "cognition.ui", "--persona", "analyst_core", "--no-color")
    cluster_result = _run_module("-m", "cognition.ui", "--cluster", "debatecluster", "--no-color")

    assert persona_result.returncode == 0, persona_result.stderr
    assert cluster_result.returncode == 0, cluster_result.stderr
    assert "Persona:" in persona_result.stdout
    assert "Cluster:" in cluster_result.stdout


def test_ui_trace_timeline_view_executes(tmp_path: Path) -> None:
    trace_payload = {
        "execution_id": "ui-trace-001",
        "events": [
            {
                "event_index": 0,
                "stage": "validate_input",
                "subsystem": "io_validator",
                "event_type": "validated",
                "payload": {"execution_id": "ui-trace-001"},
            },
            {
                "event_index": 1,
                "stage": "execute_personas",
                "subsystem": "persona",
                "event_type": "persona_executed",
                "payload": {"execution_id": "ui-trace-001", "persona_id": "analyst-core"},
            },
        ],
    }
    trace_file = tmp_path / "trace.json"
    trace_file.write_text(json.dumps(trace_payload), encoding="utf-8")

    result = _run_module(
        "-m",
        "cognition.ui",
        "--trace",
        str(trace_file),
        "--timeline",
        "--summary",
        "--no-color",
    )

    assert result.returncode == 0, result.stderr
    assert "Timeline" in result.stdout
    assert "By Subsystem" in result.stdout
