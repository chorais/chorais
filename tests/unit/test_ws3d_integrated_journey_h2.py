"""WS3-D Completion Hardening — ADDENDUM WS3-D-H2 integrated execution journey.

The integrated journey demonstrates that the accepted WS3-D capabilities work
together across real process boundaries:

  Execution A (fd15): chord run publishes the probe greet result as a declared
    composition output and persists it through the governed slot-paired
    memory pathway.
  Execution B (fd16): two fresh, independent subprocess executions (chord run
    text mode and chorais structured mode) retrieve the persisted value from
    the reopened SQLite store, apply a declared WS3-C transformation, and
    publish it as the declared composition output.
  Execution C (fd17): a negative governance control — the referenced memory
    scope is refused, the refusal is attributable, and the declared default
    filter never converts the refusal into a successful fallback value.

Each execution is a real CLI subprocess against an isolated temporary SQLite
store; no mocked memory and no in-process runtime shortcut is used (IE-14).

Evidence classes (ADDENDUM WS3-D-H2 §6) covered directly by this module:
  IE-01 Chord source, IE-02 real System Probe execution, IE-03 persistence,
  IE-04 process boundary, IE-05 rehydrated exact value, IE-06 transformation,
  IE-07 declared output, IE-08 CLI OUTPUTS block, IE-09 structured mode,
  IE-10 governance refusal, IE-11 absence/refusal distinction, IE-14
  isolation, IE-15 repeatability, IE-16 failure integrity. IE-12 provenance
  is observed directly at source; IE-13 replay remains composed evidence.
"""

from __future__ import annotations

import json
import os
import shutil
import sqlite3
import subprocess
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
PROBE_DIST = REPO_ROOT / "distributions" / "chorais-probe"
VENV_PYTHON = REPO_ROOT / ".venv" / "bin" / "python"
CHORD_CLI = REPO_ROOT / ".venv" / "bin" / "chord"
CHORAIS_CLI = REPO_ROOT / ".venv" / "bin" / "chorais"
FIXTURE_DIR = REPO_ROOT / "tests" / "fixtures" / "runtime" / "ws3d"

FD15 = FIXTURE_DIR / "fd15_journey_write.chord"
FD16 = FIXTURE_DIR / "fd16_journey_read.chord"
FD17 = FIXTURE_DIR / "fd17_journey_refusal.chord"

PROBE_IDENTITY = "probe@0.1.0"
POLICY_RECORD = {
    "distribution": "chorais-probe",
    "version": "0.1.0",
    "basis": "WS3-D hardening ADDENDUM WS3-D-H2 integrated journey; authorised by figurativelycthulhu",
    "environment": "test",
}

_GREET_VALUE = "Hello Calum"
_RESTORED_VALUE = "HELLO CALUM"

_REAL_WHEEL_TARGET_DIR: Path | None = None


def setUpModule() -> None:
    global _REAL_WHEEL_TARGET_DIR
    workdir = Path(tempfile.mkdtemp(prefix="ws3d-h2-"))
    target = workdir / "target"
    target.mkdir(parents=True)
    try:
        subprocess.run(
            ["uv", "build", "--wheel", "--out-dir", str(workdir / "wheels"), str(PROBE_DIST)],
            capture_output=True,
            text=True,
            cwd=str(REPO_ROOT),
            check=True,
            timeout=300,
        )
        wheel = sorted((workdir / "wheels").glob("chorais_probe-*.whl"))[-1]
        subprocess.run(
            [
                "uv", "pip", "install", "--python", str(VENV_PYTHON),
                "--no-deps", "--target", str(target), str(wheel),
            ],
            capture_output=True,
            text=True,
            check=True,
            timeout=300,
        )
    except Exception:
        shutil.rmtree(workdir, ignore_errors=True)
        raise
    _REAL_WHEEL_TARGET_DIR = target
    globals()["_REAL_WHEEL_WORKDIR"] = workdir


def tearDownModule() -> None:
    workdir = globals().get("_REAL_WHEEL_WORKDIR")
    if workdir is not None:
        shutil.rmtree(workdir, ignore_errors=True)


def _child_env(db_path: Path) -> dict[str, str]:
    env = dict(os.environ)
    env.pop("CHORAIS_LOCAL_DEVELOPMENT_PLUGINS", None)
    env["PYTHONPATH"] = str(_REAL_WHEEL_TARGET_DIR)
    env["CHORAIS_LOCAL_DEVELOPMENT_PLUGINS"] = json.dumps({PROBE_IDENTITY: dict(POLICY_RECORD)})
    env["CHORAIS_MEMORY_BACKEND"] = "sqlite"
    env["CHORAIS_MEMORY_DB_PATH"] = str(db_path)
    return env


def _run_cli(cmd: list[str], db_path: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        env=_child_env(db_path),
        timeout=180,
        cwd=str(REPO_ROOT),
    )


