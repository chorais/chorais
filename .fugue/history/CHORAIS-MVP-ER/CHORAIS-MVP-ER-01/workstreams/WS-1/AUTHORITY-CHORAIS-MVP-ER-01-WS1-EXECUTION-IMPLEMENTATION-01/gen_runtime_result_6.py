"""WS-1 I-13 batch step (a): regenerate runtime_result.json for the six
recorded golden fixtures into a staging directory.

Does NOT overwrite pinned fixtures. Each staged file is diffed against the
pinned version and every leaf delta attributed to an authorised Phase-1 change
before any in-place write is performed (ST-11: no silent reclassification).

Regen recipe matches tests/test_golden_runtime.py:86-94 exactly:
    to_canonical_dict(run_chord_source(source, filename=str(source_path)))
where source_path = Path("tests/golden/<fixture>/input.chord") relative to
repo root (run from repo root so provenance-bearing payloads match).
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from chord.bootstrap.run_chord import run_chord_source
from chorais.runtime.runtime_classes import to_canonical_dict

FIXTURES = [
    "simple",
    "multi_stage",
    "transitions",
    "invocations",
    "governance",
    "expansions",
]

GOLDEN_ROOT = Path("tests") / "golden"
STAGE_ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/tmp/ws1-golden-stage")


def _stable_json(value: object) -> str:
    return json.dumps(value, sort_keys=True, indent=2) + "\n"


def main() -> None:
    STAGE_ROOT.mkdir(parents=True, exist_ok=True)
    for fixture in FIXTURES:
        fixture_dir = GOLDEN_ROOT / fixture
        source_path = fixture_dir / "input.chord"
        source = source_path.read_text(encoding="utf-8")
        actual = to_canonical_dict(run_chord_source(source, filename=str(source_path)))
        out = STAGE_ROOT / fixture / "runtime_result.json"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(_stable_json(actual), encoding="utf-8")
        print(f"staged {fixture}: status={actual.get('status')} termination={actual.get('termination_reason')}")


if __name__ == "__main__":
    main()
