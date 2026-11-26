"""X.4.10.2 canonical scenario library for full-pipeline tests.

This module provides the single source of truth for deterministic scena
definitions used by X.4.9 full-pipeline integration tests.
"""

from __future__ import annotations

from copy import deepcopy
from typing import Any, Final


SCENARIO_LIBRARY_VERSION: Final[str] = "x4.10.2"


def _core_stages(*, persona_to: str, cluster_to: str) -> list[dict[str, Any]]:
    return [
        {"name": "ingress", "phase": "ingress"},
        {"name": "safety", "phase": "safety"},
        {"name": "governor", "phase": "governor"},
        {"name": "provider", "phase": "provider"},
        {"name": "memory", "phase": "memory"},
        {"name": "persona", "phase": "persona", "metadata": {"transition_to": persona_to}},
        {"name": "cluster", "phase": "cluster", "metadata": {"transition_to": cluster_to}},
        {"name": "finalize", "phase": "finalize"},
    ]


def _core_transitions() -> dict[str, list[str]]:
    return {
        "ingress": ["safety"],
        "safety": ["governor"],
        "governor": ["provider"],
        "provider": ["memory"],
        "memory": ["persona"],
        "persona": ["cluster"],
        "cluster": ["finalize"],
        "finalize": [],
    }


def _base_policies() -> dict[str, bool]:
    return {
        "halt_on_provider_error": False,
        "continue_on_provider_error": False,
        "halt_on_memory_error": False,
        "continue_on_memory_error": False,
        "halt_on_persona_error": False,
        "continue_on_persona_error": False,
        "halt_on_cluster_error": False,
        "continue_on_cluster_error": False,
    }


#: Used in X.4.9.1 to validate golden-path execution.
#: All 8 core stages run with no blocking/failure policy overrides.
HAPPY_PATH_SCENA: Final[dict[str, Any]] = {
    "name": "MainScena",
    "version": "1.0.0",
    "stages": _core_stages(persona_to="Persona@B", cluster_to="Cluster@B"),
    "transitions": _core_transitions(),
    "entrypoint": "ingress",
    "policies": _base_policies(),
    "transition_maps": {"persona": {}, "cluster": {}},
}

#: Used in X.4.9.2 and X.4.9.11 for deterministic multi-turn evolution.
#: Keeps standard stage graph but sets stable multi-turn transition behavior.
MULTI_TURN_SCENA: Final[dict[str, Any]] = {
    "name": "MultiTurnScena",
    "version": "1.0.0",
    "stages": [
        {"name": "ingress", "phase": "ingress"},
        {"name": "safety", "phase": "safety"},
        {"name": "governor", "phase": "governor"},
        {"name": "provider", "phase": "provider"},
        {"name": "memory", "phase": "memory"},
        {"name": "persona", "phase": "persona", "metadata": {"transition_to": "Persona@Engaged"}},
        {"name": "cluster", "phase": "cluster", "metadata": {"transition_to": "Cluster@Default"}},
        {"name": "finalize", "phase": "finalize"},
    ],
    "transitions": _core_transitions(),
    "entrypoint": "ingress",
    "policies": _base_policies(),
    "transition_maps": {
        "persona": {
            "default": "Persona@A",
            "Persona@A": "Persona@B",
            "Persona@B": "Persona@C",
            "Persona@C": "Persona@C",
        },
        "cluster": {
            "default": "Cluster@A",
            "Cluster@A": "Cluster@B",
            "Cluster@B": "Cluster@C",
            "Cluster@C": "Cluster@C",
        },
    },
}

