"""X.4.10.13 canonical replay snapshots for full-pipeline tests.

This module is the single source of truth for deterministic replay snapshot
structures used by X.4.9.9 and X.4.9.14 tests.

Schema definition:
        v1.0:
        {
                "version": "1.0",
                "decision": "success|halt|continue",
                "final_output": <string | canonical error shape>,
                "persona": <persona id>,
                "cluster": <cluster id>,
                "memory": [
                        {"key": <string>, "value": <string>},
                        ...
                ],
                "stages": {
                        "<stage_name>": {
                                "output": <stage output payload>,
                                "metadata": <canon-ordered metadata dict>,
                        },
                        ...
                },
        }

        v1.1 (long pipelines):
        {
                "version": "1.1",
                "decision": "success|halt|continue",
                "final_output": <string | canonical error shape>,
                "persona": <persona id>,
                "cluster": <cluster id>,
                "memory": [...],
                "stages": {
                        "<index>:<stage_name>": {
                                "output": <stage output payload>,
                                "metadata": <canon-ordered metadata dict>,
                        },
                        ...
                },
                "stage_sequence": ["<stage_name>", ...],
        }

Ordering rules:
- Top-level keys are fixed to TOP_LEVEL_KEY_ORDER.
- Stage payloads always serialize as {"output", "metadata"} in that order.
- Metadata keys follow the canonical metadata schema for the stage when one is
    defined, then append any extra keys deterministically.

Error-shape rules:
- Canonical error payloads normalize to {"type", "message", "metadata"}.
- Error metadata is preserved in deterministic key order.

Stage key rules:
- Scalar scenarios use canonical stage identifiers such as "ingress" and
    "custom:analytics" (v1.0).
- Long-pipeline scenarios use indexed stage keys such as "01:custom:preprocess"
    (v1.1).
- In v1.1 snapshots, "stage_sequence" is required and authoritative for
    plain-name ordering while "stages" is authoritative for indexed ordering.

Persona/cluster rules:
- Persona and cluster fields represent the canonical end-of-run projected state.
- Halted paths retain default identities unless the scenario canon specifies
    otherwise.

Memory rules:
- Memory is always represented as a list of {key, value} entries.
- Multi-turn scenarios accumulate entries monotonically by turn.
"""

from __future__ import annotations

import json
import re
from typing import Any, Final, Iterator

from tests.fixtures.canonical_error_storm import ERROR_STORM_HALTING_EXPECTATIONS
from tests.fixtures.canonical_errors import ALL_ERROR_SHAPES
from tests.fixtures.canonical_metadata import ALL_FAILURE_METADATA_SCHEMAS, ALL_METADATA_SCHEMAS
from tests.fixtures.canonical_replay_independent import (
    INDEPENDENT_SNAPSHOT_CLUSTER_FAILURE,
    INDEPENDENT_SNAPSHOT_CUSTOM_STAGES,
    INDEPENDENT_SNAPSHOT_ERROR_STORM,
    INDEPENDENT_SNAPSHOT_GOVERNOR_BLOCK,
    INDEPENDENT_SNAPSHOT_HAPPY_PATH,
    INDEPENDENT_SNAPSHOT_LONG_PIPELINE_20,
    INDEPENDENT_SNAPSHOT_LONG_PIPELINE_50,
    INDEPENDENT_SNAPSHOT_MEMORY_CONTINUE,
    INDEPENDENT_SNAPSHOT_MEMORY_HALT,
    INDEPENDENT_SNAPSHOT_METADATA_VOLUME,
    INDEPENDENT_SNAPSHOT_MULTI_TURN,
    INDEPENDENT_SNAPSHOT_PERSONA_CLUSTER,
    INDEPENDENT_SNAPSHOT_PERSONA_FAILURE,
    INDEPENDENT_SNAPSHOT_PROVIDER_CONTINUE,
    INDEPENDENT_SNAPSHOT_PROVIDER_FAILURE,
    INDEPENDENT_SNAPSHOT_REPLAY,
    INDEPENDENT_SNAPSHOT_SAFETY_BLOCK,
)


