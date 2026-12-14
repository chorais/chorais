"""WS-1 6a: generate the tool_anchor golden fixture (additive, new fixture).

Serialisation conventions match tests/test_golden_runtime.py and
tests/test_golden_ingestion.py exactly:
  canonical_scena.json  = chord_to_scena(source, filename=str(path)).to_dict()
  runtime_context.json  = build_runtime_context(canonical, filename=str(path)).to_dict()
  executable_plan.json  = to_canonical_dict(_build_executable_plan(ctx, canonical))
  runtime_result.json   = to_canonical_dict(run_chord_source(source, filename=str(path)))

Filename is passed exactly as the golden tests pass it (relative path from repo
root) so provenance-bearing payloads match test-time values.
"""

from __future__ import annotations

import json
from pathlib import Path

from chord.bootstrap.chord_to_scena import chord_to_scena
from chord.bootstrap.run_chord import _build_executable_plan, run_chord_source
from chorais.runtime.context_builder import build_runtime_context
from chorais.runtime.runtime_classes import to_canonical_dict

FIXTURE_DIR = Path("tests/golden/tool_anchor")
SOURCE_PATH = FIXTURE_DIR / "input.chord"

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


def _stable_json(value: object) -> str:
    return json.dumps(value, sort_keys=True, indent=2) + "\n"


def main() -> None:
    FIXTURE_DIR.mkdir(parents=True, exist_ok=True)
    source_path_str = str(SOURCE_PATH)

    (FIXTURE_DIR / "input.chord").write_text(SOURCE, encoding="utf-8")

    canonical = chord_to_scena(SOURCE, filename=source_path_str)
    (FIXTURE_DIR / "canonical_scena.json").write_text(
        _stable_json(canonical.to_dict()), encoding="utf-8"
    )

    runtime_context = build_runtime_context(canonical, filename=source_path_str)
    (FIXTURE_DIR / "runtime_context.json").write_text(
        _stable_json(runtime_context.to_dict()), encoding="utf-8"
    )

    plan = to_canonical_dict(_build_executable_plan(runtime_context, canonical))
    (FIXTURE_DIR / "executable_plan.json").write_text(_stable_json(plan), encoding="utf-8")

    result = to_canonical_dict(run_chord_source(SOURCE, filename=source_path_str))
    (FIXTURE_DIR / "runtime_result.json").write_text(_stable_json(result), encoding="utf-8")

    print("written:", sorted(p.name for p in FIXTURE_DIR.iterdir()))
    print("runtime status:", result.get("status"), "| termination:", result.get("termination_reason"))


if __name__ == "__main__":
    main()