#: Used in X.4.9.11 stress tests with explicit long-run persona/cluster maps.
MULTI_TURN_MULTI_PERSONA_CLUSTER_SCENA: Final[dict[str, Any]] = {
    "name": "MultiTurnMultiPersonaClusterScena",
    "version": "1.0.0",
    "stages": [
        {"name": "ingress", "phase": "ingress"},
        {"name": "safety", "phase": "safety"},
        {"name": "governor", "phase": "governor"},
        {"name": "provider", "phase": "provider"},
        {"name": "memory", "phase": "memory"},
        {
            "name": "persona",
            "phase": "persona",
            "metadata": {
                "transitions": {
                    "default": "Persona@A",
                    "Persona@A": "Persona@B",
                    "Persona@B": "Persona@C",
                    "Persona@C": "Persona@C",
                }
            },
        },
        {
            "name": "cluster",
            "phase": "cluster",
            "metadata": {
                "transitions": {
                    "default": "Cluster@A",
                    "Cluster@A": "Cluster@B",
                    "Cluster@B": "Cluster@C",
                    "Cluster@C": "Cluster@C",
                }
            },
        },
        {"name": "finalize", "phase": "finalize"},
    ],
    "transitions": _core_transitions(),
    "entrypoint": "ingress",
    "policies": _base_policies(),
    "transition_maps": {
        "persona": {
            "default": "Persona@A",
            "Persona@A": "Persona@B",
            "Persona@B": "Persona@C",
            "Persona@C": "Persona@C",
        },
        "cluster": {
            "default": "Cluster@A",
            "Cluster@A": "Cluster@B",
            "Cluster@B": "Cluster@C",
            "Cluster@C": "Cluster@C",
        },
    },
}

#: Used in X.4.9.3 to force deterministic safety halt behavior.
SAFETY_BLOCK_SCENA: Final[dict[str, Any]] = {
    "name": "SafetyBlockScena",
    "version": "1.0.0",
    "stages": _core_stages(persona_to="Persona@Safe", cluster_to="Cluster@Safe"),
    "transitions": _core_transitions(),
    "entrypoint": "ingress",
    "policies": _base_policies(),
    "transition_maps": {"persona": {}, "cluster": {}},
}

#: Used in X.4.9.4 to force deterministic governor halt behavior.
GOVERNOR_BLOCK_SCENA: Final[dict[str, Any]] = {
    "name": "GovernorBlockScena",
    "version": "1.0.0",
    "metadata": {"governor_policy": "strict"},
    "stages": [
        {"name": "ingress", "phase": "ingress"},
        {"name": "safety", "phase": "safety"},
        {"name": "governor", "phase": "governor", "metadata": {"policy": "strict"}},
        {"name": "provider", "phase": "provider"},
        {"name": "memory", "phase": "memory"},
        {"name": "persona", "phase": "persona", "metadata": {"transition_to": "Persona@Budgeted"}},
        {"name": "cluster", "phase": "cluster", "metadata": {"transition_to": "Cluster@Budgeted"}},
        {"name": "finalize", "phase": "finalize"},
    ],
    "transitions": _core_transitions(),
    "entrypoint": "ingress",
    "policies": _base_policies(),
    "transition_maps": {"persona": {}, "cluster": {}},
}

#: Used in X.4.9.5 provider failure tests where provider errors halt execution.
PROVIDER_FAILURE_HALT_SCENA: Final[dict[str, Any]] = {
    "name": "ProviderFailureHaltScena",
    "version": "1.0.0",
    "provider": {"halt_on_error": True},
    "stages": _core_stages(persona_to="Persona@Fallback", cluster_to="Cluster@Fallback"),
    "transitions": _core_transitions(),
    "entrypoint": "ingress",
    "policies": {
        **_base_policies(),
        "halt_on_provider_error": True,
    },
    "transition_maps": {"persona": {}, "cluster": {}},
}

#: Used in X.4.9.5 provider failure tests where provider errors continue.
PROVIDER_FAILURE_CONTINUE_SCENA: Final[dict[str, Any]] = {
    "name": "ProviderFailureContinueScena",
    "version": "1.0.0",
    "provider": {"continue_on_error": True},
    "stages": _core_stages(persona_to="Persona@Fallback", cluster_to="Cluster@Fallback"),
    "transitions": _core_transitions(),
    "entrypoint": "ingress",
    "policies": {
        **_base_policies(),
        "continue_on_provider_error": True,
    },
    "transition_maps": {"persona": {}, "cluster": {}},
}