REPLAY_SNAPSHOT_LIBRARY_VERSION: Final[str] = "x4.10.13"
SNAPSHOT_SCHEMA_VERSION: Final[str] = "1.0"
SNAPSHOT_SCHEMA_V11: Final[str] = "1.1"

TOP_LEVEL_KEY_ORDER: Final[tuple[str, ...]] = (
    "version",
    "decision",
    "final_output",
    "persona",
    "cluster",
    "memory",
    "stages",
)
TOP_LEVEL_KEY_ORDER_V11: Final[tuple[str, ...]] = TOP_LEVEL_KEY_ORDER + ("stage_sequence",)

_INDEXED_STAGE_PATTERN = re.compile(r"^\d{2,}:.+")


def _is_indexed_stage_key(stage_name: str) -> bool:
    return bool(_INDEXED_STAGE_PATTERN.match(stage_name))


def _stage_index(stage_name: str) -> int:
    return int(stage_name.split(":", 1)[0])


def _base_stage_name(stage_name: str) -> str:
    if ":" in stage_name and stage_name[:2].isdigit():
        return stage_name.split(":", 1)[1]
    return stage_name


def _ordered_metadata(stage_name: str, metadata: dict[str, Any], stage_output: dict[str, Any]) -> dict[str, Any]:
    base_name = _base_stage_name(stage_name)
    schema_name = "custom" if base_name.startswith("custom:") else base_name
    is_failure = "error" in stage_output or "reason" in metadata
    if is_failure:
        schema = ALL_FAILURE_METADATA_SCHEMAS.get(schema_name)
    else:
        schema = ALL_METADATA_SCHEMAS.get(schema_name)

    if schema is None:
        return dict(metadata)

    ordered: dict[str, Any] = {}
    for key in schema:
        if key in metadata:
            ordered[key] = metadata[key]
    for key, value in metadata.items():
        if key not in ordered:
            ordered[key] = value
    return ordered


def _ordered_error_shape(value: Any) -> Any:
    if not isinstance(value, dict):
        return value
    if not {"type", "message", "metadata"}.issubset(value.keys()):
        return value
    metadata = value.get("metadata")
    if isinstance(metadata, dict):
        metadata = {"reason": metadata.get("reason")} if "reason" in metadata else dict(metadata)
    return {
        "type": value.get("type"),
        "message": value.get("message"),
        "metadata": metadata,
    }


def _split_stage_fixture(stage_name: str, fixture: Any) -> dict[str, Any]:
    if isinstance(fixture, dict):
        stage_output = {k: v for k, v in fixture.items() if k != "metadata"}
        metadata = fixture.get("metadata", {})
        if not isinstance(metadata, dict):
            metadata = {}
    else:
        stage_output = fixture
        metadata = {}

    return {
        "output": stage_output,
        "metadata": _ordered_metadata(stage_name, metadata, stage_output if isinstance(stage_output, dict) else {}),
    }