def _snapshot_kv(db_path: Path) -> dict[tuple[str, str], tuple[str, str]]:
    """Read-only snapshot of the persisted KV table (MEM-13 evidence)."""
    if not db_path.exists():
        return {}
    conn = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
    try:
        rows = conn.execute(
            "SELECT namespace, key, value_json, metadata_json FROM memory_kv"
        ).fetchall()
    except sqlite3.OperationalError:
        return {}
    finally:
        conn.close()
    return {(namespace, key): (value, metadata) for namespace, key, value, metadata in rows}


class WS3DIntegratedJourneyH2Test(unittest.TestCase):
    """Integrated memory, binding and composition output evidence journey."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.journey_dir = Path(tempfile.mkdtemp(prefix="ws3d-h2-journey-"))
        cls.db_path = cls.journey_dir / "memory.sqlite"
        cls.snapshot_before = _snapshot_kv(cls.db_path)

        # Execution A — produce and persist (chord run, JSON mode).
        cls.proc_a = _run_cli(
            [str(CHORD_CLI), "run", str(FD15), "--output", "json"], cls.db_path
        )
        cls.payload_a = json.loads(cls.proc_a.stdout)

        # Persistence evidence, observed in-process after A terminated.
        cls.snapshot_after_a = _snapshot_kv(cls.db_path)

        # Execution B — retrieve and publish, in two fresh CLI processes.
        cls.proc_b_text = _run_cli(
            [str(CHORD_CLI), "run", str(FD16), "--output", "text"], cls.db_path
        )
        cls.proc_b_json = _run_cli(
            [str(CHORAIS_CLI), "--output-format", "json", "run", str(FD16)],
            cls.db_path,
        )
        cls.payload_b = json.loads(cls.proc_b_json.stdout)
        cls.snapshot_after_b = _snapshot_kv(cls.db_path)

        # Execution C — negative governance control.
        cls.proc_c = _run_cli(
            [str(CHORD_CLI), "run", str(FD17), "--output", "json"], cls.db_path
        )
        cls.payload_c = json.loads(cls.proc_c.stdout)

    @classmethod
    def tearDownClass(cls) -> None:
        shutil.rmtree(cls.journey_dir, ignore_errors=True)

    # ------------------------------------------------------------------
    # Journey environment
    # ------------------------------------------------------------------

    def test_ie01_chord_source_fixtures_exist(self) -> None:
        for fixture in (FD15, FD16, FD17):
            self.assertTrue(fixture.exists(), fixture.name)
            source = fixture.read_text(encoding="utf-8")
            self.assertIn("outputs {", source)
            self.assertIn("scena >", source)

    # ------------------------------------------------------------------
    # Execution A — produce and persist
    # ------------------------------------------------------------------

    def test_execution_a_declared_output_published(self) -> None:
        self.assertEqual(self.proc_a.returncode, 0)
        self.assertEqual(self.payload_a["status"], "terminated")
        self.assertEqual(self.payload_a["outputs"], {"note": _GREET_VALUE})

    def test_ie02_real_system_probe_execution(self) -> None:
        greet = self.payload_a["accumulated_outputs"]["stage_Greet"]["greet"]
        self.assertEqual(greet["output_text"], _GREET_VALUE)
        self.assertEqual(greet["provider_name"], PROBE_IDENTITY)
        self.assertEqual(
            greet["metadata"]["execution_model"], "independent-shell-subprocess"
        )
        raw = greet["raw_output"]
        self.assertEqual(raw["operation"], "greet")
        self.assertEqual(raw["plugin_identity"], PROBE_IDENTITY)
        self.assertEqual(raw["exit_status"], 0)

    def test_ie03_value_persisted_through_governed_memory(self) -> None:
        self.assertIn(("session", "note"), self.snapshot_after_a)
        value_json, _metadata = self.snapshot_after_a[("session", "note")]
        self.assertEqual(json.loads(value_json), {"value": _GREET_VALUE})
        # Nothing else was written; the store started empty.
        self.assertEqual(set(self.snapshot_after_a), {("session", "note")})

    def test_execution_a_synthesised_write_binding_acknowledged(self) -> None:
        scena_outputs = self.payload_a["accumulated_outputs"]["stage_ScenaOutputs"]
        self.assertEqual(scena_outputs["note"], _GREET_VALUE)
        write_binding = scena_outputs["_note_memory_write"]
        self.assertEqual(write_binding["scope"], "session")
        self.assertEqual(write_binding["key"], "note")
        self.assertTrue(write_binding["acknowledged"])
        delta = self.payload_a["memory_deltas"]["stage_ScenaOutputs"]
        self.assertEqual(len(delta), 1)
        self.assertEqual(delta[0]["scope"], "session")
        self.assertEqual(delta[0]["request"]["value"], {"value": _GREET_VALUE})

    def test_ie12_source_provenance_attributable(self) -> None:
        greet = self.payload_a["accumulated_outputs"]["stage_Greet"]["greet"]
        provenance = greet["metadata"]["probe_provenance"]
        self.assertEqual(provenance["plugin_identity"], PROBE_IDENTITY)
        self.assertEqual(provenance["distribution"], "chorais-probe")
        self.assertTrue(greet["invocation_id"])
        self.assertTrue(greet["output_metadata"]["invocation_id"])

    # ------------------------------------------------------------------
    # Execution B — retrieve and publish across the process boundary
    # ------------------------------------------------------------------

    def test_ie04_process_boundary_retrieval(self) -> None:
        # B ran as separate CLI subprocesses against the store written by the
        # now-terminated A process; the value could only come from the
        # durable store (fd16 performs no write and no tool invocation).
        self.assertEqual(self.proc_b_text.returncode, 0)
        self.assertEqual(self.proc_b_json.returncode, 0)
        self.assertIn(_GREET_VALUE, self.snapshot_after_a[("session", "note")][0])
        self.assertEqual(self.payload_b["outputs"], {"restored": _RESTORED_VALUE})

    def test_ie05_rehydrated_exact_value(self) -> None:
        self.assertEqual(self.payload_b["outputs"]["restored"], _GREET_VALUE.upper())

    def test_ie06_declared_transformation_applied(self) -> None:
        # The declared WS3-C chain (memory.session.note | upper) transformed
        # the retrieved value; the raw stored value was not "HELLO CALUM".
        self.assertEqual(self.payload_b["outputs"]["restored"], _RESTORED_VALUE)
        self.assertNotEqual(self.snapshot_after_a[("session", "note")][0], _RESTORED_VALUE)

    def test_ie08_cli_outputs_block_visible(self) -> None:
        stdout = self.proc_b_text.stdout
        self.assertIn("OUTPUTS", stdout)
        self.assertIn("=======", stdout)
        self.assertIn("restored:", stdout)
        self.assertIn(_RESTORED_VALUE, stdout)

    def test_ie09_structured_mode_preserves_type(self) -> None:
        self.assertEqual(self.payload_b["outputs"], {"restored": _RESTORED_VALUE})
        self.assertIsInstance(self.payload_b["outputs"]["restored"], str)
        self.assertIsNone(self.payload_b.get("outputs_failures"))
        self.assertEqual(self.payload_b["envelope_type"], "runtime.success")
        self.assertTrue(self.payload_b["execution_id"])
        self.assertTrue(self.payload_b["trace_id"])

    def test_mem13_retrieval_without_write(self) -> None:
        # Retrieval in Execution B caused no mutation: the persisted KV
        # population is byte-identical before and after both B executions.
        self.assertEqual(self.snapshot_after_a, self.snapshot_after_b)
        self.assertNotEqual(self.snapshot_before, self.snapshot_after_a)

    # ------------------------------------------------------------------
    # Execution C — negative governance control
    # ------------------------------------------------------------------

    def test_ie10_refusal_not_disclosed(self) -> None:
        # The refused private-scope value never reaches the output surface.
        self.assertEqual(self.payload_c["outputs"], {})
        failures = self.payload_c["outputs_failures"]
        self.assertIn("leaked", failures)
        self.assertEqual(
            failures["leaked"]["last_error_code"],
            "runtime.policy.memory_scope_disallowed",
        )

    def test_ie10_refusal_attributable_in_canonical_errors(self) -> None:
        codes = [
            error["code"] for error in self.payload_c["canonical_errors"]
        ]
        self.assertIn("runtime.policy.memory_scope_disallowed", codes)
        refusal = next(
            error
            for error in self.payload_c["canonical_errors"]
            if error["code"] == "runtime.policy.memory_scope_disallowed"
        )
        self.assertEqual(refusal["origin"], "memory_governance")
        self.assertEqual(refusal["metadata"]["scope"], "private")
        self.assertEqual(refusal["metadata"]["operation"], "read")

    def test_ws3d4_default_never_converts_refusal(self) -> None:
        # WS3-D4 mandatory safety rule: the declared default('fallback') must
        # not convert the governance refusal into a successful output value,
        # and no restricted value may be disclosed.
        stdout = self.proc_c.stdout
        self.assertNotIn("fallback", stdout)
        self.assertNotIn(_GREET_VALUE, stdout)
        self.assertNotIn(_RESTORED_VALUE, stdout)

    def test_ie11_refusal_distinct_from_absence(self) -> None:
        # Execution C was refused (attributable policy error); absence would
        # have produced an accepted default fallback instead. The declared
        # default did not fire, so refusal and absence remain distinguishable.
        self.assertEqual(self.payload_c["outputs"], {})
        self.assertNotEqual(
            self.payload_c["outputs"], {"leaked": "fallback"}
        )
        self.assertIn("runtime.policy.memory_scope_disallowed", self.proc_c.stdout)

    def test_ie16_failure_integrity_no_false_success(self) -> None:
        # The failed output is reported as an explicit failure entry, never
        # as a successfully resolved empty output (OUT-BLOCK-5 parity).
        failures = self.payload_c["outputs_failures"]
        self.assertEqual(
            failures["leaked"]["reason"],
            "terminal output stage 'stage_ScenaOutputs' published no bindings",
        )

    # ------------------------------------------------------------------
    # Journey hygiene
    # ------------------------------------------------------------------

    def test_ie14_isolated_temporary_store(self) -> None:
        self.assertTrue(str(self.db_path).startswith(tempfile.gettempdir()))
        self.assertNotIn(str(REPO_ROOT / "tests"), str(self.db_path))


if __name__ == "__main__":
    unittest.main()
