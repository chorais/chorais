from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Mapping, Protocol

from .provider_binding_v1 import (
    DefaultProviderBindingV1,
    ProviderRegistryRecordV1,
    capability_for_tool_id,
    is_mcp_provider_id,
)
from .runtime_classes import CanonicalError, PersonaRuntimeContext, to_canonical_dict


@dataclass(frozen=True, slots=True)
class ProviderCapabilities:
    provider_id: str
    supported_tools: tuple[str, ...] = ()
    supported_models: tuple[str, ...] = ()
    supports_streaming: bool = False
    supports_structured_output: bool = False
    metadata: Mapping[str, Any] = field(default_factory=dict)


@dataclass(frozen=True, slots=True)
class ProviderTarget:
    provider_id: str
    resolved_tool_id: str
    model_id: str | None = None
    backend_route: str = ""
    binding_metadata: Mapping[str, Any] = field(default_factory=dict)


@dataclass(frozen=True, slots=True)
class ProviderInvocationEnvelope:
    success: bool
    normalized_output: Mapping[str, Any] | None = None
    raw_response: Mapping[str, Any] | None = None
    canonical_errors: tuple[CanonicalError, ...] = ()
    provider_latency_ms: int | None = None


class ProviderWorkspaceProtocol(Protocol):
    def execute_tool(
        self,
        *,
        tool_id: str,
        provider_id: str,
        arguments: Mapping[str, Any],
        context: PersonaRuntimeContext,
    ) -> Any:
        ...

    def discover_provider(self, provider_id: str, *, context: PersonaRuntimeContext) -> Mapping[str, Any] | None:
        ...


class ProviderAdapterProtocol(Protocol):
    def resolve_capabilities(self, provider_id: str, *, context: PersonaRuntimeContext) -> ProviderCapabilities:
        ...

    def bind_target(
        self,
        *,
        provider_id: str,
        tool_id: str,
        call_kind: str,
        context: PersonaRuntimeContext,
        request_metadata: Mapping[str, Any],
    ) -> ProviderTarget:
        ...

    def invoke(
        self,
        *,
        target: ProviderTarget,
        arguments: Mapping[str, Any],
        context: PersonaRuntimeContext,
    ) -> ProviderInvocationEnvelope:
        ...