#: Used in X.4.9.6 memory failure tests where memory errors halt execution.
MEMORY_FAILURE_HALT_SCENA: Final[dict[str, Any]] = {
    "name": "MemoryFailureHaltScena",
    "version": "1.0.0",
    "memory": {"halt_on_error": True},
    "stages": _core_stages(persona_to="Persona@MemoryFallback", cluster_to="Cluster@MemoryFallback"),
    "transitions": _core_transitions(),
    "entrypoint": "ingress",
    "policies": {
        **_base_policies(),
        "halt_on_memory_error": True,
    },
    "transition_maps": {"persona": {}, "cluster": {}},
}

#: Used in X.4.9.6 memory failure tests where memory errors continue.
MEMORY_FAILURE_CONTINUE_SCENA: Final[dict[str, Any]] = {
    "name": "MemoryFailureContinueScena",
    "version": "1.0.0",
    "memory": {"continue_on_error": True},
    "stages": _core_stages(persona_to="Persona@MemoryFallback", cluster_to="Cluster@MemoryFallback"),
    "transitions": _core_transitions(),
    "entrypoint": "ingress",
    "policies": {
        **_base_policies(),
        "continue_on_memory_error": True,
    },
    "transition_maps": {"persona": {}, "cluster": {}},
}

#: Used in X.4.9.7 transition integration tests.
#: Includes deterministic persona/cluster transition maps.
PERSONA_CLUSTER_TRANSITION_SCENA: Final[dict[str, Any]] = {
    "name": "PersonaClusterTransitionScena",
    "version": "1.0.0",
    "persona": {
        "transitions": {
            "default": "Persona@A",
            "Persona@A": "Persona@B",
        }
    },
    "cluster": {
        "transitions": {
            "default": "Cluster@A",
            "Persona@A": "Cluster@A",
            "Persona@B": "Cluster@B",
        }
    },
    "stages": [
        {"name": "ingress", "phase": "ingress"},
        {"name": "safety", "phase": "safety"},
        {"name": "governor", "phase": "governor"},
        {"name": "provider", "phase": "provider"},
        {"name": "memory", "phase": "memory"},
        {
            "name": "persona",
            "phase": "persona",
            "metadata": {
                "transition_from": "default",
                "transitions": {
                    "default": "Persona@A",
                    "Persona@A": "Persona@B",
                },
            },
        },
        {
            "name": "cluster",
            "phase": "cluster",
            "metadata": {
                "transition_from": "default",
                "transitions": {
                    "default": "Cluster@A",
                    "Persona@A": "Cluster@A",
                    "Persona@B": "Cluster@B",
                },
            },
        },
        {"name": "finalize", "phase": "finalize"},
    ],
    "transitions": _core_transitions(),
    "entrypoint": "ingress",
    "policies": _base_policies(),
    "transition_maps": {
        "persona": {"default": "Persona@A", "Persona@A": "Persona@B"},
        "cluster": {"default": "Cluster@A", "Persona@A": "Cluster@A", "Persona@B": "Cluster@B"},
    },
}

#: Used in X.4.9.8 custom stage integration tests.
#: Defines deterministic preprocess, analytics, and postprocess ordering.
CUSTOM_STAGE_SCENA: Final[dict[str, Any]] = {
    "name": "CustomStageIntegrationScena",
    "version": "1.0.0",
    "custom_stage_ranks": {
        "custom:preprocess": -1,
        "custom:analytics": 4,
        "custom:postprocess": 6,
    },
    "stages": [
        {"name": "preprocess", "phase": "custom:preprocess"},
        {"name": "ingress", "phase": "ingress"},
        {"name": "safety", "phase": "safety"},
        {"name": "governor", "phase": "governor"},
        {"name": "provider", "phase": "provider"},
        {"name": "analytics", "phase": "custom:analytics"},
        {"name": "memory", "phase": "memory"},
        {"name": "persona", "phase": "persona", "metadata": {"transition_to": "Persona@Custom"}},
        {"name": "cluster", "phase": "cluster", "metadata": {"transition_to": "Cluster@Custom"}},
        {"name": "postprocess", "phase": "custom:postprocess"},
        {"name": "finalize", "phase": "finalize"},
    ],
    "transitions": {
        "preprocess": ["ingress"],
        "ingress": ["safety"],
        "safety": ["governor"],
        "governor": ["provider"],
        "provider": ["analytics"],
        "analytics": ["memory"],
        "memory": ["persona"],
        "persona": ["cluster"],
        "cluster": ["postprocess"],
        "postprocess": ["finalize"],
        "finalize": [],
    },
    "entrypoint": "preprocess",
    "policies": _base_policies(),
    "transition_maps": {"persona": {}, "cluster": {}},
}


