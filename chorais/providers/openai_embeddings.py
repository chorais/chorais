from __future__ import annotations

import json
from typing import Any, Callable

from chorais.provider.backend.interface import ProviderBackend
from chorais.providers.models import ProviderBackendCapabilities, ProviderRequest, ProviderResponse
from chorais.runtime.errors import TypedProviderError


Transport = Callable[[dict[str, Any]], dict[str, Any]]


def _missing_transport(_: dict[str, Any]) -> dict[str, Any]:
    raise TypedProviderError(
        "OpenAI embeddings transport is not configured",
        details={"provider_backend": "openai_embeddings", "reason": "missing_transport"},
    )


class OpenAIEmbeddingsProviderBackend(ProviderBackend):
    """Deterministic OpenAI-compatible embeddings backend with injectable transport."""

    def __init__(self, *, transport: Transport | None = None) -> None:
        self._transport = transport or _missing_transport

    def capabilities(self) -> ProviderBackendCapabilities:
        return ProviderBackendCapabilities(
            supports_streaming=False,
            supports_batch=True,
            supported_models=("text-embedding-3-small",),
            metadata={"vendor": "openai", "backend_kind": "embeddings", "mode": "cloud"},
        )

    def invoke(self, request: ProviderRequest) -> ProviderResponse:
        payload = {
            "model": request.model_name or "text-embedding-3-small",
            "input": request.signal.text,
            "metadata": dict(request.metadata),
        }
        try:
            raw = self._transport(payload)
        except TypedProviderError:
            raise
        except Exception as exc:
            raise TypedProviderError(
                f"OpenAI embeddings invocation failed: {exc}",
                details={"provider_backend": "openai_embeddings", "model": payload["model"]},
                underlying=exc,
            ) from exc

        if not isinstance(raw, dict):
            raise TypedProviderError(
                "OpenAI embeddings transport returned non-mapping payload",
                details={"provider_backend": "openai_embeddings", "response_type": type(raw).__name__},
            )
        if "error" in raw:
            raise TypedProviderError(
                f"OpenAI embeddings transport error: {raw['error']}",
                details={"provider_backend": "openai_embeddings", "model": payload["model"]},
            )

        try:
            vector = raw["data"][0]["embedding"]
        except Exception as exc:
            raise TypedProviderError(
                "OpenAI embeddings response schema is invalid",
                details={"provider_backend": "openai_embeddings", "model": payload["model"]},
                underlying=exc,
            ) from exc

        if not isinstance(vector, list) or not all(isinstance(item, (int, float)) for item in vector):
            raise TypedProviderError(
                "OpenAI embeddings vector is invalid",
                details={"provider_backend": "openai_embeddings", "model": payload["model"]},
            )

        return ProviderResponse(
            provider_name=request.provider_name,
            model_name=request.model_name,
            output_text=json.dumps(vector),
            raw_output=raw,
            metadata={
                "vendor": "openai",
                "backend_kind": "embeddings",
                "embedding": list(float(item) for item in vector),
                "embedding_dim": len(vector),
            },
        )


__all__ = ["OpenAIEmbeddingsProviderBackend"]
