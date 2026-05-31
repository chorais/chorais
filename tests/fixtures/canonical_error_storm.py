"""X.4.10.11 canonical error-storm fixtures for full-pipeline tests.

This module is the single source of truth for multi-failure injection patterns,
halting precedence rules, expected error bundles, and scena overlays used across
X.4.9.12 (error storm) and X.4.9.14 (regression suite). All error-storm tests
must import fixtures from this library.
"""

from __future__ import annotations

from copy import deepcopy
from typing import Any, Callable, Final

from tests.fixtures.canonical_errors import (
    CLUSTER_ERROR,
    CLUSTER_ERROR_METADATA,
    GOVERNOR_ERROR,
    GOVERNOR_ERROR_METADATA,
    MEMORY_ERROR,
    MEMORY_ERROR_METADATA,
    PERSONA_ERROR,
    PERSONA_ERROR_METADATA,
    PROVIDER_ERROR,
    PROVIDER_ERROR_METADATA,
    SAFETY_ERROR,
    SAFETY_ERROR_METADATA,
)


ERROR_STORM_LIBRARY_VERSION: Final[str] = "x4.10.11"

# ---------------------------------------------------------------------------
# Canonical halting precedence rules
# ---------------------------------------------------------------------------
# When multiple subsystems fail simultaneously, the first entry in this list
# that is failing determines the halting stage.

HALTING_PRECEDENCE: Final[list[str]] = [
    "safety",
    "governor",
    "provider",
    "memory",
    "persona",
    "cluster",
]

# ---------------------------------------------------------------------------
# Canonical multi-failure injection maps
# ---------------------------------------------------------------------------
# Each map declares which subsystems fail (True) or succeed (False).

ERROR_STORM_SAFETY_FIRST: Final[dict[str, bool]] = {
    "safety": True,
    "governor": True,
    "provider": True,
    "memory": True,
    "persona": True,
    "cluster": True,
}

ERROR_STORM_GOVERNOR_FIRST: Final[dict[str, bool]] = {
    "safety": False,
    "governor": True,
    "provider": True,
    "memory": True,
    "persona": True,
    "cluster": True,
}

ERROR_STORM_PROVIDER_FIRST: Final[dict[str, bool]] = {
    "safety": False,
    "governor": False,
    "provider": True,
    "memory": True,
    "persona": True,
    "cluster": True,
}

ERROR_STORM_MEMORY_FIRST: Final[dict[str, bool]] = {
    "safety": False,
    "governor": False,
    "provider": False,
    "memory": True,
    "persona": True,
    "cluster": True,
}

ERROR_STORM_PERSONA_FIRST: Final[dict[str, bool]] = {
    "safety": False,
    "governor": False,
    "provider": False,
    "memory": False,
    "persona": True,
    "cluster": True,
}

ERROR_STORM_CLUSTER_FIRST: Final[dict[str, bool]] = {
    "safety": False,
    "governor": False,
    "provider": False,
    "memory": False,
    "persona": False,
    "cluster": True,
}

# ---------------------------------------------------------------------------
# Canonical error bundles — (error_object, metadata) per subsystem
# ---------------------------------------------------------------------------
# Sourced entirely from X.4.10.5 canonical_errors.py.

ERROR_BUNDLES: Final[dict[str, tuple[Any, dict[str, str]]]] = {
    "safety":   (SAFETY_ERROR,   SAFETY_ERROR_METADATA),
    "governor": (GOVERNOR_ERROR, GOVERNOR_ERROR_METADATA),
    "provider": (PROVIDER_ERROR, PROVIDER_ERROR_METADATA),
    "memory":   (MEMORY_ERROR,   MEMORY_ERROR_METADATA),
    "persona":  (PERSONA_ERROR,  PERSONA_ERROR_METADATA),
    "cluster":  (CLUSTER_ERROR,  CLUSTER_ERROR_METADATA),
}

# ---------------------------------------------------------------------------
# Canonical expected halting stages per variant
# ---------------------------------------------------------------------------
# Derived from HALTING_PRECEDENCE: the first failing subsystem in precedence order.

ERROR_STORM_HALTING_EXPECTATIONS: Final[dict[str, str]] = {
    "safety_first":   "safety",
    "governor_first": "governor",
    "provider_first": "provider",
    "memory_first":   "memory",
    "persona_first":  "persona",
    "cluster_first":  "cluster",
}

# ---------------------------------------------------------------------------
# Canonical scena overlays
# ---------------------------------------------------------------------------


def overlay_error_storm(scena: dict[str, Any], failure_map: dict[str, bool]) -> dict[str, Any]:
    """Return a deep copy of *scena* with error-storm injection applied.

    Adds two deterministic keys:
      - ``error_injection``: the failure map (which subsystems fail)
      - ``halting_precedence``: the canonical HALTING_PRECEDENCE list
    """
    scena = deepcopy(scena)
    scena["error_injection"] = failure_map
    scena["halting_precedence"] = HALTING_PRECEDENCE
    return scena


ERROR_STORM_SCENA_OVERLAYS: Final[dict[str, Callable[[dict[str, Any]], dict[str, Any]]]] = {
    "safety_first":   lambda scena: overlay_error_storm(scena, ERROR_STORM_SAFETY_FIRST),
    "governor_first": lambda scena: overlay_error_storm(scena, ERROR_STORM_GOVERNOR_FIRST),
    "provider_first": lambda scena: overlay_error_storm(scena, ERROR_STORM_PROVIDER_FIRST),
    "memory_first":   lambda scena: overlay_error_storm(scena, ERROR_STORM_MEMORY_FIRST),
    "persona_first":  lambda scena: overlay_error_storm(scena, ERROR_STORM_PERSONA_FIRST),
    "cluster_first":  lambda scena: overlay_error_storm(scena, ERROR_STORM_CLUSTER_FIRST),
}

# ---------------------------------------------------------------------------
# Registry for programmatic access
# ---------------------------------------------------------------------------

ERROR_STORM_FIXTURES: Final[dict[str, Any]] = {
    "failure_maps": {
        "safety_first":   ERROR_STORM_SAFETY_FIRST,
        "governor_first": ERROR_STORM_GOVERNOR_FIRST,
        "provider_first": ERROR_STORM_PROVIDER_FIRST,
        "memory_first":   ERROR_STORM_MEMORY_FIRST,
        "persona_first":  ERROR_STORM_PERSONA_FIRST,
        "cluster_first":  ERROR_STORM_CLUSTER_FIRST,
    },
    "halting_expectations": ERROR_STORM_HALTING_EXPECTATIONS,
    "overlays": ERROR_STORM_SCENA_OVERLAYS,
    "error_bundles": ERROR_BUNDLES,
    "precedence": HALTING_PRECEDENCE,
}
