"""CLI output-parity conformance tests (chord run vs chorais run).

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-HARDENING-ACCEPTANCE-AND-CLI-RATIFICATION-01
(ADDENDUM WS3-D-H4 gate H4-8, CP-01..CP-12; extends ADDENDUM WS3-D-H3
CLI-PARITY families retained below).

Executes the parity families against the two canonical composition-output
surfaces, using subprocess invocations of the installed console scripts
(``.venv/bin/chord`` and ``.venv/bin/chorais``). Sources are literal-only
declared-output fixtures in the WS3-D profile scaffolding (no provider, no
probe wheel) mirroring ``tests/unit/test_ws3d_scena_output_realisation.py``.

Ratified contract (Document 1, Q1–Q3 / Q5): both canonical run commands
accept ``--output text|json|yaml``; text mode renders the human-readable
OUTPUTS block (chorais adds a concise envelope summary — T2); structured
values preserve types; declared outputs are independent of trace/debug
settings. The former CLI-PARITY-01 DOCUMENTED-DIVERGENCE (chorais text =
indented JSON) was resolved by the Q3 T2 ratification.

Governance-refusal evidence (CP-06) exercises the accepted fd17 negative
governance fixture through BOTH CLIs with the accepted opt-in SQLite memory
configuration — no fixture, runtime or governance modification.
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

# CP-04: authored order deliberately NON-alphabetical so the text block's
# authored-order preservation is observable (JSON carriage stays key-sorted).
_AUTHORED_ORDER_SOURCE = _scena(
    """  stage End {}
  outputs {
    zulu: "z-value"
    alpha: "a-value"
    mike: "m-value"
  }
"""
)

# CP-05: mixed native types — numeric, boolean, explicit null, list, mapping —
# each must survive text rendering without lossy stringification (OB-G3).
_MIXED_TYPES_SOURCE = _scena(
    """  stage End {}
  outputs {
    count: 42
    flag: true
    nothing: null
    items: ["alpha", "beta"]
    mapping: { k: "v" }
  }
