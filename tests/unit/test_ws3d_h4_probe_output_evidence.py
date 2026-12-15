"""WS3-D-H4 gate H4-9 — System Probe end-to-end CLI output evidence.

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-HARDENING-ACCEPTANCE-AND-CLI-RATIFICATION-01
(ADDENDUM WS3-D-H4 gate H4-9, SP-H4-01..SP-H4-05).

Each scenario executes actual Chord source through the canonical runtime with
the real System Probe distribution (wheel built and installed into an isolated
target, mirroring the accepted WS3-D-H2 integrated journey), then verifies the
declared composition output through BOTH canonical CLI commands:

  SP-H4-01  system_name → declared output → both CLIs (text + structured).
  SP-H4-02  greet with a resolved and transformed value → text/JSON/YAML.
  SP-H4-03  delayed_echo participants → quorum_2 → eligible selected result.
  SP-H4-04  governance refusal → attributable refusal, no value disclosed.
  SP-H4-05  unresolved output reference → explicit attributable failure.

A supplementary memory scenario reuses the accepted fd15/fd16 journey
fixtures across two independent executions to evidence OB-12/OB-19 through
the CLI presentation boundary: the retrieved value is displayed and
retrieval creates no additional memory write.

No System Probe modification, no runtime change, no fixture modification.
"""

from __future__ import annotations

import json
import os

import yaml as yaml_mod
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

FD04 = FIXTURE_DIR / "fd04_scena_output_join_selected.chord"
FD10 = FIXTURE_DIR / "fd10_missing_output_reference.chord"
FD15 = FIXTURE_DIR / "fd15_journey_write.chord"
FD16 = FIXTURE_DIR / "fd16_journey_read.chord"
FD17 = FIXTURE_DIR / "fd17_journey_refusal.chord"

PROBE_IDENTITY = "probe@0.1.0"
POLICY_RECORD = {
    "distribution": "chorais-probe",
    "version": "0.1.0",
    "basis": "WS3-D-H4 gate H4-9 probe evidence; authorised by figurativelycthulhu",
    "environment": "test",
}

_WHEEL_TARGET_DIR: Path | None = None
_WHEEL_WORKDIR: Path | None = None

_PROFILES = """
profile chorais@1.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}

assembly Main@1.0 {}

chorus > SPH4Suite@1.0 {
  assemblies {
    main Main@1.0
  }
}
"""


def _scena(body: str, name: str) -> str:
    return (
        _PROFILES
        + f"\nscena > {name}@1.0 {{\n"
        + body
        + "\n  run {\n    chorus: SPH4Suite@1.0\n  }\n}\n"
    )


# SP-H4-01: the simplest declared output — the System Probe system_name
# result published verbatim (OB-07; mirrors the accepted OUT-B04 pathway).
_SYSTEM_NAME_SOURCE = _scena(
    """  stage Name : tool {
    tool system_name(provider_id: "probe@0.1.0")
    goto End
  }
  stage End {}
  outputs {
    system: "${stages.stage_Name.system_name.output_text}"
  }
""",
    "SPH4SystemName",
)

# SP-H4-02: resolved tool result passing a declared WS3-C transformation
# chain (trim, upper) before publication (OUT-B09; ratification Q3/SP-OB-2).
_TRANSFORMED_SOURCE = _scena(
    """  stage Greet : tool {
    tool greet(value: "Calum", provider_id: "probe@0.1.0")
    goto End
  }
  stage End {}
  outputs {
    shout: "${stages.stage_Greet.greet.output_text | trim | upper}"
  }
""",
    "SPH4Transformed",
)


def setUpModule() -> None:
    global _WHEEL_TARGET_DIR, _WHEEL_WORKDIR
    workdir = Path(tempfile.mkdtemp(prefix="ws3d-h4-probe-"))
    target = workdir / "target"
    target.mkdir(parents=True)
    try:
        subprocess.run(
            ["uv", "build", "--wheel", "--out-dir", str(workdir / "wheels"), str(PROBE_DIST)],
            capture_output=True, text=True, cwd=str(REPO_ROOT), check=True, timeout=300,
        )
        wheel = sorted((workdir / "wheels").glob("chorais_probe-*.whl"))[-1]
        subprocess.run(
            [
                "uv", "pip", "install", "--python", str(VENV_PYTHON),
                "--no-deps", "--target", str(target), str(wheel),
            ],
            capture_output=True, text=True, check=True, timeout=300,
        )
    except Exception:
        shutil.rmtree(workdir, ignore_errors=True)
        raise
    _WHEEL_TARGET_DIR = target
    _WHEEL_WORKDIR = workdir


def tearDownModule() -> None:
    if _WHEEL_WORKDIR is not None:
        shutil.rmtree(_WHEEL_WORKDIR, ignore_errors=True)


