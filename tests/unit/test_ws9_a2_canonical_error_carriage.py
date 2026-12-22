"""WS-9 A-2 — additive canonical-error carriage on chord-path failures.

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS9-BROWSER-DEMONSTRATION-
IMPLEMENTATION-COMMISSION-01 (WS9-M1, Sutarti adaptation A-2, authorised by
the WS-9 Design Assessment Final Acceptance A3).

Validates that ``SutartiRuntime._execute_via_chorais`` failures now carry an
additive ``canonical_error`` field projected from the exception's OWN
existing identity — no invented codes, no coercion, no new taxonomy:

- ``TypedRuntimeError`` -> its existing ``to_payload()`` contract.
- chord family (``ChordIngestionError`` incl. ``ChordIRError`` /
  ``ChordRuntimeError``) -> the exception's own ``code`` / ``message``
  (/ ``filename``) attributes with ``error_type`` set to the class name.
- Any other exception -> ``canonical_error: None`` with the existing
  bare-string ``error`` fallback unchanged.

Also proves the pre-existing string-only failure paths (no chord file /
file not found) are untouched, and that every other key on the failed
result is unchanged.

Real fixtures through the real production bootstrap (``run_chord_file``);
no fake execution engine. ``CHORAIS_OLLAMA_ENDPOINT`` is deliberately unset
so the governance fixture fails closed deterministically.

Evidence: tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS9-IMPL-D2.
"""

from __future__ import annotations

from pathlib import Path

import pytest

from sutarti.runtime.core import SutartiRuntime

D01_FIXTURE = "tests/fixtures/wsle/language_features/dark/d01_duplicate_let.chord"
SKY_BLUE_FIXTURE = "tests/fixtures/breakthrough/sky_blue.chord"


@pytest.fixture(autouse=True)
def _no_ollama(monkeypatch: pytest.MonkeyPatch) -> None:
    """Deterministic fail-closed governance posture (WS9-M1 evidence note:
    the dev shell exports CHORAIS_OLLAMA_ENDPOINT; the fail-closed refusal
    is only deterministic with it unset)."""
    monkeypatch.delenv("CHORAIS_OLLAMA_ENDPOINT", raising=False)


