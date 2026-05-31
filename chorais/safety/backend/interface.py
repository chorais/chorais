"""
SafetyBackend protocol for runtime safety evaluation (X.4.4.1).

Defines the canonical typed contract for all safety backends. Safety pipelines
and runtime gating layers must depend on this interface rather than
backend-specific methods.
"""

from __future__ import annotations

from typing import Protocol, runtime_checkable

from chorais.execution.registry_errors import SafetyRegistryError
from chorais.safety.models import (
    SafetyBackendCapabilities,
    SafetyResult,
    SafetySignal,
)


class SafetyBackendConformanceError(SafetyRegistryError):
    """Raised when an object does not conform to the SafetyBackend protocol."""


@runtime_checkable
class SafetyBackend(Protocol):
    """
    Canonical runtime interface for safety backends.

    Required methods:
    - evaluate(signal) -> SafetyResult
    - capabilities() -> SafetyBackendCapabilities

    Determinism requirements:
    - identical input signals must return identical outputs
    - violation ordering must be deterministic (severity then rule_id)
    - signal must not be mutated
    """

    def evaluate(self, signal: SafetySignal) -> SafetyResult:
        """Evaluate one safety signal and return a typed SafetyResult."""
        ...

    def capabilities(self) -> SafetyBackendCapabilities:
        """Return declared backend capability metadata."""
        ...


@runtime_checkable
class SafetyBackendLifecycle(Protocol):
    """
    Optional lifecycle extension for safety backends.

    Backends that need model init/cleanup may implement these methods.
    Both methods must be idempotent and safe for repeated calls.
    """

    def load_model(self) -> None:
        """Optional model initialization hook."""
        ...

    def shutdown(self) -> None:
        """Optional cleanup hook."""
        ...


def assert_safety_backend_conformance(obj: object) -> None:
    """
    Assert that *obj* conforms to SafetyBackend.

    Raises:
        SafetyBackendConformanceError: when object lacks required methods.
    """
    if not isinstance(obj, SafetyBackend):
        raise SafetyBackendConformanceError(
            f"{type(obj).__name__!r} does not conform to SafetyBackend protocol. "
            "Expected methods: evaluate(signal) and capabilities()."
        )


def maybe_load_model(backend: SafetyBackend) -> None:
    """Invoke optional load_model() if implemented by backend."""
    if isinstance(backend, SafetyBackendLifecycle):
        backend.load_model()


def maybe_shutdown(backend: SafetyBackend) -> None:
    """Invoke optional shutdown() if implemented by backend."""
    if isinstance(backend, SafetyBackendLifecycle):
        backend.shutdown()


__all__ = [
    "SafetyBackend",
    "SafetyBackendConformanceError",
    "SafetyBackendLifecycle",
    "assert_safety_backend_conformance",
    "maybe_load_model",
    "maybe_shutdown",
]
