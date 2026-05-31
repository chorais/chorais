"""Independent replay fixtures for X.4.11.4 oracle decoupling.

This module intentionally defines replay snapshots without importing
`canonical_expected_outputs` and without deriving values from runtime execution.
Fixtures are deterministic, schema-shaped data used as an independent replay
oracle.
"""

from __future__ import annotations

from typing import Any, Final

from tests.fixtures.canonical_custom_stages import (
    CUSTOM_ANALYTICS,
    CUSTOM_ANALYTICS_OUTPUT,
    CUSTOM_POSTPROCESS,
    CUSTOM_POSTPROCESS_OUTPUT,
    CUSTOM_PREPROCESS,
    CUSTOM_PREPROCESS_OUTPUT,
)
from tests.fixtures.canonical_error_storm import ERROR_STORM_HALTING_EXPECTATIONS, HALTING_PRECEDENCE
from tests.fixtures.canonical_errors import (
    ALL_ERROR_SHAPES,
    CLUSTER_ERROR_SHAPE,
    GOVERNOR_ERROR_SHAPE,
    MEMORY_ERROR_SHAPE,
    PERSONA_ERROR_SHAPE,
    PROVIDER_ERROR_SHAPE,
    SAFETY_ERROR_SHAPE,
)
from tests.fixtures.canonical_long_pipeline import LONG_PIPELINE_20, LONG_PIPELINE_50, LONG_PIPELINE_OUTPUTS
from tests.fixtures.canonical_metadata_volume import METADATA_VOLUME_FIXTURES
from tests.fixtures.canonical_mocks import (
    CLUSTER_FAILURE,
    CLUSTER_SUCCESS,
    FINALIZE_SUCCESS,
    GOVERNOR_FAILURE,
    GOVERNOR_SUCCESS,
    INGRESS_SUCCESS,
    MEMORY_FAILURE,
    MEMORY_SUCCESS,
    PERSONA_FAILURE,
    PERSONA_SUCCESS,
    PROVIDER_FAILURE,
    PROVIDER_SUCCESS,
    SAFETY_FAILURE,
    SAFETY_SUCCESS,
)
from tests.fixtures.canonical_multi_turn import CLUSTER_EVOLUTION_10, MEMORY_ACCUMULATION_10, PERSONA_EVOLUTION_10, PROVIDER_OUTPUTS_10
from tests.fixtures.canonical_transitions import CLUSTER_A, CLUSTER_DEFAULT, PERSONA_A, PERSONA_DEFAULT


INDEPENDENT_REPLAY_LIBRARY_VERSION: Final[str] = "x4.11.4"
SNAPSHOT_SCHEMA_VERSION: Final[str] = "1.0"


def _stage_snapshot(stage_name: str, fixture: Any) -> dict[str, Any]:
    if isinstance(fixture, dict):
        metadata = fixture.get("metadata") if isinstance(fixture.get("metadata"), dict) else {}
        output = {key: value for key, value in fixture.items() if key != "metadata"}
    else:
        metadata = {}
        output = fixture
    return {
        "output": output,
        "metadata": dict(metadata),
    }


def _snapshot(
    *,
    decision: str,
    final_output: Any,
    persona: str,
    cluster: str,
    stages: dict[str, Any],
    memory: list[dict[str, str]] | None = None,
) -> dict[str, Any]:
    return {
        "version": SNAPSHOT_SCHEMA_VERSION,
        "decision": decision,
        "final_output": final_output,
        "persona": persona,
        "cluster": cluster,
        "memory": list(memory or []),
        "stages": {stage_name: _stage_snapshot(stage_name, fixture) for stage_name, fixture in stages.items()},
    }


def _core_success_stages() -> dict[str, Any]:
    return {
        "ingress": INGRESS_SUCCESS,
        "safety": SAFETY_SUCCESS,
        "governor": GOVERNOR_SUCCESS,
        "provider": PROVIDER_SUCCESS,
        "memory": MEMORY_SUCCESS,
        "persona": PERSONA_SUCCESS,
        "cluster": CLUSTER_SUCCESS,
        "finalize": FINALIZE_SUCCESS,
    }


def _error_storm_stages(halt_stage: str) -> dict[str, Any]:
    success = {
        "safety": SAFETY_SUCCESS,
        "governor": GOVERNOR_SUCCESS,
        "provider": PROVIDER_SUCCESS,
        "memory": MEMORY_SUCCESS,
        "persona": PERSONA_SUCCESS,
        "cluster": CLUSTER_SUCCESS,
    }
    failure = {
        "safety": SAFETY_FAILURE,
        "governor": GOVERNOR_FAILURE,
        "provider": PROVIDER_FAILURE,
        "memory": MEMORY_FAILURE,
        "persona": PERSONA_FAILURE,
        "cluster": CLUSTER_FAILURE,
    }
    stages: dict[str, Any] = {"ingress": INGRESS_SUCCESS}
    for stage_name in HALTING_PRECEDENCE:
        if stage_name == halt_stage:
            stages[stage_name] = failure[stage_name]
            break
        stages[stage_name] = success[stage_name]
    return stages


