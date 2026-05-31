from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Mapping

from .runtime_classes import to_canonical_dict


_TOOL_CAPABILITY_IDS: dict[str, str] = {
    "llm_generate": "llm.generate",
    "llm_chat": "llm.chat",
    "embed": "embed",
    "retrieve": "retrieve",
    "hybrid_search": "hybrid.search",
    "rerank": "rerank",
    "chunk": "chunk",
    "vector_store_query": "vector_store.query",
    "vector_store_upsert": "vector_store.upsert",
    "http_fetch": "http.fetch",
    "image_generate": "image.generate",
    "audio_transcribe": "audio.transcribe",
    "calendar_create_event": "calendar.create_event",
    "slack_post_message": "slack.post_message",
    "github_issue_create": "github.issue_create",
}


@dataclass(frozen=True, slots=True)
class ProviderRegistryRecordV1:
    provider_id: str
    provider_name: str
    provider_version: str
    capabilities: tuple[str, ...]
    enabled: bool = True
    provider_parameters: Mapping[str, Any] = field(default_factory=dict)


@dataclass(frozen=True, slots=True)
class ProviderBindingEnvelopeV1:
    provider_name: str
    provider_version: str
    capability: str
    provider_parameters: Mapping[str, Any] | None = None

    def to_canonical_dict(self) -> dict[str, Any]:
        payload: dict[str, Any] = {
            "provider_name": self.provider_name,
            "provider_version": self.provider_version,
            "capability": self.capability,
        }
        if self.provider_parameters:
            payload["provider_parameters"] = to_canonical_dict({"value": dict(self.provider_parameters)})["value"]
        return to_canonical_dict({"value": payload})["value"]


@dataclass(frozen=True, slots=True)
class ProviderBindingResultV1:
    provider_id: str
    envelope: ProviderBindingEnvelopeV1


class ProviderBindingErrorV1(RuntimeError):
    def __init__(
        self,
        *,
        error_code: str,
        error_message: str,
        error_type: str,
        metadata: Mapping[str, Any] | None = None,
    ) -> None:
        super().__init__(error_message)
        self.error_code = error_code
        self.error_message = error_message
        self.error_type = error_type
        self.metadata = dict(metadata or {})

    def to_canonical_error(self, *, provider_id: str) -> dict[str, Any]:
        return {
            "severity": "error",
            "code": self.error_code,
            "origin": "provider_binding_v1",
            "message": self.error_message,
            "error_code": self.error_code,
            "error_message": self.error_message,
            "error_type": self.error_type,
            "metadata": to_canonical_dict(
                {
                    "value": {
                        "provider_id": provider_id,
                        "error_code": self.error_code,
                        "error_message": self.error_message,
                        "error_type": self.error_type,
                        **dict(self.metadata),
                    }
                }
            )["value"],
        }


@dataclass(slots=True)
class DefaultProviderBindingV1:
    def bind_provider(
        self,
        *,
        capability: str,
        provider_hint: str | None = None,
        provider_parameters: Mapping[str, Any] | None = None,
        providers: tuple[ProviderRegistryRecordV1, ...],
    ) -> ProviderBindingResultV1:
        if not isinstance(capability, str) or not capability.strip():
            raise ProviderBindingErrorV1(
                error_code="runtime.binding.schema_error",
                error_message="capability must be a non-empty string",
                error_type="schema_error",
            )
        if provider_hint is not None and not isinstance(provider_hint, str):
            raise ProviderBindingErrorV1(
                error_code="runtime.binding.schema_error",
                error_message="provider_hint must be a string when provided",
                error_type="schema_error",
            )
        if provider_parameters is not None and not isinstance(provider_parameters, Mapping):
            raise ProviderBindingErrorV1(
                error_code="runtime.binding.schema_error",
                error_message="provider_parameters must be an object when provided",
                error_type="schema_error",
            )

        normalized_capability = capability.strip()
        provider_map = {item.provider_id: item for item in providers}

        if provider_hint:
            hinted = provider_map.get(provider_hint)
            if hinted is None:
                raise ProviderBindingErrorV1(
                    error_code="runtime.binding.provider_not_found",
                    error_message=f"Provider hint not found: {provider_hint}",
                    error_type="binding_error",
                    metadata={"provider_hint": provider_hint, "capability": normalized_capability},
                )
            self._ensure_enabled(hinted, capability=normalized_capability)
            self._ensure_capability(hinted, capability=normalized_capability)
            return ProviderBindingResultV1(
                provider_id=hinted.provider_id,
                envelope=ProviderBindingEnvelopeV1(
                    provider_name=hinted.provider_name,
                    provider_version=hinted.provider_version,
                    capability=normalized_capability,
                    provider_parameters=provider_parameters if provider_parameters else hinted.provider_parameters,
                ),
            )

        enabled = [item for item in providers if item.enabled]
        if not enabled:
            raise ProviderBindingErrorV1(
                error_code="runtime.binding.provider_not_found",
                error_message=f"No enabled providers available for capability {normalized_capability}",
                error_type="binding_error",
                metadata={"capability": normalized_capability},
            )

        candidates = [item for item in enabled if normalized_capability in item.capabilities]
        if not candidates:
            raise ProviderBindingErrorV1(
                error_code="runtime.binding.capability_mismatch",
                error_message=f"No providers declare capability {normalized_capability}",
                error_type="binding_error",
                metadata={"capability": normalized_capability},
            )

        selected = sorted(candidates, key=lambda item: (item.provider_name, item.provider_version, item.provider_id))[0]
        return ProviderBindingResultV1(
            provider_id=selected.provider_id,
            envelope=ProviderBindingEnvelopeV1(
                provider_name=selected.provider_name,
                provider_version=selected.provider_version,
                capability=normalized_capability,
                provider_parameters=provider_parameters if provider_parameters else selected.provider_parameters,
            ),
        )

    def _ensure_enabled(self, provider: ProviderRegistryRecordV1, *, capability: str) -> None:
        if provider.enabled:
            return
        raise ProviderBindingErrorV1(
            error_code="runtime.binding.provider_disabled",
            error_message=f"Provider is disabled: {provider.provider_id}",
            error_type="binding_error",
            metadata={"provider_id": provider.provider_id, "capability": capability},
        )

    def _ensure_capability(self, provider: ProviderRegistryRecordV1, *, capability: str) -> None:
        if capability in provider.capabilities:
            return
        raise ProviderBindingErrorV1(
            error_code="runtime.binding.capability_mismatch",
            error_message=f"Provider {provider.provider_id} does not support capability {capability}",
            error_type="binding_error",
            metadata={"provider_id": provider.provider_id, "capability": capability},
        )


def capability_for_tool_id(tool_id: str) -> str:
    value = _TOOL_CAPABILITY_IDS.get(tool_id)
    if value is None:
        raise KeyError(tool_id)
    return value


def is_mcp_provider_id(provider_id: str) -> bool:
    return isinstance(provider_id, str) and provider_id.startswith("mcp.")


__all__ = [
    "DefaultProviderBindingV1",
    "ProviderBindingEnvelopeV1",
    "ProviderBindingErrorV1",
    "ProviderBindingResultV1",
    "ProviderRegistryRecordV1",
    "capability_for_tool_id",
    "is_mcp_provider_id",
]