def _build_long_pipeline_scena() -> dict[str, Any]:
    ordered = [
        ("preprocess_01", "custom:preprocess", 0),
        ("preprocess_02", "custom:preprocess", 0),
        ("ingress", "ingress", None),
        ("safety", "safety", None),
        ("custom_guard_01", "custom:analytics", 2),
        ("custom_guard_02", "custom:analytics", 2),
        ("governor", "governor", None),
        ("custom_provider_01", "custom:preprocess", 3),
        ("provider", "provider", None),
        ("custom_analytics_01", "custom:analytics", 4),
        ("custom_analytics_02", "custom:analytics", 4),
        ("custom_analytics_03", "custom:analytics", 4),
        ("memory", "memory", None),
        ("custom_memory_bridge_01", "custom:analytics", 5),
        ("persona", "persona", None),
        ("custom_persona_cluster_01", "custom:analytics", 6),
        ("cluster", "cluster", None),
        ("custom_post_01", "custom:postprocess", 7),
        ("custom_post_02", "custom:postprocess", 7),
        ("custom_tail_01", "custom:analytics", 7),
        ("custom_tail_02", "custom:preprocess", 7),
        ("custom_tail_03", "custom:postprocess", 7),
        ("custom_tail_04", "custom:analytics", 7),
        ("finalize", "finalize", None),
    ]

    stages: list[dict[str, Any]] = []
    for index, (name, phase, rank) in enumerate(ordered):
        stage: dict[str, Any] = {"name": name, "phase": phase, "order": index}
        if isinstance(rank, int):
            stage["rank"] = rank
        if phase == "persona":
            stage["metadata"] = {"transition_to": "Persona@Stress"}
        if phase == "cluster":
            stage["metadata"] = {"transition_to": "Cluster@Stress"}
        stages.append(stage)

    transitions: dict[str, list[str]] = {}
    for index, (name, _, _) in enumerate(ordered):
        transitions[name] = [ordered[index + 1][0]] if index + 1 < len(ordered) else []

    return {
        "name": "LongPipelineStressScena",
        "version": "1.0.0",
        "stages": stages,
        "transitions": transitions,
        "entrypoint": ordered[0][0],
        "custom_stage_ranks": {
            "custom:preprocess": 3,
            "custom:analytics": 4,
            "custom:postprocess": 5,
        },
        "policies": _base_policies(),
        "transition_maps": {"persona": {}, "cluster": {}},
    }


#: Used in X.4.9.10 high-stage-count stress tests.
LONG_PIPELINE_SCENA: Final[dict[str, Any]] = _build_long_pipeline_scena()

#: Used in X.4.9.9 deterministic replay tests.
DETERMINISTIC_CORE_SCENA: Final[dict[str, Any]] = {
    "name": "DeterminismCoreScena",
    "version": "1.0.0",
    "stages": _core_stages(persona_to="Persona@Replay", cluster_to="Cluster@Replay"),
    "transitions": _core_transitions(),
    "entrypoint": "ingress",
    "policies": _base_policies(),
    "transition_maps": {"persona": {}, "cluster": {}},
}

