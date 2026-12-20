from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Mapping

from ..runtime_classes import to_canonical_dict


def map_mcp_error(error_code: str) -> tuple[str, str]:
    normalized = str(error_code or "").strip().lower()
    if normalized in {"invalid_envelope", "malformed_envelope"}:
        return "runtime.schema.invalid_envelope", "schema_error"
    if normalized in {"invalid_arguments", "schema_error"}:
        return "runtime.schema.invalid_arguments", "schema_error"
    if normalized in {"tool_not_found", "capability_mismatch"}:
        return "runtime.binding.capability_mismatch", "binding_error"
    if normalized in {"provider_not_found"}:
        return "runtime.binding.provider_not_found", "binding_error"
    if normalized in {"provider_disabled"}:
        return "runtime.binding.provider_disabled", "binding_error"
    if normalized in {"server_unreachable", "connection_error", "timeout"}:
        return "runtime.provider.unreachable", "provider_error"
    if normalized in {"replay_malformed", "replay_metadata_missing"}:
        return "runtime.replay.malformed_metadata", "execution_error"
    if normalized in {"execution_failed", "invocation_failed"}:
        return "runtime.execution.invocation_failed", "execution_error"
    return "runtime.execution.invocation_failed", "execution_error"


@dataclass(slots=True)
class MCPIntegrationError(RuntimeError):
    error_code: str
    error_message: str
    error_type: str
    metadata: Mapping[str, Any] = field(default_factory=dict)
    # WS-7 W7-M2 (commission §10): additive raw diagnostic identity. The
    # pre-mapping MCP raw code survives alongside the canonical classification;
    # ``None`` records explicit absence. Legacy construction sites that omit
    # the field keep byte-identical canonical output.
    raw_error_code: str | None = None

    def to_canonical_error(self, *, provider_id: str) -> dict[str, Any]:
        payload = {
            "provider_id": provider_id,
            "error_code": self.error_code,
            "error_message": self.error_message,
            "error_type": self.error_type,
            **dict(self.metadata),
        }
        # Additive raw-identity carriage: present only when a raw code was
        # actually supplied, so legacy records stay byte-identical.
        if self.raw_error_code is not None:
            payload["raw_error_code"] = self.raw_error_code
        return {
            "severity": "error",
            "code": self.error_code,
            "origin": "provider_adapter",
            "message": self.error_message,
            "error_code": self.error_code,
            "error_message": self.error_message,
            "error_type": self.error_type,
            "metadata": to_canonical_dict({"value": payload})["value"],
        }


def build_mcp_error(*, code: str, message: str, metadata: Mapping[str, Any] | None = None) -> MCPIntegrationError:
    mapped_code, error_type = map_mcp_error(code)
    raw_identity = str(code).strip() or None if code is not None else None
    return MCPIntegrationError(
        error_code=mapped_code,
        error_message=message,
        error_type=error_type,
        metadata=metadata or {},
        raw_error_code=raw_identity,
    )


__all__ = [
    "MCPIntegrationError",
    "build_mcp_error",
    "map_mcp_error",
]
