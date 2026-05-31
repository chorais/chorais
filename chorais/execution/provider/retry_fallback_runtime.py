"""
ProviderRetryFallbackRuntime (X.4.6.3).

Deterministic, scena-aware retry and fallback policy runtime for provider
execution. This layer does not construct signals/requests; it governs how a
pre-built ProviderRequest is executed under retry/fallback policy.
"""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Callable, Mapping

from chorais.providers.models import (
    ProviderErrorModel,
    ProviderExecutionError,
    ProviderFallbackPolicy,
    ProviderRequest,
    ProviderRequestError,
    ProviderResponse,
    ProviderResponseError,
    ProviderRetryPolicy,
)


class ProviderRetryFallbackRuntime:
    """Deterministic retry/fallback orchestration for provider execution."""

    __slots__ = ()

    def execute_with_retry(
        self,
        context: Any,
        request: ProviderRequest,
        *,
        invoker: Callable[[ProviderRequest], ProviderResponse],
        retry_policy: ProviderRetryPolicy,
        fallback_policy: ProviderFallbackPolicy,
        started_at: datetime | None = None,
    ) -> ProviderResponse | ProviderErrorModel:
        if not isinstance(request, ProviderRequest):
            raise ProviderRequestError(
                "execute_with_retry requires ProviderRequest",
                scena_name=self._resolve_scena_name(context),
            )

        started = started_at or datetime.now(timezone.utc)
        current_request = request
        attempted: set[tuple[str, str | None]] = {(request.provider_name, request.model_name)}

        while True:
            for attempt in range(retry_policy.max_retries + 1):
                try:
                    response = invoker(current_request)
                    if not isinstance(response, ProviderResponse):
                        raise ProviderResponseError(
                            "Provider backend returned non-ProviderResponse payload",
                            provider_name=current_request.provider_name,
                            scena_name=self._resolve_scena_name(context),
                            context_metadata={"model_name": current_request.model_name},
                        )
                    self._record_success(
                        context=context,
                        primary_provider=request.provider_name,
                        primary_model=request.model_name,
                        selected_provider=response.provider_name,
                        selected_model=response.model_name,
                        started_at=started,
                        finished_at=datetime.now(timezone.utc),
                        response_latency_ms=response.latency_ms,
                    )
                    return response
                except (
                    ProviderRequestError,
                    ProviderResponseError,
                    ProviderExecutionError,
                    Exception,
                ) as exc:
                    error_model = self._wrap_error(context, current_request, attempt, retry_policy, exc)
                    self._append_error(context, error_model)

                    if self.should_retry(error_model, retry_policy) and attempt < retry_policy.max_retries:
                        self._append_retry_event(context, current_request, attempt + 1, error_model, retry_policy)
                        continue
                    break

            last_error = self._last_error(context)
            if last_error is None:
                last_error = ProviderErrorModel(
                    provider_name=current_request.provider_name,
                    model_name=current_request.model_name,
                    error_type="unknown",
                    message="Unknown provider failure",
                    metadata={"scena_name": self._resolve_scena_name(context)},
                )

            next_request = self.apply_fallback(context, current_request, last_error, fallback_policy, attempted)
            if next_request is None:
                self._record_failure(
                    context=context,
                    primary_provider=request.provider_name,
                    primary_model=request.model_name,
                    started_at=started,
                    finished_at=datetime.now(timezone.utc),
                    final_error=last_error,
                )
                return last_error

            current_request = next_request

    def apply_fallback(
        self,
        context: Any,
        request: ProviderRequest,
        error: ProviderErrorModel,
        policy: ProviderFallbackPolicy,
        attempted: set[tuple[str, str | None]],
    ) -> ProviderRequest | None:
        if not self.should_fallback(error, policy):
            return None

        candidates = sorted(
            (
                (provider_name, self._fallback_model_for_index(policy, idx, request.model_name), idx)
                for idx, provider_name in enumerate(policy.fallback_providers)
                if isinstance(provider_name, str) and provider_name
            ),
            key=lambda item: (item[0], item[1] or "", item[2]),
        )

        for provider_name, model_name, _ in candidates:
            key = (provider_name, model_name)
            if key in attempted:
                continue

            attempted.add(key)
            next_request = ProviderRequest(
                provider_name=provider_name,
                model_name=model_name,
                signal=request.signal,
                parameters=dict(request.parameters),
                metadata=dict(request.metadata),
            )
            self._append_fallback_event(context, request, next_request, error)
            return next_request
        return None

    def should_retry(self, error: ProviderErrorModel, policy: ProviderRetryPolicy) -> bool:
        if policy.max_retries <= 0:
            return False
        if not policy.retry_on:
            return False
        return error.error_type in set(policy.retry_on)

    def should_fallback(self, error: ProviderErrorModel, policy: ProviderFallbackPolicy) -> bool:
        if not policy.fallback_providers:
            return False

        conditions = dict(policy.conditions)
        on = conditions.get("on")
        if on is None:
            return True
        if isinstance(on, str):
            return error.error_type == on
        if isinstance(on, (tuple, list)):
            allowed = [item for item in on if isinstance(item, str)]
            if not allowed:
                return False
            return error.error_type in set(allowed)
        return True

    def backoff_ms(self, attempt: int, policy: ProviderRetryPolicy) -> int:
        base = max(0, int(policy.backoff_ms))
        if policy.backoff_strategy == "none":
            return 0
        if policy.backoff_strategy == "linear":
            return attempt * base
        if policy.backoff_strategy == "exponential":
            return (2 ** attempt) * base
        return 0

    def _classify_error_type(self, exc: Exception) -> str:
        if isinstance(exc, ProviderRequestError):
            return "invalid_request"
        if isinstance(exc, ProviderResponseError):
            return "backend_error"
        if isinstance(exc, TimeoutError):
            return "timeout"
        if isinstance(exc, ProviderExecutionError):
            text = str(exc).lower()
            if "rate" in text and "limit" in text:
                return "rate_limit"
            if "timeout" in text:
                return "timeout"
            if "invalid" in text and "request" in text:
                return "invalid_request"
            return "backend_error"
        return "unknown"

    def _wrap_error(
        self,
        context: Any,
        request: ProviderRequest,
        attempt: int,
        retry_policy: ProviderRetryPolicy,
        exc: Exception,
    ) -> ProviderErrorModel:
        if isinstance(exc, ProviderErrorModel):
            return exc
        return ProviderErrorModel(
            provider_name=request.provider_name,
            model_name=request.model_name,
            error_type=self._classify_error_type(exc),
            message=str(exc),
            metadata={
                "attempt": attempt,
                "retry_limit": retry_policy.max_retries,
                "scena_name": self._resolve_scena_name(context),
            },
        )

    def _fallback_model_for_index(
        self,
        policy: ProviderFallbackPolicy,
        index: int,
        default_model: str | None,
    ) -> str | None:
        if policy.fallback_models is not None and index < len(policy.fallback_models):
            return policy.fallback_models[index]
        return default_model

    def _resolve_scena_name(self, context: Any) -> str | None:
        resources_ir = getattr(getattr(context, "scena_context", None), "resources_effective_ir", None)
        if resources_ir is not None and hasattr(resources_ir, "name"):
            return getattr(resources_ir, "name")
        persona_id = getattr(context, "persona_id", None)
        if isinstance(persona_id, str) and persona_id:
            return persona_id
        return None

    def _provider_meta(self, context: Any) -> dict[str, Any]:
        metadata = getattr(context, "metadata", None)
        if not isinstance(metadata, dict):
            return {}

        provider_meta = metadata.setdefault("provider", {})
        if not isinstance(provider_meta, dict):
            provider_meta = {}
            metadata["provider"] = provider_meta

        provider_meta.setdefault("retries", [])
        provider_meta.setdefault("fallbacks", [])
        provider_meta.setdefault("errors", [])
        return provider_meta

    def _append_retry_event(
        self,
        context: Any,
        request: ProviderRequest,
        attempt: int,
        error: ProviderErrorModel,
        policy: ProviderRetryPolicy,
    ) -> None:
        provider_meta = self._provider_meta(context)
        retries = provider_meta.setdefault("retries", [])
        if isinstance(retries, list):
            retries.append(
                {
                    "provider_name": request.provider_name,
                    "model_name": request.model_name,
                    "attempt": attempt,
                    "reason": error.error_type,
                    "backoff_ms": self.backoff_ms(attempt, policy),
                    "timestamp": datetime.now(timezone.utc).isoformat(),
                }
            )

    def _append_fallback_event(
        self,
        context: Any,
        current_request: ProviderRequest,
        next_request: ProviderRequest,
        error: ProviderErrorModel,
    ) -> None:
        provider_meta = self._provider_meta(context)
        fallbacks = provider_meta.setdefault("fallbacks", [])
        if isinstance(fallbacks, list):
            fallbacks.append(
                {
                    "from_provider": current_request.provider_name,
                    "from_model": current_request.model_name,
                    "to_provider": next_request.provider_name,
                    "to_model": next_request.model_name,
                    "reason": error.error_type,
                    "timestamp": datetime.now(timezone.utc).isoformat(),
                }
            )

    def _append_error(self, context: Any, error: ProviderErrorModel) -> None:
        provider_meta = self._provider_meta(context)
        errors = provider_meta.setdefault("errors", [])
        if isinstance(errors, list):
            errors.append(error.to_dict())

    def _last_error(self, context: Any) -> ProviderErrorModel | None:
        provider_meta = self._provider_meta(context)
        errors = provider_meta.get("errors")
        if not isinstance(errors, list) or not errors:
            return None
        latest = errors[-1]
        if not isinstance(latest, dict):
            return None
        try:
            return ProviderErrorModel(
                provider_name=latest["provider_name"],
                model_name=latest.get("model_name"),
                error_type=latest.get("error_type", "unknown"),
                message=latest.get("message", "unknown error"),
                metadata=latest.get("metadata", {}),
                timestamp=datetime.fromisoformat(latest["timestamp"]),
            )
        except Exception:
            return None

    def _record_success(
        self,
        *,
        context: Any,
        primary_provider: str,
        primary_model: str | None,
        selected_provider: str,
        selected_model: str | None,
        started_at: datetime,
        finished_at: datetime,
        response_latency_ms: float,
    ) -> None:
        provider_meta = self._provider_meta(context)
        provider_meta.update(
            {
                "primary_provider": primary_provider,
                "primary_model": primary_model,
                "selected_provider": selected_provider,
                "selected_model": selected_model,
                "retry_attempts": list(provider_meta.get("retries", [])),
                "fallbacks_used": list(provider_meta.get("fallbacks", [])),
                "final_outcome": "success",
                "started_at": started_at.isoformat(),
                "finished_at": finished_at.isoformat(),
                "latency_ms": max(0.0, (finished_at - started_at).total_seconds() * 1000.0),
                "response_latency_ms": response_latency_ms,
            }
        )

    def _record_failure(
        self,
        *,
        context: Any,
        primary_provider: str,
        primary_model: str | None,
        started_at: datetime,
        finished_at: datetime,
        final_error: ProviderErrorModel,
    ) -> None:
        provider_meta = self._provider_meta(context)
        provider_meta.update(
            {
                "primary_provider": primary_provider,
                "primary_model": primary_model,
                "retry_attempts": list(provider_meta.get("retries", [])),
                "fallbacks_used": list(provider_meta.get("fallbacks", [])),
                "final_outcome": "error",
                "final_error": final_error.to_dict(),
                "started_at": started_at.isoformat(),
                "finished_at": finished_at.isoformat(),
                "latency_ms": max(0.0, (finished_at - started_at).total_seconds() * 1000.0),
            }
        )
