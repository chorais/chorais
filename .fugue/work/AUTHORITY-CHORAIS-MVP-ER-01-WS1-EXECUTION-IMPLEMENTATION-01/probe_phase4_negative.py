"""Phase-4 probe: negative-path error surfaces via canonical run_chord_source.

Usage: python probe_phase4_negative.py <scenario>
Scenarios: unknown-capability, unadmitted, version-mismatch, malformed-args,
           no-policy, missing-auth.

Child-process script: installs a subprocess observer at process start,
builds the requested Chord fixture, and reports the canonical error surface,
import state and process-non-start evidence as JSON.
"""

from __future__ import annotations

import json
import sys

# ── observer must be installed before any execution ──────────────────────────
import subprocess

_OBSERVED_STARTS: list[list[str]] = []

_original_run = subprocess.run
_original_popen_init = subprocess.Popen.__init__


def _observing_run(argv, *args, **kwargs):  # noqa: ANN002, ANN003
    _OBSERVED_STARTS.append([str(a) for a in argv])
    return _original_run(argv, *args, **kwargs)


def _observing_popen_init(self, argv, *args, **kwargs):  # noqa: ANN002, ANN003
    _OBSERVED_STARTS.append([str(a) for a in argv])
    _original_popen_init(self, argv, *args, **kwargs)


subprocess.run = _observing_run
subprocess.Popen.__init__ = _observing_popen_init

import os  # noqa: E402

SCENARIO = sys.argv[1]
POLICY = {
    "probe@0.1.0": {
        "distribution": "chorais-probe",
        "version": "0.1.0",
        "basis": "WS-1 Phase-4 SP-09 negative-path probe",
        "environment": "test",
    }
}
if SCENARIO == "version-mismatch":
    POLICY["probe@0.1.0"]["version"] = "0.2.0"
if SCENARIO in ("no-policy", "missing-auth"):
    POLICY.clear()
if SCENARIO == "missing-auth":
    os.environ.pop("CHORAIS_LOCAL_DEVELOPMENT_PLUGINS", None)
else:
    os.environ["CHORAIS_LOCAL_DEVELOPMENT_PLUGINS"] = json.dumps(POLICY)

from chord.bootstrap.run_chord import run_chord_source  # noqa: E402

HEADER = """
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

scena > ProbeScena@1.0.0 {
  stage Probe : tool {
%s
    goto End
  }

  stage End {}

  run {
    chorus: ProbeSuite@1.0.0
  }

  metadata {
    example: "ws1-phase4-negative-%s"
  }
}
"""

TOOL_ROWS = {
    "unknown-capability": '    tool nonexistent_op(value: "x", provider_id: "probe@0.1.0")',
    "unadmitted": '    tool greet(value: "Calum", provider_id: "probe@0.1.0")',
    "version-mismatch": '    tool greet(value: "Calum", provider_id: "probe@0.1.0")',
    "malformed-args": '    tool greet(value: 42, provider_id: "probe@0.1.0")',
    "no-policy": '    tool greet(value: "Calum", provider_id: "probe@0.1.0")',
    "missing-auth": '    tool greet(value: "Calum", provider_id: "probe@0.1.0")',
}

source = HEADER % (TOOL_ROWS[SCENARIO], SCENARIO)

try:
    result = run_chord_source(source, filename="probe_negative.chord")
    last_error = None
    for e in result.canonical_errors:
        err = e if isinstance(e, dict) else {
            "code": e.code,
            "message": e.message,
            "origin": getattr(e, "origin", None),
            "metadata": dict(getattr(e, "metadata", {}) or {}),
        }
        last_error = err  # keep the last one
    payload = {
        "scenario": SCENARIO,
        "raised": False,
        "status": result.status,
        "termination_reason": result.termination_reason,
        "last_error": last_error,
        "outputs": {k: v for k, v in result.accumulated_outputs.items() if k != "__last_error__"},
        "plugin_imported": "chorais_probe" in sys.modules,
        "observed_subprocess_starts": _OBSERVED_STARTS,
    }
except Exception as exc:  # noqa: BLE001
    payload = {
        "scenario": SCENARIO,
        "raised": True,
        "exception": f"{type(exc).__name__}: {exc}",
        "plugin_imported": "chorais_probe" in sys.modules,
        "observed_subprocess_starts": _OBSERVED_STARTS,
    }

print(json.dumps(payload, indent=1, default=str))
