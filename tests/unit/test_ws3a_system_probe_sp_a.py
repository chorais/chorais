"""WS3-A System Probe end-to-end tests (SP-A1..SP-A4).

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-BINDING-REALISATION-01.

Proves actual runtime value flow: an authored Chord reference resolves
through the canonical binding contract and the resolved value reaches an
independent shell subprocess — or the dependent operation is refused before
any subprocess starts. Uses the existing ``chorais-probe`` distribution and
the WS-1 Phase-4 canonical execution pattern (real wheel, isolated child
process, Popen-boundary observer). No probe extension is authorised.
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

PROBE_IDENTITY = "probe@0.1.0"
POLICY_RECORD = {
    "distribution": "chorais-probe",
    "version": "0.1.0",
    "basis": "WS3-A canonical binding conformance; authorised by figurativelycthulhu",
    "environment": "test",
}
BRIDGE_ENVIRONMENT_VARIABLE = "CHORAIS_LOCAL_DEVELOPMENT_PLUGINS"

# ---------------------------------------------------------------------------
# Chord fixtures (same shape as WS-1 Phase-4 canonical execution)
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
    example: "ws3a-sp-a"
  }
}
"""


def fixture_source(stages_source: str) -> str:
    """Build a complete Chord source declaring plugin tool stages."""
    return _PROFILES + _SCENA_OPEN + stages_source + _SCENA_CLOSE


_SP_A1_SOURCE = fixture_source(
    """  stage Probe : tool {
    tool greet(value: "${inputs.query}", provider_id: "probe@0.1.0")
    goto End
  }
  stage End {}
"""
)

_SP_A2_SOURCE = fixture_source(
    """  stage Name : tool {
    tool system_name(provider_id: "probe@0.1.0")
    goto Greet
  }
  stage Greet : tool {
    tool greet(value: "${stages.stage_Name.system_name.output_text}", provider_id: "probe@0.1.0")
    goto End
  }
  stage End {}
"""
)

_SP_A3_SOURCE = fixture_source(
    """  stage Probe : tool {
    tool greet(value: "${inputs.absent_value}", provider_id: "probe@0.1.0")
    goto End
  }
  stage End {}
"""
)

_SP_A4_SOURCE = fixture_source(
    """  stage Probe : tool {
    tool greet(value: "Hello $5 and {x} stays", provider_id: "probe@0.1.0")
    goto End
  }
  stage End {}
"""
)


# ---------------------------------------------------------------------------
# Child runner: canonical run_chord_source with process-boundary observer
# ---------------------------------------------------------------------------

_CHILD_SCRIPT = r'''
import json
import sys

# Process-boundary observer installed BEFORE any Chorais import: counts every
# subprocess start at the Popen boundary, providing process-non-start
# evidence independent of the returned execution status.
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
    result = run_chord_source(
        config["source"], filename="ws3a_sp_a.chord", query=config.get("query")
    )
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
    binding_events = []
    for t in result.trace:
        kind = t.get("event_kind") if isinstance(t, dict) else t.event_kind
        if kind in ("binding_resolved", "binding_refused"):
            md = (t.get("metadata") if isinstance(t, dict) else t.metadata) or {}
            binding_events.append({"kind": kind, "metadata": dict(md)})
    payload = {
        "raised": False,
        "status": result.status,
        "final_stage": result.final_stage_id,
        "outputs": {
            k: v for k, v in result.accumulated_outputs.items() if k != "__last_error__"
        },
        "last_error": last_error,
        "binding_events": binding_events,
        "observed_subprocess_starts": _OBSERVED_STARTS,
    }
except Exception as exc:  # noqa: BLE001
    payload = {
        "raised": True,
        "exception": f"{type(exc).__name__}: {exc}",
        "observed_subprocess_starts": _OBSERVED_STARTS,
    }

print(json.dumps(payload, indent=1, default=str))
'''

_REAL_WHEEL_TARGET_DIR: Path | None = None


def setUpModule() -> None:
    global _REAL_WHEEL_TARGET_DIR
    workdir = Path(tempfile.mkdtemp(prefix="ws3a-sp-a-"))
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


def _stage_tool_output(payload: dict, stage_id: str, tool_id: str) -> dict:
    stage_outputs = payload["outputs"].get(stage_id) or {}
    return stage_outputs.get(tool_id) or {}


