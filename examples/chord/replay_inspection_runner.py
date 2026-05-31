from __future__ import annotations

import json
from pathlib import Path
from typing import Any


_REQUIRED_REPLAY_FIELDS = (
    "tool_name",
    "provider_name",
    "provider_version",
    "tool_input",
    "tool_output",
    "tool_error",
)


def _validate_entry_shape(entry: dict[str, Any]) -> None:
    replay = entry.get("replay_metadata")
    if not isinstance(replay, dict):
        raise ValueError("replay_metadata must be an object")

    for field in _REQUIRED_REPLAY_FIELDS:
        if field not in replay:
            raise ValueError(f"replay_metadata missing field: {field}")

    sealing = entry.get("replay_sealing_contract")
    if replay != sealing:
        raise ValueError("replay_sealing_contract must equal replay_metadata")

    metadata = entry.get("output_metadata")
    if not isinstance(metadata, dict):
        raise ValueError("output_metadata must be an object")
    if "invocation_id" not in metadata or "invocation_timestamp" not in metadata:
        raise ValueError("output_metadata missing invocation identity fields")

    provider_binding = entry.get("provider_binding")
    if isinstance(provider_binding, dict):
        if "provider_name" not in provider_binding or "provider_version" not in provider_binding:
            raise ValueError("provider_binding missing provider identity fields")


def validate_replay_json_payload(payload: list[dict[str, Any]], *, strict_replay: bool = True) -> dict[str, Any]:
    if not isinstance(payload, list):
        raise ValueError("replay payload must be a list")
    if not payload:
        raise ValueError("replay payload must contain at least one entry")

    for entry in payload:
        if not isinstance(entry, dict):
            raise ValueError("each replay entry must be an object")
        _validate_entry_shape(entry)

    ordered = sorted(
        payload,
        key=lambda item: (
            int(item.get("invocation_index", 0)),
            str(item.get("stage_id", "")),
            str(item.get("tool_name", "")),
        ),
    )
    if ordered != payload:
        raise ValueError("replay entries are not in deterministic order")

    if strict_replay:
        for entry in payload:
            replay = entry["replay_metadata"]
            if replay.get("tool_error") is None and replay.get("tool_output") is None:
                raise ValueError("strict replay requires tool_output when tool_error is null")

    return {
        "count": len(payload),
        "strict_replay": bool(strict_replay),
        "status": "ok",
    }


def validate_replay_json_file(path: str | Path, *, strict_replay: bool = True) -> dict[str, Any]:
    payload = json.loads(Path(path).read_text(encoding="utf-8"))
    return validate_replay_json_payload(payload, strict_replay=strict_replay)


def main(path: str) -> int:
    result = validate_replay_json_file(path, strict_replay=True)
    print(json.dumps(result, sort_keys=True, indent=2))
    return 0


if __name__ == "__main__":
    import sys

    if len(sys.argv) != 2:
        raise SystemExit("usage: replay_inspection_runner.py <replay-json-path>")
    raise SystemExit(main(sys.argv[1]))
