from __future__ import annotations

import pytest

from tests.verification._helpers import parse_kv_lines, run_module


pytestmark = pytest.mark.integration


def test_golden_cli_deterministic_output_and_trace_hash() -> None:
    run_a = run_module("-m", "cognition.cli", "--provider", "local", "--query", "golden cli")
    run_b = run_module("-m", "cognition.cli", "--provider", "local", "--query", "golden cli")

    assert run_a.returncode == 0, run_a.stderr
    assert run_b.returncode == 0, run_b.stderr

    lines_a = parse_kv_lines(run_a.stdout)
    lines_b = parse_kv_lines(run_b.stdout)

    assert lines_a.get("selected_persona") == lines_b.get("selected_persona")
    assert lines_a.get("trace_hash") == lines_b.get("trace_hash")
    assert "llm_output" in lines_a