@pytest.fixture(autouse=True)
def _hermetic_evidence_dir(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Keep real evidence persistence out of the repo trace corpus."""
    monkeypatch.setattr(
        "chord.test_runner.evidence.DEFAULT_EVIDENCE_DIR", tmp_path / "traces"
    )


# ---------------------------------------------------------------------------
# Real chord-path failures carry the additive canonical_error field
# ---------------------------------------------------------------------------


def test_d01_ingestion_failure_carries_canonical_error(tmp_path: Path) -> None:
    runtime = SutartiRuntime(
        node_id="sutarti-ws9-a2-d01", chorais_runtime_hub=object()
    )
    result = runtime.execute(chord_file=D01_FIXTURE, query="ws9 a2")

    assert result["status"] == "failed"
    canonical = result["canonical_error"]
    assert canonical is not None
    assert canonical["error_code"] == "chord.ir_error"
    assert canonical["error_type"] == "ChordIRError"
    assert isinstance(canonical["message"], str) and canonical["message"]
    assert canonical["filename"] == D01_FIXTURE


def test_governance_fail_closed_failure_carries_canonical_error(
    tmp_path: Path,
) -> None:
    runtime = SutartiRuntime(
        node_id="sutarti-ws9-a2-gov", chorais_runtime_hub=object()
    )
    result = runtime.execute(chord_file=SKY_BLUE_FIXTURE, query="ws9 a2")

    assert result["status"] == "failed"
    canonical = result["canonical_error"]
    assert canonical is not None
    assert canonical["error_code"] == "chord.runtime_error"
    assert canonical["error_type"] == "ChordRuntimeError"
    # The refusal names the actual missing precondition — no generic
    # placeholder, no invented taxonomy.
    assert "CHORAIS_OLLAMA_ENDPOINT" in canonical["message"]


def test_string_fallback_is_preserved_alongside_canonical_error(
    tmp_path: Path,
) -> None:
    runtime = SutartiRuntime(
        node_id="sutarti-ws9-a2-fallback", chorais_runtime_hub=object()
    )
    result = runtime.execute(chord_file=SKY_BLUE_FIXTURE, query="ws9 a2")

    # The existing bare-string error field is unchanged — canonical_error
    # is purely additive (A-2: existing status and error fields preserved).
    assert isinstance(result["error"], str) and result["error"]
    assert result["status"] == "failed"
    assert result["exec_id"]
    assert result["node_id"] == "sutarti-ws9-a2-fallback"


# ---------------------------------------------------------------------------
# Pre-existing string-only failure paths are untouched
# ---------------------------------------------------------------------------


def test_missing_chord_file_remains_string_only(tmp_path: Path) -> None:
    runtime = SutartiRuntime(node_id="sutarti-ws9-a2-nofile")
    result = runtime._execute_via_chorais(
        {"exec_id": "ws9-nofile", "parameters": {"query": "ws9 a2"}}
    )

    assert result["status"] == "failed"
    assert result["error"] == "No chord file specified"
    assert "canonical_error" not in result


def test_nonexistent_chord_file_remains_string_only(tmp_path: Path) -> None:
    runtime = SutartiRuntime(
        node_id="sutarti-ws9-a2-missing", chorais_runtime_hub=object()
    )
    result = runtime.execute(
        chord_file=str(tmp_path / "does-not-exist.chord"), query="ws9 a2"
    )

    assert result["status"] == "failed"
    assert "Chord file not found" in result["error"]
    assert "canonical_error" not in result


def test_completed_run_has_no_canonical_error_key(tmp_path: Path) -> None:
    """canonical_error is carriage on failures only; successful results do
    not grow the field (additive-on-failure contract)."""
    runtime = SutartiRuntime(
        node_id="sutarti-ws9-a2-ok", chorais_runtime_hub=object()
    )
    result = runtime.execute(
        chord_file="tests/fixtures/chorus/minimal.chord", query="ws9 a2"
    )

    assert result["status"] == "completed"
    assert "canonical_error" not in result


# ---------------------------------------------------------------------------
# Direct projection semantics of the helper (unit level)
# ---------------------------------------------------------------------------


def test_typed_runtime_error_projects_via_existing_to_payload() -> None:
    from chorais.runtime.errors import TypedRuntimeError

    runtime = SutartiRuntime(node_id="sutarti-ws9-a2-typed")
    error = TypedRuntimeError(
        error_code="runtime.contract_error",
        error_type="TypedRuntimeError",
        message="typed failure",
        details={"key": "value"},
    )
    payload = runtime._canonical_error_payload(error)
    assert payload == error.to_payload()
    assert payload["error_code"] == "runtime.contract_error"
    assert payload["details"] == {"key": "value"}


def test_chord_runtime_error_projects_own_fields() -> None:
    from chord.errors import ChordRuntimeError

    runtime = SutartiRuntime(node_id="sutarti-ws9-a2-chord")
    error = ChordRuntimeError("boom", filename="demo.chord")
    payload = runtime._canonical_error_payload(error)
    assert payload == {
        "error_code": "chord.runtime_error",
        "error_type": "ChordRuntimeError",
        "message": "boom",
        "filename": "demo.chord",
    }


def test_chord_runtime_error_without_filename_omits_filename() -> None:
    from chord.errors import ChordRuntimeError

    runtime = SutartiRuntime(node_id="sutarti-ws9-a2-chord2")
    payload = runtime._canonical_error_payload(ChordRuntimeError("boom"))
    assert payload is not None
    assert "filename" not in payload


def test_untyped_exception_projects_none() -> None:
    runtime = SutartiRuntime(node_id="sutarti-ws9-a2-untyped")
    assert runtime._canonical_error_payload(ValueError("ordinary failure")) is None
