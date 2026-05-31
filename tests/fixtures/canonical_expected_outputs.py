"""X.4.10.12 canonical expected outputs library for full-pipeline tests.

This module is the single source of truth for the deterministic expected final
payloads, decisions, metadata structures, persona/cluster states, and error
shapes across all X.4.9 full-pipeline scenarios. All X.4.9 tests must assert
against this library rather than building expected values inline.

Final payload schema used throughout:

    {
        "decision": "<success|halt|continue>",
        "output": "<final_output_string | error_shape_dict>",
        "metadata": {
            "persona": "<persona_id>",
            "cluster": "<cluster_id>",
            "stages": {
                "<stage_name>": <stage_fixture>,
                ...
            }
        }
    }

Where <stage_fixture> is the canonical success or failure fixture from
X.4.10.3 (canonical_mocks.py), or the custom stage output from X.4.10.8.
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
from tests.fixtures.canonical_error_storm import (
    ERROR_BUNDLES,
    ERROR_STORM_HALTING_EXPECTATIONS,
    HALTING_PRECEDENCE,
)
from tests.fixtures.canonical_errors import (
    ALL_ERROR_SHAPES,
    CLUSTER_ERROR_SHAPE,
    GOVERNOR_ERROR_SHAPE,
    MEMORY_ERROR_SHAPE,
    PERSONA_ERROR_SHAPE,
    PROVIDER_ERROR_SHAPE,
    SAFETY_ERROR_SHAPE,
)
from tests.fixtures.canonical_long_pipeline import LONG_PIPELINE_OUTPUTS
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
from tests.fixtures.canonical_multi_turn import (
    CLUSTER_EVOLUTION_10,
    MULTI_TURN_10,
    PERSONA_EVOLUTION_10,
    PROVIDER_OUTPUTS_10,
)
from tests.fixtures.canonical_transitions import (
    CLUSTER_A,
    CLUSTER_DEFAULT,
    PERSONA_A,
    PERSONA_DEFAULT,
)


EXPECTED_OUTPUTS_LIBRARY_VERSION: Final[str] = "x4.10.12"

# Shortcut: the canonical final pipeline output string
_FINAL_OUTPUT: Final[str] = FINALIZE_SUCCESS["output"]  # "final_output"


# ---------------------------------------------------------------------------
# Helper: build a stage-snapshot dict for standard 8-stage success pipelines
# ---------------------------------------------------------------------------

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


def _expected(decision: str, output: Any, persona: str, cluster: str,
              stages: dict[str, Any]) -> dict[str, Any]:
    return {
        "decision": decision,
        "output": output,
        "metadata": {
            "persona": persona,
            "cluster": cluster,
            "stages": stages,
        },
    }


# ---------------------------------------------------------------------------
# A. Happy Path (X.4.9.1)
# ---------------------------------------------------------------------------

EXPECTED_HAPPY_PATH: Final[dict[str, Any]] = _expected(
    decision="success",
    output=_FINAL_OUTPUT,
    persona=PERSONA_A,
    cluster=CLUSTER_A,
    stages=_core_success_stages(),
)

# ---------------------------------------------------------------------------
# B. Safety Block (X.4.9.3)
# ---------------------------------------------------------------------------

EXPECTED_SAFETY_BLOCK: Final[dict[str, Any]] = _expected(
    decision="halt",
    output=SAFETY_ERROR_SHAPE,
    persona=PERSONA_DEFAULT,
    cluster=CLUSTER_DEFAULT,
    stages={
        "ingress": INGRESS_SUCCESS,
        "safety": SAFETY_FAILURE,
    },
)

# ---------------------------------------------------------------------------
# C. Governor Block (X.4.9.4)
# ---------------------------------------------------------------------------

EXPECTED_GOVERNOR_BLOCK: Final[dict[str, Any]] = _expected(
    decision="halt",
    output=GOVERNOR_ERROR_SHAPE,
    persona=PERSONA_DEFAULT,
    cluster=CLUSTER_DEFAULT,
    stages={
        "ingress": INGRESS_SUCCESS,
        "safety": SAFETY_SUCCESS,
        "governor": GOVERNOR_FAILURE,
    },
)

# ---------------------------------------------------------------------------
# D. Provider Failure — Halt (X.4.9.5)
# ---------------------------------------------------------------------------

EXPECTED_PROVIDER_HALT: Final[dict[str, Any]] = _expected(
    decision="halt",
    output=PROVIDER_ERROR_SHAPE,
    persona=PERSONA_DEFAULT,
    cluster=CLUSTER_DEFAULT,
    stages={
        "ingress": INGRESS_SUCCESS,
        "safety": SAFETY_SUCCESS,
        "governor": GOVERNOR_SUCCESS,
        "provider": PROVIDER_FAILURE,
    },
)

# ---------------------------------------------------------------------------
# E. Provider Failure — Continue (X.4.9.5)
# Pipeline continues through remaining stages despite provider failure.
# ---------------------------------------------------------------------------

EXPECTED_PROVIDER_CONTINUE: Final[dict[str, Any]] = _expected(
    decision="continue",
    output=_FINAL_OUTPUT,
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
)

# ---------------------------------------------------------------------------
# F. Memory Failure — Halt (X.4.9.6)
# ---------------------------------------------------------------------------

EXPECTED_MEMORY_HALT: Final[dict[str, Any]] = _expected(
    decision="halt",
    output=MEMORY_ERROR_SHAPE,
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

# ---------------------------------------------------------------------------
# G. Memory Failure — Continue (X.4.9.6)
# ---------------------------------------------------------------------------

EXPECTED_MEMORY_CONTINUE: Final[dict[str, Any]] = _expected(
    decision="continue",
    output=_FINAL_OUTPUT,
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

# ---------------------------------------------------------------------------
# H. Persona & Cluster Transitions (X.4.9.7)
# PERSONA_TRANSITIONS_SIMPLE / CLUSTER_TRANSITIONS_SIMPLE: default → A
# ---------------------------------------------------------------------------

EXPECTED_PERSONA_FAILURE: Final[dict[str, Any]] = _expected(
    decision="halt",
    output=PERSONA_ERROR_SHAPE,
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
)

EXPECTED_CLUSTER_FAILURE: Final[dict[str, Any]] = _expected(
    decision="halt",
    output=CLUSTER_ERROR_SHAPE,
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
)

EXPECTED_PERSONA_CLUSTER: Final[dict[str, Any]] = _expected(
    decision="success",
    output=_FINAL_OUTPUT,
    persona=PERSONA_A,
    cluster=CLUSTER_A,
    stages=_core_success_stages(),
)

# ---------------------------------------------------------------------------
# I. Custom Stage Pipeline (X.4.9.8) — CUSTOM_STAGE_ORDER_SIMPLE (11 stages)
# ---------------------------------------------------------------------------

EXPECTED_CUSTOM_STAGES: Final[dict[str, Any]] = _expected(
    decision="success",
    output=_FINAL_OUTPUT,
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
)

# ---------------------------------------------------------------------------
# J. Deterministic Replay Snapshot (X.4.9.9)
# Replay produces an identical payload to the primary run — same as happy path.
# ---------------------------------------------------------------------------

EXPECTED_REPLAY_SNAPSHOT: Final[dict[str, Any]] = _expected(
    decision="success",
    output=_FINAL_OUTPUT,
    persona=PERSONA_A,
    cluster=CLUSTER_A,
    stages=_core_success_stages(),
)

# ---------------------------------------------------------------------------
# K. Long Pipelines (X.4.9.10)
# LONG_PIPELINE_OUTPUTS maps every stage type to its canonical output;
# used as the stages dict since long pipelines have repeated stage types.
# ---------------------------------------------------------------------------

EXPECTED_LONG_PIPELINE_20: Final[dict[str, Any]] = _expected(
    decision="success",
    output=_FINAL_OUTPUT,
    persona=PERSONA_A,
    cluster=CLUSTER_A,
    stages=LONG_PIPELINE_OUTPUTS,
)

EXPECTED_LONG_PIPELINE_50: Final[dict[str, Any]] = _expected(
    decision="success",
    output=_FINAL_OUTPUT,
    persona=PERSONA_A,
    cluster=CLUSTER_A,
    stages=LONG_PIPELINE_OUTPUTS,
)

# ---------------------------------------------------------------------------
# L. Multi-Turn (X.4.9.11) — 10-turn canonical sequence
# Each turn has a per-turn output, persona/cluster state, and memory snapshot.
# The stages dict uses the standard canonical fixtures; the top-level output
# is the turn-specific provider output (from PROVIDER_OUTPUTS_10).
# ---------------------------------------------------------------------------

def _multi_turn_stages_10(turn_index: int) -> dict[str, Any]:
    """Return the canonical 8-stage success map for any turn index."""
    return _core_success_stages()


EXPECTED_MULTI_TURN: Final[list[dict[str, Any]]] = [
    _expected(
        decision="success",
        output=PROVIDER_OUTPUTS_10[i],
        persona=PERSONA_EVOLUTION_10[i],
        cluster=CLUSTER_EVOLUTION_10[i],
        stages=_multi_turn_stages_10(i),
    )
    for i in range(len(MULTI_TURN_10))
]

# ---------------------------------------------------------------------------
# M. Error Storm (X.4.9.12) — per-variant expected outputs
# Each variant halts at the first failing stage per HALTING_PRECEDENCE.
# ---------------------------------------------------------------------------

def _error_storm_stages(halt_stage: str) -> dict[str, Any]:
    """Return the stages dict for an error-storm halt at *halt_stage*."""
    stages: dict[str, Any] = {"ingress": INGRESS_SUCCESS}
    for stage in HALTING_PRECEDENCE:
        if stage == halt_stage:
            # Map each halt stage to its canonical failure fixture
            failure_fixtures: dict[str, Any] = {
                "safety":   SAFETY_FAILURE,
                "governor": GOVERNOR_FAILURE,
                "provider": PROVIDER_FAILURE,
                "memory":   MEMORY_FAILURE,
                "persona":  PERSONA_FAILURE,
                "cluster":  CLUSTER_FAILURE,
            }
            stages[stage] = failure_fixtures[stage]
            break
        else:
            # Stage precedes the halt stage — succeeded
            success_fixtures: dict[str, Any] = {
                "safety":   SAFETY_SUCCESS,
                "governor": GOVERNOR_SUCCESS,
                "provider": PROVIDER_SUCCESS,
                "memory":   MEMORY_SUCCESS,
                "persona":  PERSONA_SUCCESS,
                "cluster":  CLUSTER_SUCCESS,
            }
            stages[stage] = success_fixtures[stage]
    return stages


EXPECTED_ERROR_STORM: Final[dict[str, dict[str, Any]]] = {
    variant: _expected(
        decision="halt",
        output=ALL_ERROR_SHAPES[halt_stage],
        persona=PERSONA_DEFAULT,
        cluster=CLUSTER_DEFAULT,
        stages=_error_storm_stages(halt_stage),
    )
    for variant, halt_stage in ERROR_STORM_HALTING_EXPECTATIONS.items()
}

# ---------------------------------------------------------------------------
# N. Metadata Volume Stress (X.4.9.13)
# Standard success pipeline but each stage's metadata is the large volume blob.
# ---------------------------------------------------------------------------

EXPECTED_METADATA_VOLUME: Final[dict[str, Any]] = _expected(
    decision="success",
    output=_FINAL_OUTPUT,
    persona=PERSONA_A,
    cluster=CLUSTER_A,
    stages={
        "ingress":   {**INGRESS_SUCCESS,  "metadata": METADATA_VOLUME_FIXTURES["ingress"]},
        "safety":    {**SAFETY_SUCCESS,   "metadata": METADATA_VOLUME_FIXTURES["safety"]},
        "governor":  {**GOVERNOR_SUCCESS, "metadata": METADATA_VOLUME_FIXTURES["governor"]},
        "provider":  {**PROVIDER_SUCCESS, "metadata": METADATA_VOLUME_FIXTURES["provider"]},
        "memory":    {**MEMORY_SUCCESS,   "metadata": METADATA_VOLUME_FIXTURES["memory"]},
        "persona":   {**PERSONA_SUCCESS,  "metadata": METADATA_VOLUME_FIXTURES["persona"]},
        "cluster":   {**CLUSTER_SUCCESS,  "metadata": METADATA_VOLUME_FIXTURES["cluster"]},
        "finalize":  {**FINALIZE_SUCCESS, "metadata": METADATA_VOLUME_FIXTURES["finalize"]},
    },
)

# ---------------------------------------------------------------------------
# Registry for programmatic access
# ---------------------------------------------------------------------------

EXPECTED_OUTPUTS: Final[dict[str, Any]] = {
    "happy_path":        EXPECTED_HAPPY_PATH,
    "safety_block":      EXPECTED_SAFETY_BLOCK,
    "governor_block":    EXPECTED_GOVERNOR_BLOCK,
    "provider_halt":     EXPECTED_PROVIDER_HALT,
    "provider_continue": EXPECTED_PROVIDER_CONTINUE,
    "memory_halt":       EXPECTED_MEMORY_HALT,
    "memory_continue":   EXPECTED_MEMORY_CONTINUE,
    "persona_failure":   EXPECTED_PERSONA_FAILURE,
    "cluster_failure":   EXPECTED_CLUSTER_FAILURE,
    "persona_cluster":   EXPECTED_PERSONA_CLUSTER,
    "custom_stages":     EXPECTED_CUSTOM_STAGES,
    "replay_snapshot":   EXPECTED_REPLAY_SNAPSHOT,
    "long_pipeline_20":  EXPECTED_LONG_PIPELINE_20,
    "long_pipeline_50":  EXPECTED_LONG_PIPELINE_50,
    "multi_turn":        EXPECTED_MULTI_TURN,
    "error_storm":       EXPECTED_ERROR_STORM,
    "metadata_volume":   EXPECTED_METADATA_VOLUME,
}
