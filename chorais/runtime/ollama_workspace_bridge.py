"""Ollama workspace bridge (ALPHA-DEMO:4 WP4).

Routes provider ``ollama`` executions on the ``chorais run`` path to the
ratified production transport (:mod:`chorais.providers.ollama_runtime_transport`)
while delegating every other provider to the wrapped workspace adapter.

Fail-closed and AP-1 truthfulness properties:

- the endpoint is supplied explicitly at activation time (``run_chord_source``
  requires ``CHORAIS_OLLAMA_ENDPOINT`` when a scena declares provider
  ``ollama`` — loud failure, no silent substitution, FAT-2);
- ``discover_provider("ollama")`` declares NO ``supported_models`` and NO
  ``supported_tools`` so the provider binding machinery can never substitute a
  model for the requested one: the model travels only via ``tool_id``;
- provider failures surface as loud canonical errors
  (``runtime.tool.invocation_failed``) with replay evidence — never fabricated
  output (FAT-1: unknown models fail at the transport with the Ollama error
  surfaced verbatim);
- invocation payloads mirror the provider-backed tool contract
  (``execution_status`` / ``provider_binding`` / ``tool_invocation`` /
  ``output_payload`` / ``replay_metadata`` / ``replay_sealing_contract``).
"""

from __future__ import annotations

from typing import Any, Mapping

from chorais.providers.models import ProviderRequest, ProviderSignal
from chorais.providers.ollama_runtime_transport import build_ollama_provider_backend
from chorais.runtime.runtime_classes import to_canonical_dict

__all__ = ["OllamaWorkspaceBridge"]

_PROVIDER_ID = "ollama"
_PROVIDER_VERSION = "1.0.0"
_CAPABILITY = "llm.generate"