# ---------------------------------------------------------------------------
# SP-A1..SP-A4
# ---------------------------------------------------------------------------


class TestWS3ASystemProbeSPA(unittest.TestCase):
    """System Probe proves actual runtime binding consumption."""

    def test_sp_a1_hosted_input_reaches_subprocess(self) -> None:
        payload = _authorised_child({"source": _SP_A1_SOURCE, "query": "Calum"})
        self.assertFalse(payload["raised"], payload.get("exception"))
        self.assertEqual(payload["status"], "terminated")

        # The independent subprocess received the RESOLVED value, not an
        # unresolved interpolation token.
        self.assertEqual(
            payload["observed_subprocess_starts"],
            [["printf", "Hello %s", "Calum"]],
        )
        greet = _stage_tool_output(payload, "stage_Probe", "greet")
        self.assertEqual(greet.get("output_text"), "Hello Calum")

        # Binding provenance is recorded at the canonical resolution locus.
        resolved = [
            event for event in payload["binding_events"] if event["kind"] == "binding_resolved"
        ]
        self.assertEqual(len(resolved), 1)
        self.assertEqual(resolved[0]["metadata"]["reference"], "inputs.query")
        self.assertEqual(resolved[0]["metadata"]["root"], "inputs")
        self.assertEqual(resolved[0]["metadata"]["origin"], "authored_marker")

    def test_sp_a2_tool_output_feeds_next_tool_input(self) -> None:
        payload = _authorised_child({"source": _SP_A2_SOURCE})
        self.assertFalse(payload["raised"], payload.get("exception"))
        self.assertEqual(payload["status"], "terminated")

        starts = payload["observed_subprocess_starts"]
        self.assertEqual(len(starts), 2)
        self.assertEqual(starts[0], ["uname", "-s"])
        self.assertEqual(starts[1][0:2], ["printf", "Hello %s"])
        system_name_value = starts[1][2]

        # The second subprocess received the ACTUAL first result: the greet
        # argv entry equals the system_name output, and the greet stdout
        # embeds exactly that value.
        system_name = _stage_tool_output(payload, "stage_Name", "system_name")
        self.assertEqual(system_name.get("output_text"), system_name_value)
        greet = _stage_tool_output(payload, "stage_Greet", "greet")
        self.assertEqual(greet.get("output_text"), f"Hello {system_name_value}")

        # The consumed value was resolved through the qualified stages root.
        resolved = [
            event for event in payload["binding_events"] if event["kind"] == "binding_resolved"
        ]
        self.assertEqual(len(resolved), 1)
        self.assertEqual(resolved[0]["metadata"]["reference"], "stages.stage_Name.system_name.output_text")
        self.assertEqual(resolved[0]["metadata"]["root"], "stages")

    def test_sp_a3_unknown_reference_prevents_subprocess(self) -> None:
        payload = _authorised_child({"source": _SP_A3_SOURCE})
        self.assertFalse(payload["raised"], payload.get("exception"))
        self.assertEqual(payload["status"], "error")
        self.assertEqual(payload["last_error"]["code"], "binding.reference.unresolved_path")
        self.assertEqual(payload["last_error"]["metadata"]["reference"], "inputs.absent_value")

        # The dependent subprocess never started (loud refusal before
        # dependent execution, SP-A3 pass condition).
        self.assertEqual(payload["observed_subprocess_starts"], [])
        refused = [
            event for event in payload["binding_events"] if event["kind"] == "binding_refused"
        ]
        self.assertEqual(len(refused), 1)
        self.assertEqual(refused[0]["metadata"]["root"], "inputs")

    def test_sp_a4_intentional_literal_preserved(self) -> None:
        payload = _authorised_child({"source": _SP_A4_SOURCE})
        self.assertFalse(payload["raised"], payload.get("exception"))
        self.assertEqual(payload["status"], "terminated")

        # An intentionally literal interpolation-shaped string stays literal
        # under the explicit authoring contract: no marker, no resolution.
        self.assertEqual(
            payload["observed_subprocess_starts"],
            [["printf", "Hello %s", "Hello $5 and {x} stays"]],
        )
        self.assertEqual(payload["binding_events"], [])


if __name__ == "__main__":
    unittest.main()
