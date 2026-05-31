from __future__ import annotations

from typing import Literal, Protocol

from chorais.registry_errors import ProviderRegistryError
from chorais.providers.models import (
    ProviderBackendCapabilities,
    ProviderExecutionError,
    ProviderRequest,
    ProviderResponse,
)


class ProviderError(RuntimeError):
    """Base error for provider abstraction failures."""


class ProviderNotFoundError(ProviderError, ProviderRegistryError, KeyError):
    """Raised when a provider adapter cannot be found in the registry."""

    def __init__(self, provider: str):
        self.provider = provider
        super().__init__(f"Provider adapter '{provider}' is not registered")


class ProviderInvocationError(ProviderError, ProviderExecutionError):
    """Raised when a provider adapter invocation fails."""

    def __init__(self, provider: str, reason: str):
        self.provider = provider
        super().__init__(f"Provider invocation failed for '{provider}': {reason}")


class ProviderNormalizationError(ProviderError):
    """Raised when provider request/response normalization fails."""


ProviderBackendKind = Literal["llm", "embeddings"]


def normalize_backend_kind(value: str | None) -> ProviderBackendKind:
    normalized = str(value or "llm").strip().lower()
    if normalized not in {"llm", "embeddings"}:
        raise ProviderNormalizationError(f"Unsupported provider backend kind: {value}")
    return normalized  # type: ignore[return-value]


class ProviderAdapter(Protocol):
    """Backward-compatible alias for the canonical ProviderBackend protocol."""

    def invoke(self, request: ProviderRequest) -> ProviderResponse:
        ...

    def capabilities(self) -> ProviderBackendCapabilities:
        ...


__all__ = [
    "ProviderAdapter",
    "ProviderBackendKind",
    "ProviderError",
    "ProviderInvocationError",
    "ProviderNormalizationError",
    "ProviderNotFoundError",
    "ProviderRequest",
    "ProviderResponse",
    "normalize_backend_kind",
]
