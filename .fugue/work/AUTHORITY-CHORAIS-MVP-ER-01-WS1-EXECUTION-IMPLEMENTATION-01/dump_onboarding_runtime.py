"""WS-1 I-13 batch step (b): dump onboarding example runtime results for
attribution. Run from a repo root (current tree or baseline worktree) and
write each example's full runtime result to the given output directory.

Recipe identical to tests/mvp/onboarding/test_onboarding_golden_x108.py:82-84.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from chord.bootstrap.run_chord import run_chord_source
from chorais.runtime.runtime_classes import to_canonical_dict

EXAMPLES = [
    "example1_basic",
    "example2_provider_persona",
    "example3_scena_library",
]

OUT_ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/tmp/ws1-onboarding-stage")


def main() -> None:
    OUT_ROOT.mkdir(parents=True, exist_ok=True)
    for example in EXAMPLES:
        fixture_dir = Path("ensemble/onboarding/examples") / example
        source_path = fixture_dir / "input.chord"
        source = source_path.read_text(encoding="utf-8")
        result = to_canonical_dict(run_chord_source(source, filename=str(source_path)))
        out = OUT_ROOT / f"{example}.runtime_result.json"
        out.write_text(json.dumps(result, sort_keys=True, indent=2) + "\n", encoding="utf-8")
        print(
            f"{example}: status={result.get('status')} "
            f"termination={result.get('termination_reason')}"
        )


if __name__ == "__main__":
    main()