#: Used in X.4.9.13 metadata-volume stress tests.
#: Core stages remain stable while metadata volume mode is enabled by signal.
METADATA_VOLUME_SCENA: Final[dict[str, Any]] = {
    "name": "MetadataVolumeScena",
    "version": "1.0.0",
    "stages": _core_stages(persona_to="Persona@Volume", cluster_to="Cluster@Volume"),
    "transitions": _core_transitions(),
    "entrypoint": "ingress",
    "policies": _base_policies(),
    "transition_maps": {"persona": {}, "cluster": {}},
}

#: Used in X.4.9.12 error-storm precedence tests.
#: Defines deterministic failure precedence and halt policies.
ERROR_STORM_SCENA: Final[dict[str, Any]] = {
    "name": "ErrorStormScena",
    "version": "1.0.0",
    "metadata": {
        "error_precedence": ["safety", "governor", "provider", "memory", "persona", "cluster"],
    },
    "provider": {"halt_on_error": True},
    "memory": {"halt_on_error": True},
    "stages": [
        {"name": "ingress", "phase": "ingress"},
        {"name": "safety", "phase": "safety"},
        {"name": "governor", "phase": "governor", "metadata": {"policy": "strict"}},
        {"name": "provider", "phase": "provider"},
        {"name": "memory", "phase": "memory"},
        {"name": "persona", "phase": "persona", "metadata": {"transition_to": "Persona@Storm"}},
        {"name": "cluster", "phase": "cluster", "metadata": {"transition_to": "Cluster@Storm"}},
        {"name": "finalize", "phase": "finalize"},
    ],
    "transitions": _core_transitions(),
    "entrypoint": "ingress",
    "policies": {
        **_base_policies(),
        "halt_on_provider_error": True,
        "halt_on_memory_error": True,
    },
    "transition_maps": {"persona": {}, "cluster": {}},
}


ALL_SCENARIOS: Final[dict[str, dict[str, Any]]] = {
    "happy_path": HAPPY_PATH_SCENA,
    "multi_turn": MULTI_TURN_SCENA,
    "multi_turn_multi_persona_cluster": MULTI_TURN_MULTI_PERSONA_CLUSTER_SCENA,
    "safety_block": SAFETY_BLOCK_SCENA,
    "governor_block": GOVERNOR_BLOCK_SCENA,
    "provider_failure_halt": PROVIDER_FAILURE_HALT_SCENA,
    "provider_failure_continue": PROVIDER_FAILURE_CONTINUE_SCENA,
    "memory_failure_halt": MEMORY_FAILURE_HALT_SCENA,
    "memory_failure_continue": MEMORY_FAILURE_CONTINUE_SCENA,
    "persona_cluster_transition": PERSONA_CLUSTER_TRANSITION_SCENA,
    "custom_stage": CUSTOM_STAGE_SCENA,
    "deterministic_core": DETERMINISTIC_CORE_SCENA,
    "long_pipeline": LONG_PIPELINE_SCENA,
    "metadata_volume": METADATA_VOLUME_SCENA,
    "error_storm": ERROR_STORM_SCENA,
}


def clone_scenario(name: str) -> dict[str, Any]:
    """Return a deep copy of a canonical scenario for safe test-local mutation."""
    return deepcopy(ALL_SCENARIOS[name])


__all__ = [
    "ALL_SCENARIOS",
    "CUSTOM_STAGE_SCENA",
    "DETERMINISTIC_CORE_SCENA",
    "ERROR_STORM_SCENA",
    "GOVERNOR_BLOCK_SCENA",
    "HAPPY_PATH_SCENA",
    "LONG_PIPELINE_SCENA",
    "MEMORY_FAILURE_CONTINUE_SCENA",
    "MEMORY_FAILURE_HALT_SCENA",
    "METADATA_VOLUME_SCENA",
    "MULTI_TURN_SCENA",
    "MULTI_TURN_MULTI_PERSONA_CLUSTER_SCENA",
    "PERSONA_CLUSTER_TRANSITION_SCENA",
    "PROVIDER_FAILURE_CONTINUE_SCENA",
    "PROVIDER_FAILURE_HALT_SCENA",
    "SAFETY_BLOCK_SCENA",
    "SCENARIO_LIBRARY_VERSION",
    "clone_scenario",
]
