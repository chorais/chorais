"""WS3-B System Probe end-to-end tests (SP-B1..SP-B5).

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-B-JOIN-RESULT-BINDING-REALISATION-01.

Proves actual join-result consumption: eligible parallel-participant results
resolve through the canonical ``joins.`` binding contract and the selected
values reach an independent shell subprocess — or an ineligible participant
reference is refused before any subprocess starts. Three ``delayed_echo``
participants (A=0.6s, B=0.2s, C=0.4s) per commission §7. Uses the existing
``chorais-probe`` distribution and the WS-1 Phase-4 canonical execution
pattern (real wheel, isolated child process, Popen-boundary observer). No
probe extension is authorised.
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
    "basis": "WS3-B join-result binding conformance; authorised by figurativelycthulhu",
    "environment": "test",
}
BRIDGE_ENVIRONMENT_VARIABLE = "CHORAIS_LOCAL_DEVELOPMENT_PLUGINS"

# ---------------------------------------------------------------------------
# Chord fixtures (same shape as WS-1 Phase-4 canonical execution / SP-A)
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
    example: "ws3b-sp-b"
  }
}
"""


def fixture_source(stages_source: str) -> str:
    """Build a complete Chord source declaring plugin tool stages."""
    return _PROFILES + _SCENA_OPEN + stages_source + _SCENA_CLOSE


def _decho(ident: str, delay: float) -> str:
    return (
        f'    tool delayed_echo(identifier: "{ident}", delay: {delay}, '
        f'provider_id: "{PROBE_IDENTITY}")'
    )


def _fan_stage(qualifier: str, consumer_value: str) -> str:
    """Fan-out stage with three delayed participants + consuming greet stage."""
    return (
        f"  stage Fan : tool {qualifier} {{\n"
        f"{_decho('A', 0.6)}\n"
        f"{_decho('B', 0.2)}\n"
        f"{_decho('C', 0.4)}\n"
        f"    goto Greet\n"
        f"  }}\n\n"
        f"  stage Greet : tool {{\n"
        f'    tool greet(value: "{consumer_value}", provider_id: "{PROBE_IDENTITY}")\n'
        f"    goto End\n"
        f"  }}\n\n"
        f"  stage End {{}}\n"
    )


# Author-facing participant identities follow the ratified D5 §3 bare-identity
# form for Level-I: ``<target>#<index>`` (rows repeat the same target, so the
# ``#index`` suffix distinguishes the three delayed_echo participants; the
# authored ``identifier`` tool argument is payload data, not an identity).
# Internal coordinator keys (``tool:delayed_echo#<index>``) stay in evidence.

# SP-B1: ALL (default, no strategy qualifier) — all eligible results available.
_SP_B1_SOURCE = fixture_source(
    _fan_stage("> parallel", "${joins.Fan.participants.delayed_echo#1.delayed_echo#1.output_text}")
)

# SP-B2: ANY — the selected successful result is available (B=0.2s wins).
_SP_B2_SOURCE = fixture_source(
    _fan_stage("> parallel strategy any", "${joins.Fan.participants.delayed_echo#1.delayed_echo#1.output_text}")
)

# SP-B3: QUORUM(2) — B+C complete before the join; selected population is B,C.
_SP_B3_SOURCE = fixture_source(
    _fan_stage("> parallel strategy quorum_2", "${joins.Fan.participants.delayed_echo#2.delayed_echo#2.output_text}")
)

# SP-B4: QUORUM(2) — the late participant A must NOT be consumable.
_SP_B4_SOURCE = fixture_source(
    _fan_stage("> parallel strategy quorum_2", "${joins.Fan.participants.delayed_echo#0.delayed_echo#0.output_text}")
)