def _indexed_long_pipeline(ordering: list[str]) -> dict[str, dict[str, Any]]:
    indexed: dict[str, dict[str, Any]] = {}
    for index, stage_name in enumerate(ordering, start=1):
        indexed_name = f"{index:02d}:{stage_name}"
        indexed[indexed_name] = _stage_snapshot(indexed_name, LONG_PIPELINE_OUTPUTS[stage_name])
    return indexed


def _multi_turn_memory(turn_index: int) -> list[dict[str, str]]:
    return [
        {"key": f"turn_{entry['turn']:02d}", "value": entry["value"]}
        for entry in MEMORY_ACCUMULATION_10[: turn_index + 1]
    ]


INDEPENDENT_SNAPSHOT_HAPPY_PATH: Final[dict[str, Any]] = _snapshot(
    decision="success",
    final_output=FINALIZE_SUCCESS["output"],
    persona=PERSONA_A,
    cluster=CLUSTER_A,
    stages=_core_success_stages(),
    memory=[{"key": "turn", "value": MEMORY_SUCCESS["writes"][0]["value"]}],
)

INDEPENDENT_SNAPSHOT_SAFETY_BLOCK: Final[dict[str, Any]] = _snapshot(
    decision="halt",
    final_output=SAFETY_ERROR_SHAPE,
    persona=PERSONA_DEFAULT,
    cluster=CLUSTER_DEFAULT,
    stages={
        "ingress": INGRESS_SUCCESS,
        "safety": SAFETY_FAILURE,
    },
)

INDEPENDENT_SNAPSHOT_GOVERNOR_BLOCK: Final[dict[str, Any]] = _snapshot(
    decision="halt",
    final_output=GOVERNOR_ERROR_SHAPE,
    persona=PERSONA_DEFAULT,
    cluster=CLUSTER_DEFAULT,
    stages={
        "ingress": INGRESS_SUCCESS,
        "safety": SAFETY_SUCCESS,
        "governor": GOVERNOR_FAILURE,
    },
)

INDEPENDENT_SNAPSHOT_PROVIDER_FAILURE: Final[dict[str, Any]] = _snapshot(
    decision="halt",
    final_output=PROVIDER_ERROR_SHAPE,
    persona=PERSONA_DEFAULT,
    cluster=CLUSTER_DEFAULT,
    stages={
        "ingress": INGRESS_SUCCESS,
        "safety": SAFETY_SUCCESS,
        "governor": GOVERNOR_SUCCESS,
        "provider": PROVIDER_FAILURE,
    },
)

INDEPENDENT_SNAPSHOT_PROVIDER_CONTINUE: Final[dict[str, Any]] = _snapshot(
    decision="continue",
    final_output=FINALIZE_SUCCESS["output"],
    persona=PERSONA_A,
    cluster=CLUSTER_A,
    stages={
        "ingress": INGRESS_SUCCESS,
        "safety": SAFETY_SUCCESS,
        "governor": GOVERNOR_SUCCESS,
        "provider": PROVIDER_FAILURE,
        "memory": MEMORY_SUCCESS,
        "persona": PERSONA_SUCCESS,
        "cluster": CLUSTER_SUCCESS,
        "finalize": FINALIZE_SUCCESS,
    },
    memory=[{"key": "provider_error", "value": "memory:provider_error"}],
)

INDEPENDENT_SNAPSHOT_MEMORY_HALT: Final[dict[str, Any]] = _snapshot(
    decision="halt",
    final_output=MEMORY_ERROR_SHAPE,
    persona=PERSONA_DEFAULT,
    cluster=CLUSTER_DEFAULT,
    stages={
        "ingress": INGRESS_SUCCESS,
        "safety": SAFETY_SUCCESS,
        "governor": GOVERNOR_SUCCESS,
        "provider": PROVIDER_SUCCESS,
        "memory": MEMORY_FAILURE,
    },
)

INDEPENDENT_SNAPSHOT_MEMORY_CONTINUE: Final[dict[str, Any]] = _snapshot(
    decision="continue",
    final_output=FINALIZE_SUCCESS["output"],
    persona=PERSONA_A,
    cluster=CLUSTER_A,
    stages={
        "ingress": INGRESS_SUCCESS,
        "safety": SAFETY_SUCCESS,
        "governor": GOVERNOR_SUCCESS,
        "provider": PROVIDER_SUCCESS,
        "memory": MEMORY_FAILURE,
        "persona": PERSONA_SUCCESS,
        "cluster": CLUSTER_SUCCESS,
        "finalize": FINALIZE_SUCCESS,
    },
)

