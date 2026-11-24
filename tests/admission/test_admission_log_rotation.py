"""Tests for the admission decision-log config gate, log folder, and rotation."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import pytest

import chorais.execution.admission_runtime as admission_rt


def _settings(**overrides: Any) -> admission_rt.AdmissionLogSettings:
    base: dict[str, Any] = {
        "enabled": True,
        "max_bytes": 10 * 1024 * 1024,
        "backup_count": 5,
        "folder": None,
    }
    base.update(overrides)
    return admission_rt.AdmissionLogSettings(**base)


def _append(entry_name: str = "demo") -> None:
    admission_rt.append_admission_log_decision(
        call_site="hub",
        category="providers",
        entry_name=entry_name,
        allowed=True,
        reason="golden",
        enforcement_code="X9.ENF.ALLOW",
        diagnostic_code="NONE",
        diagnostic_message="",
        metadata_snapshot={"governance_schema_version": "chorais-governance:1.0.0"},
        trace_envelope_ref="trace-ref",
        replay_oracle_ref="oracle-ref",
    )


@pytest.fixture()
def bound_log(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> Path:
    log_path = tmp_path / "admission-decision.log"
    monkeypatch.setattr(
        "chorais.execution.admission_runtime._ADMISSION_LOG_PATH", log_path
    )
    return log_path


def test_log_path_defaults_to_home_logs_folder() -> None:
    assert _settings().log_path == (
        Path.home() / ".chorais" / "logs" / "enforcement.log"
    )


def test_log_path_honours_configured_folder(tmp_path: Path) -> None:
    settings = _settings(folder=tmp_path / "runtime-logs")
    assert settings.log_path == tmp_path / "runtime-logs" / "enforcement.log"


def test_disabled_gate_appends_nothing(
    monkeypatch: pytest.MonkeyPatch, bound_log: Path
) -> None:
    monkeypatch.setattr(
        admission_rt, "get_admission_log_settings", lambda: _settings(enabled=False)
    )
    _append()
    assert not bound_log.exists()
    assert not list(bound_log.parent.glob("admission-decision.log.*"))


def test_enabled_gate_appends(
    monkeypatch: pytest.MonkeyPatch, bound_log: Path
) -> None:
    monkeypatch.setattr(
        admission_rt, "get_admission_log_settings", lambda: _settings()
    )
    _append()
    content = bound_log.read_text(encoding="utf-8")
    assert "decision=allowed" in content
    assert "call_site=hub" in content


def test_rotation_renames_full_log(
    monkeypatch: pytest.MonkeyPatch, bound_log: Path
) -> None:
    monkeypatch.setattr(
        admission_rt, "get_admission_log_settings", lambda: _settings(max_bytes=128)
    )
    for index in range(3):
        _append(entry_name=f"entry-{index}")
    # Each append writes >128 bytes, so every append after the first rotates.
    archives = sorted(bound_log.parent.glob("admission-decision.log.*"))
    assert len(archives) == 2
    live_lines = bound_log.read_text(encoding="utf-8").strip().splitlines()
    assert len(live_lines) == 1
    assert "entry-2" in live_lines[0]


def test_rotation_prunes_beyond_backup_count(
    monkeypatch: pytest.MonkeyPatch, bound_log: Path
) -> None:
    monkeypatch.setattr(
        admission_rt,
        "get_admission_log_settings",
        lambda: _settings(max_bytes=128, backup_count=2),
    )
    for index in range(6):
        _append(entry_name=f"entry-{index}")
    archives = sorted(bound_log.parent.glob("admission-decision.log.*"))
    assert len(archives) == 2
    # Archives sort chronologically by their UTC timestamp suffix; the newest
    # two must survive.
    assert "entry-5" in bound_log.read_text(encoding="utf-8")
    for archive in archives:
        assert archive.stat().st_size > 0


def test_zero_backup_count_disables_rotation(
    monkeypatch: pytest.MonkeyPatch, bound_log: Path
) -> None:
    monkeypatch.setattr(
        admission_rt,
        "get_admission_log_settings",
        lambda: _settings(max_bytes=128, backup_count=0),
    )
    for index in range(3):
        _append(entry_name=f"entry-{index}")
    assert not list(bound_log.parent.glob("admission-decision.log.*"))
    assert len(bound_log.read_text(encoding="utf-8").strip().splitlines()) == 3


def test_load_settings_from_config_yaml(tmp_path: Path) -> None:
    config_path = tmp_path / "config.yaml"
    config_path.write_text(
        "admission_log:\n"
        "  enabled: false\n"
        "  max_bytes: 2048\n"
        "  backup_count: 3\n",
        encoding="utf-8",
    )
    settings = admission_rt.load_admission_log_settings(config_path)
    assert settings == _settings(enabled=False, max_bytes=2048, backup_count=3)


def test_load_settings_with_logs_folder(tmp_path: Path) -> None:
    config_path = tmp_path / "config.yaml"
    config_path.write_text(
        "logs:\n"
        "  folder: ~/.chorais/runtime-logs\n"
        "admission_log:\n"
        "  enabled: true\n",
        encoding="utf-8",
    )
    settings = admission_rt.load_admission_log_settings(config_path)
    assert settings.folder == Path.home() / ".chorais" / "runtime-logs"
    assert settings.log_path == (
        Path.home() / ".chorais" / "runtime-logs" / "enforcement.log"
    )


def test_load_settings_backwards_compat_x9_session_log_key(tmp_path: Path) -> None:
    config_path = tmp_path / "config.yaml"
    config_path.write_text(
        "x9_session_log:\n"
        "  enabled: false\n"
        "  max_bytes: 4096\n",
        encoding="utf-8",
    )
    settings = admission_rt.load_admission_log_settings(config_path)
    assert settings == _settings(enabled=False, max_bytes=4096)


def test_load_settings_defaults_when_section_missing(tmp_path: Path) -> None:
    config_path = tmp_path / "config.yaml"
    config_path.write_text("unrelated:\n  key: value\n", encoding="utf-8")
    assert admission_rt.load_admission_log_settings(config_path) == _settings()


def test_load_settings_defaults_when_file_missing(tmp_path: Path) -> None:
    assert (
        admission_rt.load_admission_log_settings(tmp_path / "absent.yaml") == _settings()
    )


def test_load_settings_defaults_on_malformed_yaml(tmp_path: Path) -> None:
    config_path = tmp_path / "config.yaml"
    config_path.write_text("admission_log: [unclosed\n", encoding="utf-8")
    assert admission_rt.load_admission_log_settings(config_path) == _settings()


def test_load_settings_clamps_invalid_values(tmp_path: Path) -> None:
    config_path = tmp_path / "config.yaml"
    config_path.write_text(
        "admission_log:\n"
        "  enabled: true\n"
        "  max_bytes: not-a-number\n"
        "  backup_count: -7\n",
        encoding="utf-8",
    )
    settings = admission_rt.load_admission_log_settings(config_path)
    assert settings.max_bytes == admission_rt.DEFAULT_ADMISSION_LOG_MAX_BYTES
    assert settings.backup_count == 0
