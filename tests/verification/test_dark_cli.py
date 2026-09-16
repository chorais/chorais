from __future__ import annotations

import pytest

from tests.verification._helpers import run_module


pytestmark = pytest.mark.integration


def test_dark_cli_invalid_provider_flag() -> None:
    result = run_module("-m", "cognition.cli", "--provider", "invalid-provider")
    assert result.returncode != 0
    assert "invalid choice" in (result.stderr or result.stdout)


def test_dark_cli_missing_persona_file() -> None:
    result = run_module("-m", "cognition.cli", "--provider", "local", "--persona", "/tmp/does-not-exist.json")
    assert result.returncode != 0
