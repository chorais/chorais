"""X.4.10.8 canonical custom stage fixtures for full-pipeline tests.

This module is the single source of truth for deterministic custom stage
identifiers, handlers, outputs, metadata, and ordering patterns used across
all X.4.9 custom-stage tests (X.4.9.8, X.4.9.10, X.4.9.14). All custom-stage
tests must import fixtures from this library.

Handler rules:
- no randomness
- no timestamps
- no UUIDs
- no mutation of input
- no mutation of context
"""

from __future__ import annotations

from typing import Any, Final


CUSTOM_STAGE_LIBRARY_VERSION: Final[str] = "x4.10.8"

# ---------------------------------------------------------------------------
# Canonical custom stage identifiers
# ---------------------------------------------------------------------------

CUSTOM_PREPROCESS: Final[str] = "custom:preprocess"
CUSTOM_ANALYTICS: Final[str] = "custom:analytics"
CUSTOM_POSTPROCESS: Final[str] = "custom:postprocess"

# ---------------------------------------------------------------------------
# Canonical custom stage handlers
# ---------------------------------------------------------------------------


def custom_preprocess_handler(input: Any) -> dict[str, Any]:  # noqa: A002
    return {
        "output": "preprocessed_input",
        "metadata": {"custom_stage": "preprocess"},
    }


def custom_analytics_handler(input: Any) -> dict[str, Any]:  # noqa: A002
    return {
        "output": "analytics_result",
        "metadata": {"custom_stage": "analytics"},
    }


def custom_postprocess_handler(input: Any) -> dict[str, Any]:  # noqa: A002
    return {
        "output": "postprocessed_output",
        "metadata": {"custom_stage": "postprocess"},
    }


# ---------------------------------------------------------------------------
# Canonical custom stage outputs (deterministic fixture constants)
# ---------------------------------------------------------------------------

CUSTOM_PREPROCESS_OUTPUT: Final[dict[str, Any]] = {
    "output": "preprocessed_input",
    "metadata": {"custom_stage": "preprocess"},
}

CUSTOM_ANALYTICS_OUTPUT: Final[dict[str, Any]] = {
    "output": "analytics_result",
    "metadata": {"custom_stage": "analytics"},
}

CUSTOM_POSTPROCESS_OUTPUT: Final[dict[str, Any]] = {
    "output": "postprocessed_output",
    "metadata": {"custom_stage": "postprocess"},
}

# ---------------------------------------------------------------------------
# Canonical custom stage ordering patterns
# ---------------------------------------------------------------------------

# Simple custom stage pipeline — used in X.4.9.8
CUSTOM_STAGE_ORDER_SIMPLE: Final[list[str]] = [
    CUSTOM_PREPROCESS,
    "ingress",
    "safety",
    "governor",
    "provider",
    CUSTOM_ANALYTICS,
    "memory",
    "persona",
    "cluster",
    CUSTOM_POSTPROCESS,
    "finalize",
]

# Long custom stage pipeline — used in X.4.9.10
# Deterministic 16-stage interleaved sequence; custom stages repeat to stress
# ordering logic while preserving deterministic handler dispatch throughout.
CUSTOM_STAGE_ORDER_LONG: Final[list[str]] = [
    CUSTOM_PREPROCESS,
    "ingress",
    CUSTOM_ANALYTICS,
    "safety",
    "governor",
    CUSTOM_PREPROCESS,
    "provider",
    CUSTOM_ANALYTICS,
    "memory",
    CUSTOM_POSTPROCESS,
    "persona",
    CUSTOM_PREPROCESS,
    "cluster",
    CUSTOM_ANALYTICS,
    CUSTOM_POSTPROCESS,
    "finalize",
]

# ---------------------------------------------------------------------------
# Registries for programmatic access
# ---------------------------------------------------------------------------

CUSTOM_STAGE_HANDLERS: Final[dict[str, Any]] = {
    CUSTOM_PREPROCESS: custom_preprocess_handler,
    CUSTOM_ANALYTICS: custom_analytics_handler,
    CUSTOM_POSTPROCESS: custom_postprocess_handler,
}

CUSTOM_STAGE_OUTPUTS: Final[dict[str, dict[str, Any]]] = {
    CUSTOM_PREPROCESS: CUSTOM_PREPROCESS_OUTPUT,
    CUSTOM_ANALYTICS: CUSTOM_ANALYTICS_OUTPUT,
    CUSTOM_POSTPROCESS: CUSTOM_POSTPROCESS_OUTPUT,
}

CUSTOM_STAGE_ORDERS: Final[dict[str, list[str]]] = {
    "simple": CUSTOM_STAGE_ORDER_SIMPLE,
    "long": CUSTOM_STAGE_ORDER_LONG,
}
