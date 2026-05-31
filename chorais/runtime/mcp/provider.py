from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Mapping

from ..provider_binding_v1 import capability_for_tool_id
from ..runtime_classes import PersonaRuntimeContext, RuntimeState, ToolInvocationRequest, to_canonical_dict
from ..tool_invoker import ToolInvokerProtocol
from .envelopes import chorais_to_mcp_envelope
from .errors import build_mcp_error


@dataclass(slots=True)
class MCPToolProviderV1:
    invoker: ToolInvokerProtocol

    def list_tools(self, *, context: PersonaRuntimeContext) -> tuple[dict[str, Any], ...]:
        tools: list[dict[str, Any]] = []
        for tool_id in sorted(context.capability_profile.tools):
            capability = self._capability_for_tool(tool_id)
            tools.append(
                {
                    "name": tool_id,
                    "capability": capability,
                    "metadata": {
                        "provider_mode": "mcp.provider",
                        "tool_family": "provider_backed" if capability.startswith(("llm.", "embed", "retrieve", "hybrid.", "rerank", "chunk", "vector_", "http.", "image.", "audio.", "calendar.", "slack.", "github.")) else "intrinsic",
                    },
                }
            )
        return tuple(to_canonical_dict({"value": tools})["value"])

    def invoke_tool(
        self,
        *,
        envelope: Mapping[str, Any],
        context: PersonaRuntimeContext,
        state: RuntimeState,
    ) -> dict[str, Any]:
        tool_name = envelope.get("tool_name")
        tool_input = envelope.get("tool_input")
        if not isinstance(tool_name, str) or not tool_name:
            return {
                "error": {
                    "code": "runtime.schema.invalid_envelope",
                    "message": "missing tool_name",
                    "metadata": {"field": "tool_name"},
                }
            }
        if not isinstance(tool_input, Mapping):
            return {
                "error": {
                    "code": "runtime.schema.invalid_envelope",
                    "message": "tool_input must be an object",
                    "metadata": {"field": "tool_input"},
                }
            }

        provider_id = envelope.get("provider_id")
        if not isinstance(provider_id, str) or not provider_id:
            provider_id = self._default_provider_for_tool(tool_name, context=context)

        try:
            request = ToolInvocationRequest(
                tool_id=tool_name,
                provider_id=provider_id,
                arguments=dict(tool_input),
                stage_id=str(envelope.get("stage_id") or state.current_stage_id),
                invocation_index=int(envelope.get("invocation_index") or 0),
                call_kind="tool",
                persona_id=str(envelope.get("persona_id") or context.persona_id),
                policies=envelope.get("policies") if isinstance(envelope.get("policies"), Mapping) else {"stage": {}, "tool": {"allowed": True}},
                redaction_metadata=None,
            )
        except Exception as exc:
            error = build_mcp_error(code="invalid_envelope", message=str(exc), metadata={"field": "envelope"})
            return {"error": error.to_canonical_error(provider_id=provider_id)}

        result = self.invoker.invoke(request, context=context, state=state)
        return chorais_to_mcp_envelope(result)

    def _default_provider_for_tool(self, tool_id: str, *, context: PersonaRuntimeContext) -> str:
        try:
            capability_for_tool_id(tool_id)
        except KeyError:
            return "intrinsic.local"
        for provider in sorted(context.capability_profile.providers):
            if provider.startswith("intrinsic"):
                continue
            return provider
        return "provider.default"

    def _capability_for_tool(self, tool_id: str) -> str:
        try:
            return capability_for_tool_id(tool_id)
        except KeyError:
            return f"intrinsic.{tool_id}"


__all__ = [
    "MCPToolProviderV1",
]
