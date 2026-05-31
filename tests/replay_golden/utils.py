from __future__ import annotations

from dataclasses import asdict
import json
from pathlib import Path
from typing import Any

from chorais.runtime.replay_contract import canonical_json, canonical_hash, serialize_replay_result

FIXTURE_ROOT = Path(__file__).resolve().parent / "fixtures"

_VOLATILE_REPLAY_RESULT_FIELDS = {
    "timestamp",
    "evaluated_at",
    "provenance_hash",
}


def stable_json(value: Any) -> str:
    return json.dumps(value, sort_keys=True, indent=2)


def canonical_payload(value: Any) -> Any:
    return json.loads(canonical_json(value))


def canonical_report_payload(report: Any) -> dict[str, Any]:
    payload = canonical_payload(asdict(report))
    if not isinstance(payload, dict):
        raise TypeError("Expected report payload to be dict")
    return payload


def canonical_confidence_payload(confidence: Any) -> dict[str, Any]:
    payload = canonical_payload(asdict(confidence))
    if not isinstance(payload, dict):
        raise TypeError("Expected confidence payload to be dict")
    return payload


def canonical_replay_result_payload(result: Any) -> dict[str, Any]:
    raw = serialize_replay_result(result)
    scrubbed = _scrub_volatile_fields(raw)
    payload = canonical_payload(scrubbed)
    if not isinstance(payload, dict):
        raise TypeError("Expected replay result payload to be dict")
    return payload


def _scrub_volatile_fields(value: Any) -> Any:
    if isinstance(value, dict):
        normalized: dict[str, Any] = {}
        for key, nested in value.items():
            if key in _VOLATILE_REPLAY_RESULT_FIELDS:
                normalized[key] = "<runtime_volatile_timestamp>"
            else:
                normalized[key] = _scrub_volatile_fields(nested)
        return normalized
    if isinstance(value, list):
        return [_scrub_volatile_fields(item) for item in value]
    return value


def fixture_path(case_name: str, filename: str) -> Path:
    return FIXTURE_ROOT / case_name / filename


def read_fixture(case_name: str, filename: str) -> Any:
    path = fixture_path(case_name, filename)
    return json.loads(path.read_text(encoding="utf-8"))


def write_fixture(case_name: str, filename: str, payload: Any) -> None:
    path = fixture_path(case_name, filename)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(stable_json(payload) + "\n", encoding="utf-8")


def fixture_hash(payload: Any) -> str:
    return canonical_hash(payload)
