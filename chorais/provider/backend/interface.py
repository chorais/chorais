"""
ProviderBackend protocol for runtime provider execution (X.4.6.1).

Defines the canonical typed contract for provider backends.
Provider pipelines, retry/fallback logic, and scena policies must depend on
this interface rather than backend-specific invocation shapes.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Mapping, Protocol, runtime_checkable

from chorais.registry_errors import ProviderRegistryError

if TYPE_CHECKING:
    from chorais.providers.models import (
        ProviderBackendCapabilities,
        ProviderRequest,
        ProviderResponse,
    )


class ProviderBackendConformanceError(ProviderRegistryError):
    """Raised when an object does not conform to the ProviderBackend protocol."""


@runtime_checkable
class ProviderBackend(Protocol):
    """
    Canonical runtime interface for provider backends.

    Required methods:
    - invoke(request) -> ProviderResponse
    - capabilities() -> ProviderBackendCapabilities

    Backends must be deterministic for identical requests and must not mutate
    ProviderRequest/ProviderSignal/ProviderResponse values.
    """

    def invoke(self, request: ProviderRequest) -> ProviderResponse:
        """Execute a single provider call with no retry/fallback behavior."""
        ...

    def capabilities(self) -> ProviderBackendCapabilities:
        """Return backend-declared capabilities for registry/scena validation."""
        ...


@runtime_checkable
class ProviderBackendLifecycle(Protocol):
    """Optional lifecycle extension for stateful provider backends."""

    def load_model(self) -> None:
        """Optional initialization hook; must be idempotent."""
        ...

    def shutdown(self) -> None:
        """Optional cleanup hook; must be idempotent."""
        ...


def assert_provider_backend_conformance(obj: object) -> None:
    """Assert that *obj* conforms to ProviderBackend."""
    if not isinstance(obj, ProviderBackend):
        raise ProviderBackendConformanceError(
            f"{type(obj).__name__!r} does not conform to ProviderBackend protocol. "
            "Expected methods: invoke(request) and capabilities()."
        )


def invoke_provider_backend(
    backend: object,
    request: ProviderRequest,
    *,
    context: Any | None = None,
    strict_response: bool = True,
) -> ProviderResponse | Any:
    """
    Invoke a provider backend via the canonical contract.

    Compatibility behavior:
    - Primary call path uses invoke(request).
    - Legacy adapters that still require invoke(request, context) are supported
      temporarily when context is provided.
    """
    assert_provider_backend_conformance(backend)

    from chorais.providers.models import (
        ProviderExecutionError,
        ProviderResponse,
        ProviderResponseError,
    )

    provider_name = request.provider_name
    model_name = request.model_name
    metadata: Mapping[str, Any] = request.metadata
    scena_name = metadata.get("scena_name")

    try:
        response = backend.invoke(request)
    except TypeError:
        if context is None:
            raise
        response = backend.invoke(request, context)  # type: ignore[misc,call-arg]
    except ProviderExecutionError:
        raise
    except Exception as exc:
        raise ProviderExecutionError(
            f"Provider backend invoke failed: {exc}",
            provider_name=provider_name,
            scena_name=scena_name if isinstance(scena_name, str) else None,
            context_metadata={"model_name": model_name, "phase": "invoke"},
        ) from exc

    if strict_response and not isinstance(response, ProviderResponse):
        raise ProviderResponseError(
            "Provider backend returned non-ProviderResponse payload",
            provider_name=provider_name,
            scena_name=scena_name if isinstance(scena_name, str) else None,
            context_metadata={"model_name": model_name, "response_type": type(response).__name__},
        )

    return response


def maybe_load_model(backend: object) -> None:
    """Invoke optional load_model() if implemented by backend."""
    if isinstance(backend, ProviderBackendLifecycle):
        backend.load_model()


def maybe_shutdown(backend: object) -> None:
    """Invoke optional shutdown() if implemented by backend."""
    if isinstance(backend, ProviderBackendLifecycle):
        backend.shutdown()