def canonicalize_snapshot(snapshot: dict[str, Any]) -> dict[str, Any]:
    stages = snapshot.get("stages", {})
    stage_items: list[tuple[str, Any]] = []
    if isinstance(stages, dict):
        stage_items = list(stages.items())

    has_indexed_keys = any(_is_indexed_stage_key(stage_name) for stage_name, _ in stage_items)
    has_stage_sequence = isinstance(snapshot.get("stage_sequence"), list)
    is_v11 = has_indexed_keys or has_stage_sequence

    if is_v11 and has_indexed_keys:
        stage_items = sorted(stage_items, key=lambda item: (_stage_index(item[0]), item[0]))

    canonical_stages: dict[str, Any] = {}
    for stage_name, stage_value in stage_items:
        if isinstance(stage_value, dict):
            stage_output = stage_value.get("output", {})
            stage_metadata = stage_value.get("metadata", {})
            if not isinstance(stage_metadata, dict):
                stage_metadata = {}
            canonical_stages[stage_name] = {
                "output": stage_output,
                "metadata": _ordered_metadata(
                    stage_name,
                    stage_metadata,
                    stage_output if isinstance(stage_output, dict) else {},
                ),
            }
        else:
            canonical_stages[stage_name] = stage_value

    canonical_memory = snapshot.get("memory", [])
    if not isinstance(canonical_memory, list):
        canonical_memory = []

    canonical: dict[str, Any] = {
        "version": SNAPSHOT_SCHEMA_V11 if is_v11 else snapshot.get("version", SNAPSHOT_SCHEMA_VERSION),
        "decision": snapshot.get("decision"),
        "final_output": _ordered_error_shape(snapshot.get("final_output")),
        "persona": snapshot.get("persona"),
        "cluster": snapshot.get("cluster"),
        "memory": canonical_memory,
        "stages": canonical_stages,
    }

    if is_v11:
        if isinstance(snapshot.get("stage_sequence"), list) and all(isinstance(item, str) for item in snapshot["stage_sequence"]):
            stage_sequence = list(snapshot["stage_sequence"])
        else:
            stage_sequence = [_base_stage_name(stage_name) for stage_name in canonical_stages.keys()]
        canonical["stage_sequence"] = stage_sequence

    return canonical


def iter_stages(snapshot: dict[str, Any]) -> Iterator[tuple[str, dict[str, Any]]]:
    """Yield (stage_name, stage_data) in canonical execution order for v1.0 and v1.1 snapshots."""

    canonical = canonicalize_snapshot(snapshot)
    stages = canonical.get("stages", {})
    if not isinstance(stages, dict):
        return

    if canonical.get("version") == SNAPSHOT_SCHEMA_V11:
        stage_sequence = canonical.get("stage_sequence", [])
        if isinstance(stage_sequence, list):
            ordered_keys = list(stages.keys())
            for index, stage_name in enumerate(stage_sequence):
                if index >= len(ordered_keys):
                    break
                stage_data = stages.get(ordered_keys[index], {})
                if isinstance(stage_data, dict):
                    yield stage_name, stage_data
            return

    for stage_key, stage_data in stages.items():
        if isinstance(stage_data, dict):
            yield _base_stage_name(stage_key), stage_data


def serialize_snapshot(snapshot: dict[str, Any]) -> str:
    canonical = canonicalize_snapshot(snapshot)
    return json.dumps(canonical, separators=(",", ":"), ensure_ascii=True)


def snapshots_equal(left: dict[str, Any], right: dict[str, Any]) -> bool:
    return serialize_snapshot(left) == serialize_snapshot(right)


def assert_snapshots_equal(left: dict[str, Any], right: dict[str, Any]) -> None:
    if not snapshots_equal(left, right):
        raise AssertionError("canonical replay snapshots differ")


