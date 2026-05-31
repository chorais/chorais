"""
IngressBackend protocol for runtime ingress routing (X.4.5.1).

Defines the canonical typed contract for all ingress backends. Ingress routing
pipelines and scena policy layers must depend on this interface rather than
backend-specific methods.

Determinism requirements:
- Identical IngressSignal inputs must produce identical IngressRoute lists.
- Route ordering must be deterministic (confidence descending, then
  lexicographic tie-break on target fields).
- Signal must not be mutated by the backend.

Scope boundary:
- Backends ONLY produce candidate routes and assign confidence scores.
- Backends MUST NOT apply scena allow/deny filters.
- Backends MUST NOT select the final route.
- Backends MUST NOT apply escalation policies.
  Those responsibilities belong to the routing pipeline and scena layers.
"""

from __future__ import annotations

from typing import Protocol, runtime_checkable

from chorais.execution.registry_errors import IngressRegistryError
from chorais.ingress.models import (
    IngressBackendCapabilities,
    IngressRoute,
    IngressSignal,
)


class IngressBackendConformanceError(IngressRegistryError):
    """Raised when an object does not conform to the IngressBackend protocol."""


@runtime_checkable
class IngressBackend(Protocol):
    """
    Canonical runtime interface for ingress backends.

    Required methods:
    - route(signal) -> list[IngressRoute]
    - capabilities() -> IngressBackendCapabilities

    Determinism requirements:
    - identical input signals must return identical route lists
    - route ordering must be deterministic (confidence desc, then lexicographic)
    - signal must not be mutated

    Scope constraints:
    - backends must not apply scena policies
    - backends must not select a final route
    - backends must not write to disk, modify global state, or mutate context
    """

    def route(self, signal: IngressSignal) -> list[IngressRoute]:
        """
        Produce candidate routing options for the provided signal.

        Must return one or more IngressRoute objects.
        Must be deterministic for identical inputs.
        Must not mutate the signal.
        Must not apply scena allow/deny filters or escalation policies.
        """
        ...

    def capabilities(self) -> IngressBackendCapabilities:
        """Return declared backend capability metadata."""
        ...


@runtime_checkable
class IngressBackendLifecycle(Protocol):
    """
    Optional lifecycle extension for ingress backends.

    Backends that need model initialization or cleanup may implement these.
    Both methods must be idempotent and safe for repeated calls.
    """

    def load_model(self) -> None:
        """Optional model initialization hook. Must be idempotent."""
        ...

    def shutdown(self) -> None:
        """Optional cleanup hook. Must be idempotent."""
        ...


def assert_ingress_backend_conformance(obj: object) -> None:
    """
    Assert that *obj* conforms to IngressBackend.

    Raises:
        IngressBackendConformanceError: when object lacks required methods.
    """
    if not isinstance(obj, IngressBackend):
        raise IngressBackendConformanceError(
            f"{type(obj).__name__!r} does not conform to IngressBackend protocol. "
            "Expected methods: route(signal) and capabilities()."
        )


def maybe_load_model(backend: object) -> None:
    """Invoke optional load_model() if implemented by backend."""
    if isinstance(backend, IngressBackendLifecycle):
        backend.load_model()


def maybe_shutdown(backend: object) -> None:
    """Invoke optional shutdown() if implemented by backend."""
    if isinstance(backend, IngressBackendLifecycle):
        backend.shutdown()
