from __future__ import annotations

import pytest

from tests.verification._helpers import run_module


pytestmark = pytest.mark.integration


def test_dark_simulation_invalid_provider_flag() -> None:
    result = run_module("-m", "cognition.simulation", "--provider", "invalid")
    assert result.returncode != 0
    assert "invalid choice" in (result.stderr or result.stdout)


def test_dark_simulation_missing_persona_file() -> None:
    result = run_module(
        "-m",
        "cognition.simulation",
        "--provider",
        "local",
        "--persona",
        "/tmp/no-such-persona.json",
    )
    assert result.returncode != 0
