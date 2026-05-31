"""
ProviderRuntime orchestration layer (X.4.6.5).

Single entrypoint for provider execution in runtime flows.
"""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Mapping

from chorais.execution.provider.execution_runtime import ProviderExecutionRuntime
from chorais.execution.provider.retry_fallback_runtime import ProviderRetryFallbackRuntime
from chorais.providers.models import (
    ProviderErrorModel,
    ProviderExecutionError,
    ProviderRequest,
    ProviderRequestError,
    ProviderResponse,
)


class ProviderRuntime:
    """Canonical top-level runtime entrypoint for provider execution."""

    __slots__ = ("execution", "retry_fallback")

    def __init__(self) -> None:
        self.execution = ProviderExecutionRuntime()
        self.retry_fallback = ProviderRetryFallbackRuntime()

    def invoke(self, context: Any, text: str) -> ProviderResponse | ProviderErrorModel:
        """Execute provider call from text using scena provider configuration."""
        try:
            result = self.execution.invoke(context, text)
            self._attach_orchestration_snapshot(context, result=result)
            return result
        except (ProviderRequestError, ProviderExecutionError) as exc:
            error = self._to_error_model(context, exc)
            self._attach_orchestration_snapshot(context, result=error)
            return error

    def invoke_request(
        self, context: Any, request: ProviderRequest
    ) -> ProviderResponse | ProviderErrorModel:
        """Execute provider call for a pre-built ProviderRequest."""
        if not isinstance(request, ProviderRequest):
            raise ProviderRequestError(
                "ProviderRuntime.invoke_request requires ProviderRequest"
            )

        try:
            result = self.execution.invoke_request(context, request)
            self._attach_orchestration_snapshot(context, request=request, result=result)
            return result
        except (ProviderRequestError, ProviderExecutionError) as exc:
            error = self._to_error_model(context, exc, request=request)
            self._attach_orchestration_snapshot(context, request=request, result=error)
            return error

    def is_success(self, response_or_error: ProviderResponse | ProviderErrorModel) -> bool:
        """Convenience result classifier for orchestrators and governors."""
        return isinstance(response_or_error, ProviderResponse)

    def _to_error_model(
        self,
        context: Any,
        exc: Exception,
        request: ProviderRequest | None = None,
    ) -> ProviderErrorModel:
        provider_meta = self._provider_metadata(context)

        final_error = provider_meta.get("final_error")
        if isinstance(final_error, Mapping):
            try:
                timestamp_raw = final_error.get("timestamp")
                timestamp = (
                    datetime.fromisoformat(str(timestamp_raw))
                    if isinstance(timestamp_raw, str)
                    else datetime.now(timezone.utc)
                )
                return ProviderErrorModel(
                    provider_name=str(
                        final_error.get("provider_name")
                        or self._provider_name_from_request(request)
                        or "unknown"
                    ),
                    model_name=(
                        final_error.get("model_name")
                        if isinstance(final_error.get("model_name"), str)
                        else self._model_name_from_request(request)
                    ),
                    error_type=final_error.get("error_type", "unknown"),
                    message=str(final_error.get("message", str(exc))),
                    metadata=(
                        dict(final_error.get("metadata"))
                        if isinstance(final_error.get("metadata"), Mapping)
                        else {}
                    ),
                    timestamp=timestamp,
                )
            except Exception:
                pass

        provider_name = (
            self._provider_name_from_request(request)
            or provider_meta.get("provider")
            or provider_meta.get("primary_provider")
        )
        model_name = (
            self._model_name_from_request(request)
            or provider_meta.get("model")
            or provider_meta.get("primary_model")
        )

        text = str(exc).lower()
        if "rate" in text and "limit" in text:
            error_type = "rate_limit"
        elif "timeout" in text:
            error_type = "timeout"
        elif "invalid" in text and "request" in text:
            error_type = "invalid_request"
        elif isinstance(exc, ProviderRequestError):
            error_type = "invalid_request"
        else:
            error_type = "backend_error"

        return ProviderErrorModel(
            provider_name=provider_name if isinstance(provider_name, str) and provider_name else "unknown",
            model_name=model_name if isinstance(model_name, str) and model_name else None,
            error_type=error_type,
            message=str(exc),
            metadata={
                "scena_name": self._resolve_scena_name(context),
                "context_provider_meta_keys": sorted(provider_meta.keys()),
            },
        )

    def _attach_orchestration_snapshot(
        self,
        context: Any,
        *,
        request: ProviderRequest | None = None,
        result: ProviderResponse | ProviderErrorModel,
    ) -> None:
        provider_meta = self._provider_metadata(context)

        if request is not None:
            provider_meta["provider"] = request.provider_name
            provider_meta["model"] = request.model_name
            provider_meta["parameters"] = dict(request.parameters)
        elif isinstance(result, ProviderResponse):
            provider_meta["provider"] = result.provider_name
            provider_meta["model"] = result.model_name

        provider_meta.setdefault("retries", [])
        provider_meta.setdefault("fallbacks", [])
        provider_meta.setdefault("errors", [])

        provider_meta["retry_attempts"] = list(provider_meta.get("retries", []))
        provider_meta["fallbacks_used"] = list(provider_meta.get("fallbacks", []))

        if isinstance(result, ProviderResponse):
            provider_meta["latency_ms"] = result.latency_ms
            provider_meta["timestamp"] = datetime.now(timezone.utc).isoformat()
            provider_meta["final_outcome"] = "success"
        else:
            provider_meta["final_error"] = result.to_dict()
            provider_meta["timestamp"] = datetime.now(timezone.utc).isoformat()
            provider_meta["final_outcome"] = "error"

    def _provider_metadata(self, context: Any) -> dict[str, Any]:
        metadata = getattr(context, "metadata", None)
        if not isinstance(metadata, dict):
            return {}
        provider_meta = metadata.setdefault("provider", {})
        if not isinstance(provider_meta, dict):
            provider_meta = {}
            metadata["provider"] = provider_meta
        return provider_meta

    def _resolve_scena_name(self, context: Any) -> str | None:
        resources_ir = getattr(
            getattr(context, "scena_context", None), "resources_effective_ir", None
        )
        if resources_ir is not None and hasattr(resources_ir, "name"):
            return getattr(resources_ir, "name")
        persona_id = getattr(context, "persona_id", None)
        if isinstance(persona_id, str) and persona_id:
            return persona_id
        return None

    def _provider_name_from_request(self, request: ProviderRequest | None) -> str | None:
        if request is None:
            return None
        return request.provider_name

    def _model_name_from_request(self, request: ProviderRequest | None) -> str | None:
        if request is None:
            return None
        return request.model_name


__all__ = ["ProviderRuntime"]