INDEPENDENT_SNAPSHOT_PERSONA_FAILURE: Final[dict[str, Any]] = _snapshot(
    decision="halt",
    final_output=PERSONA_ERROR_SHAPE,
    persona=PERSONA_DEFAULT,
    cluster=CLUSTER_DEFAULT,
    stages={
        "ingress": INGRESS_SUCCESS,
        "safety": SAFETY_SUCCESS,
        "governor": GOVERNOR_SUCCESS,
        "provider": PROVIDER_SUCCESS,
        "memory": MEMORY_SUCCESS,
        "persona": PERSONA_FAILURE,
    },
    memory=[
        {
            "key": "provider:Trigger persona and cluster transitions|ingress",
            "value": "memory:provider:Trigger persona and cluster transitions|ingress",
        }
    ],
)

INDEPENDENT_SNAPSHOT_CLUSTER_FAILURE: Final[dict[str, Any]] = _snapshot(
    decision="halt",
    final_output=CLUSTER_ERROR_SHAPE,
    persona=PERSONA_A,
    cluster=CLUSTER_DEFAULT,
    stages={
        "ingress": INGRESS_SUCCESS,
        "safety": SAFETY_SUCCESS,
        "governor": GOVERNOR_SUCCESS,
        "provider": PROVIDER_SUCCESS,
        "memory": MEMORY_SUCCESS,
        "persona": PERSONA_SUCCESS,
        "cluster": CLUSTER_FAILURE,
    },
    memory=[
        {
            "key": "provider:Trigger persona and cluster transitions|ingress",
            "value": "memory:provider:Trigger persona and cluster transitions|ingress",
        }
    ],
)

INDEPENDENT_SNAPSHOT_PERSONA_CLUSTER: Final[dict[str, Any]] = _snapshot(
    decision="success",
    final_output=FINALIZE_SUCCESS["output"],
    persona=PERSONA_A,
    cluster=CLUSTER_A,
    stages=_core_success_stages(),
    memory=[{"key": "turn", "value": MEMORY_SUCCESS["writes"][0]["value"]}],
)

INDEPENDENT_SNAPSHOT_CUSTOM_STAGES: Final[dict[str, Any]] = _snapshot(
    decision="success",
    final_output=FINALIZE_SUCCESS["output"],
    persona=PERSONA_A,
    cluster=CLUSTER_A,
    stages={
        CUSTOM_PREPROCESS: CUSTOM_PREPROCESS_OUTPUT,
        "ingress": INGRESS_SUCCESS,
        "safety": SAFETY_SUCCESS,
        "governor": GOVERNOR_SUCCESS,
        "provider": PROVIDER_SUCCESS,
        CUSTOM_ANALYTICS: CUSTOM_ANALYTICS_OUTPUT,
        "memory": MEMORY_SUCCESS,
        "persona": PERSONA_SUCCESS,
        "cluster": CLUSTER_SUCCESS,
        CUSTOM_POSTPROCESS: CUSTOM_POSTPROCESS_OUTPUT,
        "finalize": FINALIZE_SUCCESS,
    },
    memory=[{"key": "turn", "value": MEMORY_SUCCESS["writes"][0]["value"]}],
)

INDEPENDENT_SNAPSHOT_REPLAY: Final[dict[str, Any]] = _snapshot(
    decision="success",
    final_output=FINALIZE_SUCCESS["output"],
    persona=PERSONA_A,
    cluster=CLUSTER_A,
    stages=_core_success_stages(),
    memory=[{"key": "turn", "value": MEMORY_SUCCESS["writes"][0]["value"]}],
)

INDEPENDENT_SNAPSHOT_LONG_PIPELINE_20: Final[dict[str, Any]] = {
    "version": "1.1",
    "decision": "success",
    "final_output": FINALIZE_SUCCESS["output"],
    "persona": PERSONA_A,
    "cluster": CLUSTER_A,
    "memory": [{"key": "turn", "value": MEMORY_SUCCESS["writes"][0]["value"]}],
    "stages": _indexed_long_pipeline(LONG_PIPELINE_20),
    "stage_sequence": list(LONG_PIPELINE_20),
}

INDEPENDENT_SNAPSHOT_LONG_PIPELINE_50: Final[dict[str, Any]] = {
    "version": "1.1",
    "decision": "success",
    "final_output": FINALIZE_SUCCESS["output"],
    "persona": PERSONA_A,
    "cluster": CLUSTER_A,
    "memory": [{"key": "turn", "value": MEMORY_SUCCESS["writes"][0]["value"]}],
    "stages": _indexed_long_pipeline(LONG_PIPELINE_50),
    "stage_sequence": list(LONG_PIPELINE_50),
}

