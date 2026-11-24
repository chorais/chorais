from __future__ import annotations

from copy import deepcopy

import pytest

from chorais.runtime.errors import PersonaProviderError, ProviderInvocationRuntimeError
from chorais.runtime.persona_executor import PersonaExecutor
from chorais.runtime.provider_runtime import invoke_provider

from ._admission_suite_helpers import (
    StubRuntimeHubForPersona,
    build_execution_context,
    persona_request_payload,
)


def test_x96_persona_provider_authorised_allows(monkeypatch) -> None:
    monkeypatch.setattr(
        "chorais.runtime.provider_runtime.ProviderExecutionRuntime.invoke_request",
        lambda self, context, provider_request: {"output": "ok", "provider_metadata": {}},
    )
    context = build_execution_context(provider_name="allowed-provider", allowlist=["allowed-provider"])
    result = invoke_provider(context, "allowed-provider", {"model": "m", "prompt": "hello"})
    assert result.output == "ok"


def test_x96_persona_provider_not_authorised_emits_x9e002(monkeypatch) -> None:
    monkeypatch.setattr(
        "chorais.runtime.provider_runtime.ProviderExecutionRuntime.invoke_request",
        lambda self, context, provider_request: {"output": "unexpected", "provider_metadata": {}},
    )
    context = build_execution_context(provider_name="blocked-provider", allowlist=["allowed-provider"])
    with pytest.raises(ProviderInvocationRuntimeError, match=r"admission gate blocked provider"):
        invoke_provider(context, "blocked-provider", {"model": "m", "prompt": "hello"})
    diagnostics = context.provider_info.get("admission_enforcement_diagnostics", [])
    assert diagnostics and diagnostics[0].get("code") == "X9.E002"


def test_x96_persona_provider_metadata_and_context_no_drift(monkeypatch) -> None:
    monkeypatch.setattr("chorais.runtime.persona_executor.invoke_provider_backend", lambda *args, **kwargs: None)
    monkeypatch.setattr("chorais.runtime.persona_executor.coerce_runtime_registry_hub", lambda hub: hub)

    context = build_execution_context(provider_name="blocked-provider", allowlist=["allowed-provider"])
    metadata_before = deepcopy(context.metadata)
    provider_info_before = deepcopy(context.provider_info)
    request = persona_request_payload()
    request_before = deepcopy(request)

    executor = PersonaExecutor(registry_hub=StubRuntimeHubForPersona(object()))
    with pytest.raises(PersonaProviderError, match=r"admission gate blocked provider invocation"):
        executor._invoke_provider("blocked-provider", "m", request, context)

    assert request == request_before
    assert context.metadata == metadata_before
    assert context.provider_info == provider_info_before
    assert executor.compatibility_diagnostics[0].get("code") == "X9.E002"
