from __future__ import annotations

import json
import re
import unittest
from pathlib import Path
from typing import Any

from chord.bootstrap.chord_to_scena import chord_to_scena

_GOLDEN_ROOT = Path(__file__).parent / "golden"
_INGESTION_FIXTURES = (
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

    forbidden_keys = {
        "created_at",
        "updated_at",
        "request_id",
        "execution_id",
    }

    def _walk(value: Any) -> None:
        if isinstance(value, dict):
            for key, nested in value.items():
                self_key = str(key).lower()
                test_case.assertNotIn(self_key, forbidden_keys, msg=f"forbidden nondeterministic key: {key}")
                _walk(nested)
            return
        if isinstance(value, list):
            for item in value:
                _walk(item)

    _walk(payload)


class TestGoldenIngestion(unittest.TestCase):
    def test_canonical_scena_matches_golden(self) -> None:
        for fixture in _INGESTION_FIXTURES:
            with self.subTest(fixture=fixture):
                fixture_dir = _GOLDEN_ROOT / fixture
                source_path = fixture_dir / "input.chord"
                expected_path = fixture_dir / "canonical_scena.json"

                source = source_path.read_text(encoding="utf-8")
                actual = chord_to_scena(source, filename=str(source_path)).to_dict()
                expected = _load_json(expected_path)

                self.assertEqual(_stable_json(actual), _stable_json(expected))
                _assert_no_nondeterministic_fields(self, actual)

    def test_canonical_scena_is_reproducible(self) -> None:
        for fixture in _INGESTION_FIXTURES:
            with self.subTest(fixture=fixture):
                fixture_dir = _GOLDEN_ROOT / fixture
                source_path = fixture_dir / "input.chord"
                source = source_path.read_text(encoding="utf-8")

                a = chord_to_scena(source, filename=str(source_path)).to_dict()
                b = chord_to_scena(source, filename=str(source_path)).to_dict()

                self.assertEqual(_stable_json(a), _stable_json(b))


if __name__ == "__main__":
    unittest.main()
