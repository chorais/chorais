from __future__ import annotations

from copy import deepcopy
from typing import Any

import pytest

from chorais.runtime.errors import PersonaProviderError, ProviderInvocationRuntimeError
from chorais.runtime.persona_executor import PersonaExecutor
from chorais.runtime.provider_runtime import invoke_provider

from tests.admission.suite._admission_suite_helpers import StubRuntimeHubForPersona, build_execution_context, persona_request_payload


def test_fastlane_persona_provider_authorized_stable(monkeypatch: Any) -> None:
    monkeypatch.setattr(
        "chorais.runtime.provider_runtime.ProviderExecutionRuntime.invoke_request",
        lambda self, context, provider_request: {"output": "ok", "provider_metadata": {}},
    )
    monkeypatch.setattr(
        "chorais.runtime.persona_executor.invoke_provider_backend",
        lambda adapter, request, context, strict_response=False: {"output": "persona-ok", "provider_metadata": {}},
    )
    monkeypatch.setattr("chorais.runtime.persona_executor.coerce_runtime_registry_hub", lambda hub: hub)

    outputs: list[tuple[str, str]] = []
    for _ in range(2):
        provider_context = build_execution_context(provider_name="allowed-provider", allowlist=["allowed-provider"])
        provider_response = invoke_provider(provider_context, "allowed-provider", {"model": "m", "prompt": "hello"})

        persona_context = build_execution_context(provider_name="allowed-provider", allowlist=["allowed-provider"])
        persona_response = PersonaExecutor(registry_hub=StubRuntimeHubForPersona(object()))._invoke_provider(
            "allowed-provider", "m", persona_request_payload(), persona_context
        )
        outputs.append((provider_response.output_text, persona_response.output_text))

    assert outputs[0] == outputs[1]


def test_fastlane_persona_provider_unauthorized_and_immutability(monkeypatch: Any) -> None:
    monkeypatch.setattr("chorais.runtime.persona_executor.coerce_runtime_registry_hub", lambda hub: hub)

    provider_context = build_execution_context(provider_name="blocked-provider", allowlist=["allowed-provider"])
    provider_before = deepcopy(provider_context.provider_info)

    with pytest.raises(ProviderInvocationRuntimeError, match=r"admission gate blocked provider"):
        invoke_provider(provider_context, "blocked-provider", {"model": "m", "prompt": "hello"})

    persona_context = build_execution_context(provider_name="blocked-provider", allowlist=["allowed-provider"])
    request = persona_request_payload()
    request_before = deepcopy(request)
    executor = PersonaExecutor(registry_hub=StubRuntimeHubForPersona(object()))

    with pytest.raises(PersonaProviderError, match=r"admission gate blocked provider invocation"):
        executor._invoke_provider("blocked-provider", "m", request, persona_context)

    assert provider_context.provider_info != provider_before
    assert request == request_before
    assert executor.compatibility_diagnostics[0]["code"] == "X9.E002"
