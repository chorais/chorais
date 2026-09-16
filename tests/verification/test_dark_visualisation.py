from __future__ import annotations

import pytest

from tests.verification._helpers import run_module


pytestmark = pytest.mark.integration


def test_dark_visualisation_invalid_persona_reference() -> None:
    result = run_module("-m", "cognition.ui", "--persona", "no-such-persona", "--no-color")
    assert result.returncode != 0
    assert "Persona reference not found" in (result.stderr + result.stdout)


def test_dark_visualisation_corrupted_trace_json(tmp_path) -> None:
    trace_path = tmp_path / "corrupted.json"
    trace_path.write_text("{not-json", encoding="utf-8")
    result = run_module("-m", "cognition.ui", "--trace", str(trace_path), "--timeline", "--no-color")
    assert result.returncode != 0
