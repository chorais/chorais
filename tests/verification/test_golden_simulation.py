from __future__ import annotations

import json

import pytest

from tests.verification._helpers import run_module


pytestmark = pytest.mark.integration


def test_golden_simulation_deterministic_report() -> None:
    run_a = run_module("-m", "cognition.simulation", "--provider", "local", "--query", "golden simulation")
    run_b = run_module("-m", "cognition.simulation", "--provider", "local", "--query", "golden simulation")

    assert run_a.returncode == 0, run_a.stderr
    assert run_b.returncode == 0, run_b.stderr
    assert run_a.stdout == run_b.stdout
    assert "selected_persona=" in run_a.stdout


def test_golden_simulation_summary_metrics_shape() -> None:
    result = run_module("-m", "cognition.simulation", "--provider", "local", "--query", "metrics shape")
    assert result.returncode == 0, result.stderr
    marker = "evaluation_summary=\n"
    payload_text = result.stdout.split(marker, 1)[1]
    payload = json.loads(payload_text)
    assert sorted(payload.keys()) == ["mean_score", "score_distribution", "score_variance"]
