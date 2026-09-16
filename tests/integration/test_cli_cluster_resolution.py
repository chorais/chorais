from __future__ import annotations

import pytest

from tests.verification._helpers import parse_kv_lines, run_module


pytestmark = pytest.mark.integration


def test_cli_accepts_short_cluster_reference() -> None:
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
        "integration cluster short ref",
    )
    assert result.returncode == 0, result.stderr
    parsed = parse_kv_lines(result.stdout)
    assert "trace_hash" in parsed


def test_cli_accepts_path_cluster_reference() -> None:
    result = run_module(
        "-m",
        "cognition.cli",
        "--provider",
        "local",
        "--persona",
        "analyst@1.0",
        "--cluster",
        "path:standard_library/clusters/arbiter/1.0.0/arbiter.chord",
        "--query",
        "integration cluster path ref",
    )
    assert result.returncode == 0, result.stderr
    parsed = parse_kv_lines(result.stdout)
    assert "trace_hash" in parsed
