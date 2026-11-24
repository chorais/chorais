from __future__ import annotations

from copy import deepcopy
from datetime import datetime, timezone
from typing import Any, Mapping

from chorais.execution.provider import ProviderExecutionRuntime
from chorais.provider.backend.interface import invoke_provider_backend
from chorais.providers.adapter import (
    ProviderError,
    ProviderExecutionError,
    ProviderRequest,
    ProviderResponse,
)
from chorais.providers.models import ProviderSignal
from chorais.execution.admission_runtime import run_admission_gate_with_decision_log
from chorais.runtime.context import ExecutionContext, declaration_aliases_for, declaration_config_for
from chorais.runtime.errors import (
    TypedProviderError,
    ProviderFallbackRuntimeError,
    ProviderInvocationRuntimeError,
    ProviderMalformedResponseRuntimeError,
    ProviderSelectionRuntimeError,
    ProviderTokenLimitRuntimeError,
    context_snapshot_from_context,
)


def _as_mapping(value: Any) -> dict[str, Any]:
    return value if isinstance(value, dict) else {}


def _build_admission_provider_metadata(context: ExecutionContext, request: dict[str, Any]) -> dict[str, Any]:
    metadata: dict[str, Any] = {}
    context_metadata = _as_mapping(getattr(context, "metadata", {}))
    governance_metadata = _as_mapping(context_metadata.get("governanceMetadata"))
    if governance_metadata:
        governance_contract: dict[str, Any] = {}
        for field in ("governance_schema_version", "governanceId", "governance_profile_id", "posture_ref"):
            value = governance_metadata.get(field)
            if value is not None and str(value).strip():
                governance_contract[field] = str(value).strip()
        provider_allowlist = governance_metadata.get("provider_allowlist")
        if isinstance(provider_allowlist, (list, tuple, set, frozenset)):
            governance_contract["provider_allowlist"] = [
                str(item).strip() for item in provider_allowlist if str(item).strip()
            ]
        elif isinstance(provider_allowlist, str) and provider_allowlist.strip():
            governance_contract["provider_allowlist"] = [provider_allowlist.strip()]
        if governance_contract:
            metadata["governance_contract"] = governance_contract

    request_metadata = _as_mapping(request.get("metadata"))
    if "provider_allowlist" in request_metadata and "governance_contract" in metadata:
        allowlist = request_metadata.get("provider_allowlist")
        if isinstance(allowlist, (list, tuple, set, frozenset)):
            metadata["governance_contract"]["provider_allowlist"] = [
                str(item).strip() for item in allowlist if str(item).strip()
            ]
        elif isinstance(allowlist, str) and allowlist.strip():
            metadata["governance_contract"]["provider_allowlist"] = [allowlist.strip()]
    return metadata


def _provider_registry_from_context(context: ExecutionContext) -> Any:
    registry_hub = getattr(context, "registry_hub", None)
    if registry_hub is not None and hasattr(registry_hub, "providers"):
        return registry_hub.providers

    provider_context = context.provider_context
    if provider_context is not None and provider_context.registry_hub is not None:
        return provider_context.registry_hub.providers

    raise ProviderInvocationRuntimeError(
        "RuntimeRegistryHub is missing from ExecutionContext",
        context_snapshot=context_snapshot_from_context(context),
    )


def _ordered_providers(context: ExecutionContext, request: dict[str, Any]) -> list[str]:
    provider_context = context.provider_context
    if provider_context is None:
        raise ProviderSelectionRuntimeError(
            "ProviderContext is missing from ExecutionContext",
            context_snapshot=context_snapshot_from_context(context),
        )

    request_provider = request.get("provider") if isinstance(request.get("provider"), str) else None
    provider_config = _as_mapping(provider_context.provider_config)
    priority = provider_config.get("priority")
    priority_order = [item for item in priority if isinstance(item, str)] if isinstance(priority, list) else []

    names = provider_context._provider_names()
    ordered = []
    if request_provider is not None:
        ordered.append(request_provider)
    ordered.extend(priority_order)
    ordered.extend(sorted(name for name in names if name not in ordered))
    return ordered


def select_provider(context: ExecutionContext, request: dict[str, Any]) -> str:
    """Select the provider deterministically using request and context config only."""
    provider_context = context.provider_context
    if provider_context is None:
        raise ProviderSelectionRuntimeError(
            "ProviderContext is missing from ExecutionContext",
            context_snapshot=context_snapshot_from_context(context),
        )

    explicit_provider = request.get("provider") if isinstance(request.get("provider"), str) else None
    if explicit_provider is not None and not provider_context._has_provider(explicit_provider):
        raise ProviderSelectionRuntimeError(
            f"Requested provider '{explicit_provider}' is not available",
            context_snapshot=context_snapshot_from_context(context),
        )

    for candidate in _ordered_providers(context, request):
        if provider_context._has_provider(candidate):
            provider_context.active_provider = candidate
            fallback_map = _as_mapping(provider_context.provider_config).get("fallbacks")
            if isinstance(fallback_map, dict):
                configured = fallback_map.get(candidate, [])
                if isinstance(configured, list):
                    provider_context.fallback_providers = [
                        item for item in configured if isinstance(item, str)
                    ]
                    provider_context._normalize_fallback_order()
            return candidate

    raise ProviderSelectionRuntimeError(
        "No valid provider could be selected for request",
        context_snapshot=context_snapshot_from_context(context),
    )


