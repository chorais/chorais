from __future__ import annotations

from typing import Any, Callable

from chorais.provider.backend.interface import ProviderBackend
from chorais.providers.models import ProviderBackendCapabilities, ProviderRequest, ProviderResponse
from chorais.runtime.errors import TypedProviderError


Transport = Callable[[dict[str, Any]], dict[str, Any]]

# M.5.4.F (F-1): mirrors the host's DEFAULT_COMPLETION_BUDGET (1024,
# chorais.runtime.persona_executor) as a carriage-level fallback only — the
# PersonaExecutor always supplies a resolved budget on the delegated and
# in-process paths, so this value is exercised solely by direct adapter use.
DEFAULT_COMPLETION_BUDGET = 1024


def _missing_transport(_: dict[str, Any]) -> dict[str, Any]:
    raise TypedProviderError(
        "Ollama LLM transport is not configured",
        details={"provider_backend": "ollama_llm", "reason": "missing_transport"},
    )


class OllamaLLMProviderBackend(ProviderBackend):
    """Deterministic Ollama-compatible generate backend with injectable transport."""

    def __init__(self, *, transport: Transport | None = None) -> None:
        self._transport = transport or _missing_transport

    def capabilities(self) -> ProviderBackendCapabilities:
        return ProviderBackendCapabilities(
            supports_streaming=True,
            supports_batch=False,
            supported_models=("llama3.2", "mistral"),
            metadata={"vendor": "ollama", "backend_kind": "llm", "mode": "local"},
        )

    def invoke(self, request: ProviderRequest) -> ProviderResponse:
        payload = {
            "model": request.model_name or "llama3.2",
            "prompt": request.signal.text,
            "stream": bool(request.metadata.get("stream", False)),
            "options": {
                "temperature": float(request.parameters.get("temperature", 0.0)),
                "num_predict": int(request.parameters.get("max_tokens", DEFAULT_COMPLETION_BUDGET)),
            },
        }
        try:
            raw = self._transport(payload)
        except TypedProviderError:
            raise
        except Exception as exc:
            raise TypedProviderError(
                f"Ollama LLM invocation failed: {exc}",
                details={"provider_backend": "ollama_llm", "model": payload["model"]},
                underlying=exc,
            ) from exc

        if not isinstance(raw, dict):
            raise TypedProviderError(
                "Ollama LLM transport returned non-mapping payload",
                details={"provider_backend": "ollama_llm", "response_type": type(raw).__name__},
            )
        if "error" in raw:
            raise TypedProviderError(
                f"Ollama LLM transport error: {raw['error']}",
                details={"provider_backend": "ollama_llm", "model": payload["model"]},
            )

        output = raw.get("response")
        if not isinstance(output, str):
            raise TypedProviderError(
                "Ollama LLM response schema is invalid",
                details={"provider_backend": "ollama_llm", "model": payload["model"]},
            )

        return ProviderResponse(
            provider_name=request.provider_name,
            model_name=request.model_name,
            output_text=output,
            raw_output=raw,
            metadata={"vendor": "ollama", "backend_kind": "llm"},
        )


__all__ = ["OllamaLLMProviderBackend"]
