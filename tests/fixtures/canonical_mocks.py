"""X.4.10.3 canonical mock output fixtures for full-pipeline tests.

This module is the single source of truth for deterministic subsystem mock
outputs, metadata schemas, and failure structures used by X.4.9 tests.
"""

from __future__ import annotations

from copy import deepcopy
from typing import Any, Final

from tests.fixtures.canonical_metadata import (
    CLUSTER_FAILURE_METADATA_SCHEMA,
    CLUSTER_METADATA_SCHEMA,
    CUSTOM_STAGE_FAILURE_METADATA_SCHEMA,
    CUSTOM_STAGE_METADATA_SCHEMA,
    FINALIZE_METADATA_SCHEMA,
    GOVERNOR_FAILURE_METADATA_SCHEMA,
    GOVERNOR_METADATA_SCHEMA,
    INGRESS_METADATA_SCHEMA,
    MEMORY_FAILURE_METADATA_SCHEMA,
    MEMORY_METADATA_SCHEMA,
    PERSONA_FAILURE_METADATA_SCHEMA,
    PERSONA_METADATA_SCHEMA,
    PROVIDER_FAILURE_METADATA_SCHEMA,
    PROVIDER_METADATA_SCHEMA,
    SAFETY_FAILURE_METADATA_SCHEMA,
    SAFETY_METADATA_SCHEMA,
)
from tests.fixtures.canonical_errors import (
    ALL_ERRORS,
    CLUSTER_ERROR_SHAPE,
    CUSTOM_STAGE_ERROR_SHAPE,
    GOVERNOR_ERROR_SHAPE,
    MEMORY_ERROR_SHAPE,
    PERSONA_ERROR_SHAPE,
    PROVIDER_ERROR_SHAPE,
    SAFETY_ERROR_SHAPE,
)


MOCK_LIBRARY_VERSION: Final[str] = "x4.10.3"


#: Canonical ingress success output used for normalized routing assertions.
INGRESS_SUCCESS: Final[dict[str, Any]] = {
    "normalized_input": "<canonical-normalized-input>",
    "metadata": {
        "ingress_version": "1.0",
        "received": True,
    },
}

#: Canonical safety success output used for allowed-path assertions.
SAFETY_SUCCESS: Final[dict[str, Any]] = {
    "allowed": True,
    "metadata": {
        "safety_checks": ["check1", "check2"],
        "risk_score": 0,
    },
}

#: Canonical governor success output used for quota/token assertions.
GOVERNOR_SUCCESS: Final[dict[str, Any]] = {
    "allowed": True,
    "metadata": {
        "token_usage": 42,
        "quota_remaining": 1000,
    },
}

#: Canonical provider success output template.
PROVIDER_SUCCESS: Final[dict[str, Any]] = {
    "output": "provider_output",
    "metadata": {
        "model": "mock-model",
        "latency_ms": 5,
    },
}

#: Canonical memory success output template.
MEMORY_SUCCESS: Final[dict[str, Any]] = {
    "writes": [{"key": "turn", "value": "<canonical-value>"}],
    "metadata": {
        "memory_write_count": 1,
    },
}

#: Canonical persona success output template.
PERSONA_SUCCESS: Final[dict[str, Any]] = {
    "persona": "Persona@A",
    "metadata": {
        "transition_from": "default",
        "transition_to": "Persona@A",
    },
}

#: Canonical cluster success output template.
CLUSTER_SUCCESS: Final[dict[str, Any]] = {
    "cluster": "Cluster@A",
    "metadata": {
        "transition_from": "default",
        "transition_to": "Cluster@A",
    },
}

#: Canonical finalize success output template.
FINALIZE_SUCCESS: Final[dict[str, Any]] = {
    "allowed": True,
    "output": "final_output",
    "metadata": {
        "finalized": True,
    },
}


#: Canonical deterministic failure reasons used by fixture mocks.
FAILURE_REASONS: Final[dict[str, str]] = {
    "safety": ALL_ERRORS["safety"][0].message,
    "governor": ALL_ERRORS["governor"][0].message,
    "provider": ALL_ERRORS["provider"][0].message,
    "memory": ALL_ERRORS["memory"][0].message,
    "persona": ALL_ERRORS["persona"][0].message,
    "cluster": ALL_ERRORS["cluster"][0].message,
    "custom_stage": ALL_ERRORS["custom"][0].message,
}


def _error_fixture(shape: dict[str, Any]) -> dict[str, Any]:
    return {
        "type": shape["type"],
        "code": shape["message"],
        "message": shape["message"],
        "metadata": dict(shape.get("metadata", {})),
    }


#: Canonical safety failure structure.
SAFETY_FAILURE: Final[dict[str, Any]] = {
    "allowed": False,
    "error": _error_fixture(SAFETY_ERROR_SHAPE),
    "metadata": {"reason": FAILURE_REASONS["safety"]},
}