# SP-B5: ANY winner identifier handed to greet.
_SP_B5_SOURCE = fixture_source(_fan_stage("> parallel strategy any", "${joins.Fan.winner}"))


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
        config["source"], filename="ws3b_sp_b.chord", query=config.get("query")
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
    join_evidence = None
    for t in result.trace:
        kind = t.get("event_kind") if isinstance(t, dict) else t.event_kind
        md = (t.get("metadata") if isinstance(t, dict) else t.metadata) or {}
        if kind in ("binding_resolved", "binding_refused"):
            binding_events.append({"kind": kind, "metadata": dict(md)})
        elif kind == "stage_end" and md.get("join_evidence"):
            join_evidence = {"stage": md.get("stage_id"), "join_evidence": md.get("join_evidence")}
    payload = {
        "raised": False,
        "status": result.status,
        "final_stage": result.final_stage_id,
        "outputs": {
            k: v for k, v in result.accumulated_outputs.items() if k != "__last_error__"
        },
        "last_error": last_error,
        "binding_events": binding_events,
        "join_evidence": join_evidence,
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
    workdir = Path(tempfile.mkdtemp(prefix="ws3b-sp-b-"))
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
# SP-B1..SP-B5
# ---------------------------------------------------------------------------


class TestWS3BSystemProbeSPB(unittest.TestCase):
    """System Probe proves actual join-result binding consumption."""

    def test_sp_b1_all_join_all_eligible_results_available(self) -> None:
        payload = _authorised_child({"source": _SP_B1_SOURCE})
        self.assertFalse(payload["raised"], payload.get("exception"))
        self.assertEqual(payload["status"], "terminated")

        # All three participants were dispatched and merged under ALL.
        evidence = payload["join_evidence"]["join_evidence"]
        self.assertEqual(evidence["join_strategy"], "all")
        self.assertEqual(sorted(evidence["merge_order"]),
                         ["tool:delayed_echo#0", "tool:delayed_echo#1", "tool:delayed_echo#2"])
        self.assertEqual(payload["final_stage"], "stage_End")

        # The consuming greet subprocess received participant B's ACTUAL
        # resolved output, not a marker or an internal key.
        participant_b = _stage_tool_output(payload, "stage_Fan", "delayed_echo#1")
        greet_argv = payload["observed_subprocess_starts"][-1]
        self.assertEqual(greet_argv[0:2], ["printf", "Hello %s"])
        self.assertEqual(greet_argv[2], participant_b["output_text"])

        # The consumed value resolved through the joins root with attribution:
        # the author-facing participant identity is the D5 §3 bare-identity
        # form; the verbatim runtime key stays in evidence/provenance only.
        resolved = [
            event for event in payload["binding_events"] if event["kind"] == "binding_resolved"
        ]
        self.assertTrue(resolved)
        metadata = resolved[-1]["metadata"]
        self.assertEqual(metadata["root"], "joins")
        self.assertEqual(metadata["join_id"], "Fan")
        self.assertEqual(metadata["participant"], "delayed_echo#1")
        self.assertEqual(metadata["selection_status"], "eligible")

    def test_sp_b2_any_join_selected_result_available(self) -> None:
        payload = _authorised_child({"source": _SP_B2_SOURCE})
        self.assertFalse(payload["raised"], payload.get("exception"))
        self.assertEqual(payload["status"], "terminated")

        # B (0.2s) completes first; the ANY join selects exactly B.
        evidence = payload["join_evidence"]["join_evidence"]
        self.assertEqual(evidence["join_strategy"], "any")
        self.assertEqual(evidence["decision"]["winner"], "tool:delayed_echo#1")
        self.assertEqual(evidence["merge_order"], ["tool:delayed_echo#1"])

        participant_b = _stage_tool_output(payload, "stage_Fan", "delayed_echo#1")
        greet_argv = payload["observed_subprocess_starts"][-1]
        self.assertEqual(greet_argv[0:2], ["printf", "Hello %s"])
        self.assertEqual(greet_argv[2], participant_b["output_text"])

    def test_sp_b3_quorum_selected_population_available(self) -> None:
        payload = _authorised_child({"source": _SP_B3_SOURCE})
        self.assertFalse(payload["raised"], payload.get("exception"))
        self.assertEqual(payload["status"], "terminated")

        # QUORUM(2): B (0.2s) and C (0.4s) meet the quorum; A (0.6s) is a
        # post-join straggler that stays evidence-only.
        evidence = payload["join_evidence"]["join_evidence"]
        self.assertEqual(evidence["join_strategy"], "quorum")
        self.assertEqual(sorted(evidence["merge_order"]),
                         ["tool:delayed_echo#1", "tool:delayed_echo#2"])
        self.assertEqual(evidence["decision"]["stage_status"], "success")

        participant_c = _stage_tool_output(payload, "stage_Fan", "delayed_echo#2")
        greet_argv = payload["observed_subprocess_starts"][-1]
        self.assertEqual(greet_argv[0:2], ["printf", "Hello %s"])
        self.assertEqual(greet_argv[2], participant_c["output_text"])

    def test_sp_b4_late_participant_reference_refused_before_subprocess(self) -> None:
        payload = _authorised_child({"source": _SP_B4_SOURCE})
        self.assertFalse(payload["raised"], payload.get("exception"))
        self.assertEqual(payload["status"], "error")
        self.assertEqual(payload["last_error"]["code"], "binding.reference.unknown_participant")
        self.assertEqual(payload["last_error"]["metadata"]["participant"], "delayed_echo#0")
        self.assertEqual(payload["last_error"]["metadata"]["join_id"], "Fan")

        # The dependent greet subprocess never started: the late participant
        # cannot be consumed after the join completed (SP-B4 pass condition).
        greet_starts = [argv for argv in payload["observed_subprocess_starts"] if argv[0:2] == ["printf", "Hello %s"]]
        self.assertEqual(greet_starts, [])

        # All three delayed_echo participants did dispatch their subprocesses
        # (three bounded `sleep` waits) — A ran, but stays evidence-only.
        sleep_starts = [argv for argv in payload["observed_subprocess_starts"] if argv[:1] == ["sleep"]]
        self.assertEqual(len(sleep_starts), 3)

    def test_sp_b5_join_to_tool_handoff_passes_selected_identifier(self) -> None:
        payload = _authorised_child({"source": _SP_B5_SOURCE})
        self.assertFalse(payload["raised"], payload.get("exception"))
        self.assertEqual(payload["status"], "terminated")

        # The independent greet subprocess received the actual selected
        # participant identifier — the D5 §3 bare-identity form of the 0.2s
        # winner under ANY (authored identifier "B"; internal key
        # ``tool:delayed_echo#1`` stays evidence-only).
        greet_argv = payload["observed_subprocess_starts"][-1]
        self.assertEqual(greet_argv, ["printf", "Hello %s", "delayed_echo#1"])

        # The winner binding carries selection attribution.
        resolved = [
            event for event in payload["binding_events"] if event["kind"] == "binding_resolved"
        ]
        metadata = resolved[-1]["metadata"]
        self.assertEqual(metadata["root"], "joins")
        self.assertEqual(metadata["category"], "winner")
        self.assertEqual(metadata["participant"], "delayed_echo#1")
        self.assertEqual(metadata["selection_status"], "winner")


if __name__ == "__main__":
    unittest.main()
