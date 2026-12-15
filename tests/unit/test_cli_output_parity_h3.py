"""H3 CLI output-parity conformance tests (chord run vs chorais run).

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01
(ADDENDUM WS3-D-H3, CLI Output-Option Alignment).

Executes the CLI-PARITY families specified in H3-D4 against the two canonical
composition-output surfaces, using subprocess invocations of the installed
console scripts (``.venv/bin/chord`` and ``.venv/bin/chorais``). Sources are
literal-only declared-output fixtures in the WS3-D profile scaffolding (no
provider, no probe wheel) mirroring
``tests/unit/test_ws3d_scena_output_realisation.py``.

Where the two CLIs are KNOWN to diverge (CLI-PARITY-01 text mode; YAML degrade
path), the tests assert the DOCUMENTED CURRENT behaviour of each surface and
are labelled DOCUMENTED-DIVERGENCE with references to the divergence record
H3-D2 — they do not assert parity that does not exist.

No source file is modified; this module is additive-only evidence.
"""

from __future__ import annotations

import json
import os
import subprocess
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
CHORD = REPO_ROOT / ".venv" / "bin" / "chord"
CHORAIS = REPO_ROOT / ".venv" / "bin" / "chorais"
SUBPROCESS_TIMEOUT = 60

_PROFILES = """
profile chorais@1.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}

persona > cognition ProbeWorker@1.0.0 {
  profile: "chorais@1.0"
  description: "system probe persona"
}

cluster > cognition ProbeCluster@1.0.0 {
  profile: "chorais@1.0"
  description: "system probe cluster"
}

assembly Main@1.0.0 {
  profile: "chorais@1.0"
  description: "system probe assembly"
}

chorus > ProbeSuite@1.0.0 {
  assemblies {
    main Main@1.0.0
  }
}
"""


def _scena(body: str, metadata: str = '    example: "h3-cli-parity"\n') -> str:
    return (
        _PROFILES
        + "\nscena > ProbeScena@1.0.0 {\n"
        + body
        + "\n  run {\n    chorus: ProbeSuite@1.0.0\n  }\n\n  metadata {\n"
        + metadata
        + "  }\n}\n"
    )


# CLI-PARITY-02/05: single literal + structured list output.
_SINGLE_STRUCTURED_SOURCE = _scena(
    """  stage End {}
  outputs {
    plain: "literal-value"
    items: ["alpha", "beta"]
  }
"""
)

# CLI-PARITY-04: three declared outputs in authored order. Names are chosen
# alphabetically so authored order and key-sorted serialisation order coincide
# (JSON carriage is key-sorted; the chord text block is authored-order —
# H3-D2 §4) without weakening the declared-order assertion.
_MULTI_SOURCE = _scena(
    """  stage End {}
  outputs {
    alpha: "one"
    bravo: "two"
    charlie: "three"
  }
"""
)

# CLI-PARITY-08: no declared outputs block at all.
_NO_OUTPUTS_SOURCE = _scena("  stage End {}\n")

# CLI-PARITY-07: declared output references a stage that never ran.
_MISSING_SOURCE = _scena(
    """  stage End {}
  outputs {
    broken: "${stages.stage_Absent.echo.output_text}"
  }
"""
)

# CLI-PARITY-01: minimal single-output source for the text-mode divergence
# assertions.
_TEXT_SOURCE = _scena(
    """  stage End {}
  outputs {
    plain: "literal-value"
  }
"""
)

_RESULTS: dict[tuple[str, str, str], subprocess.CompletedProcess[str]] = {}


def _run(cli: str, fmt_flag: str, fmt: str, source: str, tmp_path: Path) -> subprocess.CompletedProcess[str]:
    """Invoke one run CLI, caching per (cli, fmt, source) to keep runtime modest.

    chorais' global ``--output-format`` must precede the subcommand (main.py
    L228–235); chord's per-command ``--output`` follows the subcommand.
    """
    key = (cli, fmt, source)
    if key in _RESULTS:
        return _RESULTS[key]
    path = tmp_path / "fixture.chord"
    path.write_text(source, encoding="utf-8")
    if cli == "chord":
        argv = [str(CHORD), "run", "--output", fmt, str(path)]
    else:
        argv = [str(CHORAIS), "--output-format", fmt, "run", str(path)]
    result = subprocess.run(
        argv,
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        timeout=SUBPROCESS_TIMEOUT,
        env=dict(os.environ),
    )
    _RESULTS[key] = result
    return result


