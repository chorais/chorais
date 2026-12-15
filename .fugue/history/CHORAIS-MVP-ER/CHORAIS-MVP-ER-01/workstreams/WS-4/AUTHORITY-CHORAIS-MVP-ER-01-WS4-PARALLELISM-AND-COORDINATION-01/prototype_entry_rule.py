"""WS-4 W2 fixture prototyping, round 2: proper W2-04 (in-plan never
executed), W2-05b (completed-evidence via trace), W2-05a shape, and full
Join stage_execution_end metadata dump.

Run: .venv/bin/python <this file>
"""
from __future__ import annotations

import json
import sys

from chord.bootstrap.run_chord import run_chord_source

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

_SCENA_CLOSE = """
  run {
    chorus: ProbeSuite@1.0.0
  }

  metadata {
    example: "ws4-probe"
  }
}
"""


def composition(stages: str) -> str:
    return _PROFILES + f"scena > WS4Probe@1.0.0 {{\n{stages}" + _SCENA_CLOSE


def _err_code(e) -> str | None:
    if isinstance(e, dict):
        return e.get("code")
    return getattr(e, "code", None)


def summarise(label: str, source: str) -> None:
    result = run_chord_source(source, filename="prototype.chord")
    errors = [{"code": _err_code(e), "message": getattr(e, "message", None) if not isinstance(e, dict) else e.get("message")}
              for e in result.canonical_errors]
    events = []
    for t in result.trace:
        kind = t.get("event_kind") if isinstance(t, dict) else t.event_kind
        md = (t.get("metadata") if isinstance(t, dict) else t.metadata) or {}
        sid = md.get("stage_id")
        if kind == "stage_execution_end" and sid in ("stage_Join",):
            events.append({"kind": kind, "stage": sid, "status": md.get("status"),
                           "metadata": md})
    outputs = {k: sorted(v.keys()) if isinstance(v, dict) else v
               for k, v in result.accumulated_outputs.items() if k != "__last_error__"}
    print(f"=== {label} ===")
    print(json.dumps({
        "status": result.status,
        "final_stage": result.final_stage_id,
        "termination_reason": result.termination_reason,
        "errors": errors,
        "join_events": events,
        "output_keys": outputs,
    }, indent=1, default=str))


# W2-04 proper: B declared in-plan (unreachable root, lexicographic-min entry
# stays stage_A) but never executed.
summarise(
    "w2-04 (B in-plan, never executed)",
    composition(
        "  stage A > parallel {\n    goto Mid\n  }\n\n"
        "  stage Mid {\n    goto Join\n  }\n\n"
        "  stage Join > wait stage_B {\n    goto End\n  }\n\n"
        "  stage B {\n    goto End\n  }\n\n"
        "  stage End {}\n"
    ),
)

# W2-05b: plain Alpha executes (no outputs) then wait stage_Alpha -> trace
# evidence path.
summarise(
    "w2-05b (Alpha plain, completed, trace evidence)",
    composition(
        "  stage Alpha {\n    goto Join\n  }\n\n"
        "  stage Join > wait stage_Alpha {\n    goto End\n  }\n\n"
        "  stage End {}\n"
    ),
)

sys.exit(0)
