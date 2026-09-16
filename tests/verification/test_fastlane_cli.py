from __future__ import annotations

import pytest

from tests.verification._helpers import timed_run_module


pytestmark = pytest.mark.integration


def test_fastlane_cli_local_under_two_seconds() -> None:
    result, elapsed = timed_run_module("-m", "cognition.cli", "--provider", "local", "--query", "fastlane cli")
    assert result.returncode == 0, result.stderr
    assert elapsed < 2.0
