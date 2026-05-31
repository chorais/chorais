from __future__ import annotations

from copy import deepcopy
from typing import Any

from chorais.providers.adapter import (
    ProviderAdapter,
    ProviderInvocationError,
    ProviderRequest,
    ProviderResponse,
)
from chorais.providers.models import ProviderBackendCapabilities


class MockProviderAdapter(ProviderAdapter):
    """Deterministic provider adapter for regression tests; no external calls."""

    def __init__(
        self,
        default_output: str = "mock-output",
        *,
        model_outputs: dict[str, str] | None = None,
        should_fail: bool = False,
        failure_message: str = "mock invocation failure",
        raw_template: dict[str, Any] | None = None,
    ) -> None:
        self.default_output = default_output
        self.model_outputs = model_outputs or {}
        self.should_fail = should_fail
        self.failure_message = failure_message
        self.raw_template = raw_template or {}

        self.invocation_count = 0
        self.calls: list[dict[str, Any]] = []
        self._cap_supported_models = (
            tuple(sorted(self.model_outputs)) if self.model_outputs else tuple()
        )
        self._cap_metadata = {"provider": "mock"}

    def capabilities(self) -> ProviderBackendCapabilities:
        return ProviderBackendCapabilities(
            supports_streaming=False,
            supports_batch=False,
            supported_models=self._cap_supported_models,
            metadata=dict(self._cap_metadata),
        )

    def invoke(self, request: ProviderRequest, context: Any | None = None) -> ProviderResponse:
        self.invocation_count += 1
        self.calls.append(
            {
                "provider_name": request.provider_name,
                "model": request.model_name,
                "prompt": request.signal.text,
                "temperature": request.parameters.get("temperature", 0.0),
                "max_tokens": request.parameters.get("max_tokens", 512),
                "metadata": dict(request.metadata),
                "request_id": getattr(context, "request_id", None),
            }
        )

        if self.should_fail:
            raise ProviderInvocationError("mock", self.failure_message)

        selected_model = request.model_name or ""
        output = self.model_outputs.get(selected_model, self.default_output)
        raw = {
            "provider": "mock",
            "model": selected_model,
            "output": output,
            **deepcopy(self.raw_template),
        }

        provider_metadata = {
            "provider": "mock",
            "model": selected_model,
            "invocation_count": self.invocation_count,
        }

        return ProviderResponse(
            provider_name=request.provider_name,
            model_name=request.model_name,
            output_text=output,
            raw_output=raw,
            metadata=provider_metadata,
        )


__all__ = ["MockProviderAdapter"]