SNAPSHOT_HAPPY_PATH: Final[dict[str, Any]] = canonicalize_snapshot(INDEPENDENT_SNAPSHOT_HAPPY_PATH)
SNAPSHOT_SAFETY_BLOCK: Final[dict[str, Any]] = canonicalize_snapshot(INDEPENDENT_SNAPSHOT_SAFETY_BLOCK)
SNAPSHOT_GOVERNOR_BLOCK: Final[dict[str, Any]] = canonicalize_snapshot(INDEPENDENT_SNAPSHOT_GOVERNOR_BLOCK)
SNAPSHOT_PROVIDER_HALT: Final[dict[str, Any]] = canonicalize_snapshot(INDEPENDENT_SNAPSHOT_PROVIDER_FAILURE)
SNAPSHOT_PROVIDER_CONTINUE: Final[dict[str, Any]] = canonicalize_snapshot(INDEPENDENT_SNAPSHOT_PROVIDER_CONTINUE)
SNAPSHOT_MEMORY_HALT: Final[dict[str, Any]] = canonicalize_snapshot(INDEPENDENT_SNAPSHOT_MEMORY_HALT)
SNAPSHOT_MEMORY_CONTINUE: Final[dict[str, Any]] = canonicalize_snapshot(INDEPENDENT_SNAPSHOT_MEMORY_CONTINUE)
SNAPSHOT_PERSONA_FAILURE: Final[dict[str, Any]] = canonicalize_snapshot(INDEPENDENT_SNAPSHOT_PERSONA_FAILURE)
SNAPSHOT_CLUSTER_FAILURE: Final[dict[str, Any]] = canonicalize_snapshot(INDEPENDENT_SNAPSHOT_CLUSTER_FAILURE)
SNAPSHOT_PERSONA_CLUSTER: Final[dict[str, Any]] = canonicalize_snapshot(INDEPENDENT_SNAPSHOT_PERSONA_CLUSTER)
SNAPSHOT_CUSTOM_STAGES: Final[dict[str, Any]] = canonicalize_snapshot(INDEPENDENT_SNAPSHOT_CUSTOM_STAGES)
SNAPSHOT_REPLAY: Final[dict[str, Any]] = canonicalize_snapshot(INDEPENDENT_SNAPSHOT_REPLAY)
SNAPSHOT_LONG_PIPELINE_20: Final[dict[str, Any]] = canonicalize_snapshot(INDEPENDENT_SNAPSHOT_LONG_PIPELINE_20)
SNAPSHOT_LONG_PIPELINE_50: Final[dict[str, Any]] = canonicalize_snapshot(INDEPENDENT_SNAPSHOT_LONG_PIPELINE_50)

SNAPSHOTS_MULTI_TURN: Final[list[dict[str, Any]]] = [
    canonicalize_snapshot(snapshot)
    for snapshot in INDEPENDENT_SNAPSHOT_MULTI_TURN
]

SNAPSHOT_ERROR_STORM: Final[dict[str, dict[str, Any]]] = {
    variant: canonicalize_snapshot(snapshot)
    for variant, snapshot in INDEPENDENT_SNAPSHOT_ERROR_STORM.items()
}

SNAPSHOT_METADATA_VOLUME: Final[dict[str, Any]] = canonicalize_snapshot(INDEPENDENT_SNAPSHOT_METADATA_VOLUME)

REPLAY_SNAPSHOTS: Final[dict[str, Any]] = {
    "happy_path": SNAPSHOT_HAPPY_PATH,
    "safety_block": SNAPSHOT_SAFETY_BLOCK,
    "governor_block": SNAPSHOT_GOVERNOR_BLOCK,
    "provider_halt": SNAPSHOT_PROVIDER_HALT,
    "provider_continue": SNAPSHOT_PROVIDER_CONTINUE,
    "memory_halt": SNAPSHOT_MEMORY_HALT,
    "memory_continue": SNAPSHOT_MEMORY_CONTINUE,
    "persona_failure": SNAPSHOT_PERSONA_FAILURE,
    "cluster_failure": SNAPSHOT_CLUSTER_FAILURE,
    "persona_cluster": SNAPSHOT_PERSONA_CLUSTER,
    "custom_stages": SNAPSHOT_CUSTOM_STAGES,
    "replay_snapshot": SNAPSHOT_REPLAY,
    "long_pipeline_20": SNAPSHOT_LONG_PIPELINE_20,
    "long_pipeline_50": SNAPSHOT_LONG_PIPELINE_50,
    "multi_turn": SNAPSHOTS_MULTI_TURN,
    "error_storm": SNAPSHOT_ERROR_STORM,
    "metadata_volume": SNAPSHOT_METADATA_VOLUME,
}

# Consistency check: error-storm variants map to the expected final error shape.
for _variant, _halt_stage in ERROR_STORM_HALTING_EXPECTATIONS.items():
    assert SNAPSHOT_ERROR_STORM[_variant]["final_output"] == ALL_ERROR_SHAPES[_halt_stage]
