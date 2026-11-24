"""Shared test-session configuration.

Redirects the admission decision-log seam away from the operator's
``~/.chorais/logs/enforcement.log`` for the whole test session. Individual
tests that need to inspect the log still bind their own path via
``monkeypatch.setattr(..., "_ADMISSION_LOG_PATH", ...)``; that override wins
for the duration of the test and this fixture's value is restored afterwards.
"""

from __future__ import annotations

from typing import Any

import pytest

import chorais.execution.admission_runtime as admission_rt


@pytest.fixture(autouse=True, scope="session")
def _session_admission_log(tmp_path_factory: pytest.TempPathFactory) -> Any:
    session_log_dir = tmp_path_factory.mktemp("admission-logs")
    original = admission_rt._ADMISSION_LOG_PATH
    admission_rt._ADMISSION_LOG_PATH = session_log_dir / "enforcement.log"
    yield admission_rt._ADMISSION_LOG_PATH
    admission_rt._ADMISSION_LOG_PATH = original
