"""AL3-WP-3 Stream B (DEMO-ALIGNMENT / DEMO-AL:3) — chord run evidence parity.

Commission: AL3-WP-3-COMMISSION-01 (AD-AL3-SCCD-01), Stream B "Chord
Evidence Parity". Origin: AD-AL3-WP1-REVIEW-01 Q2.

Authority finding adopted by the commission:

    Current State = Evidence Gap, not Capability Gap

Chord execution previously produced stdout only — ``RuntimeResult.trace``
events were built in memory and discarded
(``chord/test_runner/cli.py`` run-mode branch). Stream B closes the gap by
persisting a DPI-aligned ``chord_run_trace`` artefact for ``chord run``
(default-on, silent side-channel file), which the DPI provenance surfaces
expose without any DPI-side change.

Constraints proven here: stdout determinism preserved (locked contract,
``tests/fastlane/cli_unification/test_cli_unification_fastlane.py``);
no fabricated evidence (every recorded value is derived from the real
runtime result); no narrative inflation.
"""

from __future__ import annotations

import json
from pathlib import Path
from types import SimpleNamespace

import pytest

from chord.test_runner import cli as runner_cli
from chord.test_runner import evidence as chord_evidence
from chord.test_runner.loader import LoadedChordSource
from chorais.runtime.runtime_classes import to_canonical_dict
from sutarti.web.governance import GovernanceSurface

SOURCE = "scena > Sample@1.0.0 {}\n"


def _fake_runtime_result(mode: str = "run") -> dict[str, object]:
    return {
        "mode": mode,
        "status": "success",
        "trace": [
            {"event_id": "e1", "event_kind": "stage_enter", "logical_time": 0},
            {"event_id": "e2", "event_kind": "stage_exit", "logical_time": 1},
        ],
        "output": {"value": 1},
    }


