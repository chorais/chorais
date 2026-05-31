"""X.4.10.5 canonical error fixtures for full-pipeline tests.

This module is the single source of truth for deterministic error objects,
metadata, and serialized error shapes used across X.4.9/X.4.10 tests.
"""

from __future__ import annotations

from typing import Any, Final


ERROR_LIBRARY_VERSION: Final[str] = "x4.10.5"


class CanonicalError(Exception):
    """Base deterministic test error with stable equality semantics."""

    def __init__(self, message: str) -> None:
        super().__init__(message)
        self.message = message

    def __eq__(self, other: object) -> bool:
        return isinstance(other, self.__class__) and self.message == other.message

    def __hash__(self) -> int:
        return hash((self.__class__.__name__, self.message))


class SafetyError(CanonicalError):
    pass


class GovernorError(CanonicalError):
    pass


class ProviderError(CanonicalError):
    pass


class MemoryError(CanonicalError):
    pass


class PersonaError(CanonicalError):
    pass


class ClusterError(CanonicalError):
    pass


class CustomStageError(CanonicalError):
    pass


SAFETY_ERROR: Final[SafetyError] = SafetyError("forbidden_content")
SAFETY_ERROR_METADATA: Final[dict[str, str]] = {"reason": "forbidden_content"}

GOVERNOR_ERROR: Final[GovernorError] = GovernorError("token_limit_exceeded")
GOVERNOR_ERROR_METADATA: Final[dict[str, str]] = {"reason": "token_limit_exceeded"}

PROVIDER_ERROR: Final[ProviderError] = ProviderError("mock_provider_failure")
PROVIDER_ERROR_METADATA: Final[dict[str, str]] = {"reason": "mock_provider_failure"}

MEMORY_ERROR: Final[MemoryError] = MemoryError("mock_memory_failure")
MEMORY_ERROR_METADATA: Final[dict[str, str]] = {"reason": "mock_memory_failure"}

PERSONA_ERROR: Final[PersonaError] = PersonaError("mock_persona_failure")
PERSONA_ERROR_METADATA: Final[dict[str, str]] = {"reason": "mock_persona_failure"}

CLUSTER_ERROR: Final[ClusterError] = ClusterError("mock_cluster_failure")
CLUSTER_ERROR_METADATA: Final[dict[str, str]] = {"reason": "mock_cluster_failure"}

CUSTOM_STAGE_ERROR: Final[CustomStageError] = CustomStageError("mock_custom_stage_failure")
CUSTOM_STAGE_ERROR_METADATA: Final[dict[str, str]] = {"reason": "mock_custom_stage_failure"}


def _shape(error: CanonicalError, metadata: dict[str, str]) -> dict[str, Any]:
    return {
        "type": error.__class__.__name__,
        "message": error.message,
        "metadata": dict(metadata),
    }


SAFETY_ERROR_SHAPE: Final[dict[str, Any]] = _shape(SAFETY_ERROR, SAFETY_ERROR_METADATA)
GOVERNOR_ERROR_SHAPE: Final[dict[str, Any]] = _shape(GOVERNOR_ERROR, GOVERNOR_ERROR_METADATA)
PROVIDER_ERROR_SHAPE: Final[dict[str, Any]] = _shape(PROVIDER_ERROR, PROVIDER_ERROR_METADATA)
MEMORY_ERROR_SHAPE: Final[dict[str, Any]] = _shape(MEMORY_ERROR, MEMORY_ERROR_METADATA)
PERSONA_ERROR_SHAPE: Final[dict[str, Any]] = _shape(PERSONA_ERROR, PERSONA_ERROR_METADATA)
CLUSTER_ERROR_SHAPE: Final[dict[str, Any]] = _shape(CLUSTER_ERROR, CLUSTER_ERROR_METADATA)
CUSTOM_STAGE_ERROR_SHAPE: Final[dict[str, Any]] = _shape(CUSTOM_STAGE_ERROR, CUSTOM_STAGE_ERROR_METADATA)


ALL_ERRORS: Final[dict[str, tuple[CanonicalError, dict[str, str]]]] = {
    "safety": (SAFETY_ERROR, SAFETY_ERROR_METADATA),
    "governor": (GOVERNOR_ERROR, GOVERNOR_ERROR_METADATA),
    "provider": (PROVIDER_ERROR, PROVIDER_ERROR_METADATA),
    "memory": (MEMORY_ERROR, MEMORY_ERROR_METADATA),
    "persona": (PERSONA_ERROR, PERSONA_ERROR_METADATA),
    "cluster": (CLUSTER_ERROR, CLUSTER_ERROR_METADATA),
    "custom": (CUSTOM_STAGE_ERROR, CUSTOM_STAGE_ERROR_METADATA),
}


ALL_ERROR_SHAPES: Final[dict[str, dict[str, Any]]] = {
    "safety": SAFETY_ERROR_SHAPE,
    "governor": GOVERNOR_ERROR_SHAPE,
    "provider": PROVIDER_ERROR_SHAPE,
    "memory": MEMORY_ERROR_SHAPE,
    "persona": PERSONA_ERROR_SHAPE,
    "cluster": CLUSTER_ERROR_SHAPE,
    "custom": CUSTOM_STAGE_ERROR_SHAPE,
}


def clone_error(name: str) -> CanonicalError:
    """Return a fresh deterministic error instance for runtime raising paths."""
    error, _ = ALL_ERRORS[name]
    return type(error)(error.message)


__all__ = [
    "ALL_ERRORS",
    "ALL_ERROR_SHAPES",
    "CanonicalError",
    "CLUSTER_ERROR",
    "CLUSTER_ERROR_METADATA",
    "CLUSTER_ERROR_SHAPE",
    "ClusterError",
    "CUSTOM_STAGE_ERROR",
    "CUSTOM_STAGE_ERROR_METADATA",
    "CUSTOM_STAGE_ERROR_SHAPE",
    "CustomStageError",
    "ERROR_LIBRARY_VERSION",
    "GOVERNOR_ERROR",
    "GOVERNOR_ERROR_METADATA",
    "GOVERNOR_ERROR_SHAPE",
    "GovernorError",
    "MEMORY_ERROR",
    "MEMORY_ERROR_METADATA",
    "MEMORY_ERROR_SHAPE",
    "MemoryError",
    "PERSONA_ERROR",
    "PERSONA_ERROR_METADATA",
    "PERSONA_ERROR_SHAPE",
    "PersonaError",
    "PROVIDER_ERROR",
    "PROVIDER_ERROR_METADATA",
    "PROVIDER_ERROR_SHAPE",
    "ProviderError",
    "SAFETY_ERROR",
    "SAFETY_ERROR_METADATA",
    "SAFETY_ERROR_SHAPE",
    "SafetyError",
    "clone_error",
]