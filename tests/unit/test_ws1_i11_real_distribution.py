"""WS-1 I-11 mandatory real-distribution conformance tests (RD-1..RD-3).

Authority basis: AUTHORITY-CHORAIS-MVP-ER-01-WS1-X8419-LOADER-DISPOSITION-01,
Addendum I-11 §3. These tests SHALL use actual installed distribution
metadata rather than synthetic entry-point doubles and SHALL NOT rely on
fabricated signature attributes.

Fixture: builds the real ``chorais-probe`` wheel plus an independently
identified third-party sentinel wheel, installs both into an isolated target
directory, and runs each canonical provider scan in a subprocess whose
``PYTHONPATH`` includes only that target (no cross-test contamination).
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
PROBE_DIST = REPO_ROOT / "distributions" / "chorais-probe"
VENV_PYTHON = REPO_ROOT / ".venv" / "bin" / "python"

PROBE_POLICY_RECORD = {
    "distribution": "chorais-probe",
    "version": "0.1.0",
    "basis": "WS-1 I-11 local-development authorisation",
    "environment": "test",
}

SENTINEL_MODULE = '''"""Third-party sentinel plugin for RD-3 (I-11 real-distribution tests)."""


class SentinelAdapter:
    def invoke(self, request, context):
        raise NotImplementedError("sentinel is never invoked")
'''

SENTINEL_PYPROJECT = '''[build-system]
requires = ["setuptools>=68", "wheel"]
build-backend = "setuptools.build_meta"

[project]
name = "ws1-third-party-sentinel"
version = "3.1.4"
description = "Independently identified third-party distribution (RD-3)"
requires-python = ">=3.10"
dependencies = []

[project.entry-points."chorus.providers"]
"sentinel@3.1.4" = "ws1_tp_sentinel:SentinelAdapter"

[tool.setuptools]
py-modules = ["ws1_tp_sentinel"]
'''

_SUBPROCESS_SCRIPT = '''
import json
import sys

from chorais.execution.admission import RegistryExtensionLoader

policy = json.loads(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1] else None
loader = RegistryExtensionLoader(local_development_plugins=policy)
loader.ingest_entry_points()
print(json.dumps({
    "providers": sorted(loader.providers),
    "versions": dict(loader.entry_point_versions),
    "error_entry_points": [error.entry_point for error in loader.load_errors],
    "error_messages": [str(error) for error in loader.load_errors],
    "x8419_entries": sorted(
        d["entry_id"] for d in loader.boundary_diagnostics if d.get("code") == "X8419"
    ),
    "i11_decisions": [
        {"entry_id": d["entry_id"], **d["details"]}
        for d in loader.boundary_diagnostics
        if d.get("code") == "I11-LOCAL-DEV-LOAD"
    ],
}))
'''


def _run_scan(policy: dict | None) -> dict:
    env = dict(os.environ)
    env["PYTHONPATH"] = str(_SCAN_TARGET_DIR)
    proc = subprocess.run(
        [str(VENV_PYTHON), "-c", _SUBPROCESS_SCRIPT, json.dumps(policy) if policy else ""],
        capture_output=True,
        text=True,
        env=env,
        timeout=120,
        check=True,
    )
    return json.loads(proc.stdout)


_SCAN_TARGET_DIR: Path | None = None


def setUpModule() -> None:
    global _SCAN_TARGET_DIR
    workdir = Path(tempfile.mkdtemp(prefix="ws1-i11-real-dist-"))
    _SCAN_TARGET_DIR = workdir / "target"
    _SCAN_TARGET_DIR.mkdir(parents=True)
    built: list[Path] = []
    try:
        # RD-1/RD-2 substrate: the real System Probe wheel from its own
        # distribution directory (not a synthetic double).
        build = subprocess.run(
            ["uv", "build", "--wheel", "--out-dir", str(workdir / "wheels"), str(PROBE_DIST)],
            capture_output=True,
            text=True,
            cwd=str(REPO_ROOT),
            check=True,
        )
        probe_wheel = sorted((workdir / "wheels").glob("chorais_probe-*.whl"))[-1]
        subprocess.run(
            [
                "uv",
                "pip",
                "install",
                "--python",
                str(VENV_PYTHON),
                "--no-deps",
                "--target",
                str(_SCAN_TARGET_DIR),
                str(probe_wheel),
            ],
            capture_output=True,
            text=True,
            check=True,
        )
        # RD-3 substrate: an independently identified third-party distribution
        # with no local ownership and no workspace authorisation.
        sentinel_dir = workdir / "ws1-third-party-sentinel"
        sentinel_dir.mkdir()
        (sentinel_dir / "pyproject.toml").write_text(SENTINEL_PYPROJECT, encoding="utf-8")
        (sentinel_dir / "ws1_tp_sentinel.py").write_text(SENTINEL_MODULE, encoding="utf-8")
        subprocess.run(
            ["uv", "build", "--wheel", "--out-dir", str(workdir / "wheels"), str(sentinel_dir)],
            capture_output=True,
            text=True,
            cwd=str(REPO_ROOT),
            check=True,
        )
        sentinel_wheel = sorted((workdir / "wheels").glob("ws1_third_party_sentinel-*.whl"))[-1]
        subprocess.run(
            [
                "uv",
                "pip",
                "install",
                "--python",
                str(VENV_PYTHON),
                "--no-deps",
                "--target",
                str(_SCAN_TARGET_DIR),
                str(sentinel_wheel),
            ],
            capture_output=True,
            text=True,
            check=True,
        )
    except Exception:
        shutil.rmtree(workdir, ignore_errors=True)
        raise
    # Expose for tearDownModule cleanup.
    globals()["_SCAN_WORKDIR"] = workdir
    # uv build may leave egg-info metadata inside the probe source tree; prune.
    for egg_info in PROBE_DIST.rglob("*.egg-info"):
        globals().setdefault("_SCAN_EGG_INFOS", []).append(egg_info)


def tearDownModule() -> None:
    workdir = globals().get("_SCAN_WORKDIR")
    if workdir is not None:
        shutil.rmtree(workdir, ignore_errors=True)
    for egg_info in globals().get("_SCAN_EGG_INFOS", []) or []:
        shutil.rmtree(egg_info, ignore_errors=True)


class TestRealDistributionConformance(unittest.TestCase):
    def test_rd_1_authorised_local_distribution_admitted(self) -> None:
        """The real installed System Probe wheel is admitted through the
        authorised local-development posture with exact identity, version and
        recorded-as-missing signature evidence."""
        result = _run_scan({"probe@0.1.0": dict(PROBE_POLICY_RECORD)})

        self.assertEqual(result["providers"], ["probe@0.1.0"])
        self.assertEqual(result["versions"]["probe@0.1.0"], "0.1.0")
        # The unverified third-party sentinel is refused in the same scan:
        # each candidate is evaluated independently, no trust inheritance.
        self.assertEqual(result["error_entry_points"], ["sentinel@3.1.4"])
        self.assertEqual(result["x8419_entries"], ["sentinel@3.1.4"])
        self.assertIn("sentinel@3.1.4", result["error_messages"][0])
        decisions = [d for d in result["i11_decisions"] if d["entry_id"] == "probe@0.1.0"]
        self.assertEqual(len(decisions), 1)
        details = decisions[0]
        self.assertEqual(details["origin_classification"], "LOCAL-DEVELOPER")
        self.assertEqual(details["loader_policy"], "shadow_compatible")
        self.assertEqual(details["outcome"], "eligible-for-bounded-loading")
        self.assertEqual(details["distribution"], "chorais-probe")
        self.assertEqual(details["distribution_version"], "0.1.0")
        self.assertEqual(details["signature_evidence"], "missing")

    def test_rd_2_same_distribution_without_authorisation_refused(self) -> None:
        """The same real wheel and metadata under the strict posture is
        refused by the authoritative loader gate (X8419)."""
        result = _run_scan(None)

        self.assertEqual(result["providers"], [])
        self.assertIn("probe@0.1.0", result["x8419_entries"])
        self.assertIn("sentinel@3.1.4", result["x8419_entries"])
        self.assertEqual(result["i11_decisions"], [])

    def test_rd_3_unverified_third_party_distribution_never_gains_eligibility(self) -> None:
        """An independently identified third-party distribution does not
        acquire local-development eligibility, even when a local policy
        exists naming a different plugin."""
        result = _run_scan({"probe@0.1.0": dict(PROBE_POLICY_RECORD)})

        self.assertNotIn("sentinel@3.1.4", result["providers"])
        self.assertIn("sentinel@3.1.4", result["x8419_entries"])
        sentinel_decisions = [
            d for d in result["i11_decisions"] if d["entry_id"] == "sentinel@3.1.4"
        ]
        self.assertEqual(sentinel_decisions, [])


if __name__ == "__main__":
    unittest.main()