@pytest.fixture()
def fast_run(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> dict[str, object]:
    """Hermetic pipeline: adapters patched, real evidence writer active."""
    source_path = tmp_path / "sample.chord"
    source_path.write_text(SOURCE, encoding="utf-8")
    runtime_result = _fake_runtime_result()

    def fake_load_chord_file(path: str, *, encoding: str = "utf-8") -> LoadedChordSource:
        _ = encoding
        return LoadedChordSource(
            path=Path(path),
            source=SOURCE,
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
        return runtime_result

    def fake_validate_replay(runtime_result: object, *, expected_digest: str | None = None) -> SimpleNamespace:
        _ = (runtime_result, expected_digest)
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
        return SimpleNamespace(matched=True, exists=True, message="golden file matched", path=source_path)

    monkeypatch.setattr(runner_cli.loader, "load_chord_file", fake_load_chord_file)
    monkeypatch.setattr(runner_cli.scena_adapter, "build_scena", fake_build_scena)
    monkeypatch.setattr(runner_cli.ir_adapter, "build_ir", fake_build_ir)
    monkeypatch.setattr(runner_cli.effective_ir_adapter, "build_effective_ir", fake_build_effective_ir)
    monkeypatch.setattr(runner_cli.runtime_adapter, "execute_runtime", fake_execute_runtime)
    monkeypatch.setattr(runner_cli.replay_validator, "validate_replay", fake_validate_replay)
    monkeypatch.setattr(runner_cli.golden_file, "compare_golden", fake_compare_golden)

    return {"source_path": source_path, "runtime_result": runtime_result}


def _read_artefact(evidence_dir: Path) -> dict:
    files = sorted(evidence_dir.glob("*.json"))
    assert len(files) == 1
    return json.loads(files[0].read_text(encoding="utf-8"))


# ---------------------------------------------------------------------------
# Evidence persistence (chord run, default-on)
# ---------------------------------------------------------------------------


def test_chord_run_persists_dpi_aligned_artefact(fast_run, tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    evidence_dir = tmp_path / "traces"
    monkeypatch.setattr(chord_evidence, "DEFAULT_EVIDENCE_DIR", evidence_dir)
    exit_code = runner_cli.run_pipeline(str(fast_run["source_path"]), mode="run", no_color=True)
    assert exit_code == 0

    artefact = _read_artefact(evidence_dir)
    assert artefact["artefact_kind"] == "chord_run_trace"
    assert artefact["artefact_version"] == 1
    assert artefact["actor_type"] == "chord_program"
    assert artefact["actor_reference"] == str(fast_run["source_path"])
    assert artefact["created_at"]
    assert artefact["execution_id"]


def test_chord_run_artefact_carries_runtime_trace_events(fast_run, tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    """The previously-discarded in-memory trace is now persisted evidence."""
    evidence_dir = tmp_path / "traces"
    monkeypatch.setattr(chord_evidence, "DEFAULT_EVIDENCE_DIR", evidence_dir)
    assert runner_cli.run_pipeline(str(fast_run["source_path"]), mode="run", no_color=True) == 0
    artefact = _read_artefact(evidence_dir)
    assert artefact["runtime_result"]["trace"] == _fake_runtime_result()["trace"]


def test_evidence_digest_matches_replay_digest(fast_run, tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    """The recorded digest is the digest the replay stage would compute —
    evidence parity, not a parallel hash implementation."""
    evidence_dir = tmp_path / "traces"
    monkeypatch.setattr(chord_evidence, "DEFAULT_EVIDENCE_DIR", evidence_dir)
    assert runner_cli.run_pipeline(str(fast_run["source_path"]), mode="run", no_color=True) == 0
    artefact = _read_artefact(evidence_dir)
    assert (
        artefact["trace_hashes"]["runtime_canonical_digest"]
        == chord_evidence.runtime_canonical_digest(fast_run["runtime_result"])
    )


def test_chord_run_stdout_unchanged_by_evidence_writer(fast_run, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]):
    """Stdout determinism contract: the evidence writer must be invisible on
    stdout (locked fastlane contract)."""
    evidence_dir = tmp_path / "traces"
    monkeypatch.setattr(chord_evidence, "DEFAULT_EVIDENCE_DIR", evidence_dir)
    assert runner_cli.run_pipeline(str(fast_run["source_path"]), mode="run", no_color=True) == 0
    first = capsys.readouterr()
    assert first.err == ""

    assert runner_cli.run_pipeline(str(fast_run["source_path"]), mode="run", no_color=True) == 0
    second = capsys.readouterr()
    assert first.out == second.out


def test_chord_test_mode_writes_no_run_artefact(fast_run, tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    """Evidence scoping is truthful: Stream B wires ``chord run``; test mode
    keeps its golden/replay assertion chain and writes no chord_run_trace."""
    evidence_dir = tmp_path / "traces"
    monkeypatch.setattr(chord_evidence, "DEFAULT_EVIDENCE_DIR", evidence_dir)
    assert runner_cli.run_pipeline(str(fast_run["source_path"]), mode="test", no_color=True) == 0
    assert not evidence_dir.exists()


def test_failed_run_still_persists_evidence(fast_run, tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    """Evidence of a failed run is still evidence: the artefact records the
    real error status and the command still exits 1 (FAT-1 truthful exit)."""
    evidence_dir = tmp_path / "traces"
    monkeypatch.setattr(chord_evidence, "DEFAULT_EVIDENCE_DIR", evidence_dir)
    monkeypatch.setattr(
        runner_cli.runtime_adapter,
        "execute_runtime",
        lambda *a, **k: _fake_runtime_result() | {"status": "error"},
    )
    assert runner_cli.run_pipeline(str(fast_run["source_path"]), mode="run", no_color=True) == 1
    artefact = _read_artefact(evidence_dir)
    assert artefact["runtime_result"]["status"] == "error"


def test_evidence_write_failure_does_not_corrupt_run(fast_run, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]):
    """If evidence cannot be persisted the failure surfaces on stderr — never
    silently — and the run outcome is unchanged."""

    def broken_persist(*args, **kwargs):
        raise OSError("disk full")

    monkeypatch.setattr(runner_cli.evidence, "persist_run_evidence", broken_persist)
    assert runner_cli.run_pipeline(str(fast_run["source_path"]), mode="run", no_color=True) == 0
    captured = capsys.readouterr()
    assert "run evidence could not be persisted" in captured.err
    assert captured.out  # run result still reported on stdout


# ---------------------------------------------------------------------------
# DPI surface integration (provenance corpus, zero DPI-side change)
# ---------------------------------------------------------------------------


def test_chord_artefact_surfaces_in_dpi_provenance_corpus(fast_run, tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    """The chord artefact dropped in the shared trace corpus appears through
    ``GovernanceSurface.list_traces`` (the DPI provenance projection) — the
    evidence chain closes without touching the DPI surface."""
    evidence_dir = tmp_path / "traces"
    monkeypatch.setattr(chord_evidence, "DEFAULT_EVIDENCE_DIR", evidence_dir)
    assert runner_cli.run_pipeline(str(fast_run["source_path"]), mode="run", no_color=True) == 0

    surface = GovernanceSurface.from_defaults(fugue_root=tmp_path / ".fugue", traces_dir=evidence_dir)
    listed = surface.list_traces()
    assert listed["available"] is True
    assert listed["total"] == 1
    entry = listed["traces"][0]
    assert entry["artefact_kind"] == "chord_run_trace"
    assert entry["actor_type"] == "chord_program"
    assert entry["actor_reference"] == str(fast_run["source_path"])
    # Hash chains the chord pathway does not produce render truthfully as
    # Unavailable — never fabricated.
    assert entry["envelope_trace_hash"] == "Unavailable"
    assert entry["engine_trace_hash"] == "Unavailable"


# ---------------------------------------------------------------------------
# Writer unit behaviour
# ---------------------------------------------------------------------------


def test_execution_id_rejects_path_traversal(tmp_path: Path):
    with pytest.raises(ValueError):
        chord_evidence.persist_run_evidence(
            _fake_runtime_result(),
            source_path=tmp_path / "sample.chord",
            execution_id="../escape",
        )


def test_execution_id_collision_produces_distinct_files(tmp_path: Path):
    result = _fake_runtime_result()
    first = chord_evidence.persist_run_evidence(
        result, source_path=tmp_path / "sample.chord", out_dir=tmp_path
    )
    second = chord_evidence.persist_run_evidence(
        result, source_path=tmp_path / "sample.chord", out_dir=tmp_path
    )
    assert first != second
    assert first.exists() and second.exists()
