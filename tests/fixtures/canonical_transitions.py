"""X.4.10.6 canonical persona & cluster transition maps for full-pipeline tests.

This module is the single source of truth for deterministic persona and cluster
identifiers, transition maps, and transition metadata used across all X.4.9 and
X.4.10 tests. All persona/cluster transitions in tests must reference this library.
"""

from __future__ import annotations

from typing import Any, Final


TRANSITION_LIBRARY_VERSION: Final[str] = "x4.10.6"

# ---------------------------------------------------------------------------
# Canonical persona identifiers
# ---------------------------------------------------------------------------

PERSONA_DEFAULT: Final[str] = "Persona@Default"
PERSONA_A: Final[str] = "Persona@A"
PERSONA_B: Final[str] = "Persona@B"
PERSONA_C: Final[str] = "Persona@C"

# ---------------------------------------------------------------------------
# Canonical cluster identifiers
# ---------------------------------------------------------------------------

CLUSTER_DEFAULT: Final[str] = "Cluster@Default"
CLUSTER_A: Final[str] = "Cluster@A"
CLUSTER_B: Final[str] = "Cluster@B"
CLUSTER_C: Final[str] = "Cluster@C"

# ---------------------------------------------------------------------------
# Canonical persona transition maps
# ---------------------------------------------------------------------------

# Used in X.4.9.7 (single-turn persona transitions)
PERSONA_TRANSITIONS_SIMPLE: Final[dict[str, str]] = {
    "default": PERSONA_A,
    PERSONA_A: PERSONA_B,
    PERSONA_B: PERSONA_C,
}

# Used in X.4.9.2 and X.4.9.11 (multi-turn persona evolution)
PERSONA_TRANSITIONS_MULTI_TURN: Final[dict[str, str]] = {
    "default": PERSONA_A,
    PERSONA_A: PERSONA_A,  # stable for early turns
    PERSONA_B: PERSONA_B,
    PERSONA_C: PERSONA_C,
}

# Used in X.4.9.12 (error-storm scenarios)
PERSONA_TRANSITIONS_ERROR: Final[dict[str, str]] = {
    "default": PERSONA_A,
    PERSONA_A: PERSONA_A,
}

# ---------------------------------------------------------------------------
# Canonical cluster transition maps
# ---------------------------------------------------------------------------

# Used in X.4.9.7 (single-turn cluster transitions)
CLUSTER_TRANSITIONS_SIMPLE: Final[dict[str, str]] = {
    "default": CLUSTER_A,
    CLUSTER_A: CLUSTER_B,
    CLUSTER_B: CLUSTER_C,
}

# Used in X.4.9.2 and X.4.9.11 (multi-turn cluster evolution)
CLUSTER_TRANSITIONS_MULTI_TURN: Final[dict[str, str]] = {
    "default": CLUSTER_A,
    CLUSTER_A: CLUSTER_A,
    CLUSTER_B: CLUSTER_B,
    CLUSTER_C: CLUSTER_C,
}

# Used in X.4.9.12 (error-storm scenarios)
CLUSTER_TRANSITIONS_ERROR: Final[dict[str, str]] = {
    "default": CLUSTER_A,
    CLUSTER_A: CLUSTER_A,
}

# ---------------------------------------------------------------------------
# Canonical transition metadata helpers
# ---------------------------------------------------------------------------


def persona_transition_metadata(from_id: str, to_id: str) -> dict[str, Any]:
    """Return canonical metadata for a persona transition (matches X.4.10.4)."""
    return {
        "transition_from": from_id,
        "transition_to": to_id,
    }


def cluster_transition_metadata(from_id: str, to_id: str) -> dict[str, Any]:
    """Return canonical metadata for a cluster transition (matches X.4.10.4)."""
    return {
        "transition_from": from_id,
        "transition_to": to_id,
    }


# ---------------------------------------------------------------------------
# Registries for programmatic access
# ---------------------------------------------------------------------------

ALL_PERSONA_TRANSITIONS: Final[dict[str, dict[str, str]]] = {
    "simple": PERSONA_TRANSITIONS_SIMPLE,
    "multi_turn": PERSONA_TRANSITIONS_MULTI_TURN,
    "error": PERSONA_TRANSITIONS_ERROR,
}

ALL_CLUSTER_TRANSITIONS: Final[dict[str, dict[str, str]]] = {
    "simple": CLUSTER_TRANSITIONS_SIMPLE,
    "multi_turn": CLUSTER_TRANSITIONS_MULTI_TURN,
    "error": CLUSTER_TRANSITIONS_ERROR,
}