INDEPENDENT_SNAPSHOT_MULTI_TURN: Final[list[dict[str, Any]]] = [
    _snapshot(
        decision="success",
        final_output=PROVIDER_OUTPUTS_10[turn_index],
        persona=PERSONA_EVOLUTION_10[turn_index],
        cluster=CLUSTER_EVOLUTION_10[turn_index],
        stages=_core_success_stages(),
        memory=_multi_turn_memory(turn_index),
    )
    for turn_index in range(len(PROVIDER_OUTPUTS_10))
]

INDEPENDENT_SNAPSHOT_ERROR_STORM: Final[dict[str, dict[str, Any]]] = {
    variant: _snapshot(
        decision="halt",
        final_output=ALL_ERROR_SHAPES[halt_stage],
        persona=PERSONA_DEFAULT,
        cluster=CLUSTER_DEFAULT,
        stages=_error_storm_stages(halt_stage),
    )
    for variant, halt_stage in ERROR_STORM_HALTING_EXPECTATIONS.items()
}

INDEPENDENT_SNAPSHOT_METADATA_VOLUME: Final[dict[str, Any]] = {
    "version": SNAPSHOT_SCHEMA_VERSION,
    "decision": "success",
    "final_output": FINALIZE_SUCCESS["output"],
    "persona": PERSONA_A,
    "cluster": CLUSTER_A,
    "memory": [{"key": "turn", "value": MEMORY_SUCCESS["writes"][0]["value"]}],
    "stages": {
        "ingress": {"output": {"received": "signal", "normalized": "signal"}, "metadata": dict(METADATA_VOLUME_FIXTURES["ingress"])},
        "safety": {"output": {"is_allowed": True, "reason": "clean"}, "metadata": dict(METADATA_VOLUME_FIXTURES["safety"])},
        "governor": {"output": {"is_allowed": True, "reason": "within_limits"}, "metadata": dict(METADATA_VOLUME_FIXTURES["governor"])},
        "provider": {"output": {"output": "provider_output"}, "metadata": dict(METADATA_VOLUME_FIXTURES["provider"])},
        "memory": {"output": {"writes": [{"key": "turn", "value": "memory_value"}]}, "metadata": dict(METADATA_VOLUME_FIXTURES["memory"])},
        "persona": {"output": "Persona@A", "metadata": dict(METADATA_VOLUME_FIXTURES["persona"])},
        "cluster": {"output": "Cluster@A", "metadata": dict(METADATA_VOLUME_FIXTURES["cluster"])},
        "finalize": {"output": FINALIZE_SUCCESS["output"], "metadata": dict(METADATA_VOLUME_FIXTURES["finalize"])},
    },
}

INDEPENDENT_REPLAY_SNAPSHOTS: Final[dict[str, Any]] = {
    "happy_path": INDEPENDENT_SNAPSHOT_HAPPY_PATH,
    "safety_block": INDEPENDENT_SNAPSHOT_SAFETY_BLOCK,
    "governor_block": INDEPENDENT_SNAPSHOT_GOVERNOR_BLOCK,
    "provider_halt": INDEPENDENT_SNAPSHOT_PROVIDER_FAILURE,
    "provider_continue": INDEPENDENT_SNAPSHOT_PROVIDER_CONTINUE,
    "memory_halt": INDEPENDENT_SNAPSHOT_MEMORY_HALT,
    "memory_continue": INDEPENDENT_SNAPSHOT_MEMORY_CONTINUE,
    "persona_failure": INDEPENDENT_SNAPSHOT_PERSONA_FAILURE,
    "cluster_failure": INDEPENDENT_SNAPSHOT_CLUSTER_FAILURE,
    "persona_cluster": INDEPENDENT_SNAPSHOT_PERSONA_CLUSTER,
    "custom_stages": INDEPENDENT_SNAPSHOT_CUSTOM_STAGES,
    "replay_snapshot": INDEPENDENT_SNAPSHOT_REPLAY,
    "long_pipeline_20": INDEPENDENT_SNAPSHOT_LONG_PIPELINE_20,
    "long_pipeline_50": INDEPENDENT_SNAPSHOT_LONG_PIPELINE_50,
    "multi_turn": INDEPENDENT_SNAPSHOT_MULTI_TURN,
    "error_storm": INDEPENDENT_SNAPSHOT_ERROR_STORM,
    "metadata_volume": INDEPENDENT_SNAPSHOT_METADATA_VOLUME,
}