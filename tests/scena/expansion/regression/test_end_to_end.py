from __future__ import annotations

import difflib
import json
from pathlib import Path

from chorais.scena.expansion.api import expand_scena
from tests.scena.expansion.regression.cases import get_regression_cases

_SNAPSHOT_DIR = Path(__file__).parent / "snapshots"


def _stable(value: object) -> object:
    if isinstance(value, dict):
        return {k: _stable(value[k]) for k in sorted(value.keys(), key=str)}
    if isinstance(value, list):
        return [_stable(item) for item in value]
    return value


def _serialize_case_output(case_name: str) -> dict:
    scena = get_regression_cases()[case_name]
    expanded = expand_scena(scena, registry=None)
    payload = {
        "case": case_name,
        "expanded_scena": expanded.to_dict(),
        "trace": expanded.trace.to_dict(),
        "errors": [err.to_dict() for err in expanded.errors],
    }
    return _stable(payload)


def _load_snapshot(case_name: str) -> dict:
    path = _SNAPSHOT_DIR / f"{case_name}.json"
    assert path.exists(), f"Missing snapshot for case '{case_name}': {path}"
    return json.loads(path.read_text(encoding="utf-8"))


def _assert_snapshot_matches(case_name: str) -> None:
    import os

    actual = _serialize_case_output(case_name)
    path = _SNAPSHOT_DIR / f"{case_name}.json"
    if os.environ.get("UPDATE_SNAPSHOTS") == "1":
        path.write_text(json.dumps(actual, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return
    expected = _load_snapshot(case_name)
    if actual != expected:
        actual_text = json.dumps(actual, indent=2, sort_keys=True) + "\n"
        expected_text = json.dumps(expected, indent=2, sort_keys=True) + "\n"
        diff = "\n".join(
            difflib.unified_diff(
                expected_text.splitlines(),
                actual_text.splitlines(),
                fromfile=f"snapshot/{case_name}",
                tofile=f"actual/{case_name}",
                lineterm="",
            )
        )
        raise AssertionError(f"Snapshot drift detected for {case_name}:\n{diff}")


def test_regression_snapshots_end_to_end() -> None:
    for case_name in sorted(get_regression_cases().keys()):
        _assert_snapshot_matches(case_name)