class OllamaWorkspaceBridge:
    """Workspace adapter delegating provider ``ollama`` to the ratified transport."""

    def __init__(self, *, inner: Any, endpoint: str) -> None:
        endpoint_text = str(endpoint or "").strip().rstrip("/")
        if not endpoint_text:
            raise ValueError(
                "OllamaWorkspaceBridge requires a non-empty endpoint "
                "(fail-closed: FAT-2 semantics are enforced at activation)"
            )
        self._inner = inner
        self._endpoint = endpoint_text

    @property
    def endpoint(self) -> str:
        return self._endpoint

    # ── Discovery ────────────────────────────────────────────────────────────

    def discover_provider(self, provider_id: str, *, context: Any) -> Mapping[str, Any] | None:
        if provider_id == _PROVIDER_ID:
            return {
                # Empty supported_tools/supported_models: the prompt-stage tool_id
                # (the requested model) is never validated away and never
                # substituted — model travels via tool_id only.
                "supported_tools": (),
                "supported_models": (),
                "supports_streaming": False,
                "supports_structured_output": False,
                "metadata": {
                    "provider_name": _PROVIDER_ID,
                    "provider_version": _PROVIDER_VERSION,
                    "enabled": True,
                    "capabilities": [_CAPABILITY],
                    "endpoint": self._endpoint,
                },
            }
        return self._inner.discover_provider(provider_id, context=context)

    # ── Execution ────────────────────────────────────────────────────────────

    def execute_tool(
        self,
        *,
        tool_id: str,
        provider_id: str,
        arguments: Mapping[str, Any],
        context: Any,
    ) -> Any:
        if provider_id != _PROVIDER_ID:
            return self._inner.execute_tool(
                tool_id=tool_id,
                provider_id=provider_id,
                arguments=arguments,
                context=context,
            )
        return self._execute_ollama(tool_id=tool_id, arguments=arguments)

    def _execute_ollama(self, *, tool_id: str, arguments: Mapping[str, Any]) -> dict[str, Any]:
        canonical_args = to_canonical_dict({"value": dict(arguments)})["value"]
        prompt = arguments.get("prompt")
        if not isinstance(prompt, str) or not prompt.strip():
            return self._error_response(
                tool_id=tool_id,
                canonical_args=canonical_args,
                code="runtime.tool.invalid_arguments",
                message="Ollama invocation requires a non-empty 'prompt' argument",
                details={"reason": "missing_prompt"},
            )

        request = ProviderRequest(
            provider_name=_PROVIDER_ID,
            model_name=tool_id,
            signal=ProviderSignal(text=prompt, source="tool"),
            parameters={
                "temperature": arguments.get("temperature", 0.0),
                "max_tokens": arguments.get("max_tokens", 1024),
            },
        )
        backend = build_ollama_provider_backend(self._endpoint)
        try:
            response = backend.invoke(request)
        except Exception as exc:
            return self._error_response(
                tool_id=tool_id,
                canonical_args=canonical_args,
                code="runtime.tool.invocation_failed",
                message=str(exc) or exc.__class__.__name__,
                details={
                    "model": tool_id,
                    "endpoint": self._endpoint,
                    "exception_type": exc.__class__.__name__,
                },
            )

        output_payload: dict[str, Any] = {
            "text": response.output_text,
            "model": tool_id,
            "endpoint": self._endpoint,
        }
        completion = getattr(response, "metadata", None)
        if isinstance(completion, Mapping) and completion:
            output_payload["completion_metadata"] = to_canonical_dict({"value": dict(completion)})["value"]

        replay: dict[str, Any] = {
            "tool_name": tool_id,
            "provider_name": _PROVIDER_ID,
            "provider_version": _PROVIDER_VERSION,
            "tool_input": canonical_args,
            "tool_output": to_canonical_dict({"value": output_payload})["value"],
            "tool_error": None,
        }
        return {
            "execution_status": "success",
            "tool_name": tool_id,
            "provider_binding": {
                "provider_name": _PROVIDER_ID,
                "provider_version": _PROVIDER_VERSION,
                "capability": _CAPABILITY,
                "endpoint": self._endpoint,
            },
            "tool_invocation": {
                "tool_name": tool_id,
                "provider_id": _PROVIDER_ID,
                "capability": _CAPABILITY,
                "contract_version": "1.0",
            },
            "output_payload": to_canonical_dict({"value": output_payload})["value"],
            "output_metadata": {
                "tool_name": tool_id,
                "tool_version": "1.0",
                "invocation_id": f"ollama-production:{tool_id}",
                "invocation_timestamp": "deterministic",
                "input_schema_version": "1.0",
                "output_schema_version": "1.0",
                "execution_status": "success",
                "replay_metadata_version": "1.0",
            },
            "replay_metadata": to_canonical_dict({"value": replay})["value"],
            "replay_sealing_contract": to_canonical_dict({"value": replay})["value"],
        }

    def _error_response(
        self,
        *,
        tool_id: str,
        canonical_args: Mapping[str, Any],
        code: str,
        message: str,
        details: Mapping[str, Any],
    ) -> dict[str, Any]:
        replay: dict[str, Any] = {
            "tool_name": tool_id,
            "provider_name": _PROVIDER_ID,
            "provider_version": _PROVIDER_VERSION,
            "tool_input": to_canonical_dict({"value": dict(canonical_args)})["value"],
            "tool_output": None,
            "tool_error": {
                "code": code,
                "message": message,
                "metadata": to_canonical_dict({"value": dict(details)})["value"],
            },
        }
        return {
            "execution_status": "error",
            "tool_name": tool_id,
            "error": {
                "severity": "error",
                "code": code,
                "origin": "workspace_adapter",
                "message": message,
                "metadata": to_canonical_dict({"value": {**dict(details), "tool_id": tool_id}})["value"],
            },
            "replay_metadata": to_canonical_dict({"value": replay})["value"],
            "replay_sealing_contract": to_canonical_dict({"value": replay})["value"],
        }