# ---------------------------------------------------------------------------
# CLI-PARITY-02 — JSON success: both CLIs publish equal declared outputs
# ---------------------------------------------------------------------------


def test_cli_parity_02_json_success_outputs_equal(tmp_path: Path) -> None:
    chord = _run("chord", "--output", "json", _SINGLE_STRUCTURED_SOURCE, tmp_path)
    chorais = _run("chorais", "--output-format", "json", _SINGLE_STRUCTURED_SOURCE, tmp_path)
    assert chord.returncode == 0, chord.stderr
    assert chorais.returncode == 0, chorais.stderr
    chord_payload = json.loads(chord.stdout)
    chorais_envelope = json.loads(chorais.stdout)
    # Additive declared-output carriage present on both surfaces.
    assert chord_payload["outputs"] == {"plain": "literal-value", "items": ["alpha", "beta"]}
    assert chorais_envelope["outputs"] == {"plain": "literal-value", "items": ["alpha", "beta"]}
    # The two derivation paths agree (chord: lowering metadata scena_outputs;
    # chorais: independent source re-parse — H3-D2 §3).
    assert chord_payload["outputs"] == chorais_envelope["outputs"]
    assert not chord_payload.get("outputs_failures")
    assert not chorais_envelope.get("outputs_failures")


# ---------------------------------------------------------------------------
# CLI-PARITY-04 — multiple declared outputs in declared order
# ---------------------------------------------------------------------------


def test_cli_parity_04_multiple_declared_outputs_declared_order(tmp_path: Path) -> None:
    chord = _run("chord", "--output", "json", _MULTI_SOURCE, tmp_path)
    chorais = _run("chorais", "--output-format", "json", _MULTI_SOURCE, tmp_path)
    assert chord.returncode == 0, chord.stderr
    assert chorais.returncode == 0, chorais.stderr
    chord_outputs = json.loads(chord.stdout)["outputs"]
    chorais_outputs = json.loads(chorais.stdout)["outputs"]
    expected = {"alpha": "one", "bravo": "two", "charlie": "three"}
    assert chord_outputs == expected
    assert chorais_outputs == expected
    # Declared-order carriage: names coincide alphabetically with authored
    # order by fixture design (H3-D2 §4 records the sorted-vs-authored fact).
    assert list(chord_outputs) == ["alpha", "bravo", "charlie"]
    assert list(chorais_outputs) == ["alpha", "bravo", "charlie"]
    assert chord_outputs == chorais_outputs


# ---------------------------------------------------------------------------
# CLI-PARITY-05 — structured output preserved as JSON types
# ---------------------------------------------------------------------------


def test_cli_parity_05_structured_output_types_preserved(tmp_path: Path) -> None:
    chord = _run("chord", "--output", "json", _SINGLE_STRUCTURED_SOURCE, tmp_path)
    chorais = _run("chorais", "--output-format", "json", _SINGLE_STRUCTURED_SOURCE, tmp_path)
    assert chord.returncode == 0, chord.stderr
    assert chorais.returncode == 0, chorais.stderr
    chord_items = json.loads(chord.stdout)["outputs"]["items"]
    chorais_items = json.loads(chorais.stdout)["outputs"]["items"]
    assert isinstance(chord_items, list) and chord_items == ["alpha", "beta"]
    assert isinstance(chorais_items, list) and chorais_items == ["alpha", "beta"]


# ---------------------------------------------------------------------------
# CLI-PARITY-08 — no declared outputs: additive keys absent on both surfaces
# ---------------------------------------------------------------------------


def test_cli_parity_08_no_declared_outputs_no_outputs_key(tmp_path: Path) -> None:
    chord = _run("chord", "--output", "json", _NO_OUTPUTS_SOURCE, tmp_path)
    chorais = _run("chorais", "--output-format", "json", _NO_OUTPUTS_SOURCE, tmp_path)
    assert chord.returncode == 0, chord.stderr
    assert chorais.returncode == 0, chorais.stderr
    chord_payload = json.loads(chord.stdout)
    chorais_envelope = json.loads(chorais.stdout)
    # chord: byte-identical presentation to the canonical no-outputs run —
    # no additive keys (OB-15, reporter.py).
    assert "outputs" not in chord_payload
    assert "outputs_failures" not in chord_payload
    # chorais: _envelope_declared_outputs returns None → envelope unchanged.
    assert "outputs" not in chorais_envelope
    assert "outputs_failures" not in chorais_envelope


# ---------------------------------------------------------------------------
# CLI-PARITY-15-adjacent — invalid format explicitly rejected (exit 2)
# ---------------------------------------------------------------------------


