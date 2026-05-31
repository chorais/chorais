"""
GovernorBackend protocol for runtime token/concurrency/rate governance (X.4.7.1).

Defines the canonical typed contract for all governor backends. Governor
runtime and scena policy layers must depend on this interface rather than
backend-specific methods.
"""

from __future__ import annotations

from typing import Protocol, runtime_checkable

from chorais.execution.registry_errors import GovernorRegistryError
from chorais.governor.models import (
    ConcurrencyLimit,
    GovernorBackendCapabilities,
    GovernorDecision,
    RateLimit,
    TokenBudget,
    TokenUsage,
)


class GovernorBackendConformanceError(GovernorRegistryError):
    """Raised when an object does not conform to the GovernorBackend protocol."""


@runtime_checkable
class GovernorBackend(Protocol):
    """
    Canonical runtime interface for governor backends.

    Required methods:
    - evaluate_token_budget(usage, budget) -> GovernorDecision
    - evaluate_concurrency(current_concurrency, limit) -> GovernorDecision
    - evaluate_rate_limit(current_count, limit) -> GovernorDecision
    - capabilities() -> GovernorBackendCapabilities

    Determinism requirements:
    - identical input values must return identical GovernorDecision outputs
    - backend must not mutate input model values
    - backend must not mutate GovernorDecision values

    Side-effect constraints:
    - no disk writes
    - no global mutable state updates
    - no mutation of execution context
    """

    def evaluate_token_budget(
        self, usage: TokenUsage, budget: TokenBudget
    ) -> GovernorDecision:
        """Evaluate whether usage fits within token budget constraints."""
        ...

    def evaluate_concurrency(
        self, current_concurrency: int, limit: ConcurrencyLimit
    ) -> GovernorDecision:
        """Evaluate whether a request can proceed under concurrency limit."""
        ...

    def evaluate_rate_limit(
        self, current_count: int, limit: RateLimit
    ) -> GovernorDecision:
        """Evaluate whether a request can proceed under rate-limit constraints."""
        ...

    def capabilities(self) -> GovernorBackendCapabilities:
        """Return backend-declared capability metadata."""
        ...


@runtime_checkable
class GovernorBackendLifecycle(Protocol):
    """Optional lifecycle extension for governor backends."""

    def load_model(self) -> None:
        """Optional initialization hook; must be idempotent."""
        ...

    def shutdown(self) -> None:
        """Optional cleanup hook; must be idempotent."""
        ...


def assert_governor_backend_conformance(obj: object) -> None:
    """
    Assert that *obj* conforms to GovernorBackend.

    Raises:
        GovernorBackendConformanceError: when object lacks required methods.
    """
    if not isinstance(obj, GovernorBackend):
        raise GovernorBackendConformanceError(
            f"{type(obj).__name__!r} does not conform to GovernorBackend protocol. "
            "Expected methods: evaluate_token_budget(usage, budget), "
            "evaluate_concurrency(current_concurrency, limit), "
            "evaluate_rate_limit(current_count, limit), and capabilities()."
        )


def maybe_load_model(backend: object) -> None:
    """Invoke optional load_model() if implemented by backend."""
    if isinstance(backend, GovernorBackendLifecycle):
        backend.load_model()


def maybe_shutdown(backend: object) -> None:
    """Invoke optional shutdown() if implemented by backend."""
    if isinstance(backend, GovernorBackendLifecycle):
        backend.shutdown()


__all__ = [
    "GovernorBackend",
    "GovernorBackendConformanceError",
    "GovernorBackendLifecycle",
    "assert_governor_backend_conformance",
    "maybe_load_model",
    "maybe_shutdown",
]
