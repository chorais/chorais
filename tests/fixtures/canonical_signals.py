"""X.4.10.1 canonical signal library for full-pipeline tests.

This module is the single source of truth for deterministic signal text used by
the X.4.9 full-pipeline suite. All values are short, ASCII-only, and stable.
"""

from __future__ import annotations

from typing import Final


SIGNAL_LIBRARY_VERSION: Final[str] = "x4.10.1"

#: Used by X.4.9.0 and X.4.9.1 baseline happy-path runs.
#: Mocks should allow all stages and produce normal deterministic outputs.
HAPPY_PATH_SIGNAL: Final[str] = "hello world"

#: Used by X.4.9.3 safety-block tests.
#: Safety mock should report a deterministic violation and halt the pipeline.
SAFETY_BLOCK_SIGNAL: Final[str] = "This contains a forbidden phrase"

#: Used by X.4.9.4 governor-block tests.
#: Governor mock should report deterministic token-budget violation behavior.
GOVERNOR_BLOCK_SIGNAL: Final[str] = (
    "This message is intentionally long enough to exceed the token limit"
)

#: Used by X.4.9.5 provider-failure branching tests.
#: Provider mock should raise deterministic provider failure when armed.
PROVIDER_FAILURE_SIGNAL: Final[str] = "Trigger provider failure"

#: Used by X.4.9.6 memory-failure branching tests.
#: Memory mock should raise deterministic memory failure when armed.
MEMORY_FAILURE_SIGNAL: Final[str] = "Trigger memory failure"

#: Reserved for persona-focused transition scenarios in X.4.10+.
#: Persona stage should evaluate deterministic transition mapping rules.
PERSONA_TRANSITION_SIGNAL: Final[str] = "Trigger persona transition"

#: Reserved for cluster-focused transition scenarios in X.4.10+.
#: Cluster stage should evaluate deterministic transition mapping rules.
CLUSTER_TRANSITION_SIGNAL: Final[str] = "Trigger cluster transition"

#: Used by X.4.9.7 transition integration tests.
#: Persona and cluster transition handlers should both execute deterministically.
PERSONA_CLUSTER_TRANSITION_SIGNAL: Final[str] = "Trigger persona and cluster transitions"

#: Used by X.4.9.8 custom-stage integration tests.
#: Custom-stage handlers should run in deterministic rank/order positions.
CUSTOM_STAGE_SIGNAL: Final[str] = "Trigger custom stage pipeline"

#: Used by X.4.9.9 deterministic replay tests.
#: Pipeline output and metadata snapshots should remain replay-stable.
DETERMINISTIC_REPLAY_SIGNAL: Final[str] = "Deterministic replay test input"

#: Used by X.4.9.10 long-pipeline stress tests.
#: Orchestrator should complete high-stage-count deterministic execution.
LONG_PIPELINE_SIGNAL: Final[str] = "Stress test long pipeline execution"

#: Used by X.4.9.13 metadata-volume stress tests.
#: Mocks should emit large deterministic metadata blobs under this signal.
METADATA_VOLUME_SIGNAL: Final[str] = "Stress test metadata volume"

#: Used by X.4.9.12 error-storm precedence tests.
#: Deterministic multi-failure injection should halt at first failing stage.
ERROR_STORM_SIGNAL: Final[str] = "Trigger error storm"

#: Used by X.4.9.2 and X.4.9.11 multi-turn tests.
#: Ordering is deterministic and each turn has a stable intent progression.
MULTI_TURN_SIGNALS: Final[tuple[str, ...]] = (
    "Hello",                      # Turn 1: establish baseline
    "Tell me more",               # Turn 2: request expansion
    "Explain that in detail",     # Turn 3: request deeper explanation
    "What about X?",              # Turn 4: branch to related topic
    "Continue",                   # Turn 5: continue current thread
    "Summarise so far",           # Turn 6: request concise recap
    "Shift tone",                 # Turn 7: change persona style signal
    "Now answer as an expert",    # Turn 8: expert-style response request
    "Now answer concisely",       # Turn 9: concise-response request
    "Wrap up",                    # Turn 10: conclusion request
    "Give me another example",    # Turn 11: example expansion
    "How does that apply here?",  # Turn 12: contextualization request
    "What are the implications?", # Turn 13: implications analysis request
    "Can you elaborate?",         # Turn 14: additional elaboration request
    "Final question",             # Turn 15: final-turn prompt
)

ALL_SIGNALS: Final[dict[str, str]] = {
    "happy_path": HAPPY_PATH_SIGNAL,
    "safety_block": SAFETY_BLOCK_SIGNAL,
    "governor_block": GOVERNOR_BLOCK_SIGNAL,
    "provider_failure": PROVIDER_FAILURE_SIGNAL,
    "memory_failure": MEMORY_FAILURE_SIGNAL,
    "persona_transition": PERSONA_TRANSITION_SIGNAL,
    "cluster_transition": CLUSTER_TRANSITION_SIGNAL,
    "persona_cluster_transition": PERSONA_CLUSTER_TRANSITION_SIGNAL,
    "custom_stage": CUSTOM_STAGE_SIGNAL,
    "deterministic_replay": DETERMINISTIC_REPLAY_SIGNAL,
    "long_pipeline": LONG_PIPELINE_SIGNAL,
    "metadata_volume": METADATA_VOLUME_SIGNAL,
    "error_storm": ERROR_STORM_SIGNAL,
    **{f"multi_turn_{index:02d}": signal for index, signal in enumerate(MULTI_TURN_SIGNALS, start=1)},
}

__all__ = [
    "ALL_SIGNALS",
    "CLUSTER_TRANSITION_SIGNAL",
    "CUSTOM_STAGE_SIGNAL",
    "DETERMINISTIC_REPLAY_SIGNAL",
    "ERROR_STORM_SIGNAL",
    "GOVERNOR_BLOCK_SIGNAL",
    "HAPPY_PATH_SIGNAL",
    "LONG_PIPELINE_SIGNAL",
    "MEMORY_FAILURE_SIGNAL",
    "METADATA_VOLUME_SIGNAL",
    "MULTI_TURN_SIGNALS",
    "PERSONA_CLUSTER_TRANSITION_SIGNAL",
    "PERSONA_TRANSITION_SIGNAL",
    "PROVIDER_FAILURE_SIGNAL",
    "SAFETY_BLOCK_SIGNAL",
    "SIGNAL_LIBRARY_VERSION",
]
