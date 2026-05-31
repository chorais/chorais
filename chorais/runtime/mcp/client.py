from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Mapping, Protocol

from ..runtime_classes import to_canonical_dict
from .envelopes import MCPToolDescriptor, parse_mcp_tool_response
from .errors import MCPIntegrationError, build_mcp_error


class MCPTransportProtocol(Protocol):
    def list_tools(self, *, provider_id: str) -> list[Mapping[str, Any]]:
        ...

    def invoke_tool(self, *, provider_id: str, request_envelope: Mapping[str, Any]) -> Mapping[str, Any]:
        ...


@dataclass(slots=True)
class InMemoryMCPTransport:
    providers: dict[str, dict[str, Any]] = field(default_factory=dict)

    def register_provider(
        self,
        *,
        provider_id: str,
        tools: list[Mapping[str, Any]],
        handler,
    ) -> None:
        self.providers[provider_id] = {
            "tools": [to_canonical_dict({"value": dict(item)})["value"] for item in tools],
            "handler": handler,
        }

    def list_tools(self, *, provider_id: str) -> list[Mapping[str, Any]]:
        provider = self.providers.get(provider_id)
        if provider is None:
            raise ConnectionError(f"MCP provider not found: {provider_id}")
        tools = provider["tools"]
        return [to_canonical_dict({"value": dict(item)})["value"] for item in sorted(tools, key=lambda item: str(item.get("name") or ""))]

    def invoke_tool(self, *, provider_id: str, request_envelope: Mapping[str, Any]) -> Mapping[str, Any]:
        provider = self.providers.get(provider_id)
        if provider is None:
            raise ConnectionError(f"MCP provider not found: {provider_id}")
        handler = provider["handler"]
        response = handler(to_canonical_dict({"value": dict(request_envelope)})["value"])
        if not isinstance(response, Mapping):
            raise build_mcp_error(code="invalid_envelope", message="MCP handler must return an object")
        return to_canonical_dict({"value": dict(response)})["value"]


@dataclass(slots=True)
class MCPClientV1:
    transport: MCPTransportProtocol
    strict_replay_metadata: bool = False

    def list_tools(self, *, provider_id: str) -> tuple[MCPToolDescriptor, ...]:
        try:
            raw = self.transport.list_tools(provider_id=provider_id)
        except (ConnectionError, TimeoutError, OSError) as exc:
            raise build_mcp_error(code="server_unreachable", message=str(exc), metadata={"provider_id": provider_id}) from exc
        descriptors = tuple(sorted((MCPToolDescriptor.from_mapping(item) for item in raw), key=lambda item: item.name))
        return descriptors

    def invoke_tool(
        self,
        *,
        provider_id: str,
        tool_name: str,
        tool_input: Mapping[str, Any],
        capability: str,
    ) -> tuple[dict[str, Any], dict[str, Any]]:
        envelope = {
            "tool_name": tool_name,
            "tool_input": to_canonical_dict({"value": dict(tool_input)})["value"],
            "metadata": {
                "capability": capability,
            },
        }
        try:
            response = self.transport.invoke_tool(provider_id=provider_id, request_envelope=envelope)
        except MCPIntegrationError:
            raise
        except (ConnectionError, TimeoutError, OSError) as exc:
            raise build_mcp_error(code="server_unreachable", message=str(exc), metadata={"provider_id": provider_id}) from exc
        except Exception as exc:
            raise build_mcp_error(code="execution_failed", message=str(exc), metadata={"provider_id": provider_id}) from exc

        stream = response.get("stream")
        if isinstance(stream, list) and "result" not in response:
            buffered = self._buffer_stream(stream)
            response = to_canonical_dict({"value": {**dict(response), "result": {"stream_text": buffered}}})["value"]

        result, metadata = parse_mcp_tool_response(response)
        if self.strict_replay_metadata:
            replay = metadata.get("replay_metadata") if isinstance(metadata, Mapping) else None
            if replay is not None:
                if not isinstance(replay, Mapping):
                    raise build_mcp_error(code="replay_malformed", message="MCP replay_metadata must be an object")
                missing = [field for field in ("tool_input", "tool_output", "tool_error") if field not in replay]
                if missing:
                    raise build_mcp_error(code="replay_malformed", message=f"MCP replay_metadata missing {', '.join(missing)}")
        return result, metadata

    def _buffer_stream(self, stream: list[Any]) -> str:
        chunks: list[tuple[int, str]] = []
        for index, item in enumerate(stream):
            if isinstance(item, Mapping):
                position = int(item.get("index", index))
                text = str(item.get("text", ""))
            else:
                position = index
                text = str(item)
            chunks.append((position, text))
        return "".join(chunk for _, chunk in sorted(chunks, key=lambda item: (item[0], item[1])))


__all__ = [
    "InMemoryMCPTransport",
    "MCPClientV1",
    "MCPTransportProtocol",
]
