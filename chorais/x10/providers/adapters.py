from __future__ import annotations

from typing import Any, Mapping

from chorais.providers.models import ProviderRequest, ProviderResponse
from chorais.x10.providers.adapter_interface import (
    AdapterInvocationContext,
    ProviderExecutionAdapter,
)


class EchoProviderAdapter(ProviderExecutionAdapter):
    """Deterministic adapter that echoes prompt payloads."""

    def invoke(
        self,
        request: ProviderRequest,
        context: AdapterInvocationContext | None = None,
    ) -> ProviderResponse:
        text = request.signal.text
        output = f"echo:{text}"
        request_id = context.request_id if context else None
        return ProviderResponse(
            provider_name=request.provider_name,
            model_name=request.model_name,
            output_text=output,
            raw_output={"provider": "echo-basic", "output": output},
            metadata={"adapter": "echo", "request_id": request_id},
        )

    def adapter_metadata(self) -> Mapping[str, Any]:
        return {"adapter_id": "echo-basic-adapter", "version": "1.0.0"}

    def capability_mapping(self) -> Mapping[str, Any]:
        return {
            "supports_streaming": False,
            "supports_batch": False,
            "supports_tools": False,
            "supports_vision": False,
        }


class UpperOpsProviderAdapter(ProviderExecutionAdapter):
    """Deterministic adapter that uppercases prompt payloads."""

    def invoke(
        self,
        request: ProviderRequest,
        context: AdapterInvocationContext | None = None,
    ) -> ProviderResponse:
        del context
        output = request.signal.text.upper()
        return ProviderResponse(
            provider_name=request.provider_name,
            model_name=request.model_name,
            output_text=output,
            raw_output={"provider": "upper-ops", "output": output},
            metadata={"adapter": "upper", "length": len(output)},
        )

    def adapter_metadata(self) -> Mapping[str, Any]:
        return {"adapter_id": "upper-ops-adapter", "version": "1.0.0"}

    def capability_mapping(self) -> Mapping[str, Any]:
        return {
            "supports_streaming": True,
            "supports_batch": True,
            "supports_tools": True,
            "supports_vision": False,
        }


__all__ = ["EchoProviderAdapter", "UpperOpsProviderAdapter"]
