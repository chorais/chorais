"""Phase-4 opening probe 2: no-declaration provider form + governance authoring.

P4: no providers block; tool row authors provider_id "probe@0.1.0" directly.
    Verify build_runtime_context: tool_registry, EBC-1B skip, entry stage.
P5: governance tool_denylist authored inside scena metadata; verify it reaches
    runtime_context.governance.
"""

from __future__ import annotations

import json

from chord.bootstrap.chord_to_scena import chord_to_scena
from chorais.runtime.context_builder import build_runtime_context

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
  stage Greet {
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
    example: "ws1-phase4-probe2"
%s
  }
}
"""


def show(source: str, name: str) -> None:
    print(f"=== {name} ===")
    try:
        scena = chord_to_scena(source, filename=f"{name}.chord")
    except Exception as exc:  # noqa: BLE001
        print(f"PARSE FAILED: {type(exc).__name__}: {exc}")
        return
    meta = dict(scena.metadata.values) if scena.metadata else {}
    print("metadata keys:", sorted(meta))
    print("providers:", json.dumps(meta.get("providers"), default=str, sort_keys=True))
    print("governance:", json.dumps(meta.get("governance"), default=str, sort_keys=True))
    for stage in scena.stages:
        invs = stage.config.get("invocations")
        print("stage:", stage.id, "invocations:", json.dumps(invs, default=str, sort_keys=True))
    try:
        ctx = build_runtime_context(scena, filename=f"{name}.chord")
    except Exception as exc:  # noqa: BLE001
        print(f"RUNTIME CONTEXT FAILED: {type(exc).__name__}: {exc}")
        return
    print("tool_registry:", json.dumps(dict(ctx.tool_registry), default=str, sort_keys=True))
    print("provider_registry:", json.dumps(dict(ctx.provider_registry), default=str, sort_keys=True))
    print("governance:", json.dumps(dict(ctx.governance), default=str, sort_keys=True))
    print("initial_stage:", ctx.initial_stage_id)


show(HEADER + FOOTER % "", "P4_no_provider_declaration")
show(HEADER + FOOTER % '    governance {\n      tool_denylist: ["greet"]\n    }', "P5_governance_denylist")