def _configuration_provenance(
    declarations: Any,
    provider: str,
    provider_config: dict[str, Any],
    request_config: dict[str, Any],
) -> dict[str, str]:
    """FC-003B I-1: per-key configuration origin (key names only, never values).

    Origins: ``context`` (ProviderContext.provider_config),
    ``declaration:<alias>`` (hydrated provider declaration), ``request``
    (request-scoped provider_config). Precedence request > declaration >
    context, so later origins overwrite earlier ones per key.
    """
    origins: dict[str, str] = {key: "context" for key in provider_config}
    for alias in declaration_aliases_for(declarations or {}, provider):
        declaration = declarations[alias]
        config = declaration.get("config")
        if isinstance(config, Mapping):
            for key in config:
                origins[key] = f"declaration:{alias}"
    for key in request_config:
        origins[key] = "request"
    return origins


def _build_provider_request(context: ExecutionContext, provider: str, request: dict[str, Any]) -> ProviderRequest:
    provider_context = context.provider_context
    provider_config = _as_mapping(provider_context.provider_config if provider_context is not None else {})
    request_config = _as_mapping(request.get("provider_config"))
    # FC-003B G-2: hydrated declaration config participates in the merge with
    # deterministic precedence request > declaration > context. Selection
    # remains declaration-blind: the merge happens only after a provider has
    # been selected.
    declaration_config = declaration_config_for(
        getattr(provider_context, "provider_declarations", {}) or {}, provider
    ) if provider_context is not None else {}
    merged = {**provider_config, **declaration_config, **request_config}

    model = request.get("model")
    if not isinstance(model, str) or not model:
        raise ProviderInvocationRuntimeError(
            f"Provider '{provider}' request is missing model",
            context_snapshot=context_snapshot_from_context(context),
        )

    prompt = request.get("prompt")
    if not isinstance(prompt, str):
        raise ProviderInvocationRuntimeError(
            f"Provider '{provider}' request is missing prompt",
            context_snapshot=context_snapshot_from_context(context),
        )

    try:
        temperature = float(merged.get("temperature", request.get("temperature", 0.0)))
        max_tokens = int(merged.get("max_tokens", request.get("max_tokens", 512)))
    except (TypeError, ValueError) as exc:
        raise ProviderInvocationRuntimeError(
            f"Provider '{provider}' request config is invalid: {exc}",
            context_snapshot=context_snapshot_from_context(context),
        ) from exc

    request_metadata = deepcopy(_as_mapping(request.get("metadata")))
    request_metadata.setdefault("provider", provider)
    request_metadata.setdefault("stream", bool(request.get("stream", False)))
    declarations = (
        getattr(provider_context, "provider_declarations", None)
        if provider_context is not None
        else None
    )
    if declarations:
        # FC-003B I-1: value-origin provenance, keys only.
        request_metadata["configuration_provenance"] = _configuration_provenance(
            declarations, provider, provider_config, request_config
        )
    signal = ProviderSignal(
        text=prompt,
        metadata={
            "request_id": context.request_id,
            "persona_id": context.persona_id,
            "cluster_id": context.cluster_id,
            **request_metadata,
        },
        source="user",
        timestamp=datetime.now(timezone.utc),
    )
    return ProviderRequest(
        provider_name=provider,
        model_name=model,
        signal=signal,
        parameters={
            "temperature": temperature,
            "max_tokens": max_tokens,
        },
        metadata=request_metadata,
    )


def _normalize_response(response: Any, provider: str) -> ProviderResponse:
    if isinstance(response, ProviderResponse):
        return response

    if isinstance(response, dict):
        output = response.get("output")
        if not isinstance(output, str):
            text = response.get("text")
            if isinstance(text, str):
                output = text
        if not isinstance(output, str):
            raise ProviderMalformedResponseRuntimeError(
                f"Provider '{provider}' returned malformed response without string output",
            )
        raw = response.get("raw") if isinstance(response.get("raw"), dict) else dict(response)
        provider_metadata = (
            response.get("provider_metadata") if isinstance(response.get("provider_metadata"), dict) else {}
        )
        return ProviderResponse(
            provider_name=provider,
            model_name=response.get("model_name") if isinstance(response.get("model_name"), str) else None,
            output_text=output,
            raw_output=raw,
            metadata=provider_metadata,
        )

    raise ProviderMalformedResponseRuntimeError(
        f"Provider '{provider}' returned unsupported response type",
    )


def _extract_token_usage(response: ProviderResponse) -> tuple[int, int]:
    provider_metadata = dict(response.metadata)
    raw = dict(response.raw_output)

    tokens_in = provider_metadata.get("tokens_in")
    tokens_out = provider_metadata.get("tokens_out")

    usage = raw.get("usage") if isinstance(raw.get("usage"), dict) else {}
    if tokens_in is None:
        tokens_in = usage.get("prompt_tokens", 0)
    if tokens_out is None:
        tokens_out = usage.get("completion_tokens", 0)

    return int(tokens_in or 0), int(tokens_out or 0)


