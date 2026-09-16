from __future__ import annotations

from tests.verification._helpers import parse_kv_lines, run_module


def test_cli_fastlane_registry_reference_smoke() -> None:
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
        "fastlane registry smoke",
    )

    assert result.returncode == 0, result.stderr
    parsed = parse_kv_lines(result.stdout)
    assert parsed.get("selected_persona") == "analyst"
    assert "trace_hash" in parsed
