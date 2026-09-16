from __future__ import annotations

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


def test_cognition_simulation_cli_local() -> None:
    result = _run_module(
        "-m",
        "cognition.simulation",
        "--provider",
        "local",
        "--query",
        "evaluate deterministic simulation",
    )

    assert result.returncode == 0, result.stderr
    assert "persona_scores=" in result.stdout
    assert "consensus=" in result.stdout
    assert "selected_persona=" in result.stdout
    assert "evaluation_summary=" in result.stdout
