from __future__ import annotations

import json
import re
import unittest
from pathlib import Path
from typing import Any

from chord.bootstrap.chord_to_scena import chord_to_scena
from chord.bootstrap.run_chord import _build_executable_plan, run_chord_source
from chorais.runtime.context_builder import build_runtime_context
from chorais.runtime.runtime_classes import to_canonical_dict

_GOLDEN_ROOT = Path(__file__).parent / "golden"
_RUNTIME_FIXTURES = (
    "simple",
    "multi_stage",
    "transitions",
    "invocations",
    "governance",
    "expansions",
    "host_style",
    "tool_anchor",
)


def _load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def _stable_json(value: Any) -> str:
    return json.dumps(value, sort_keys=True, indent=2)


def _assert_no_nondeterministic_fields(test_case: unittest.TestCase, payload: Any) -> None:
    serialised = json.dumps(payload, sort_keys=True)
    test_case.assertIsNone(
        re.search(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}", serialised, re.IGNORECASE),
        msg="UUID-like value found in golden payload",
    )


class TestGoldenRuntime(unittest.TestCase):
    def test_runtime_context_matches_golden(self) -> None:
        for fixture in _RUNTIME_FIXTURES:
            with self.subTest(fixture=fixture):
                fixture_dir = _GOLDEN_ROOT / fixture
                source_path = fixture_dir / "input.chord"
                source = source_path.read_text(encoding="utf-8")

                canonical = chord_to_scena(source, filename=str(source_path))
                actual = build_runtime_context(canonical, filename=str(source_path)).to_dict()
                expected = _load_json(fixture_dir / "runtime_context.json")

                self.assertEqual(_stable_json(actual), _stable_json(expected))
                _assert_no_nondeterministic_fields(self, actual)

    def test_executable_plan_matches_golden(self) -> None:
        for fixture in _RUNTIME_FIXTURES:
            with self.subTest(fixture=fixture):
                fixture_dir = _GOLDEN_ROOT / fixture
                source_path = fixture_dir / "input.chord"
                source = source_path.read_text(encoding="utf-8")

                canonical = chord_to_scena(source, filename=str(source_path))
                runtime_context = build_runtime_context(canonical, filename=str(source_path))

                if canonical.stages:
                    actual = to_canonical_dict(_build_executable_plan(runtime_context, canonical))
                else:
                    actual = {
                        "entry_stage_id": "",
                        "stage_policies": {},
                        "stages_by_id": {},
                        "tool_policies": {},
                        "transition_graph": {},
                    }

                expected = _load_json(fixture_dir / "executable_plan.json")
                self.assertEqual(_stable_json(actual), _stable_json(expected))
                _assert_no_nondeterministic_fields(self, actual)

    def test_runtime_result_matches_golden(self) -> None:
        for fixture in _RUNTIME_FIXTURES:
            with self.subTest(fixture=fixture):
                fixture_dir = _GOLDEN_ROOT / fixture
                source_path = fixture_dir / "input.chord"
                source = source_path.read_text(encoding="utf-8")

                actual = to_canonical_dict(run_chord_source(source, filename=str(source_path)))
                expected = _load_json(fixture_dir / "runtime_result.json")

                self.assertEqual(_stable_json(actual), _stable_json(expected))
                _assert_no_nondeterministic_fields(self, actual)

    def test_runtime_result_is_reproducible(self) -> None:
        for fixture in _RUNTIME_FIXTURES:
            with self.subTest(fixture=fixture):
                fixture_dir = _GOLDEN_ROOT / fixture
                source_path = fixture_dir / "input.chord"
                source = source_path.read_text(encoding="utf-8")

                a = to_canonical_dict(run_chord_source(source, filename=str(source_path)))
                b = to_canonical_dict(run_chord_source(source, filename=str(source_path)))
                self.assertEqual(_stable_json(a), _stable_json(b))


if __name__ == "__main__":
    unittest.main()
