from __future__ import annotations

import json
from typing import Any, Callable

from chorais.provider.backend.interface import ProviderBackend
from chorais.providers.models import ProviderBackendCapabilities, ProviderRequest, ProviderResponse
from chorais.runtime.errors import TypedProviderError


Transport = Callable[[dict[str, Any]], dict[str, Any]]


def _missing_transport(_: dict[str, Any]) -> dict[str, Any]:
    raise TypedProviderError(
        "Ollama embeddings transport is not configured",
        details={"provider_backend": "ollama_embeddings", "reason": "missing_transport"},
    )


class OllamaEmbeddingsProviderBackend(ProviderBackend):
    """Deterministic Ollama embeddings backend with injectable transport."""

    def __init__(self, *, transport: Transport | None = None) -> None:
        self._transport = transport or _missing_transport

    def capabilities(self) -> ProviderBackendCapabilities:
        return ProviderBackendCapabilities(
            supports_streaming=False,
            supports_batch=True,
            supported_models=("nomic-embed-text",),
            metadata={"vendor": "ollama", "backend_kind": "embeddings", "mode": "local"},
        )

    def invoke(self, request: ProviderRequest) -> ProviderResponse:
        payload = {
            "model": request.model_name or "nomic-embed-text",
            "prompt": request.signal.text,
        }
        try:
            raw = self._transport(payload)
        except TypedProviderError:
            raise
        except Exception as exc:
            raise TypedProviderError(
                f"Ollama embeddings invocation failed: {exc}",
                details={"provider_backend": "ollama_embeddings", "model": payload["model"]},
                underlying=exc,
            ) from exc

        if not isinstance(raw, dict):
            raise TypedProviderError(
                "Ollama embeddings transport returned non-mapping payload",
                details={"provider_backend": "ollama_embeddings", "response_type": type(raw).__name__},
            )
        if "error" in raw:
            raise TypedProviderError(
                f"Ollama embeddings transport error: {raw['error']}",
                details={"provider_backend": "ollama_embeddings", "model": payload["model"]},
            )

        vector = raw.get("embedding")
        if not isinstance(vector, list) or not all(isinstance(item, (int, float)) for item in vector):
            raise TypedProviderError(
                "Ollama embeddings response schema is invalid",
                details={"provider_backend": "ollama_embeddings", "model": payload["model"]},
            )

        return ProviderResponse(
            provider_name=request.provider_name,
            model_name=request.model_name,
            output_text=json.dumps(vector),
            raw_output=raw,
            metadata={
                "vendor": "ollama",
                "backend_kind": "embeddings",
                "embedding": list(float(item) for item in vector),
                "embedding_dim": len(vector),
            },
        )


__all__ = ["OllamaEmbeddingsProviderBackend"]
