from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Mapping, Protocol

from chorais.providers.models import ProviderRequest, ProviderResponse


@dataclass(frozen=True)
class AdapterInvocationContext:
    """Optional context passed to provider execution adapters."""

    request_id: str | None = None
    metadata: Mapping[str, Any] = field(default_factory=dict)


class ProviderExecutionAdapter(Protocol):
    """X.10 adapter interface for additive provider bundles."""

    def invoke(
        self,
        request: ProviderRequest,
        context: AdapterInvocationContext | None = None,
    ) -> ProviderResponse:
        ...

    def adapter_metadata(self) -> Mapping[str, Any]:
        ...

    def capability_mapping(self) -> Mapping[str, Any]:
        ...
