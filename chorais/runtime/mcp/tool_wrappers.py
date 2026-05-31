from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Mapping

from ..provider_binding_v1 import capability_for_tool_id
from ..runtime_classes import PersonaRuntimeContext, to_canonical_dict
from .client import MCPClientV1
from .envelopes import MCPToolDescriptor, mcp_to_chorais_success
from .errors import build_mcp_error


@dataclass(frozen=True, slots=True)
class MCPProviderConfig:
    provider_id: str
    provider_name: str
    provider_version: str
    enabled: bool = True


@dataclass(slots=True)
class MCPProviderBackedWorkspaceAdapter:
    client: MCPClientV1
    providers: dict[str, MCPProviderConfig] = field(default_factory=dict)

    def discover_provider(self, provider_id: str, *, context: PersonaRuntimeContext) -> Mapping[str, Any] | None:
        _ = context
        config = self.providers.get(provider_id)
        if config is None:
            return None
        descriptors = self.client.list_tools(provider_id=provider_id)
        capabilities = tuple(sorted({descriptor.capability for descriptor in descriptors}))
        tools = tuple(sorted({descriptor.name for descriptor in descriptors}))
        return {
            "supported_tools": list(tools),
            "supported_models": ["mcp-default"],
            "supports_streaming": True,
            "supports_structured_output": True,
            "metadata": {
                "provider_name": config.provider_name,
                "provider_version": config.provider_version,
                "enabled": config.enabled,
                "capabilities": list(capabilities),
                "provider_parameters": {"transport": "mcp"},
            },
        }

    def execute_tool(
        self,
        *,
        tool_id: str,
        provider_id: str,
        arguments: Mapping[str, Any],
        context: PersonaRuntimeContext,
    ) -> Any:
        _ = context
        config = self.providers.get(provider_id)
        if config is None:
            raise build_mcp_error(code="provider_not_found", message=f"MCP provider not found: {provider_id}")
        if not config.enabled:
            raise build_mcp_error(code="provider_disabled", message=f"MCP provider disabled: {provider_id}")

        try:
            capability = capability_for_tool_id(tool_id)
        except KeyError as exc:
            raise build_mcp_error(code="tool_not_found", message=f"Unsupported tool id for MCP wrapper: {tool_id}") from exc

        descriptors = self.client.list_tools(provider_id=provider_id)
        descriptor = self._select_descriptor(descriptors=descriptors, tool_id=tool_id, capability=capability)
        if descriptor is None:
            raise build_mcp_error(
                code="capability_mismatch",
                message=f"No MCP tool found for capability {capability}",
                metadata={"tool_id": tool_id, "capability": capability},
            )

        normalized_args = self._validate_arguments(arguments=arguments, descriptor=descriptor)
        result, metadata = self.client.invoke_tool(
            provider_id=provider_id,
            tool_name=descriptor.name,
            tool_input=normalized_args,
            capability=capability,
        )
        return mcp_to_chorais_success(
            provider_id=provider_id,
            provider_name=config.provider_name,
            provider_version=config.provider_version,
            tool_id=tool_id,
            capability=capability,
            tool_input=normalized_args,
            mcp_tool_name=descriptor.name,
            mcp_result=result,
            mcp_metadata=metadata,
        )

    def _select_descriptor(
        self,
        *,
        descriptors: tuple[MCPToolDescriptor, ...],
        tool_id: str,
        capability: str,
    ) -> MCPToolDescriptor | None:
        matching = [item for item in descriptors if item.capability == capability or item.name == tool_id]
        if not matching:
            return None
        return sorted(matching, key=lambda item: (item.name, item.capability))[0]

    def _validate_arguments(
        self,
        *,
        arguments: Mapping[str, Any],
        descriptor: MCPToolDescriptor,
    ) -> dict[str, Any]:
        payload = to_canonical_dict({"value": dict(arguments)})["value"]
        required = set(descriptor.required_parameters)
        optional = set(descriptor.optional_parameters)
        if required:
            missing = sorted(required - set(payload.keys()))
            if missing:
                raise build_mcp_error(
                    code="invalid_arguments",
                    message=f"Missing required parameters: {', '.join(missing)}",
                    metadata={"missing": missing},
                )
            allowed = required | optional
            undeclared = sorted(set(payload.keys()) - allowed)
            if undeclared:
                raise build_mcp_error(
                    code="invalid_arguments",
                    message=f"Undeclared parameters: {', '.join(undeclared)}",
                    metadata={"undeclared": undeclared},
                )
        return payload


__all__ = [
    "MCPProviderBackedWorkspaceAdapter",
    "MCPProviderConfig",
]