def invoke_provider(context: ExecutionContext, provider: str, request: dict[str, Any]) -> ProviderResponse:
    """Invoke a provider adapter synchronously and record deterministic token usage."""
    provider_context = context.provider_context
    if provider_context is None:
        raise ProviderInvocationRuntimeError(
            "ProviderContext is missing from ExecutionContext",
            context_snapshot=context_snapshot_from_context(context),
        )

    admission_result = run_admission_gate_with_decision_log(
        call_site="provider",
        category="providers",
        entry_name=provider,
        metadata=_build_admission_provider_metadata(context, request),
        extra_context={
            "persona_id": str(context.persona_id or ""),
            "requested_provider": provider,
        },
    )
    if not admission_result.allowed:
        context.provider_info.setdefault("admission_enforcement_diagnostics", []).extend(
            list(admission_result.diagnostics)
        )
        raise ProviderInvocationRuntimeError(
            f"admission gate blocked provider '{provider}': {admission_result.reason}",
            context_snapshot=context_snapshot_from_context(context),
        )

    registry = _provider_registry_from_context(context)
    provider_request = _build_provider_request(context, provider, request)
    pipeline = ProviderExecutionRuntime()

    try:
        capabilities = registry.get_capabilities(provider)
    except Exception:
        capabilities = None

    if request.get("stream") and capabilities is not None and not getattr(capabilities, "supports_streaming", False):
        raise ProviderInvocationRuntimeError(
            f"Provider '{provider}' does not support streaming",
            context_snapshot=context_snapshot_from_context(context),
        )

    try:
        response = pipeline.invoke_request(context, provider_request)
    except TypedProviderError:
        raise
    except ProviderExecutionError as exc:
        message = str(exc).lower()
        if "non-providerresponse payload" in message or "malformed" in message:
            raise ProviderMalformedResponseRuntimeError(
                f"Provider '{provider}' returned malformed response",
                context_snapshot=context_snapshot_from_context(context),
                details={"provider": provider, "model": provider_request.model_name or ""},
                underlying=exc,
            ) from exc
        if "token accounting failed" in message or "token ceiling" in message:
            raise ProviderTokenLimitRuntimeError(
                str(exc),
                context_snapshot=context_snapshot_from_context(context),
                details={"provider": provider, "model": provider_request.model_name or ""},
                underlying=exc,
            ) from exc
        raise ProviderInvocationRuntimeError(
            f"Provider '{provider}' invocation failed: {exc}",
            context_snapshot=context_snapshot_from_context(context),
            details={"provider": provider, "model": provider_request.model_name or ""},
            underlying=exc,
        ) from exc
    except ProviderError as exc:
        raise ProviderInvocationRuntimeError(
            f"Provider '{provider}' invocation failed: {exc}",
            context_snapshot=context_snapshot_from_context(context),
            details={"provider": provider, "model": provider_request.model_name or ""},
            underlying=exc,
        ) from exc
    except Exception as exc:
        raise ProviderInvocationRuntimeError(
            f"Provider '{provider}' invocation failed: {exc}",
            context_snapshot=context_snapshot_from_context(context),
            details={"provider": provider, "model": provider_request.model_name or ""},
            underlying=exc,
        ) from exc

    try:
        normalized = _normalize_response(response, provider)
    except ProviderMalformedResponseRuntimeError as exc:
        exc.context_snapshot = context_snapshot_from_context(context)
        raise

    context.provider_info["provider"] = normalized.provider_name
    context.provider_info["model"] = normalized.model_name
    if capabilities is not None:
        caps_metadata = dict(getattr(capabilities, "metadata", {}))
        context.provider_info["capabilities"] = {
            "supports_streaming": getattr(capabilities, "supports_streaming", False),
            "supports_tools": getattr(capabilities, "supports_tools", False),
            "supports_vision": getattr(capabilities, "supports_vision", False),
            **deepcopy(caps_metadata),
        }
    context.provider_info["last_response_metadata"] = deepcopy(dict(normalized.metadata))
    return normalized


def fallback_to_next_provider(context: ExecutionContext, request: dict[str, Any]) -> ProviderResponse:
    """Advance to the next provider in the configured fallback chain and re-invoke."""
    provider_context = context.provider_context
    if provider_context is None:
        raise ProviderFallbackRuntimeError(
            "ProviderContext is missing from ExecutionContext",
            context_snapshot=context_snapshot_from_context(context),
        )

    try:
        next_provider = provider_context.fallback_to_next_provider()
    except Exception as exc:
        raise ProviderFallbackRuntimeError(
            str(exc),
            context_snapshot=context_snapshot_from_context(context),
            underlying=exc,
        ) from exc

    next_request = deepcopy(request)
    next_request["provider"] = next_provider
    return invoke_provider(context, next_provider, next_request)


__all__ = [
    "fallback_to_next_provider",
    "invoke_provider",
    "select_provider",
]