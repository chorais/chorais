from __future__ import annotations

from typing import Any, Callable

from chorais.provider.backend.interface import ProviderBackend
from chorais.providers.models import ProviderBackendCapabilities, ProviderRequest, ProviderResponse
from chorais.runtime.errors import TypedProviderError


Transport = Callable[[dict[str, Any]], dict[str, Any]]


def _missing_transport(_: dict[str, Any]) -> dict[str, Any]:
    raise TypedProviderError(
        "OpenAI LLM transport is not configured",
        details={"provider_backend": "openai_llm", "reason": "missing_transport"},
    )


class OpenAILLMProviderBackend(ProviderBackend):
    """Deterministic OpenAI-compatible chat backend with injectable transport."""

    def __init__(self, *, transport: Transport | None = None) -> None:
        self._transport = transport or _missing_transport

    def capabilities(self) -> ProviderBackendCapabilities:
        return ProviderBackendCapabilities(
            supports_streaming=True,
            supports_batch=False,
            supported_models=("gpt-4o-mini", "gpt-4.1-mini"),
            metadata={"vendor": "openai", "backend_kind": "llm", "mode": "cloud"},
        )

    def invoke(self, request: ProviderRequest) -> ProviderResponse:
        payload = {
            "model": request.model_name or "gpt-4o-mini",
            "messages": [{"role": "user", "content": request.signal.text}],
            "temperature": float(request.parameters.get("temperature", 0.0)),
            "max_tokens": int(request.parameters.get("max_tokens", 512)),
            "metadata": dict(request.metadata),
        }
        try:
            raw = self._transport(payload)
        except TypedProviderError:
            raise
        except Exception as exc:
            raise TypedProviderError(
                f"OpenAI LLM invocation failed: {exc}",
                details={"provider_backend": "openai_llm", "model": payload["model"]},
                underlying=exc,
            ) from exc

        if not isinstance(raw, dict):
            raise TypedProviderError(
                "OpenAI LLM transport returned non-mapping payload",
                details={"provider_backend": "openai_llm", "response_type": type(raw).__name__},
            )
        if "error" in raw:
            raise TypedProviderError(
                f"OpenAI LLM transport error: {raw['error']}",
                details={"provider_backend": "openai_llm", "model": payload["model"]},
            )

        try:
            output = str(raw["choices"][0]["message"]["content"])
        except Exception as exc:
            raise TypedProviderError(
                "OpenAI LLM response schema is invalid",
                details={"provider_backend": "openai_llm", "model": payload["model"]},
                underlying=exc,
            ) from exc

        return ProviderResponse(
            provider_name=request.provider_name,
            model_name=request.model_name,
            output_text=output,
            raw_output=raw,
            metadata={"vendor": "openai", "backend_kind": "llm"},
        )


__all__ = ["OpenAILLMProviderBackend"]
