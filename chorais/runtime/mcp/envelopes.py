from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Mapping

from ..runtime_classes import ToolInvocationResult, to_canonical_dict
from .errors import MCPIntegrationError, build_mcp_error


@dataclass(frozen=True, slots=True)
class MCPToolDescriptor:
    name: str
    capability: str
    required_parameters: tuple[str, ...] = ()
    optional_parameters: tuple[str, ...] = ()
    metadata: Mapping[str, Any] = field(default_factory=dict)

    @classmethod
    def from_mapping(cls, payload: Mapping[str, Any]) -> "MCPToolDescriptor":
        name = payload.get("name")
        capability = payload.get("capability")
        if not isinstance(name, str) or not name.strip():
            raise build_mcp_error(code="invalid_envelope", message="MCP tool descriptor missing name")
        if not isinstance(capability, str) or not capability.strip():
            raise build_mcp_error(code="invalid_envelope", message="MCP tool descriptor missing capability")

        required_raw = payload.get("required_parameters")
        optional_raw = payload.get("optional_parameters")
        required = tuple(sorted(str(item) for item in required_raw if isinstance(item, str))) if isinstance(required_raw, (list, tuple)) else ()
        optional = tuple(sorted(str(item) for item in optional_raw if isinstance(item, str))) if isinstance(optional_raw, (list, tuple)) else ()
        metadata = dict(payload.get("metadata") or {}) if isinstance(payload.get("metadata"), Mapping) else {}
        return cls(
            name=name.strip(),
            capability=capability.strip(),
            required_parameters=required,
            optional_parameters=optional,
            metadata=to_canonical_dict({"value": metadata})["value"],
        )


def chorais_to_mcp_envelope(result: ToolInvocationResult) -> dict[str, Any]:
    if result.success:
        output = dict(result.output or {})
        replay = output.get("replay_metadata") if isinstance(output.get("replay_metadata"), Mapping) else {}
        tool_output = replay.get("tool_output") if isinstance(replay, Mapping) else output.get("output_payload")
        payload = {
            "result": to_canonical_dict({"value": {"tool_output": tool_output}})["value"],
            "metadata": to_canonical_dict(
                {
                    "value": {
                        "status": "success",
                        "tool_name": result.tool_id,
                        "replay_metadata": replay,
                    }
                }
            )["value"],
        }
        return to_canonical_dict({"value": payload})["value"]

    error = dict(result.error or {})
    payload = {
        "error": to_canonical_dict(
            {
                "value": {
                    "code": str(error.get("code") or "runtime.execution.invocation_failed"),
                    "message": str(error.get("message") or "Tool invocation failed"),
                    "error_type": str(error.get("error_type") or "execution_error"),
                    "metadata": dict(error.get("metadata") or {}),
                }
            }
        )["value"],
        "metadata": to_canonical_dict({"value": {"status": "error", "tool_name": result.tool_id}})["value"],
    }
    return to_canonical_dict({"value": payload})["value"]


def mcp_to_chorais_success(
    *,
    provider_id: str,
    provider_name: str,
    provider_version: str,
    tool_id: str,
    capability: str,
    tool_input: Mapping[str, Any],
    mcp_tool_name: str,
    mcp_result: Mapping[str, Any],
    mcp_metadata: Mapping[str, Any],
) -> dict[str, Any]:
    output_payload = {"tool_output": to_canonical_dict({"value": dict(mcp_result)})["value"]}
    replay = {
        "tool_name": tool_id,
        "provider_name": provider_name,
        "provider_version": provider_version,
        "tool_input": to_canonical_dict({"value": dict(tool_input)})["value"],
        "tool_output": output_payload,
        "tool_error": None,
        "capability": capability,
    }
    return to_canonical_dict(
        {
            "value": {
                "execution_status": "success",
                "tool_name": tool_id,
                "provider_binding": {
                    "provider_name": provider_name,
                    "provider_version": provider_version,
                    "capability": capability,
                },
                "tool_invocation": {
                    "tool_name": tool_id,
                    "provider_id": provider_id,
                    "capability": capability,
                    "contract_version": "1.0",
                    "mcp_tool_name": mcp_tool_name,
                },
                "output_payload": output_payload,
                "output_metadata": {
                    "tool_name": tool_id,
                    "execution_status": "success",
                    "mcp_metadata": to_canonical_dict({"value": dict(mcp_metadata)})["value"],
                },
                "replay_metadata": replay,
                "replay_sealing_contract": replay,
            }
        }
    )["value"]


def mcp_error_to_chorais_error(*, mcp_error: Mapping[str, Any], metadata: Mapping[str, Any] | None = None) -> dict[str, Any]:
    code = str(mcp_error.get("code") or "execution_failed")
    message = str(mcp_error.get("message") or "MCP invocation failed")
    mapped = build_mcp_error(code=code, message=message, metadata={**dict(metadata or {}), **dict(mcp_error.get("metadata") or {})})
    return {
        "severity": "error",
        "code": mapped.error_code,
        "origin": "provider_adapter",
        "message": mapped.error_message,
        "metadata": to_canonical_dict({"value": dict(mapped.metadata)})["value"],
    }


def parse_mcp_tool_response(response: Mapping[str, Any]) -> tuple[dict[str, Any], dict[str, Any]]:
    if not isinstance(response, Mapping):
        raise build_mcp_error(code="invalid_envelope", message="MCP response must be an object")
    metadata = dict(response.get("metadata") or {}) if isinstance(response.get("metadata"), Mapping) else {}
    if isinstance(response.get("error"), Mapping):
        error = mcp_error_to_chorais_error(mcp_error=response["error"], metadata=metadata)
        raise MCPIntegrationError(
            error_code=str(error["code"]),
            error_message=str(error["message"]),
            error_type="provider_error",
            metadata=dict(error.get("metadata") or {}),
        )
    result = response.get("result")
    if not isinstance(result, Mapping):
        raise build_mcp_error(code="invalid_envelope", message="MCP response missing result object")
    return to_canonical_dict({"value": dict(result)})["value"], to_canonical_dict({"value": metadata})["value"]


__all__ = [
    "MCPToolDescriptor",
    "chorais_to_mcp_envelope",
    "mcp_to_chorais_success",
    "parse_mcp_tool_response",
]