#: Canonical governor failure structure.
GOVERNOR_FAILURE: Final[dict[str, Any]] = {
    "allowed": False,
    "error": _error_fixture(GOVERNOR_ERROR_SHAPE),
    "metadata": {"reason": FAILURE_REASONS["governor"]},
}

#: Canonical provider failure structure.
PROVIDER_FAILURE: Final[dict[str, Any]] = {
    "error": _error_fixture(PROVIDER_ERROR_SHAPE),
    "metadata": {"reason": FAILURE_REASONS["provider"]},
}

#: Canonical memory failure structure.
MEMORY_FAILURE: Final[dict[str, Any]] = {
    "error": _error_fixture(MEMORY_ERROR_SHAPE),
    "metadata": {"reason": FAILURE_REASONS["memory"]},
}

#: Canonical persona failure structure.
PERSONA_FAILURE: Final[dict[str, Any]] = {
    "error": _error_fixture(PERSONA_ERROR_SHAPE),
    "metadata": {"reason": FAILURE_REASONS["persona"]},
}

#: Canonical cluster failure structure.
CLUSTER_FAILURE: Final[dict[str, Any]] = {
    "error": _error_fixture(CLUSTER_ERROR_SHAPE),
    "metadata": {"reason": FAILURE_REASONS["cluster"]},
}

#: Canonical custom-stage failure structure.
CUSTOM_STAGE_FAILURE: Final[dict[str, Any]] = {
    "error": _error_fixture(CUSTOM_STAGE_ERROR_SHAPE),
    "metadata": {"reason": FAILURE_REASONS["custom_stage"]},
}


#: Canonical custom stage deterministic outputs.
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


ALL_MOCK_OUTPUTS: Final[dict[str, dict[str, Any]]] = {
    "ingress_success": INGRESS_SUCCESS,
    "safety_success": SAFETY_SUCCESS,
    "safety_failure": SAFETY_FAILURE,
    "governor_success": GOVERNOR_SUCCESS,
    "governor_failure": GOVERNOR_FAILURE,
    "provider_success": PROVIDER_SUCCESS,
    "provider_failure": PROVIDER_FAILURE,
    "memory_success": MEMORY_SUCCESS,
    "memory_failure": MEMORY_FAILURE,
    "persona_success": PERSONA_SUCCESS,
    "persona_failure": PERSONA_FAILURE,
    "cluster_success": CLUSTER_SUCCESS,
    "cluster_failure": CLUSTER_FAILURE,
    "finalize_success": FINALIZE_SUCCESS,
    "custom_preprocess_output": CUSTOM_PREPROCESS_OUTPUT,
    "custom_analytics_output": CUSTOM_ANALYTICS_OUTPUT,
    "custom_postprocess_output": CUSTOM_POSTPROCESS_OUTPUT,
    "custom_stage_failure": CUSTOM_STAGE_FAILURE,
}


def clone_mock_output(name: str) -> dict[str, Any]:
    """Return a deep copy of a canonical mock output fixture."""
    return deepcopy(ALL_MOCK_OUTPUTS[name])


__all__ = [
    "ALL_MOCK_OUTPUTS",
    "CLUSTER_FAILURE_METADATA_SCHEMA",
    "CLUSTER_FAILURE",
    "CLUSTER_METADATA_SCHEMA",
    "CLUSTER_SUCCESS",
    "CUSTOM_STAGE_FAILURE_METADATA_SCHEMA",
    "CUSTOM_ANALYTICS_OUTPUT",
    "CUSTOM_STAGE_METADATA_SCHEMA",
    "CUSTOM_POSTPROCESS_OUTPUT",
    "CUSTOM_PREPROCESS_OUTPUT",
    "CUSTOM_STAGE_FAILURE",
    "FAILURE_REASONS",
    "FINALIZE_METADATA_SCHEMA",
    "FINALIZE_SUCCESS",
    "GOVERNOR_FAILURE_METADATA_SCHEMA",
    "GOVERNOR_FAILURE",
    "GOVERNOR_METADATA_SCHEMA",
    "GOVERNOR_SUCCESS",
    "INGRESS_METADATA_SCHEMA",
    "INGRESS_SUCCESS",
    "MEMORY_FAILURE_METADATA_SCHEMA",
    "MEMORY_FAILURE",
    "MEMORY_METADATA_SCHEMA",
    "MEMORY_SUCCESS",
    "MOCK_LIBRARY_VERSION",
    "PERSONA_FAILURE_METADATA_SCHEMA",
    "PERSONA_FAILURE",
    "PERSONA_METADATA_SCHEMA",
    "PERSONA_SUCCESS",
    "PROVIDER_FAILURE_METADATA_SCHEMA",
    "PROVIDER_FAILURE",
    "PROVIDER_METADATA_SCHEMA",
    "PROVIDER_SUCCESS",
    "SAFETY_FAILURE_METADATA_SCHEMA",
    "SAFETY_FAILURE",
    "SAFETY_METADATA_SCHEMA",
    "SAFETY_SUCCESS",
    "clone_mock_output",
]