@dataclass(slots=True)
class DefaultProviderAdapter:
    workspace_adapter: ProviderWorkspaceProtocol
    provider_binding: DefaultProviderBindingV1 = field(default_factory=DefaultProviderBindingV1)

    def resolve_capabilities(self, provider_id: str, *, context: PersonaRuntimeContext) -> ProviderCapabilities:
        if not provider_id:
            raise ValueError("provider_id must be non-empty")
        if context.capability_profile.providers and provider_id not in context.capability_profile.providers:
            raise KeyError(f"unknown provider {provider_id!r}")

        discovered = self.workspace_adapter.discover_provider(provider_id, context=context)
        if discovered is None:
            return ProviderCapabilities(
                provider_id=provider_id,
                supported_tools=tuple(sorted(context.capability_profile.tools)),
                supported_models=(),
                metadata={"discovery": "fallback"},
            )

        tools = tuple(sorted(str(item) for item in discovered.get("supported_tools", ()) if isinstance(item, str)))
        models = tuple(sorted(str(item) for item in discovered.get("supported_models", ()) if isinstance(item, str)))
        return ProviderCapabilities(
            provider_id=provider_id,
            supported_tools=tools,
            supported_models=models,
            supports_streaming=bool(discovered.get("supports_streaming", False)),
            supports_structured_output=bool(discovered.get("supports_structured_output", False)),
            metadata=to_canonical_dict({"value": dict(discovered.get("metadata", {}))})["value"],
        )

    def bind_target(
        self,
        *,
        provider_id: str,
        tool_id: str,
        call_kind: str,
        context: PersonaRuntimeContext,
        request_metadata: Mapping[str, Any],
    ) -> ProviderTarget:
        if provider_id.startswith("intrinsic"):
            capabilities = self.resolve_capabilities(provider_id, context=context)
            if capabilities.supported_tools and tool_id not in capabilities.supported_tools:
                raise ValueError(f"unsupported tool {tool_id!r} for provider {provider_id!r}")

            model_hint = str(request_metadata.get("model_id") or "") if isinstance(request_metadata, Mapping) else ""
            model_id = model_hint or None
            if model_id is None and capabilities.supported_models:
                model_id = capabilities.supported_models[0]

            backend_route = f"{provider_id}:{tool_id}:{call_kind}"
            return ProviderTarget(
                provider_id=provider_id,
                resolved_tool_id=tool_id,
                model_id=model_id,
                backend_route=backend_route,
                binding_metadata={
                    "call_kind": str(call_kind),
                    "supports_streaming": capabilities.supports_streaming,
                },
            )

        if is_mcp_provider_id(provider_id):
            capability = capability_for_tool_id(tool_id)
            records = self._provider_records(context)
            provider_parameters = request_metadata.get("provider_parameters") if isinstance(request_metadata, Mapping) else None
            binding = self.provider_binding.bind_provider(
                capability=capability,
                provider_hint=provider_id,
                provider_parameters=provider_parameters if isinstance(provider_parameters, Mapping) else None,
                providers=records,
            )
            capabilities = self.resolve_capabilities(binding.provider_id, context=context)
            backend_route = f"mcp://{binding.provider_id}/{tool_id}/{call_kind}"
            return ProviderTarget(
                provider_id=binding.provider_id,
                resolved_tool_id=tool_id,
                model_id=None,
                backend_route=backend_route,
                binding_metadata={
                    "call_kind": str(call_kind),
                    "supports_streaming": capabilities.supports_streaming,
                    "provider_binding": binding.envelope.to_canonical_dict(),
                    "mcp_provider": True,
                },
            )

        try:
            capability = capability_for_tool_id(tool_id)
        except KeyError:
            capabilities = self.resolve_capabilities(provider_id, context=context)
            if capabilities.supported_tools and tool_id not in capabilities.supported_tools:
                raise ValueError(f"unsupported tool {tool_id!r} for provider {provider_id!r}")

            model_hint = str(request_metadata.get("model_id") or "") if isinstance(request_metadata, Mapping) else ""
            model_id = model_hint or None
            if model_id is None and capabilities.supported_models:
                model_id = capabilities.supported_models[0]

            backend_route = f"{provider_id}:{tool_id}:{call_kind}"
            return ProviderTarget(
                provider_id=provider_id,
                resolved_tool_id=tool_id,
                model_id=model_id,
                backend_route=backend_route,
                binding_metadata={
                    "call_kind": str(call_kind),
                    "supports_streaming": capabilities.supports_streaming,
                },
            )

        records = self._provider_records(context)
        provider_parameters = request_metadata.get("provider_parameters") if isinstance(request_metadata, Mapping) else None
        binding = self.provider_binding.bind_provider(
            capability=capability,
            provider_hint=provider_id,
            provider_parameters=provider_parameters if isinstance(provider_parameters, Mapping) else None,
            providers=records,
        )

        capabilities = self.resolve_capabilities(binding.provider_id, context=context)
        if capabilities.supported_tools and tool_id not in capabilities.supported_tools:
            raise ValueError(f"unsupported tool {tool_id!r} for provider {binding.provider_id!r}")

        model_hint = str(request_metadata.get("model_id") or "") if isinstance(request_metadata, Mapping) else ""
        model_id = model_hint or None
        if model_id is None and capabilities.supported_models:
            model_id = capabilities.supported_models[0]

        backend_route = f"{binding.provider_id}:{tool_id}:{call_kind}"
        return ProviderTarget(
            provider_id=binding.provider_id,
            resolved_tool_id=tool_id,
            model_id=model_id,
            backend_route=backend_route,
            binding_metadata={
                "call_kind": str(call_kind),
                "supports_streaming": capabilities.supports_streaming,
                "provider_binding": binding.envelope.to_canonical_dict(),
            },
        )

    def _provider_records(self, context: PersonaRuntimeContext) -> tuple[ProviderRegistryRecordV1, ...]:
        records: list[ProviderRegistryRecordV1] = []
        for candidate_provider in sorted(set(context.capability_profile.providers)):
            if candidate_provider.startswith("intrinsic"):
                continue
            discovered = self.workspace_adapter.discover_provider(candidate_provider, context=context)
            if not isinstance(discovered, Mapping):
                continue
            metadata = dict(discovered.get("metadata") or {}) if isinstance(discovered.get("metadata"), Mapping) else {}
            capabilities_raw = metadata.get("capabilities")
            capabilities = tuple(
                sorted(
                    str(item)
                    for item in (capabilities_raw if isinstance(capabilities_raw, (list, tuple)) else [])
                    if isinstance(item, str)
                )
            )
            enabled = bool(metadata.get("enabled", True))
            provider_name = str(metadata.get("provider_name") or candidate_provider)
            provider_version = str(metadata.get("provider_version") or "")
            provider_parameters = metadata.get("provider_parameters")
            records.append(
                ProviderRegistryRecordV1(
                    provider_id=candidate_provider,
                    provider_name=provider_name,
                    provider_version=provider_version,
                    capabilities=capabilities,
                    enabled=enabled,
                    provider_parameters=dict(provider_parameters) if isinstance(provider_parameters, Mapping) else {},
                )
            )
        return tuple(sorted(records, key=lambda item: (item.provider_name, item.provider_version, item.provider_id)))

    def invoke(
        self,
        *,
        target: ProviderTarget,
        arguments: Mapping[str, Any],
        context: PersonaRuntimeContext,
    ) -> ProviderInvocationEnvelope:
        try:
            response = self.workspace_adapter.execute_tool(
                tool_id=target.resolved_tool_id,
                provider_id=target.provider_id,
                arguments=arguments,
                context=context,
            )
        except Exception as exc:
            if hasattr(exc, "to_canonical_error"):
                try:
                    canonical = exc.to_canonical_error(provider_id=target.provider_id)  # type: ignore[attr-defined]
                    return ProviderInvocationEnvelope(
                        success=False,
                        normalized_output=None,
                        raw_response={"exception_type": exc.__class__.__name__},
                        canonical_errors=(to_canonical_dict({"value": dict(canonical)})["value"],),
                    )
                except Exception:
                    pass
            error = self._canonical_error(
                code="runtime.tool.invocation_failed",
                origin="workspace_adapter",
                message=str(exc) or exc.__class__.__name__,
                metadata={
                    "provider_id": target.provider_id,
                    "tool_id": target.resolved_tool_id,
                    "backend_route": target.backend_route,
                },
            )
            return ProviderInvocationEnvelope(
                success=False,
                normalized_output=None,
                raw_response={"exception_type": exc.__class__.__name__},
                canonical_errors=(error,),
            )

        if isinstance(response, Mapping) and str(response.get("execution_status") or "").lower() == "error":
            error_payload = response.get("error")
            if isinstance(error_payload, Mapping):
                canonical_error = {
                    "severity": str(error_payload.get("severity") or "error"),
                    "code": str(error_payload.get("code") or "runtime.tool.invocation_failed"),
                    "origin": str(error_payload.get("origin") or "workspace_adapter"),
                    "message": str(error_payload.get("message") or "Tool execution failed"),
                    "metadata": to_canonical_dict({"value": dict(error_payload.get("metadata") or {})})["value"],
                }
                return ProviderInvocationEnvelope(
                    success=False,
                    normalized_output=None,
                    raw_response=to_canonical_dict({"value": dict(response)})["value"],
                    canonical_errors=(canonical_error,),
                )

        normalized = to_canonical_dict({"value": dict(response) if isinstance(response, Mapping) else {"value": response}})["value"]
        return ProviderInvocationEnvelope(
            success=True,
            normalized_output=normalized,
            raw_response=normalized,
            canonical_errors=(),
        )

    def _canonical_error(
        self,
        *,
        code: str,
        origin: str,
        message: str,
        metadata: Mapping[str, Any],
    ) -> CanonicalError:
        return {
            "severity": "error",
            "code": code,
            "origin": origin,
            "message": message,
            "metadata": to_canonical_dict({"value": dict(metadata)})["value"],
        }


__all__ = [
    "DefaultProviderAdapter",
    "ProviderAdapterProtocol",
    "ProviderCapabilities",
    "ProviderInvocationEnvelope",
    "ProviderTarget",
    "ProviderWorkspaceProtocol",
]
