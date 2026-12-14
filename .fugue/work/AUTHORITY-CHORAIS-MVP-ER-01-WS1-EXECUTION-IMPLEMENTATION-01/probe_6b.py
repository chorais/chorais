"""Read-only probe: qualifier-bearing composition fails loudly at materialisation (6b, Locus B).

Exercises the canonical pipeline (chord_to_scena): the materialisation
diagnostic must surface as ChordIRError (step 4) with the stable diagnostic
code prefix `scena.materialisation.unsupported_scheduling_qualifier`.
"""

import sys

sys.path.insert(0, ".")

from chord.bootstrap.chord_to_scena import chord_to_scena
from chord.errors import ChordIRError

QUALIFIER_SOURCES = {
    "parallel+timeout": """
profile chorais@1.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}
assembly Main@1.0 {}
chorus > MainSuite@1.0 {
  assemblies {
    main Main@1.0
  }
}
scena > Probe@1.0 {
  run {
    chorus: MainSuite@1.0
  }
  stage Worker > parallel timeout 30s continue {
    tool AnalyzeData
  }
  entry_stage: Worker
}
""",
    "parallel-fanout": """
profile chorais@1.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}
assembly Main@1.0 {}
chorus > MainSuite@1.0 {
  assemblies {
    main Main@1.0
  }
}
scena > Probe@1.0 {
  run {
    chorus: MainSuite@1.0
  }
  stage Fanout > parallel {
    tool EmitVariantA
    tool EmitVariantB
  }
  entry_stage: Fanout
}
""",
    "deterministic": """
profile chorais@1.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}
assembly Main@1.0 {}
chorus > MainSuite@1.0 {
  assemblies {
    main Main@1.0
  }
}
scena > Probe@1.0 {
  run {
    chorus: MainSuite@1.0
  }
  stage SealStage > deterministic {
    tool CanonHash
  }
  entry_stage: SealStage
}
""",
}

CODE = "scena.materialisation.unsupported_scheduling_qualifier"
failures = 0
for label, source in QUALIFIER_SOURCES.items():
    try:
        chord_to_scena(source)
        print(f"[{label}] FAIL: no diagnostic raised")
        failures += 1
    except ChordIRError as exc:
        msg = str(exc)
        ok = CODE in msg
        print(f"[{label}] {'LOUD (code present)' if ok else 'LOUD (code MISSING)'}: {msg[:100]}...")
        if not ok:
            failures += 1

sys.exit(1 if failures else 0)
