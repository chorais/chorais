"""Production transport for the M.5.3-ratified real-Ollama pattern (Batch N N1).

The real-provider backend pattern ratified during Batch M evidence sessions
(``OllamaRuntimeBackend`` in the M.5.3 AC-1 demonstration, ``OllamaCorpusBackend``
in the M.5.4 corpus runs) existed only inside evidence scripts; CR-07 records
the consequence: "real responses achieved via evidence-script bridges;
production transport wiring not performed". This module is the production
instantiation of that ratified pattern (N1 work unit §4):

- direct HTTP POST to ``<endpoint>/api/generate``
- non-streaming (``stream:false``)
- ``think:false`` carriage — thinking disabled for thinking-capable models
  (the repo client does not expose the parameter; carriage is transport-level
  so the backend payload shape is unchanged)
- ``num_predict`` completion-budget carriage
- loud failures (``TypedProviderError`` chain; never fabricated output)

Additive module: no existing surface is modified (N1 §5 Non-Goals). Wiring is
opt-in configuration (Activation Default OFF preserved, N1 §4): default hub
construction is untouched; a deployment gains a real provider path only by
explicitly building and registering the backend via
:func:`build_ollama_provider_backend` / :func:`register_ollama_production_provider`.
"""

from __future__ import annotations

import json
import urllib.request
from typing import Any, Callable

from chorais.providers.models import ProviderBackendCapabilities
from chorais.providers.ollama_llm import (
    DEFAULT_COMPLETION_BUDGET,
    OllamaLLMProviderBackend,
    Transport,
)
from chorais.runtime.errors import TypedProviderError

__all__ = [
    "OllamaHTTPTransport",
    "build_ollama_provider_backend",
    "register_ollama_production_provider",
]

Poster = Callable[[dict[str, Any]], dict[str, Any]]


class OllamaHTTPTransport:
    """Transport callable posting the backend payload to a real Ollama endpoint.

    Implements the ratified pattern at transport level: prepares the payload
    (``stream:false``, ``think:false``, ``num_predict`` budget carriage) and
    posts it directly. Returns the raw Ollama mapping for the backend's
    response schema (``response`` string required by
    ``OllamaLLMProviderBackend.invoke``).

    ``poster`` is injectable for deterministic tests; the default poster
    performs the real HTTP POST (used by live provider validation).
    """

    def __init__(
        self,
        endpoint: str,
        *,
        poster: Poster | None = None,
        timeout_seconds: float = 600.0,
    ) -> None:
        endpoint_text = str(endpoint or "").strip().rstrip("/")
        if not endpoint_text:
            raise TypedProviderError(
                "Ollama production transport requires a non-empty endpoint",
                details={
                    "provider_backend": "ollama_runtime_transport",
                    "reason": "missing_endpoint",
                },
            )
        self._endpoint = endpoint_text
        self._poster: Poster = poster if poster is not None else self._post_generate
        self._timeout_seconds = timeout_seconds

    @property
    def endpoint(self) -> str:
        return self._endpoint

    def __call__(self, payload: dict[str, Any]) -> dict[str, Any]:
        """Execute one transport call (Transport protocol: payload -> raw body)."""
        return self._poster(self._prepare_payload(payload))

    def _prepare_payload(self, payload: dict[str, Any]) -> dict[str, Any]:
        body: dict[str, Any] = dict(payload) if isinstance(payload, dict) else {}
        # Ratified-pattern carriage (transport-level; the backend's payload
        # shape is unchanged — N1 §5: no existing-surface mutation).
        body["stream"] = False
        body["think"] = False
        options = body.get("options")
        options = dict(options) if isinstance(options, dict) else {}
        options.setdefault("num_predict", DEFAULT_COMPLETION_BUDGET)
        body["options"] = options
        return body

    def _post_generate(self, body: dict[str, Any]) -> dict[str, Any]:
        request = urllib.request.Request(
            f"{self._endpoint}/api/generate",
            data=json.dumps(body).encode(),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(request, timeout=self._timeout_seconds) as response:
                raw = response.read()
        except TypedProviderError:
            raise
        except Exception as exc:
            raise TypedProviderError(
                f"Ollama production transport request failed: {exc}",
                details={
                    "provider_backend": "ollama_runtime_transport",
                    "endpoint": self._endpoint,
                    "model": body.get("model"),
                },
                underlying=exc,
            ) from exc

        try:
            parsed = json.loads(raw.decode())
        except Exception as exc:
            raise TypedProviderError(
                "Ollama production transport returned a non-JSON body",
                details={
                    "provider_backend": "ollama_runtime_transport",
                    "endpoint": self._endpoint,
                    "model": body.get("model"),
                },
                underlying=exc,
            ) from exc

        if not isinstance(parsed, dict):
            raise TypedProviderError(
                "Ollama production transport returned a non-mapping payload",
                details={
                    "provider_backend": "ollama_runtime_transport",
                    "endpoint": self._endpoint,
                    "model": body.get("model"),
                    "response_type": type(parsed).__name__,
                },
            )
        if "error" in parsed:
            raise TypedProviderError(
                f"Ollama production transport error: {parsed['error']}",
                details={
                    "provider_backend": "ollama_runtime_transport",
                    "endpoint": self._endpoint,
                    "model": body.get("model"),
                },
            )
        return parsed


def build_ollama_provider_backend(
    endpoint: str,
    *,
    poster: Poster | None = None,
    timeout_seconds: float = 600.0,
) -> OllamaLLMProviderBackend:
    """Build the conformant backend bound to the production transport.

    Reuses the existing protocol-family backend (retrofit > rewrite; the
    single provider protocol is preserved — D-M5.3-6/7 semantics unchanged).
    """
    transport = OllamaHTTPTransport(
        endpoint, poster=poster, timeout_seconds=timeout_seconds
    )
    return OllamaLLMProviderBackend(transport=transport)


def register_ollama_production_provider(
    registry: Any,
    name: str,
    endpoint: str,
    *,
    identity_version: str,
    poster: Poster | None = None,
    timeout_seconds: float = 600.0,
    metadata_extensions: dict[str, Any] | None = None,
) -> OllamaLLMProviderBackend:
    """Register the production Ollama backend under *name* in a ProviderRegistry.

    Opt-in configuration seam (Activation Default OFF): the caller decides
    whether a deployment carries a real provider path. Registration goes
    through the existing conformance-checked ``register_backend`` API with a
    caller-declared identity version (fail-closed versioning, ADR-0151).
    """
    backend = build_ollama_provider_backend(
        endpoint, poster=poster, timeout_seconds=timeout_seconds
    )
    registry.register_backend(
        name,
        backend,
        identity_version=identity_version,
        metadata_extensions=metadata_extensions,
    )
    return backend


def production_transport_capabilities() -> ProviderBackendCapabilities:
    """Capabilities declared for the production transport instance.

    Non-streaming transport: the backend's declared streaming capability is
    not exercised by this transport (stream:false is forced at the payload).
    """
    return ProviderBackendCapabilities(
        supports_streaming=False,
        metadata={
            "vendor": "ollama",
            "backend_kind": "llm",
            "mode": "production_transport",
        },
    )