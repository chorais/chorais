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


def test_cognition_cli_and_runtime_entrypoints() -> None:
    cli_result = _run_module(
        "-m",
        "cognition.cli",
        "--provider",
        "local",
        "--query",
        "integration test query",
    )
    runtime_result = _run_module(
        "-m",
        "cognition.engine.runtime",
        "--provider",
        "local",
        "--query",
        "integration runtime query",
    )

    assert cli_result.returncode == 0, cli_result.stderr
    assert runtime_result.returncode == 0, runtime_result.stderr
    assert "selected_persona=" in cli_result.stdout
    assert "trace_hash=" in cli_result.stdout
    assert "selected_persona=" in runtime_result.stdout


def test_cognition_debugger_cli_surface(tmp_path: Path) -> None:
    trace_payload = {
        "execution_id": "cli-debug-exec-001",
        "events": [
            {
                "event_index": 0,
                "stage": "validate_input",
                "subsystem": "io_validator",
                "event_type": "validated",
                "payload": {"execution_id": "cli-debug-exec-001"},
            },
            {
                "event_index": 1,
                "stage": "execute_personas",
                "subsystem": "persona",
                "event_type": "persona_executed",
                "payload": {"execution_id": "cli-debug-exec-001"},
            },
        ],
    }
    trace_file = tmp_path / "cli_trace.json"
    trace_file.write_text(json.dumps(trace_payload, sort_keys=True), encoding="utf-8")

    debug_result = _run_module(
        "-m",
        "cognition.debugger.cli",
        "cognition",
        "--trace",
        str(trace_file),
        "--format",
        "json",
        "--cmd",
        "step-over",
    )

    assert debug_result.returncode == 0, debug_result.stderr
    payload = json.loads(debug_result.stdout)
    assert payload["event_count"] == 2
    assert payload["command"] == "step-over"
