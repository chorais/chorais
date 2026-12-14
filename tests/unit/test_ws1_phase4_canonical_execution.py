"""WS-1 Phase 4 canonical System Probe execution conformance tests.

Authority basis: AUTHORITY-CHORAIS-MVP-ER-01-WS1-PHASE4-PROCEED-01
(parent AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01, as
continued by AUTHORITY-CHORAIS-MVP-ER-01-WS1-I11-ACCEPTANCE-DISPOSITION-01).

Every test executes an actual Chord composition through the canonical
``run_chord_source`` pathway in an isolated child process with the real
``chorais-probe`` wheel installed (I-11 authorised local-development
posture). A subprocess observer is installed at the child's process start —
before any Chorais import — counting every ``subprocess.run`` and
``subprocess.Popen`` start, providing process-non-start evidence independent
of the returned execution status (RC2-06).

Security distinction recorded by these tests (Phase-4 §6.3):

    SP-08 proves refusal before the shell subprocess starts. It does not
    prove that Python plugin import was prevented.

Each payload therefore reports ``plugin_imported`` separately from
``observed_subprocess_starts``.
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
PROBE_FIXTURE_FILE = PROBE_DIST / "src" / "chorais_probe" / "data" / "probe_fixture.txt"
VENV_PYTHON = REPO_ROOT / ".venv" / "bin" / "python"

PROBE_IDENTITY = "probe@0.1.0"
POLICY_RECORD = {
    "distribution": "chorais-probe",
    "version": "0.1.0",
    "basis": "WS-1 Phase-4 canonical conformance; authorised by figurativelycthulhu",
    "environment": "test",
}
BRIDGE_ENVIRONMENT_VARIABLE = "CHORAIS_LOCAL_DEVELOPMENT_PLUGINS"

# ---------------------------------------------------------------------------
# Chord fixtures (no providers block: the tool row authors the plugin
# provider id directly; stage ``: tool`` anchor is mandatory for execution)
# ---------------------------------------------------------------------------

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

_SCENA_OPEN = "scena > ProbeScena@1.0.0 {\n"
_SCENA_CLOSE = """
  run {
    chorus: ProbeSuite@1.0.0
  }

  metadata {
    example: "%(example)s"
%(governance)s  }
}
"""


def fixture_source(tool_row: str, *, governance: str = "", example: str = "ws1-phase4") -> str:
    """Build a complete Chord source declaring one plugin tool stage."""
    return (
        _PROFILES
        + _SCENA_OPEN
        + f"  stage Probe : tool {{\n    {tool_row}\n    goto End\n  }}\n"
        + "\n  stage End {}\n"
        + _SCENA_CLOSE % {"example": example, "governance": governance}
    )


GOVERNANCE_DENYLIST_GREET = (
    "    governance {\n"
    '      governanceId: "ws1-phase4-sp08b"\n'
    '      governance_schema_version: "chorais-governance:1.0.0"\n'
    '      namespace: "chord.bootstrap"\n'
    '      policySet: "ws1-phase4-sp08b"\n'
    '      tool_denylist: ["greet"]\n'
    "    }\n"
)


def _greet_row() -> str:
    return f'tool greet(value: "Calum", provider_id: "{PROBE_IDENTITY}")'


# ---------------------------------------------------------------------------
# Child runner: canonical run_chord_source with process-boundary observer
# ---------------------------------------------------------------------------

_CHILD_SCRIPT = r'''
import json
import sys

# Process-boundary observer installed BEFORE any Chorais import: counts every
# subprocess start at the Popen boundary (subprocess.run constructs a Popen,
# so this single seam covers both), independent of the returned execution
# status (Phase-4 RC2-06).
import subprocess

_OBSERVED_STARTS = []
_original_popen_init = subprocess.Popen.__init__


def _observing_popen_init(self, argv, *args, **kwargs):
    _OBSERVED_STARTS.append([str(a) for a in argv])
    _original_popen_init(self, argv, *args, **kwargs)


subprocess.Popen.__init__ = _observing_popen_init

import os

config = json.loads(sys.argv[1])
policy = config["policy"]
if policy is None:
    os.environ.pop("CHORAIS_LOCAL_DEVELOPMENT_PLUGINS", None)
else:
    os.environ["CHORAIS_LOCAL_DEVELOPMENT_PLUGINS"] = json.dumps(policy)

from chord.bootstrap.run_chord import run_chord_source  # noqa: E402

try:
    result = run_chord_source(config["source"], filename="ws1_phase4.chord")
    last_error = None
    for e in result.canonical_errors:
        if isinstance(e, dict):
            last_error = {
                "code": e.get("code"),
                "message": e.get("message"),
                "origin": e.get("origin"),
                "severity": e.get("severity"),
                "metadata": dict(e.get("metadata") or {}),
            }
        else:
            last_error = {
                "code": e.code,
                "message": e.message,
                "origin": getattr(e, "origin", None),
                "severity": getattr(e, "severity", None),
                "metadata": dict(getattr(e, "metadata", {}) or {}),
            }
    tool_trace = []
    for t in result.trace:
        kind = t.get("event_kind") if isinstance(t, dict) else t.event_kind
        md = (t.get("metadata") if isinstance(t, dict) else t.metadata) or {}
        if isinstance(md, dict) and ("tool_id" in md or "provider_id" in md):
            tool_trace.append({"kind": kind, "metadata": dict(md)})
    payload = {
        "raised": False,
        "status": result.status,
        "final_stage": result.final_stage_id,
        "termination_reason": result.termination_reason,
        "outputs": {
            k: v for k, v in result.accumulated_outputs.items() if k != "__last_error__"
        },
        "last_error": last_error,
        "tool_trace": tool_trace,
        "plugin_imported": "chorais_probe" in sys.modules,
        "observed_subprocess_starts": _OBSERVED_STARTS,
    }
except Exception as exc:  # noqa: BLE001
    payload = {
        "raised": True,
        "exception": f"{type(exc).__name__}: {exc}",
        "plugin_imported": "chorais_probe" in sys.modules,
        "observed_subprocess_starts": _OBSERVED_STARTS,
    }

print(json.dumps(payload, indent=1, default=str))
'''

_REAL_WHEEL_TARGET_DIR: Path | None = None


def setUpModule() -> None:
    global _REAL_WHEEL_TARGET_DIR
    workdir = Path(tempfile.mkdtemp(prefix="ws1-phase4-canonical-"))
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
    globals()["_REAL_WHEEL_EGG_INFOS"] = list(PROBE_DIST.rglob("*.egg-info"))


def tearDownModule() -> None:
    workdir = globals().get("_REAL_WHEEL_WORKDIR")
    if workdir is not None:
        shutil.rmtree(workdir, ignore_errors=True)
    for egg_info in globals().get("_REAL_WHEEL_EGG_INFOS", []) or []:
        shutil.rmtree(egg_info, ignore_errors=True)


def run_chord_child(config: dict) -> dict:
    env = dict(os.environ)
    env.pop(BRIDGE_ENVIRONMENT_VARIABLE, None)
    env["PYTHONPATH"] = str(_REAL_WHEEL_TARGET_DIR)
    proc = subprocess.run(
        [str(VENV_PYTHON), "-c", _CHILD_SCRIPT, json.dumps(config)],
        capture_output=True,
        text=True,
        env=env,
        timeout=180,
        check=True,
    )
    return json.loads(proc.stdout)


def _authorised_child(config: dict) -> dict:
    return run_chord_child({**config, "policy": {PROBE_IDENTITY: dict(POLICY_RECORD)}})


def _error_of(payload: dict) -> dict:
    return payload.get("last_error") or {}


def _stage_output(payload: dict) -> dict:
    probe = payload["outputs"].get("stage_Probe") or payload["outputs"].get("stage_Greet") or {}
    return next(iter(probe.values())) if probe else {}


def _bridge_result(payload: dict) -> dict:
    return _stage_output(payload).get("provider_raw") or {}


def _bridge_metadata(payload: dict) -> dict:
    return (_bridge_result(payload).get("metadata") or {})


def _probe_provenance(payload: dict) -> dict:
    return _bridge_metadata(payload).get("probe_provenance") or {}


# ---------------------------------------------------------------------------
# SP-01..SP-06, SP-12: canonical execution of the four declared operations
# ---------------------------------------------------------------------------


class TestCanonicalSystemProbeExecution(unittest.TestCase):
    """All four operations execute from a Chord composition through the
    canonical runtime into an independent shell subprocess (Gate P4-A)."""

    def test_sp01_sp03_greet_independent_process_and_argument_fidelity(self) -> None:
        payload = _authorised_child({
            "source": fixture_source(_greet_row(), example="ws1-phase4-sp03"),
        })
        self.assertFalse(payload["raised"], payload.get("exception"))
        self.assertEqual(payload["status"], "terminated")
        self.assertEqual(payload["final_stage"], "stage_End")

        result = _bridge_result(payload)
        self.assertEqual(result.get("output_text"), "Hello Calum")
        self.assertEqual(result.get("provider_name"), PROBE_IDENTITY)

        metadata = _bridge_metadata(payload)
        self.assertEqual(metadata.get("execution_model"), "independent-shell-subprocess")

        # SP-01: an actual independent shell subprocess was reached, with the
        # exact authored value travelling as an argv entry (SP-03).
        self.assertEqual(
            payload["observed_subprocess_starts"],
            [["printf", "Hello %s", "Calum"]],
        )

    def test_sp02_zero_argument_invocation_system_name(self) -> None:
        payload = _authorised_child({
            "source": fixture_source(
                f'tool system_name(provider_id: "{PROBE_IDENTITY}")',
                example="ws1-phase4-sp02",
            ),
        })
        self.assertFalse(payload["raised"], payload.get("exception"))
        self.assertEqual(payload["status"], "terminated")
        result = _bridge_result(payload)
        self.assertEqual(result.get("provider_name"), PROBE_IDENTITY)
        # uname-derived output is environmental (varies by OS); only its
        # non-emptiness and subprocess form are asserted here (Phase-4 §5.3).
        self.assertTrue(str(result.get("output_text") or "").strip())
        self.assertEqual(payload["observed_subprocess_starts"], [["uname", "-s"]])

    def test_sp04_read_fixture_returns_packaged_bytes_unchanged(self) -> None:
        payload = _authorised_child({
            "source": fixture_source(
                f'tool read_fixture(provider_id: "{PROBE_IDENTITY}")',
                example="ws1-phase4-sp04",
            ),
        })
        self.assertFalse(payload["raised"], payload.get("exception"))
        self.assertEqual(payload["status"], "terminated")
        expected = PROBE_FIXTURE_FILE.read_text()
        self.assertEqual(_bridge_result(payload).get("output_text"), expected)
        self.assertEqual(len(payload["observed_subprocess_starts"]), 1)
        argv = payload["observed_subprocess_starts"][0]
        self.assertEqual(argv[0], "cat")
        # The packaged fixture path is plugin-derived; caller-controlled paths
        # never reach the subprocess (§8.2).
        self.assertIn("chorais_probe", argv[1])

    def test_sp12_delayed_echo_preserves_identifier_and_delay(self) -> None:
        payload = _authorised_child({
            "source": fixture_source(
                f'tool delayed_echo(identifier: "ID-42", delay: 1, provider_id: "{PROBE_IDENTITY}")',
                example="ws1-phase4-sp12",
            ),
        })
        self.assertFalse(payload["raised"], payload.get("exception"))
        self.assertEqual(payload["status"], "terminated")
        self.assertEqual(_bridge_result(payload).get("output_text"), "ID-42")
        # Bounded delay: sleep then echo — two sequential subprocesses.
        self.assertEqual(
            payload["observed_subprocess_starts"],
            [["sleep", "1.0"], ["printf", "%s", "ID-42"]],
        )
        self.assertGreaterEqual(
            float(_bridge_result(payload).get("latency_ms", 0.0)), 1000.0
        )

    def test_sp05_provider_identity_fidelity(self) -> None:
        payload = _authorised_child({"source": fixture_source(_greet_row())})
        result = _bridge_result(payload)
        self.assertEqual(result.get("provider_name"), PROBE_IDENTITY)
        self.assertEqual(result.get("raw_output", {}).get("plugin_identity"), PROBE_IDENTITY)
        # Trace attribution carries the same provider identity.
        invocation = [t for t in payload["tool_trace"] if t["kind"] == "tool_invocation"]
        self.assertTrue(invocation)
        self.assertEqual(invocation[0]["metadata"]["provider_id"], PROBE_IDENTITY)
        self.assertEqual(invocation[0]["metadata"]["tool_id"], "greet")

    def test_sp06_capability_resolution_through_canonical_admission(self) -> None:
        payload = _authorised_child({"source": fixture_source(_greet_row())})
        provenance = _probe_provenance(payload)
        self.assertEqual(provenance.get("plugin_identity"), PROBE_IDENTITY)
        self.assertEqual(provenance.get("entry_point_group"), "chorus.providers")
        self.assertEqual(provenance.get("entry_point_name"), PROBE_IDENTITY)
        self.assertEqual(provenance.get("namespace"), "plugins")
        self.assertEqual(provenance.get("distribution"), "chorais-probe")
        self.assertEqual(
            provenance.get("operations"),
            ["system_name", "greet", "read_fixture", "delayed_echo"],
        )
        self.assertIn("A-1", str(provenance.get("version_carrier")))


# ---------------------------------------------------------------------------
# SP-08A..E: governance refusal before subprocess start (Gate P4-B)
# ---------------------------------------------------------------------------


class TestGovernanceRefusal(unittest.TestCase):
    """SP-08 negative path: runtime governance refuses an admitted plugin
    invocation before the shell subprocess can start (RC2-01..RC2-09)."""

    def test_sp08a_authorised_control_executes(self) -> None:
        """RC2-09: an otherwise equivalent authorised invocation executes,
        establishing that refusal is caused by governance, not a broken
        plugin pathway."""
        payload = _authorised_child({"source": fixture_source(_greet_row())})
        self.assertEqual(payload["status"], "terminated")
        self.assertEqual(_bridge_result(payload).get("output_text"), "Hello Calum")
        self.assertEqual(len(payload["observed_subprocess_starts"]), 1)

    def test_sp08b_governance_refusal_is_typed_and_pre_subprocess(self) -> None:
        """RC2-01/02/03/04/05: the refusal originates from an actual Chord
        composition, an admitted plugin, a valid capability, and the runtime
        governance mechanism — before the subprocess could start."""
        payload = _authorised_child({
            "source": fixture_source(_greet_row(), governance=GOVERNANCE_DENYLIST_GREET),
        })
        self.assertEqual(payload["status"], "error")
        error = _error_of(payload)
        self.assertEqual(error.get("code"), "runtime.policy.tool_disallowed")
        self.assertEqual(error.get("message"), "Tool in denylist")
        self.assertEqual(error.get("origin"), "tool_invoker")
        # RC2-05: governance denied before execution — the shell subprocess
        # never started (observer evidence, RC2-06).
        self.assertEqual(payload["observed_subprocess_starts"], [])
        # RC2-08: attribution — requested capability, plugin identity,
        # governance decision reason.
        upstream = error.get("metadata", {}).get("error", {}).get("metadata", {})
        self.assertEqual(upstream.get("tool_id"), "greet")
        self.assertEqual(upstream.get("provider_id"), PROBE_IDENTITY)
        self.assertEqual(upstream.get("error_type"), "schema_error")
        # The refusal is distinguishable from an execution failure: a policy
        # code, not runtime.tool.invocation_failed.
        self.assertNotEqual(error.get("code"), "runtime.tool.invocation_failed")

    def test_sp08c_refusal_attribution_preserved_in_evidence(self) -> None:
        """The refusal is preserved in execution evidence (outputs' last
        error and the tool trace record the denied invocation)."""
        payload = _authorised_child({
            "source": fixture_source(_greet_row(), governance=GOVERNANCE_DENYLIST_GREET),
        })
        denied = [t for t in payload["tool_trace"] if t["kind"] == "tool_invocation"]
        self.assertTrue(denied)
        self.assertEqual(denied[0]["metadata"]["tool_id"], "greet")
        self.assertEqual(denied[0]["metadata"]["provider_id"], PROBE_IDENTITY)
        tool_results = [t for t in payload["tool_trace"] if t["kind"] == "tool_result"]
        self.assertTrue(tool_results)
        self.assertEqual(tool_results[0]["metadata"].get("status"), "error")

    def test_sp08d_import_versus_execution_distinction(self) -> None:
        """Phase-4 §6.3: SP-08 proves refusal before the shell subprocess
        starts. It does not prove that Python plugin import was prevented.
        This test records both facts separately: the plugin module WAS
        imported during canonical loading/admission, and the shell subprocess
        was NOT started."""
        payload = _authorised_child({
            "source": fixture_source(_greet_row(), governance=GOVERNANCE_DENYLIST_GREET),
        })
        self.assertTrue(payload["plugin_imported"])  # loading precedes governance
        self.assertEqual(payload["observed_subprocess_starts"], [])  # no execution

    def test_sp08e_permitted_work_continues_after_refusal(self) -> None:
        """A subsequent permitted invocation follows existing execution
        policy: the refusal does not poison the canonical pathway."""
        refused = _authorised_child({
            "source": fixture_source(_greet_row(), governance=GOVERNANCE_DENYLIST_GREET),
        })
        self.assertEqual(refused["status"], "error")
        permitted = _authorised_child({"source": fixture_source(_greet_row())})
        self.assertEqual(permitted["status"], "terminated")
        self.assertEqual(_bridge_result(permitted).get("output_text"), "Hello Calum")
        self.assertEqual(len(permitted["observed_subprocess_starts"]), 1)


# ---------------------------------------------------------------------------
# SP-09A..E: explicit negative paths (Gate P4-B)
# ---------------------------------------------------------------------------


class TestExplicitNegativePaths(unittest.TestCase):
    def test_sp09a_unknown_capability_fails_explicitly_no_fallback(self) -> None:
        payload = _authorised_child({
            "source": fixture_source(
                f'tool nonexistent_op(value: "x", provider_id: "{PROBE_IDENTITY}")',
                example="ws1-phase4-sp09a",
            ),
        })
        self.assertEqual(payload["status"], "error")
        error = _error_of(payload)
        self.assertEqual(error.get("code"), "runtime.tool.unsupported_capability")
        self.assertIn("nonexistent_op", error.get("message", ""))
        self.assertIn(PROBE_IDENTITY, error.get("message", ""))
        # No fallback provider executed and no subprocess started.
        self.assertEqual(payload["observed_subprocess_starts"], [])
        self.assertEqual(
            [t["metadata"]["provider_id"] for t in payload["tool_trace"]
             if t["kind"] == "tool_invocation"],
            [PROBE_IDENTITY],
        )

    def test_sp09b_unadmitted_plugin_strict_refusal(self) -> None:
        """Without local-development authorisation the strict loading posture
        keeps the bridge inactive; the plugin id is refused loudly and the
        plugin module is never imported."""
        payload = run_chord_child({"policy": None, "source": fixture_source(_greet_row())})
        self.assertEqual(payload["status"], "error")
        self.assertEqual(_error_of(payload).get("code"), "runtime.tool.unsupported_capability")
        self.assertFalse(payload["plugin_imported"])
        self.assertEqual(payload["observed_subprocess_starts"], [])

    def test_sp09c_malformed_arguments_fail_typed_validation(self) -> None:
        payload = _authorised_child({
            "source": fixture_source(
                f'tool greet(value: 42, provider_id: "{PROBE_IDENTITY}")',
                example="ws1-phase4-sp09c",
            ),
        })
        self.assertEqual(payload["status"], "error")
        error = _error_of(payload)
        self.assertEqual(error.get("code"), "runtime.tool.invocation_failed")
        self.assertIn("requires exactly one string argument", error.get("message", ""))
        self.assertIn("int 42", error.get("message", ""))
        self.assertEqual(payload["observed_subprocess_starts"], [])

    def test_sp09d_version_mismatch_fail_closed_admission(self) -> None:
        """A policy version disagreeing with the installed distribution is
        fail-closed at admission (no provider admitted) and refused loudly on
        the canonical path (I11-10 posture)."""
        mismatched = {PROBE_IDENTITY: {**POLICY_RECORD, "version": "0.2.0"}}
        payload = run_chord_child({
            "policy": mismatched,
            "source": fixture_source(_greet_row()),
        })
        self.assertEqual(payload["status"], "error")
        self.assertFalse(payload["plugin_imported"])
        self.assertEqual(payload["observed_subprocess_starts"], [])

    def test_sp09e_missing_local_authorisation_strict_posture(self) -> None:
        """The wheel is installed but no authorisation is recorded: strict
        loading posture retained (I11-22 carried to the canonical path)."""
        payload = run_chord_child({
            "policy": {},
            "source": fixture_source(_greet_row()),
        })
        self.assertEqual(payload["status"], "error")
        self.assertEqual(_error_of(payload).get("code"), "runtime.tool.unsupported_capability")
        self.assertFalse(payload["plugin_imported"])
        self.assertEqual(payload["observed_subprocess_starts"], [])


# ---------------------------------------------------------------------------
# SP-10/SP-11: provenance, invocation identity and replay (Gate P4-C)
# ---------------------------------------------------------------------------


class TestProvenanceAndReplay(unittest.TestCase):
    def test_sp10_plugin_identity_version_and_origin_provenance(self) -> None:
        payload = _authorised_child({"source": fixture_source(_greet_row())})
        result = _bridge_result(payload)
        metadata = _bridge_metadata(payload)
        provenance = _probe_provenance(payload)
        self.assertEqual(metadata.get("invocation_id"), result.get("invocation_id"))
        self.assertEqual(metadata.get("execution_model"), "independent-shell-subprocess")
        self.assertEqual(provenance.get("plugin_name"), "probe")
        self.assertEqual(provenance.get("plugin_version"), "0.1.0")
        self.assertEqual(provenance.get("adapter"), "chorais_probe.adapter:ProbeProviderAdapter")
        # SP-11D: no fabricated signature or verification claims — signature
        # evidence remains missing, never represented as verified.
        self.assertFalse(
            any("signature" in str(key).lower() for key in provenance)
        )
        self.assertFalse(
            any("verified" in str(value).lower() for key, value in provenance.items()
                if isinstance(value, str))
        )

    def test_sp10d_result_attribution_identifies_subprocess_execution(self) -> None:
        payload = _authorised_child({"source": fixture_source(_greet_row())})
        raw = _bridge_result(payload).get("raw_output") or {}
        self.assertEqual(raw.get("exit_status"), 0)
        self.assertEqual(raw.get("plugin_identity"), PROBE_IDENTITY)
        self.assertEqual(
            _bridge_metadata(payload).get("execution_model"),
            "independent-shell-subprocess",
        )

    def test_sp11b_deterministic_invocation_identity(self) -> None:
        """Equivalent inputs produce a stable invocation identity across
        runs (deterministic orchestration evidence)."""
        first = _authorised_child({"source": fixture_source(_greet_row())})
        second = _authorised_child({"source": fixture_source(_greet_row())})
        id_first = _bridge_result(first).get("invocation_id")
        id_second = _bridge_result(second).get("invocation_id")
        self.assertTrue(id_first)
        self.assertEqual(id_first, id_second)

    def test_sp11c_failure_replay_remains_attributable(self) -> None:
        refused = _authorised_child({
            "source": fixture_source(_greet_row(), governance=GOVERNANCE_DENYLIST_GREET),
        })
        error = _error_of(refused)
        self.assertEqual(error.get("code"), "runtime.policy.tool_disallowed")
        upstream = error.get("metadata", {}).get("error", {}).get("metadata", {})
        self.assertEqual(upstream.get("tool_id"), "greet")
        self.assertEqual(upstream.get("provider_id"), PROBE_IDENTITY)


# ---------------------------------------------------------------------------
# I11-15 / I11-23 gated tests through the canonical pathway (RC-I11-2)
# ---------------------------------------------------------------------------


class TestI11GatedCanonicalRefusal(unittest.TestCase):
    def test_i11_15_admitted_plugin_invocation_refused_by_governance(self) -> None:
        payload = _authorised_child({
            "source": fixture_source(_greet_row(), governance=GOVERNANCE_DENYLIST_GREET),
        })
        self.assertEqual(payload["status"], "error")
        self.assertEqual(_error_of(payload).get("code"), "runtime.policy.tool_disallowed")

    def test_i11_23_refusal_prevents_shell_subprocess_start(self) -> None:
        payload = _authorised_child({
            "source": fixture_source(_greet_row(), governance=GOVERNANCE_DENYLIST_GREET),
        })
        self.assertEqual(payload["observed_subprocess_starts"], [])

    def test_rc2_admission_state_is_collision_free(self) -> None:
        """RC-I11-1 posture: the admitted System Probe identity is the sole
        admitted provider — no identity collision occurs in the authorised
        execution path."""
        script = (
            "import json, sys\n"
            "from chorais.execution.admission import RuntimeRegistryHubBuilder\n"
            "policy = json.loads(sys.argv[1])\n"
            "hub = RuntimeRegistryHubBuilder().ingest(local_development_plugins=policy).build()\n"
            "print(json.dumps(list(hub.providers.list_providers())))\n"
        )
        env = dict(os.environ)
        env.pop(BRIDGE_ENVIRONMENT_VARIABLE, None)
        env["PYTHONPATH"] = str(_REAL_WHEEL_TARGET_DIR)
        proc = subprocess.run(
            [str(VENV_PYTHON), "-c", script, json.dumps({PROBE_IDENTITY: dict(POLICY_RECORD)})],
            capture_output=True, text=True, env=env, timeout=120, check=True,
        )
        self.assertEqual(json.loads(proc.stdout), [PROBE_IDENTITY])


if __name__ == "__main__":
    unittest.main()
