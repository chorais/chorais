"""X.4.10.9 canonical long-pipeline fixtures for full-pipeline tests.

This module is the single source of truth for deterministic long-pipeline
scena definitions used across X.4.9.10 (long pipeline stress) and X.4.9.14
(regression suite). It defines 20-stage and 50-stage orderings, a unified
output map, a unified metadata-schema map, and a registry for programmatic
access. All long-pipeline tests must import fixtures from this library.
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
from tests.fixtures.canonical_metadata import (
    CLUSTER_METADATA_SCHEMA,
    CUSTOM_STAGE_METADATA_SCHEMA,
    FINALIZE_METADATA_SCHEMA,
    GOVERNOR_METADATA_SCHEMA,
    INGRESS_METADATA_SCHEMA,
    MEMORY_METADATA_SCHEMA,
    PERSONA_METADATA_SCHEMA,
    PROVIDER_METADATA_SCHEMA,
    SAFETY_METADATA_SCHEMA,
)
from tests.fixtures.canonical_mocks import (
    CLUSTER_SUCCESS,
    FINALIZE_SUCCESS,
    GOVERNOR_SUCCESS,
    INGRESS_SUCCESS,
    MEMORY_SUCCESS,
    PERSONA_SUCCESS,
    PROVIDER_SUCCESS,
    SAFETY_SUCCESS,
)


LONG_PIPELINE_LIBRARY_VERSION: Final[str] = "x4.10.9"

# ---------------------------------------------------------------------------
# Canonical 20-stage pipeline (medium stress — used in X.4.9.10)
# ---------------------------------------------------------------------------
# Custom stages are interleaved throughout; core stages maintain relative order.

LONG_PIPELINE_20: Final[list[str]] = [
    CUSTOM_PREPROCESS,   # 1
    "ingress",           # 2
    CUSTOM_ANALYTICS,    # 3
    "safety",            # 4
    "governor",          # 5
    CUSTOM_PREPROCESS,   # 6
    "provider",          # 7
    CUSTOM_ANALYTICS,    # 8
    "memory",            # 9
    "persona",           # 10
    CUSTOM_POSTPROCESS,  # 11
    "cluster",           # 12
    CUSTOM_ANALYTICS,    # 13
    CUSTOM_PREPROCESS,   # 14
    CUSTOM_POSTPROCESS,  # 15
    "provider",          # 16
    "memory",            # 17
    "persona",           # 18
    "cluster",           # 19
    "finalize",          # 20
]

# ---------------------------------------------------------------------------
# Canonical 50-stage pipeline (large stress — maximum endurance)
# ---------------------------------------------------------------------------
# Deterministic, fully enumerated; custom stages dominate; finalize is last.

LONG_PIPELINE_50: Final[list[str]] = [
    CUSTOM_PREPROCESS,   # 1
    "ingress",           # 2
    CUSTOM_ANALYTICS,    # 3
    "safety",            # 4
    CUSTOM_PREPROCESS,   # 5
    "governor",          # 6
    CUSTOM_ANALYTICS,    # 7
    "provider",          # 8
    CUSTOM_POSTPROCESS,  # 9
    "memory",            # 10
    CUSTOM_ANALYTICS,    # 11
    "persona",           # 12
    CUSTOM_PREPROCESS,   # 13
    "cluster",           # 14
    CUSTOM_POSTPROCESS,  # 15
    "provider",          # 16
    CUSTOM_ANALYTICS,    # 17
    "memory",            # 18
    CUSTOM_PREPROCESS,   # 19
    "persona",           # 20
    CUSTOM_POSTPROCESS,  # 21
    "cluster",           # 22
    CUSTOM_ANALYTICS,    # 23
    "provider",          # 24
    CUSTOM_PREPROCESS,   # 25
    "memory",            # 26
    CUSTOM_ANALYTICS,    # 27
    "persona",           # 28
    CUSTOM_POSTPROCESS,  # 29
    "cluster",           # 30
    CUSTOM_ANALYTICS,    # 31
    "provider",          # 32
    CUSTOM_PREPROCESS,   # 33
    "memory",            # 34
    CUSTOM_ANALYTICS,    # 35
    "persona",           # 36
    CUSTOM_POSTPROCESS,  # 37
    "cluster",           # 38
    CUSTOM_ANALYTICS,    # 39
    "provider",          # 40
    CUSTOM_PREPROCESS,   # 41
    "memory",            # 42
    CUSTOM_ANALYTICS,    # 43
    "persona",           # 44
    CUSTOM_POSTPROCESS,  # 45
    "cluster",           # 46
    CUSTOM_ANALYTICS,    # 47
    "provider",          # 48
    CUSTOM_ANALYTICS,    # 49
    "finalize",          # 50
]

# ---------------------------------------------------------------------------
# Canonical output map — one expected output per stage type
# ---------------------------------------------------------------------------
# Core stage outputs sourced from X.4.10.3; custom outputs from X.4.10.8.

LONG_PIPELINE_OUTPUTS: Final[dict[str, dict[str, Any]]] = {
    CUSTOM_PREPROCESS: CUSTOM_PREPROCESS_OUTPUT,
    CUSTOM_ANALYTICS: CUSTOM_ANALYTICS_OUTPUT,
    CUSTOM_POSTPROCESS: CUSTOM_POSTPROCESS_OUTPUT,
    "ingress": INGRESS_SUCCESS,
    "safety": SAFETY_SUCCESS,
    "governor": GOVERNOR_SUCCESS,
    "provider": PROVIDER_SUCCESS,
    "memory": MEMORY_SUCCESS,
    "persona": PERSONA_SUCCESS,
    "cluster": CLUSTER_SUCCESS,
    "finalize": FINALIZE_SUCCESS,
}

# ---------------------------------------------------------------------------
# Canonical metadata-schema map — one schema per stage type (from X.4.10.4)
# ---------------------------------------------------------------------------

LONG_PIPELINE_METADATA: Final[dict[str, dict[str, type]]] = {
    CUSTOM_PREPROCESS: CUSTOM_STAGE_METADATA_SCHEMA,
    CUSTOM_ANALYTICS: CUSTOM_STAGE_METADATA_SCHEMA,
    CUSTOM_POSTPROCESS: CUSTOM_STAGE_METADATA_SCHEMA,
    "ingress": INGRESS_METADATA_SCHEMA,
    "safety": SAFETY_METADATA_SCHEMA,
    "governor": GOVERNOR_METADATA_SCHEMA,
    "provider": PROVIDER_METADATA_SCHEMA,
    "memory": MEMORY_METADATA_SCHEMA,
    "persona": PERSONA_METADATA_SCHEMA,
    "cluster": CLUSTER_METADATA_SCHEMA,
    "finalize": FINALIZE_METADATA_SCHEMA,
}

# ---------------------------------------------------------------------------
# Registry for programmatic access
# ---------------------------------------------------------------------------

LONG_PIPELINE_FIXTURES: Final[dict[str, dict[str, Any]]] = {
    "20_stage": {
        "order": LONG_PIPELINE_20,
        "outputs": LONG_PIPELINE_OUTPUTS,
        "metadata": LONG_PIPELINE_METADATA,
    },
    "50_stage": {
        "order": LONG_PIPELINE_50,
        "outputs": LONG_PIPELINE_OUTPUTS,
        "metadata": LONG_PIPELINE_METADATA,
    },
}
