"""Phase-4 opening probe 3: canonical run_chord_source -> bridge -> subprocess.

Run in an isolated child process with PYTHONPATH pointing at the actually
installed chorais-probe wheel target. Scenarios:

  authorised: P4 fixture (no providers block; tool row authors
              provider_id "probe@0.1.0") + local-development policy env.
  refused:    same fixture but scena metadata governance tool_denylist
              ["greet"] — governance must refuse BEFORE subprocess start
              (SP-08B/RC2-04..06).

A subprocess-run observer (test-only instrumentation) records every
subprocess.run argv at the `subprocess` module boundary, proving
process-non-start independently of the returned status.
"""

from __future__ import annotations

import json
import sys

# ── observer must be installed before any execution ──────────────────────────
import subprocess

_OBSERVED_STARTS: list[list[str]] = []

_original_run = subprocess.run


def _observing_run(argv, *args, **kwargs):  # noqa: ANN002, ANN003
    _OBSERVED_STARTS.append([str(a) for a in argv])
    return _original_run(argv, *args, **kwargs)


subprocess.run = _observing_run

import os

os.environ.setdefault("CHORAIS_LOCAL_DEVELOPMENT_PLUGINS", sys.argv[2])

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
  stage Greet : tool {
    tool greet(value: "Calum", provider_id: "probe@0.1.0")
    goto End
  }

  stage End {}
"""

FOOTER = """
  run {
    chorus: ProbeSuite@1.0.0
  }

  metadata {
    example: "ws1-phase4-probe3"
%s
  }
}
"""

governance = (
    '    governance {\n'
    '      governanceId: "ws1-phase4-sp08b"\n'
    '      governance_schema_version: "chorais-governance:1.0.0"\n'
    '      namespace: "chord.bootstrap"\n'
    '      policySet: "ws1-phase4-sp08b"\n'
    '      tool_denylist: ["greet"]\n'
    '    }\n'
    if sys.argv[1] == "refused"
    else ""
)
source = HEADER + FOOTER % governance

try:
    result = run_chord_source(source, filename="probe_phase4.chord")
    payload = {
        "scenario": sys.argv[1],
        "status": result.status,
        "final_stage": result.final_stage_id,
        "termination_reason": result.termination_reason,
        "outputs": result.accumulated_outputs,
        "canonical_errors": [
            e if isinstance(e, dict) else {"code": e.code, "message": e.message, "metadata": dict(getattr(e, "metadata", {}) or {})}
            for e in result.canonical_errors
        ],
        "trace_kinds": [t["event_kind"] if isinstance(t, dict) else t.event_kind for t in result.trace],
        "trace_metadata": [
            dict(t.get("metadata") or {}) if isinstance(t, dict) else dict(t.metadata)
            for t in result.trace
        ],
        "observed_subprocess_starts": _OBSERVED_STARTS,
    }
except Exception as exc:  # noqa: BLE001
    payload = {
        "scenario": sys.argv[1],
        "exception": f"{type(exc).__name__}: {exc}",
        "observed_subprocess_starts": _OBSERVED_STARTS,
    }

print(json.dumps(payload, indent=1, default=str))