def _child_env(db_path: Path | None = None) -> dict[str, str]:
    env = dict(os.environ)
    env.pop("CHORAIS_LOCAL_DEVELOPMENT_PLUGINS", None)
    env["PYTHONPATH"] = str(_WHEEL_TARGET_DIR)
    env["CHORAIS_LOCAL_DEVELOPMENT_PLUGINS"] = json.dumps({PROBE_IDENTITY: dict(POLICY_RECORD)})
    if db_path is not None:
        env["CHORAIS_MEMORY_BACKEND"] = "sqlite"
        env["CHORAIS_MEMORY_DB_PATH"] = str(db_path)
    return env


def _snapshot_kv(db_path: Path) -> int:
    if not db_path.exists():
        return 0
    conn = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
    try:
        return conn.execute("SELECT COUNT(*) FROM memory_kv").fetchone()[0]
    except sqlite3.OperationalError:
        return 0
    finally:
        conn.close()


class SPH4ProbeOutputEvidenceTest(unittest.TestCase):
    """SP-H4-01..05 end-to-end CLI composition-output evidence."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.tmp = Path(tempfile.mkdtemp(prefix="ws3d-h4-sp-"))
        cls.db_path = cls.tmp / "memory.sqlite"

    @classmethod
    def tearDownClass(cls) -> None:
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def _run(
        self, cli: str, source: Path, fmt: str, local: bool = False,
        env: dict[str, str] | None = None,
    ) -> subprocess.CompletedProcess[str]:
        if cli == "chord":
            argv = [str(CHORD_CLI), "run", "--output", fmt, str(source)]
        elif local:
            argv = [str(CHORAIS_CLI), "run", "--output", fmt, str(source)]
        else:
            argv = [str(CHORAIS_CLI), "--output-format", fmt, "run", str(source)]
        return subprocess.run(
            argv, capture_output=True, text=True,
            env=env if env is not None else _child_env(),
            timeout=180, cwd=str(REPO_ROOT),
        )

    # ------------------------------------------------------------------
    # SP-H4-01 — simple output: system_name through both CLI commands.
    # ------------------------------------------------------------------

    def test_sp_h4_01_system_name_simple_output(self) -> None:
        source = self.tmp / "sp01_system_name.chord"
        source.write_text(_SYSTEM_NAME_SOURCE, encoding="utf-8")
        chord_text = self._run("chord", source, "text")
        chorais_text = self._run("chorais", source, "text")
        chord_json = self._run("chord", source, "json")
        chorais_json = self._run("chorais", source, "json", local=True)
        chorais_yaml = self._run("chorais", source, "yaml")
        for proc in (chord_text, chorais_text, chord_json, chorais_json, chorais_yaml):
            self.assertEqual(proc.returncode, 0, proc.stderr)
        # OUTPUTS block visible through both CLIs in text mode.
        for out in (chord_text.stdout, chorais_text.stdout):
            self.assertIn("OUTPUTS", out)
            self.assertIn("system:", out)
        # The published value IS the actual probe subprocess result
        # (uname -s); identical and non-empty across both derivation paths.
        chord_value = json.loads(chord_json.stdout)["outputs"]["system"]
        chorais_value = json.loads(chorais_json.stdout)["outputs"]["system"]
        self.assertTrue(chord_value)
        self.assertEqual(chord_value, chorais_value)
        # YAML carriage preserves the same typed value.
        self.assertEqual(yaml_mod.safe_load(chorais_yaml.stdout)["outputs"]["system"], chord_value)

    # ------------------------------------------------------------------
    # SP-H4-02 — transformed output: greet + declared trim/upper chain.
    # ------------------------------------------------------------------

    def test_sp_h4_02_greet_transformed_output(self) -> None:
        source = self.tmp / "sp02_transformed.chord"
        source.write_text(_TRANSFORMED_SOURCE, encoding="utf-8")
        chord_text = self._run("chord", source, "text")
        chorais_text = self._run("chorais", source, "text")
        chord_json = self._run("chord", source, "json")
        chorais_json = self._run("chorais", source, "json")
        chorais_yaml = self._run("chorais", source, "yaml", local=True)
        for proc in (chord_text, chorais_text, chord_json, chorais_json, chorais_yaml):
            self.assertEqual(proc.returncode, 0, proc.stderr)
        # The displayed value matches the actual subprocess result — the
        # transformed greet output, not the raw tool text.
        for out in (chord_text.stdout, chorais_text.stdout):
            self.assertIn("shout:", out)
            self.assertIn("HELLO CALUM", out)
            self.assertNotIn("Hello Calum\n", out)
        for payload in (
            json.loads(chord_json.stdout),
            json.loads(chorais_json.stdout),
            yaml_mod.safe_load(chorais_yaml.stdout),
        ):
            self.assertEqual(payload["outputs"]["shout"], "HELLO CALUM")

    # ------------------------------------------------------------------
    # SP-H4-03 — join output: quorum_2 eligible selected population.
    # ------------------------------------------------------------------

    def test_sp_h4_03_quorum_join_selected_output(self) -> None:
        chord_text = self._run("chord", FD04, "text")
        chorais_text = self._run("chorais", FD04, "text")
        chord_json = self._run("chord", FD04, "json")
        chorais_json = self._run("chorais", FD04, "json", local=True)
        for proc in (chord_text, chorais_text, chord_json, chorais_json):
            self.assertEqual(proc.returncode, 0, proc.stderr)
        # The eligible first participant (B, 0.2s) is the published
        # join-selected output; the late participant A never appears.
        for out in (chord_text.stdout, chorais_text.stdout):
            self.assertIn("selected:", out)
            self.assertIn("b", out)
        chord_value = json.loads(chord_json.stdout)["outputs"]["selected"]
        chorais_value = json.loads(chorais_json.stdout)["outputs"]["selected"]
        self.assertEqual(chord_value, "b")
        self.assertEqual(chorais_value, chord_value)

    # ------------------------------------------------------------------
    # SP-H4-04 — governance refusal: attributable, no value disclosed.
    # ------------------------------------------------------------------

    def test_sp_h4_04_governance_refusal_no_disclosure(self) -> None:
        env = _child_env(self.db_path)
        chord_text = self._run("chord", FD17, "text", env=env)
        chorais_text = self._run("chorais", FD17, "text", env=env)
        chorais_json = self._run("chorais", FD17, "json", env=env)
        for proc in (chord_text, chorais_text, chorais_json):
            self.assertEqual(proc.returncode, 0, proc.stderr)
        for out in (chord_text.stdout, chorais_text.stdout):
            self.assertIn("leaked:", out)
            self.assertIn("[not resolved]", out)
            self.assertIn("runtime.policy.memory_scope_disallowed", out)
            # The restricted value is never disclosed and the declared
            # default filter never converts the refusal into a success.
            self.assertNotIn("stored_secret", out)
            self.assertNotIn("fallback", out)
        envelope = json.loads(chorais_json.stdout)
        self.assertEqual(envelope["outputs"], {})
        failure = envelope["outputs_failures"]["leaked"]
        self.assertEqual(failure["last_error_code"], "runtime.policy.memory_scope_disallowed")

    # ------------------------------------------------------------------
    # SP-H4-05 — missing output: explicit attributable failure.
    # ------------------------------------------------------------------

    def test_sp_h4_05_missing_output_explicit_failure(self) -> None:
        chord_text = self._run("chord", FD10, "text")
        chorais_text = self._run("chorais", FD10, "text")
        chorais_json = self._run("chorais", FD10, "json", local=True)
        for proc in (chord_text, chorais_text, chorais_json):
            self.assertEqual(proc.returncode, 0, proc.stderr)
        for out in (chord_text.stdout, chorais_text.stdout):
            self.assertIn("broken:", out)
            self.assertIn("[not resolved]", out)
            self.assertIn("binding.reference.unresolved_path", out)
        envelope = json.loads(chorais_json.stdout)
        self.assertEqual(envelope["outputs"], {})
        self.assertEqual(
            envelope["outputs_failures"]["broken"]["last_error_code"],
            "binding.reference.unresolved_path",
        )

    # ------------------------------------------------------------------
    # Supplementary — memory output through the CLI presentation boundary:
    # the retrieved value is displayed (OB-12) and retrieval across the
    # independent process creates no additional memory write (OB-19).
    # ------------------------------------------------------------------

    def test_sp_h4_memory_output_no_extra_write(self) -> None:
        env = _child_env(self.db_path)
        # Execution A — produce and persist through the governed pathway.
        write_json = self._run("chord", FD15, "json", env=env)
        self.assertEqual(write_json.returncode, 0, write_json.stderr)
        self.assertEqual(json.loads(write_json.stdout)["outputs"]["note"], "Hello Calum")
        after_write = _snapshot_kv(self.db_path)
        self.assertEqual(after_write, 1)
        # Execution B — independent CLI process retrieves, transforms and
        # publishes; the CLI OUTPUTS block displays the governed value.
        chorais_text = self._run("chorais", FD16, "text", env=env)
        chorais_json = self._run("chorais", FD16, "json", env=env)
        chord_text = self._run("chord", FD16, "text", env=env)
        for proc in (chorais_text, chorais_json, chord_text):
            self.assertEqual(proc.returncode, 0, proc.stderr)
        for out in (chorais_text.stdout, chord_text.stdout):
            self.assertIn("restored:", out)
            self.assertIn("HELLO CALUM", out)
        self.assertEqual(json.loads(chorais_json.stdout)["outputs"]["restored"], "HELLO CALUM")
        # Retrieval created no additional memory write (still exactly one
        # entry — the fd15 slot-paired publication).
        self.assertEqual(_snapshot_kv(self.db_path), after_write)


if __name__ == "__main__":
    unittest.main()
