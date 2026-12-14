"""WS-1 6a probe: tool-anchor golden fixture candidate, end-to-end via run_chord_source.

Read-only against production code; exercises the canonical bootstrap pathway
(ProviderBackedWorkspaceAdapter wired at run_chord.py:687) with a provider-backed
tool (llm_generate) and an authored provider selection (provider.default).
"""

from __future__ import annotations

import json
import sys

sys.path.insert(0, ".")

from chord.bootstrap.chord_to_scena import chord_to_scena
from chord.bootstrap.run_chord import _build_executable_plan, run_chord_source
from chorais.runtime.context_builder import build_runtime_context
from chorais.runtime.runtime_classes import to_canonical_dict

SOURCE = """profile chorais@1.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}

assembly Probe@1.0 {}

chorus > Suite@1.0 {
  assemblies {
    main Probe@1.0
  }
}

scena > ToolAnchor@1.0.0 {
  stage Generate: tool {
    tool LlmGenerate(provider_id: "provider.default", prompt: "hello tool anchor")
    goto End
  }

  stage End {}

  run {
    chorus: Suite@1.0
  }
}
"""


def main() -> None:
    canonical = chord_to_scena(SOURCE, filename="probe_6a.chord")
    stage = canonical.stages[0]
    print("== stage fields:", [f for f in dir(stage) if not f.startswith("_")])
    print("== stage config:")
    print(json.dumps(getattr(stage, "config", None), sort_keys=True, indent=2, default=str))
    runtime_context = build_runtime_context(canonical, filename="probe_6a.chord")
    print("== provider registry keys:", sorted(runtime_context.provider_registry))
    print("== tool registry keys:", sorted(runtime_context.tool_registry))
    plan = _build_executable_plan(runtime_context, canonical)
    print("== plan stages:", sorted(plan.stages_by_id))
    result = to_canonical_dict(run_chord_source(SOURCE, filename="probe_6a.chord"))
    print("== runtime result:")
    print(json.dumps(result, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