"""
)

_RESULTS: dict[tuple[str, str, str], subprocess.CompletedProcess[str]] = {}


def _run(
    cli: str,
    fmt_flag: str,
    fmt: str,
    source: str,
    tmp_path: Path,
    local: bool = False,
    extra_args: list[str] | None = None,
) -> subprocess.CompletedProcess[str]:
    """Invoke one run CLI, caching per invocation shape to keep runtime modest.

    chorais' global ``--output-format`` must precede the subcommand; the
    ratified per-command ``--output`` (dest ``run_output``) follows it
    (``local=True``). chord's per-command ``--output`` always follows the
    subcommand.
    """
    key = (cli, fmt, source, local, tuple(extra_args or ()))
    if key in _RESULTS:
        return _RESULTS[key]
    path = tmp_path / "fixture.chord"
    path.write_text(source, encoding="utf-8")
    if cli == "chord":
        argv = [str(CHORD), "run", "--output", fmt, str(path)]
    elif local:
        argv = [str(CHORAIS), "run", "--output", fmt, str(path)]
    else:
        argv = [str(CHORAIS), "--output-format", fmt, "run", str(path)]
    if extra_args:
        argv.extend(extra_args)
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


def _run_with_env(
    cli: str,
    fmt_flag: str,
    fmt: str,
    source_path: Path,
    env: dict[str, str],
    local: bool = False,
) -> subprocess.CompletedProcess[str]:
    """Invoke one run CLI against an EXISTING source file with a custom env.

    Used for governance-refusal parity (CP-06) and trace-independence
    (CP-11) evidence, where the accepted opt-in memory configuration or a
    stripped diagnostic environment is part of the scenario. Not cached.
    """
    if cli == "chord":
        argv = [str(CHORD), "run", "--output", fmt, str(source_path)]
    elif local:
        argv = [str(CHORAIS), "run", "--output", fmt, str(source_path)]
    else:
        argv = [str(CHORAIS), "--output-format", fmt, "run", str(source_path)]
    return subprocess.run(
        argv,
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        timeout=SUBPROCESS_TIMEOUT,
        env=env,
    )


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
# CP-01 — text output: equivalent declared values (ratified T2)
# ---------------------------------------------------------------------------


def test_cp_01_text_success_outputs_equal(tmp_path: Path) -> None:
    """CP-01 (ratification Q3, gate H4-3): both canonical run commands render
    the human-readable OUTPUTS block; chorais adds the T2 concise envelope
    summary. Declared values are equivalent across the two surfaces.
    """
    chord = _run("chord", "--output", "text", _TEXT_SOURCE, tmp_path)
    chorais = _run("chorais", "--output-format", "text", _TEXT_SOURCE, tmp_path)
    assert chord.returncode == 0, chord.stderr
    assert chorais.returncode == 0, chorais.stderr
    for out in (chord.stdout, chorais.stdout):
        assert "OUTPUTS" in out
        assert "=======" in out
        assert "plain:" in out
        assert "literal-value" in out
        # No lossy JSON envelope in text mode on either surface.
        assert '"outputs"' not in out
    # T2: the chorais text presentation also carries the concise envelope
    # summary with execution status and execution identity.
    assert "EXECUTION" in chorais.stdout
    assert "status:" in chorais.stdout
    assert "execution:" in chorais.stdout
    assert "runtime.success" in chorais.stdout
    # chord's accepted text presentation is the OUTPUTS block only.
    assert "EXECUTION" not in chord.stdout


# ---------------------------------------------------------------------------
# CP-04 — multiple declared outputs: authored ordering preserved in text
# ---------------------------------------------------------------------------


def test_cp_04_text_authored_order_preserved(tmp_path: Path) -> None:
    """CP-04 (OB-06): the text OUTPUTS block presents declared outputs in
    authored order even when authored order is non-alphabetical; the JSON
    carriage remains key-sorted by its documented contract.
    """
    chorais = _run("chorais", "--output-format", "text", _AUTHORED_ORDER_SOURCE, tmp_path, local=True)
    chord = _run("chord", "--output", "text", _AUTHORED_ORDER_SOURCE, tmp_path)
    assert chorais.returncode == 0, chorais.stderr
    assert chord.returncode == 0, chord.stderr
    expected = ["zulu:", "alpha:", "mike:"]
    for out in (chorais.stdout, chord.stdout):
        positions = [out.index(name) for name in expected]
        assert positions == sorted(positions)
    # JSON carriage stays key-sorted (documented divergence in carriage order,
    # not presentation order).
    envelope = json.loads(
        _run("chorais", "--output-format", "json", _AUTHORED_ORDER_SOURCE, tmp_path).stdout
    )
    assert list(envelope["outputs"]) == ["alpha", "mike", "zulu"]


# ---------------------------------------------------------------------------
# CP-05 — structured output: no lossy conversion in text or JSON
# ---------------------------------------------------------------------------


def test_cp_05_structured_output_no_lossy_conversion(tmp_path: Path) -> None:
    """CP-05 (OB-G3 / CLI-A05): numeric, boolean, explicit null, list and
    mapping values survive text rendering as typed literals and the JSON
    carriage as native types.
    """
    chorais_text = _run("chorais", "--output-format", "text", _MIXED_TYPES_SOURCE, tmp_path)
    chord_text = _run("chord", "--output", "text", _MIXED_TYPES_SOURCE, tmp_path)
    assert chorais_text.returncode == 0, chorais_text.stderr
    assert chord_text.returncode == 0, chord_text.stderr
    block = "\n".join(chorais_text.stdout.splitlines())
    assert "count:\n  42" in block
    assert "flag:\n  true" in block
    assert "nothing:\n  null" in block
    assert "items:\n  - alpha\n  - beta" in block
    assert 'mapping:\n  {"k": "v"}' in block
    envelope = json.loads(
        _run("chorais", "--output-format", "json", _MIXED_TYPES_SOURCE, tmp_path).stdout
    )
    outputs = envelope["outputs"]
    assert outputs["count"] == 42 and isinstance(outputs["count"], int)
    assert outputs["flag"] is True
    assert outputs["nothing"] is None
    assert outputs["items"] == ["alpha", "beta"]
    assert outputs["mapping"] == {"k": "v"}
    # chord's JSON carriage preserves the same typed values.
    chord_json = json.loads(
        _run("chord", "--output", "json", _MIXED_TYPES_SOURCE, tmp_path).stdout
    )["outputs"]
    assert chord_json == outputs


# ---------------------------------------------------------------------------
# CP-06 — governance refusal: no restricted value disclosed, attributable
# ---------------------------------------------------------------------------


def test_cp_06_governance_refusal_parity(tmp_path: Path) -> None:
    """CP-06 (OB-14 / CLI-A11): the accepted fd17 negative governance fixture
    (references the undeclared 'private' memory scope under the accepted
    governance contract) refuses identically through both CLIs. The restricted
    value is never disclosed and the declared default never converts the
    refusal into a successful fallback value (WS3-D4 safety rule).
    """
    import sqlite3

    fd17 = REPO_ROOT / "tests" / "fixtures" / "runtime" / "ws3d" / "fd17_journey_refusal.chord"
    db_path = tmp_path / "cp06-memory.db"
    env = dict(os.environ)
    env.pop("CHORAIS_LOCAL_DEVELOPMENT_PLUGINS", None)
    env["CHORAIS_MEMORY_BACKEND"] = "sqlite"
    env["CHORAIS_MEMORY_DB_PATH"] = str(db_path)
    chord = _run_with_env("chord", "--output", "text", fd17, env)
    chorais = _run_with_env("chorais", "--output-format", "text", fd17, env)
    chorais_json = _run_with_env("chorais", "--output-format", "json", fd17, env)
    # Normal terminated status: exit 0 with attributable refusal in the payload
    # (ratification Q7 qualification — output failure visible in the payload).
    assert chord.returncode == 0, chord.stderr
    assert chorais.returncode == 0, chorais.stderr
    assert chorais_json.returncode == 0, chorais_json.stderr
    for out in (chord.stdout, chorais.stdout):
        assert "leaked:" in out
        assert "[not resolved]" in out
        assert "runtime.policy.memory_scope_disallowed" in out
        # No restricted value and no successful fallback disclosed.
        assert "stored_secret" not in out
        assert "fallback" not in out
    envelope = json.loads(chorais_json.stdout)
    assert envelope["outputs"] == {}
    failure = envelope["outputs_failures"]["leaked"]
    assert failure["last_error_code"] == "runtime.policy.memory_scope_disallowed"
    # The refusal is attributable in the canonical errors, not converted.
    conn = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
    try:
        rows = conn.execute("SELECT COUNT(*) FROM memory_kv").fetchone()[0]
    finally:
        conn.close()
    assert rows == 0  # refusal produced no persistence side effect


# ---------------------------------------------------------------------------
# CP-07 — missing output reference: explicit attributable failure in text
# ---------------------------------------------------------------------------


def test_cp_07_text_missing_output_explicit_failure(tmp_path: Path) -> None:
    """CP-07 (OUT-BLOCK-5 / CLI-A12): a declared output that cannot resolve is
    presented as an explicit failure — never as an empty successful value.
    """
    chord = _run("chord", "--output", "text", _MISSING_SOURCE, tmp_path)
    chorais = _run("chorais", "--output-format", "text", _MISSING_SOURCE, tmp_path)
    assert chord.returncode == 0, chord.stderr
    assert chorais.returncode == 0, chorais.stderr
    for out in (chord.stdout, chorais.stdout):
        assert "broken:" in out
        assert "[not resolved]" in out
        assert "binding.reference.unresolved_path" in out
    # chorais T2 summary retains attributable failure information.
    assert "EXECUTION" in chorais.stdout


# ---------------------------------------------------------------------------
# CP-08 — no declared outputs: existing behaviour preserved in text
# ---------------------------------------------------------------------------


def test_cp_08_text_no_declared_outputs_summary_only(tmp_path: Path) -> None:
    """CP-08 (OUT-BLOCK-4 / CLI-A13): compositions declaring no outputs keep
    the accepted behaviour — chorais renders the T2 envelope summary only, no
    empty OUTPUTS section; chord emits the canonical runtime JSON envelope.
    """
    chorais = _run("chorais", "--output-format", "text", _NO_OUTPUTS_SOURCE, tmp_path)
    chord = _run("chord", "--output", "text", _NO_OUTPUTS_SOURCE, tmp_path)
    assert chorais.returncode == 0, chorais.stderr
    assert chord.returncode == 0, chord.stderr
    assert "OUTPUTS" not in chorais.stdout
    assert "EXECUTION" in chorais.stdout
    assert "runtime.success" in chorais.stdout
    # chord text without declared outputs = canonical runtime JSON (accepted).
    envelope = json.loads(chord.stdout)
    assert "outputs" not in envelope


# ---------------------------------------------------------------------------
# CP-09 — local and global flags: ratified precedence (per-command, global,
# default)
# ---------------------------------------------------------------------------


def test_cp_09_precedence_local_over_global(tmp_path: Path) -> None:
    """CP-09 (CLI-A07): the per-command ``--output`` takes precedence over the
    global ``--output-format`` in both directions; the global option applies
    when no per-command option is supplied (covered by the other families).
    """
    path = tmp_path / "fixture.chord"
    path.write_text(_TEXT_SOURCE, encoding="utf-8")

    def _both(global_fmt: str, local_fmt: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [str(CHORAIS), "--output-format", global_fmt, "run", "--output", local_fmt, str(path)],
            capture_output=True, text=True, timeout=SUBPROCESS_TIMEOUT, cwd=REPO_ROOT,
        )

    # Per-command text beats global json.
    chorais_text = _both("json", "text")
    assert chorais_text.returncode == 0, chorais_text.stderr
    assert "OUTPUTS" in chorais_text.stdout
    assert '"envelope_type"' not in chorais_text.stdout
    # Per-command yaml beats global json.
    pytest.importorskip("yaml")
    import yaml as yaml_mod

    chorais_yaml = _both("json", "yaml")
    assert chorais_yaml.returncode == 0, chorais_yaml.stderr
    payload = yaml_mod.safe_load(chorais_yaml.stdout)
    assert payload["outputs"] == {"plain": "literal-value"}
    # Per-command json beats global yaml.
    chorais_json_over_yaml = _both("yaml", "json")
    assert chorais_json_over_yaml.returncode == 0, chorais_json_over_yaml.stderr
    envelope = json.loads(chorais_json_over_yaml.stdout)
    assert envelope["outputs"] == {"plain": "literal-value"}
    assert "outputs:" not in chorais_json_over_yaml.stdout[:200]


def test_cp_09_global_applies_when_no_local(tmp_path: Path) -> None:
    """CP-09 (CLI-A06/A07): the global ``--output-format`` remains functional
    when no per-command ``--output`` is supplied.
    """
    yaml = pytest.importorskip("yaml")
    chorais_yaml = _run("chorais", "--output-format", "yaml", _SINGLE_STRUCTURED_SOURCE, tmp_path)
    assert chorais_yaml.returncode == 0, chorais_yaml.stderr
    payload = yaml.safe_load(chorais_yaml.stdout)
    assert payload["outputs"] == {"plain": "literal-value", "items": ["alpha", "beta"]}


# ---------------------------------------------------------------------------
# CP-10 — invalid format: explicit rejection on BOTH flag positions
# ---------------------------------------------------------------------------


def test_cp_10_invalid_format_rejected_both_positions(tmp_path: Path) -> None:
    """CP-10 (CLI-A08): unsupported format names fail explicitly (argparse
    choices rejection) on the global AND per-command positions.
    """
    path = tmp_path / "fixture.chord"
    path.write_text(_TEXT_SOURCE, encoding="utf-8")
    global_bad = subprocess.run(
        [str(CHORAIS), "--output-format", "bogus", "run", str(path)],
        capture_output=True, text=True, timeout=SUBPROCESS_TIMEOUT, cwd=REPO_ROOT,
    )
    local_bad = subprocess.run(
        [str(CHORAIS), "run", "--output", "bogus", str(path)],
        capture_output=True, text=True, timeout=SUBPROCESS_TIMEOUT, cwd=REPO_ROOT,
    )
    assert global_bad.returncode == 2
    assert local_bad.returncode == 2
    assert "invalid choice" in (global_bad.stderr + local_bad.stderr)


# ---------------------------------------------------------------------------
# CP-11 — trace independence: declared outputs visible with diagnostics off
# ---------------------------------------------------------------------------


def test_cp_11_declared_outputs_trace_independent(tmp_path: Path) -> None:
    """CP-11 (OUT-BLOCK-1/3 / CLI-A10): declared outputs appear with no trace,
    debug or verbosity mechanism engaged. The ``run`` command exposes no
    trace/verbosity suppression flags; the stripped-diagnostic-environment
    invocation below pins that the plain path always presents the block.
    """
    path = tmp_path / "fixture.chord"
    path.write_text(_TEXT_SOURCE, encoding="utf-8")
    env = {
        k: v for k, v in os.environ.items()
        if k not in {"OUTPUT_FORMAT", "CHORAIS_OUTPUT_FORMAT", "NO_COLOR"}
    }
    result = _run_with_env("chorais", "--output-format", "text", path, env)
    chord_result = _run_with_env("chord", "--output", "text", path, env)
    assert result.returncode == 0, result.stderr
    assert chord_result.returncode == 0, chord_result.stderr
    for out in (result.stdout, chord_result.stdout):
        assert "OUTPUTS" in out
        assert "plain:" in out
        assert "literal-value" in out


# ---------------------------------------------------------------------------
# CP-12 — replay execution: exit and result semantics assessed (CLI-A15)
# ---------------------------------------------------------------------------


def test_cp_12_replay_exit_and_result_semantics(tmp_path: Path) -> None:
    """CP-12 (CLI-A15): the replay pathway is a hydration/validation pathway.
    A successful pipeline replay exits 0; an ineligible envelope exits 1 with
    an explicit error. Text mode presents the genuine envelope summary; the
    full structured envelope remains available through json.

    The lineage envelope is produced through the canonical pipeline API (the
    CLI ``--envelope-out`` artefact is a minimal debug envelope, not a lineage
    envelope) — test-side evidence only, no runtime change.
    """
    import sys

    source = tmp_path / "replay.chord"
    source.write_text(_NO_OUTPUTS_SOURCE, encoding="utf-8")
    env_path = tmp_path / "lineage.json"
    build = subprocess.run(
        [
            sys.executable, "-c",
            "import json, sys;"
            "from chorais.cli.runtime_cli import build_runtime_cli_output;"
            "out = build_runtime_cli_output(sys.argv[1], mode='new', run_id='cp12', timestamp='t0');"
            "print(json.dumps(out['envelope'], sort_keys=True))",
            str(source),
        ],
        capture_output=True, text=True, timeout=SUBPROCESS_TIMEOUT, cwd=REPO_ROOT,
    )
    assert build.returncode == 0, build.stderr
    env_path.write_text(build.stdout, encoding="utf-8")

    replay_text = subprocess.run(
        [str(CHORAIS), "run", str(source), "--mode", "replay", "--envelope-in", str(env_path), "--output", "text"],
        capture_output=True, text=True, timeout=SUBPROCESS_TIMEOUT, cwd=REPO_ROOT,
    )
    assert replay_text.returncode == 0, replay_text.stderr
    assert "EXECUTION" in replay_text.stdout
    assert "mode:        replay" in replay_text.stdout
    assert "validation:  pass" in replay_text.stdout

    replay_json = subprocess.run(
        [str(CHORAIS), "run", str(source), "--mode", "replay", "--envelope-in", str(env_path), "--output", "json"],
        capture_output=True, text=True, timeout=SUBPROCESS_TIMEOUT, cwd=REPO_ROOT,
    )
    assert replay_json.returncode == 0, replay_json.stderr
    payload = json.loads(replay_json.stdout)
    assert payload["envelope"]["execution_mode"] == "replay"
    assert payload["validation"]["status"] == "pass"

    # Negative path: an ineligible envelope fails explicitly with exit 1.
    bad_env = tmp_path / "bad.json"
    bad_env.write_text(json.dumps({"envelope_id": ""}), encoding="utf-8")
    replay_bad = subprocess.run(
        [str(CHORAIS), "run", str(source), "--mode", "replay", "--envelope-in", str(bad_env)],
        capture_output=True, text=True, timeout=SUBPROCESS_TIMEOUT, cwd=REPO_ROOT,
    )
    assert replay_bad.returncode == 1
    assert "error" in replay_bad.stderr.lower()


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
