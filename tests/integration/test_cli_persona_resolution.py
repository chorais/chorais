from __future__ import annotations

import pytest

from tests.verification._helpers import parse_kv_lines, run_module


pytestmark = pytest.mark.integration


def test_cli_accepts_short_persona_reference() -> None:
    result = run_module(
        "-m",
        "cognition.cli",
        "--provider",
        "local",
        "--persona",
        "analyst@1.0",
        "--cluster",
        "arbiter@1.0",
        "--query",
        "integration persona short ref",
    )
    assert result.returncode == 0, result.stderr
    parsed = parse_kv_lines(result.stdout)
    assert parsed.get("selected_persona") == "analyst"


def test_cli_accepts_namespaced_persona_reference() -> None:
    result = run_module(
        "-m",
        "cognition.cli",
        "--provider",
        "local",
        "--persona",
        "core/analyst@1.0.0",
        "--cluster",
        "arbiter@1.0",
        "--query",
        "integration persona namespaced ref",
    )
    assert result.returncode == 0, result.stderr
    parsed = parse_kv_lines(result.stdout)
    assert parsed.get("selected_persona") == "analyst"
