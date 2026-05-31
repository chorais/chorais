"""
ProviderExecutionRuntime orchestration layer (X.4.6.2).

Canonical provider execution pipeline for runtime calls:
- signal and request construction
- registry-driven backend resolution
- deterministic retry and fallback policy application
- structured provider error modeling
- execution metadata attachment for governance/audit
"""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Mapping

from chorais.provider.backend.interface import invoke_provider_backend
from chorais.execution.provider.retry_fallback_runtime import ProviderRetryFallbackRuntime
from chorais.providers.models import (
    ProviderExecutionError,
    ProviderFallbackPolicy,
    ProviderRequest,
    ProviderRequestError,
    ProviderResponse,
    ProviderResponseError,
    ProviderRetryPolicy,
    ProviderSignal,
    ProviderSignalError,
)


class ProviderExecutionRuntime:
    """Canonical runtime pipeline for provider execution."""

    __slots__ = ("retry_fallback",)

    def __init__(self) -> None:
        self.retry_fallback = ProviderRetryFallbackRuntime()

    def invoke(self, context: Any, text: str) -> ProviderResponse:
        """Construct signal/request from context and execute provider pipeline."""
        if not isinstance(text, str) or not text:
            raise ProviderSignalError(
                "ProviderExecutionRuntime.invoke requires non-empty text",
                provider_name=self._default_provider_name(context),
                scena_name=self._resolve_scena_name(context),
            )

        provider_cfg = self._provider_config_from_context(context)
        provider_name = self._coerce_provider_name(context, provider_cfg)
        model_name = self._coerce_model_name(context, provider_cfg)

        signal_source = provider_cfg.get("source", "user")
        signal_metadata = {
            "request_id": getattr(context, "request_id", None),
            "persona_id": getattr(context, "persona_id", None),
            "cluster_id": getattr(context, "cluster_id", None),
            "scena_name": self._resolve_scena_name(context),
            "provider_name": provider_name,
            "model_name": model_name,
        }
        signal = ProviderSignal(
            text=text,
            source=signal_source,  # type: ignore[arg-type]
            timestamp=datetime.now(timezone.utc),
            metadata=signal_metadata,
        )

        request_metadata = {
            "scena_name": self._resolve_scena_name(context),
            "request_id": getattr(context, "request_id", None),
            "persona_id": getattr(context, "persona_id", None),
            "cluster_id": getattr(context, "cluster_id", None),
        }
        request = ProviderRequest(
            provider_name=provider_name,
            model_name=model_name,
            signal=signal,
            parameters=self._request_parameters_from_config(provider_cfg),
            metadata=request_metadata,
        )
        return self.invoke_request(context, request)

    def invoke_request(self, context: Any, request: ProviderRequest) -> ProviderResponse:
        """Execute provider pipeline for a pre-built ProviderRequest."""
        if not isinstance(request, ProviderRequest):
            raise ProviderRequestError(
                "ProviderExecutionRuntime.invoke_request requires ProviderRequest"
            )

        started_at = datetime.now(timezone.utc)
        retry_policy = self._resolve_retry_policy(context, request)
        fallback_policy = self._resolve_fallback_policy(context, request)

        def _invoker(current_request: ProviderRequest) -> ProviderResponse:
            backend = self._resolve_backend(context, current_request.provider_name)
            response = invoke_provider_backend(
                backend,
                current_request,
                context=context,
                strict_response=True,
            )
            normalized = self._ensure_response_identity(response, current_request)
            self._record_token_usage(context, normalized)
            return normalized

        result = self.retry_fallback.execute_with_retry(
            context,
            request,
            invoker=_invoker,
            retry_policy=retry_policy,
            fallback_policy=fallback_policy,
            started_at=started_at,
        )

        if isinstance(result, ProviderResponse):
            return result

        raise ProviderExecutionError(
            f"Provider execution failed after retries and fallback: {result.message}",
            provider_name=result.provider_name,
            scena_name=self._resolve_scena_name(context),
            context_metadata={
                "model_name": result.model_name,
                "error_type": result.error_type,
                "error": result.to_dict(),
                "retry_attempts": list(
                    context.metadata.get("provider", {}).get("retry_attempts", [])
                    if isinstance(getattr(context, "metadata", None), dict)
                    else []
                ),
                "fallbacks": list(
                    context.metadata.get("provider", {}).get("fallbacks_used", [])
                    if isinstance(getattr(context, "metadata", None), dict)
                    else []
                ),
            },
        )

    def _resolve_backend(self, context: Any, provider_name: str) -> object:
        registry = getattr(context, "registry", None)
        if registry is None or not hasattr(registry, "providers"):
            raise ProviderExecutionError(
                "ExecutionContext.registry is required for provider resolution",
                provider_name=provider_name,
                scena_name=self._resolve_scena_name(context),
            )
        try:
            return registry.providers.get(provider_name)
        except Exception as exc:
            raise ProviderExecutionError(
                "Failed to resolve provider backend via registry.providers.get",
                provider_name=provider_name,
                scena_name=self._resolve_scena_name(context),
                context_metadata={"provider_name": provider_name},
            ) from exc

    def _provider_config_from_context(self, context: Any) -> Mapping[str, Any]:
        provider_context = getattr(context, "provider_context", None)
        cfg = getattr(provider_context, "provider_config", {}) if provider_context is not None else {}
        return cfg if isinstance(cfg, Mapping) else {}

    def _coerce_provider_name(self, context: Any, cfg: Mapping[str, Any]) -> str:
        provider_name = cfg.get("provider")
        if not isinstance(provider_name, str) or not provider_name:
            provider_info = getattr(context, "provider_info", {})
            provider_name = provider_info.get("provider") if isinstance(provider_info, dict) else None
        if not isinstance(provider_name, str) or not provider_name:
            provider_context = getattr(context, "provider_context", None)
            provider_name = getattr(provider_context, "active_provider", None)
        if not isinstance(provider_name, str) or not provider_name:
            raise ProviderRequestError(
                "Unable to resolve provider_name from scena provider config",
                scena_name=self._resolve_scena_name(context),
            )
        return provider_name

    def _coerce_model_name(self, context: Any, cfg: Mapping[str, Any]) -> str | None:
        model_name = cfg.get("model")
        if isinstance(model_name, str) and model_name:
            return model_name
        provider_info = getattr(context, "provider_info", {})
        if isinstance(provider_info, dict):
            model_name = provider_info.get("model")
            if isinstance(model_name, str) and model_name:
                return model_name
        return None

    def _request_parameters_from_config(self, cfg: Mapping[str, Any]) -> dict[str, Any]:
        params = cfg.get("parameters")
        parameters: dict[str, Any] = dict(params) if isinstance(params, dict) else {}
        if "temperature" in cfg and "temperature" not in parameters:
            parameters["temperature"] = cfg["temperature"]
        if "max_tokens" in cfg and "max_tokens" not in parameters:
            parameters["max_tokens"] = cfg["max_tokens"]
        return parameters

    def _resolve_retry_policy(self, context: Any, request: ProviderRequest) -> ProviderRetryPolicy:
        request_meta = dict(request.metadata)
        policy = request_meta.get("retry_policy")
        if isinstance(policy, ProviderRetryPolicy):
            return policy
        if isinstance(policy, dict):
            return ProviderRetryPolicy(**policy)

        cfg = self._provider_config_from_context(context)
        policy = cfg.get("retry_policy", cfg.get("retry"))
        if isinstance(policy, ProviderRetryPolicy):
            return policy
        if isinstance(policy, dict):
            return ProviderRetryPolicy(**policy)
        return ProviderRetryPolicy()

    def _resolve_fallback_policy(self, context: Any, request: ProviderRequest) -> ProviderFallbackPolicy:
        request_meta = dict(request.metadata)
        policy = request_meta.get("fallback_policy")
        if isinstance(policy, ProviderFallbackPolicy):
            return policy
        if isinstance(policy, dict):
            return ProviderFallbackPolicy(**policy)

        cfg = self._provider_config_from_context(context)
        policy = cfg.get("fallback_policy", cfg.get("fallback"))
        if isinstance(policy, ProviderFallbackPolicy):
            return policy
        if isinstance(policy, dict):
            return ProviderFallbackPolicy(**policy)

        fallback_providers = cfg.get("fallbacks")
        if isinstance(fallback_providers, (list, tuple)):
            return ProviderFallbackPolicy(
                fallback_providers=tuple(
                    item for item in fallback_providers if isinstance(item, str) and item
                )
            )
        return ProviderFallbackPolicy()


    def _ensure_response_identity(
        self, response: ProviderResponse, request: ProviderRequest
    ) -> ProviderResponse:
        if response.provider_name == request.provider_name and response.model_name == request.model_name:
            return response

        return ProviderResponse(
            provider_name=request.provider_name,
            model_name=request.model_name,
            output_text=response.output_text,
            raw_output=dict(response.raw_output),
            latency_ms=response.latency_ms,
            metadata=dict(response.metadata),
        )

    def _record_token_usage(self, context: Any, response: ProviderResponse) -> None:
        provider_context = getattr(context, "provider_context", None)
        if provider_context is None or not hasattr(provider_context, "record_token_usage"):
            return

        provider_metadata = dict(response.metadata)
        raw = dict(response.raw_output)
        usage = raw.get("usage") if isinstance(raw.get("usage"), dict) else {}
        tokens_in = provider_metadata.get("tokens_in", usage.get("prompt_tokens", 0))
        tokens_out = provider_metadata.get("tokens_out", usage.get("completion_tokens", 0))

        try:
            provider_context.record_token_usage(
                response.provider_name,
                int(tokens_in or 0),
                int(tokens_out or 0),
                scena_context=getattr(context, "scena_context", None),
            )
        except Exception as exc:
            raise ProviderExecutionError(
                f"Token accounting failed: {exc}",
                provider_name=response.provider_name,
                scena_name=self._resolve_scena_name(context),
                context_metadata={"model_name": response.model_name},
            ) from exc


    def _resolve_scena_name(self, context: Any) -> str | None:
        resources_ir = getattr(getattr(context, "scena_context", None), "resources_effective_ir", None)
        if resources_ir is not None and hasattr(resources_ir, "name"):
            return getattr(resources_ir, "name")
        persona_id = getattr(context, "persona_id", None)
        if isinstance(persona_id, str) and persona_id:
            return persona_id
        return None

    def _default_provider_name(self, context: Any) -> str | None:
        cfg = self._provider_config_from_context(context)
        provider_name = cfg.get("provider")
        if isinstance(provider_name, str) and provider_name:
            return provider_name
        return None
