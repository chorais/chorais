from __future__ import annotations

from typing import Any, Callable, Mapping

from chorais.provider.backend.interface import ProviderBackend
from chorais.providers.completion_handoff import derive_completion_metadata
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
        # N6 completion_budget: the value actually sent is extracted once —
        # single source for the wire payload and the handoff metadata.
        budget_sent = int(request.parameters.get("max_tokens", DEFAULT_COMPLETION_BUDGET))
        # Defaults subsystem carriage (AUTHORITY-CHORAIS-MVP-ER-01-DEFAULTS-
        # SUBSYSTEM-INTEGRATION-COMMISSION-01, DM-M3; Lattice LRV precedent —
        # num_ctx rides the ollama Options map): additive only. Absent
        # parameters["num_ctx"] leaves the wire payload byte-identical to the
        # accepted contract. A present-but-invalid value fails closed BEFORE
        # any transport call.
        num_ctx = request.parameters.get("num_ctx")
        if num_ctx is not None:
            try:
                num_ctx_int = int(num_ctx)
            except (TypeError, ValueError):
                raise TypedProviderError(
                    f"Ollama LLM num_ctx must be an integer, got {num_ctx!r}",
                    details={"provider_backend": "ollama_llm", "reason": "invalid_num_ctx"},
                )
            if num_ctx_int <= 0:
                raise TypedProviderError(
                    f"Ollama LLM num_ctx must be a positive integer, got {num_ctx_int}",
                    details={"provider_backend": "ollama_llm", "reason": "invalid_num_ctx"},
                )
        payload = {
            "model": request.model_name or "llama3.2",
            "prompt": request.signal.text,
            "stream": bool(request.metadata.get("stream", False)),
            "options": {
                "temperature": float(request.parameters.get("temperature", 0.0)),
                "num_predict": budget_sent,
            },
        }
        if num_ctx is not None:
            payload["options"]["num_ctx"] = num_ctx_int
        # WS5-C native structured output (NSO commission §4): the PersonaExecutor
        # carries the translated provider-native JSON-Schema representation on
        # the open ``parameters`` mapping; the adapter maps it to the native
        # wire ``format`` field. Additive only: absent ``format`` leaves the
        # wire payload byte-identical to the accepted contract (schema-less
        # opaque_text parity). A non-mapping format fails closed BEFORE any
        # transport call. The runtime transport forwards the key verbatim
        # (``_prepare_payload`` copies the payload without key validation).
        native_format = request.parameters.get("format")
        if native_format is not None:
            if not isinstance(native_format, Mapping):
                raise TypedProviderError(
                    "Ollama LLM native structured-output format must be a mapping",
                    details={"provider_backend": "ollama_llm", "reason": "invalid_format"},
                )
            payload["format"] = dict(native_format)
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

        # N6 response handoff (validated contract; charter N6 + A1 N6-scope +
        # A3): author the observational completion-metadata family into the
        # carriage metadata at the bridge (attachment point 1). Fields appear
        # only when the payload carries their sources (absence semantics —
        # never fabricated). Observational carriage only: no field feeds
        # behaviour; raw_output carriage remains deferred (D-M5.3-4).
        metadata = {"vendor": "ollama", "backend_kind": "llm"}
        if native_format is not None:
            # Observational carriage only (absence semantics): records that the
            # request carried a native structured-output format. Never feeds
            # behaviour; validation remains CIET-owned.
            metadata["structured_output_requested"] = True
        metadata.update(
            derive_completion_metadata(
                raw_output=raw,
                output_text=output,
                budget_sent=budget_sent,
            )
        )
        return ProviderResponse(
            provider_name=request.provider_name,
            model_name=request.model_name,
            output_text=output,
            raw_output=raw,
            metadata=metadata,
        )


__all__ = ["OllamaLLMProviderBackend"]
