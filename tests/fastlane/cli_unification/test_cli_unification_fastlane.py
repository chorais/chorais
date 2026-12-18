from __future__ import annotations

from pathlib import Path
from types import SimpleNamespace

import pytest

import chord.cli as chord_cli
from chord.test_runner import cli as runner_cli
from chord.test_runner.loader import LoadedChordSource


@pytest.fixture()
def _patch_fast_pipeline(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> dict[str, int]:
    calls = {"replay": 0, "golden": 0}

    source_path = tmp_path / "sample.chord"
    source_path.write_text("scena > Sample@1.0.0 {}\n", encoding="utf-8")

    def fake_load_chord_file(path: str, *, encoding: str = "utf-8") -> LoadedChordSource:
        _ = encoding
        return LoadedChordSource(
            path=Path(path),
            source="scena > Sample@1.0.0 {}\n",
            filename=str(path),
            stdlib_records=(),
        )

    def fake_build_scena(source: str, *, filename: str | None = None) -> dict[str, object]:
        _ = (source, filename)
        return {"scena": "ok"}

    def fake_build_ir(source: str, *, filename: str | None = None) -> SimpleNamespace:
        _ = (source, filename)
        return SimpleNamespace(file_ir=SimpleNamespace(scenas={"sample": object()}))

    def fake_build_effective_ir(file_ir: object) -> dict[str, object]:
        _ = file_ir
        return {"effective": "ok"}

    def fake_execute_runtime(
        source: str,
        *,
        canonical_scena: object,
        filename: str | None = None,
        mode: str = "test",
    ) -> dict[str, object]:
        _ = (source, canonical_scena, filename)
        return {
            "mode": mode,
            "status": "terminated",
            "trace": [{"step": "runtime"}],
            "output": {"value": 1},
        }

    def fake_validate_replay(runtime_result: object, *, expected_digest: str | None = None) -> SimpleNamespace:
        _ = runtime_result
        _ = expected_digest
        calls["replay"] += 1
        return SimpleNamespace(is_valid=True, digest="digest-123", message="ok")

    def fake_compare_golden(
        *,
        source_path: Path,
        actual_payload: dict[str, object],
        update: bool = False,
        generate: bool = False,
        suppress_warning: bool = False,
    ) -> SimpleNamespace:
        _ = (source_path, actual_payload, update, generate, suppress_warning)
        calls["golden"] += 1
        return SimpleNamespace(matched=True, exists=True, message="golden file matched", path=source_path)

    monkeypatch.setattr(runner_cli.loader, "load_chord_file", fake_load_chord_file)
    monkeypatch.setattr(runner_cli.scena_adapter, "build_scena", fake_build_scena)
    monkeypatch.setattr(runner_cli.ir_adapter, "build_ir", fake_build_ir)
    monkeypatch.setattr(runner_cli.effective_ir_adapter, "build_effective_ir", fake_build_effective_ir)
    monkeypatch.setattr(runner_cli.runtime_adapter, "execute_runtime", fake_execute_runtime)
    monkeypatch.setattr(runner_cli.replay_validator, "validate_replay", fake_validate_replay)
    monkeypatch.setattr(runner_cli.golden_file, "compare_golden", fake_compare_golden)

    calls["path"] = str(source_path)  # type: ignore[index]
    return calls


def test_cli_smoke_run_and_test_commands_route_to_unified_pipeline(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    recorded: list[tuple[str, str]] = []

    def fake_run_pipeline(
        path: str,
        *,
        mode: str,
        encoding: str = "utf-8",
        no_color: bool = False,
        update_golden: bool = False,
        generate_golden: bool = False,
        suppress_golden_warning: bool = False,
        # WS3-D D5 (addendum WS3-D-OUTPUT-01): the run handler forwards --output.
        output_format: str | None = None,
    ) -> int:
        _ = (encoding, no_color, update_golden, generate_golden, suppress_golden_warning, output_format)
        recorded.append((mode, path))
        return 0

    monkeypatch.setattr(chord_cli, "run_test_runner_pipeline", fake_run_pipeline)

    assert chord_cli.main(["run", "examples/chord/basic.chord", "--no-color"]) == 0
    assert chord_cli.main(["test", "examples/chord/basic.chord", "--no-color"]) == 0
    assert recorded == [
        ("run", "examples/chord/basic.chord"),
        ("test", "examples/chord/basic.chord"),
    ]


def test_cli_smoke_run_and_test_execute_without_error(
    _patch_fast_pipeline: dict[str, int], capsys: pytest.CaptureFixture[str]
) -> None:
    path = _patch_fast_pipeline["path"]  # type: ignore[index]

    assert chord_cli.main(["run", path, "--no-color"]) == 0
    run_output = capsys.readouterr().out
    assert '"mode": "run"' in run_output

    assert chord_cli.main(["test", path, "--no-color"]) == 0
    test_output = capsys.readouterr().out
    assert "[stage] replay" in test_output


def test_run_mode_is_deterministic(_patch_fast_pipeline: dict[str, int], capsys: pytest.CaptureFixture[str]) -> None:
    path = _patch_fast_pipeline["path"]  # type: ignore[index]

    assert runner_cli.run_pipeline(path, mode="run", no_color=True) == 0
    first = capsys.readouterr().out

    assert runner_cli.run_pipeline(path, mode="run", no_color=True) == 0
    second = capsys.readouterr().out

    assert first == second


def test_no_color_run_mode_has_no_ansi(
    _patch_fast_pipeline: dict[str, int], capsys: pytest.CaptureFixture[str]
) -> None:
    path = _patch_fast_pipeline["path"]  # type: ignore[index]

    assert runner_cli.run_pipeline(path, mode="run", no_color=True) == 0
    output = capsys.readouterr().out

    assert "\x1b[" not in output


def test_no_color_test_mode_has_no_ansi(
    _patch_fast_pipeline: dict[str, int], capsys: pytest.CaptureFixture[str]
) -> None:
    path = _patch_fast_pipeline["path"]  # type: ignore[index]

    assert runner_cli.run_pipeline(path, mode="test", no_color=True) == 0
    output = capsys.readouterr().out

    assert "\x1b[" not in output


def test_test_mode_runs_replay_and_golden(
    _patch_fast_pipeline: dict[str, int], capsys: pytest.CaptureFixture[str]
) -> None:
    path = _patch_fast_pipeline["path"]  # type: ignore[index]

    assert runner_cli.run_pipeline(path, mode="test", no_color=True) == 0
    output = capsys.readouterr().out

    assert _patch_fast_pipeline["replay"] == 1
    assert _patch_fast_pipeline["golden"] == 1
    assert "[stage] replay" in output
    assert "[stage] golden" in output


def test_run_mode_skips_replay_and_golden(
    _patch_fast_pipeline: dict[str, int], capsys: pytest.CaptureFixture[str]
) -> None:
    path = _patch_fast_pipeline["path"]  # type: ignore[index]

    assert runner_cli.run_pipeline(path, mode="run", no_color=True) == 0
    output = capsys.readouterr().out

    assert _patch_fast_pipeline["replay"] == 0
    assert _patch_fast_pipeline["golden"] == 0
    assert "[stage] replay" not in output
    assert "[stage] golden" not in output