def test_cli_parity_15_adjacent_invalid_format_rejected(tmp_path: Path) -> None:
    chord = _run("chord", "--output", "bogus", _TEXT_SOURCE, tmp_path)
    chorais = _run("chorais", "--output-format", "bogus", _TEXT_SOURCE, tmp_path)
    # argparse `choices` rejection on both surfaces (H3-D2 §6).
    assert chord.returncode == 2
    assert chorais.returncode == 2


# ---------------------------------------------------------------------------
# CLI-PARITY-07 — missing output reference: attributable failure, exit 0
# ---------------------------------------------------------------------------


def test_cli_parity_07_missing_output_reference_attributable(tmp_path: Path) -> None:
    chord = _run("chord", "--output", "json", _MISSING_SOURCE, tmp_path)
    chorais = _run("chorais", "--output-format", "json", _MISSING_SOURCE, tmp_path)
    # `terminated` is the normal-completion status; both CLIs exit 0 and carry
    # the attributable failure in the payload (H3-D2 §10 — pinned via H3-D7 Q7).
    assert chord.returncode == 0, chord.stderr
    assert chorais.returncode == 0, chorais.stderr
    chord_payload = json.loads(chord.stdout)
    chorais_envelope = json.loads(chorais.stdout)
    assert chord_payload["outputs"] == {}
    assert chorais_envelope["outputs"] == {}
    assert (
        chord_payload["outputs_failures"]["broken"]["last_error_code"]
        == "binding.reference.unresolved_path"
    )
    assert (
        chorais_envelope["outputs_failures"]["broken"]["last_error_code"]
        == "binding.reference.unresolved_path"
    )


# ---------------------------------------------------------------------------
# DOCUMENTED-DIVERGENCE (CLI-PARITY-01) — text mode is not parity today
# ---------------------------------------------------------------------------


def test_documented_divergence_parity_01_text_mode(tmp_path: Path) -> None:
    """CLI-PARITY-01 as DOCUMENTED-DIVERGENCE.

    chord run --output text renders the human-readable OUTPUTS block
    (reporter.py _print_outputs_text_block); chorais --output-format text run
    renders the full indented JSON envelope (main.py L1184–1185 else-branch).
    H3-D2 §2 records this divergence; no cross-CLI text parity is asserted.
    """
    chord = _run("chord", "--output", "text", _TEXT_SOURCE, tmp_path)
    chorais = _run("chorais", "--output-format", "text", _TEXT_SOURCE, tmp_path)
    assert chord.returncode == 0, chord.stderr
    assert chorais.returncode == 0, chorais.stderr
    # chord text = OUTPUTS block.
    assert "OUTPUTS" in chord.stdout
    assert "=======" in chord.stdout
    assert "plain:" in chord.stdout
    assert "literal-value" in chord.stdout
    # chorais text = indented JSON envelope (the else-branch degrade).
    envelope = json.loads(chorais.stdout)
    assert envelope["outputs"] == {"plain": "literal-value"}
    assert "OUTPUTS" not in chorais.stdout


# ---------------------------------------------------------------------------
# CLI-PARITY-03 — YAML success (real PyYAML today; degrade path documented)
# ---------------------------------------------------------------------------


def test_cli_parity_03_yaml_success_outputs_equal(tmp_path: Path) -> None:
    """CLI-PARITY-03 as CURRENT-BEHAVIOUR assertion.

    Both surfaces are real PyYAML today; each carries a silent
    degrade-to-JSON-on-ImportError fallback (H3-D2 §5). yaml.safe_load accepts
    either, so the parse below holds under degradation too; the equality and
    key assertions pin the current real-YAML behaviour.
    """
    yaml = pytest.importorskip("yaml")
    chord = _run("chord", "--output", "yaml", _SINGLE_STRUCTURED_SOURCE, tmp_path)
    chorais = _run("chorais", "--output-format", "yaml", _SINGLE_STRUCTURED_SOURCE, tmp_path)
    assert chord.returncode == 0, chord.stderr
    assert chorais.returncode == 0, chorais.stderr
    chord_payload = yaml.safe_load(chord.stdout)
    chorais_envelope = yaml.safe_load(chorais.stdout)
    assert chord_payload["outputs"] == {"plain": "literal-value", "items": ["alpha", "beta"]}
    assert chorais_envelope["outputs"] == {"plain": "literal-value", "items": ["alpha", "beta"]}
    assert chord_payload["outputs"] == chorais_envelope["outputs"]
