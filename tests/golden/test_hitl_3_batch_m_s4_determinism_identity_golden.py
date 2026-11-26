"""HITL-3 Batch M — M.4.4 S4 golden validation: D-8 identity happy paths.

Golden area of the S4 validation mandate (golden = happy paths). Proves the
ratified D-8 identity lifecycle end-to-end through the real delegation
bridge (readiness §9, RATIFIED as DR-1):

- §9.5 fresh-hub regression guard: two fresh hubs + identical logical inputs
  ⇒ identical delegation identity, request envelope id and response envelope
  id (extends the approved Q-M2.1-4 fresh-hub guard pattern to the
  delegation identity).
- §9.3 counter lifecycle through the real bridge: per-execution-context
  monotonic ordering (DR-1 scope: per scena execution) with ordered,
  discriminating identities.
- §9.4 consumers: the real facade echoes the counter/identity pair into
  response replay_metadata verbatim.
- Delegated output determinism is preserved on the identity-bearing path.
"""

from __future__ import annotations

import re
from datetime import datetime, timezone
from typing import Any
from unittest.mock import patch

import pytest
from chord.ir.types import (
    BooleanIR,
    ListIR,
    MapIR,
    NumberIR,
    PersonaEffectiveIR,
    StringIR,
)
from cognition.engine.contracts import PersonaModel as EnginePersonaModel
from cognition.engine.runtime import CognitionEngineRuntime
from chorais.runtime.context import ExecutionContext, ProviderContext
from chorais.runtime.persona_executor import PersonaExecutor

ACTOR = "DelegatedAnalyst@1.0.0"
QUERY = "Summarise the incident"


# ---------------------------------------------------------------------------
# Harness (mirrors the S3 golden harness)
# ---------------------------------------------------------------------------


class _PersonaEntry:
    def __init__(self, adapter: Any) -> None:
        self.adapter = adapter


class _PersonasRegistryStub:
    def __init__(self) -> None:
        self._entries: dict[str, Any] = {}

    def register(self, key: str, adapter: Any) -> None:
        self._entries[key] = _PersonaEntry(adapter)

    def get(self, key: str) -> Any:
        return self._entries.get(key)


class _RuntimeProviderBackend:
    """New-protocol deterministic backend for the delegated provider path.

    Conforms to the runtime ``ProviderBackend`` protocol so the delegated
    path's host-owned provider execution (``invoke_provider``) resolves it
    through the hub providers registry. Output is a distinguishable
    deterministic transformation of the request — not a prompt echo
    (M.5.3 AC-1; D-M5.3-1 harness amendment, Option 1 RATIFIED).
    """

    def __init__(self) -> None:
        self.calls: list[dict[str, Any]] = []

    @property
    def call_count(self) -> int:
        return len(self.calls)

    def capabilities(self) -> Any:
        from chorais.providers.models import ProviderBackendCapabilities

        return ProviderBackendCapabilities()

    def invoke(self, request: Any) -> Any:
        from chorais.providers.models import ProviderResponse

        text = request.signal.text
        self.calls.append(
            {
                "prompt": text,
                "provider_name": request.provider_name,
                "model_name": request.model_name,
                "parameters": dict(request.parameters),
                "metadata": dict(request.metadata),
            }
        )
        return ProviderResponse(
            provider_name=request.provider_name,
            model_name=request.model_name,
            output_text=(
                f"PROVIDER_EXECUTED::{request.model_name}::{len(text)}::{text[:24]}"
            ),
            raw_output={"usage": {"prompt_tokens": len(text), "completion_tokens": 13}},
            metadata={"deterministic": True},
        )


class _ProvidersRegistryStub:
    """Duck-typed runtime providers registry resolved by ``invoke_provider``."""

    def __init__(self, backend: Any) -> None:
        self._backend = backend

    def get(self, name: str) -> Any:
        if name != "openai":
            raise KeyError(name)
        return self._backend

    def get_capabilities(self, name: str) -> Any:
        raise KeyError(name)


class _DelegationHub:
    """Duck-typed hub: in-process provider lookup + R5 persona resolution."""

    def __init__(self, provider_backend: Any = None, providers_backend: Any = None) -> None:
        self._provider_backend = provider_backend
        self.personas = _PersonasRegistryStub()
        # M.5.3 amendment (D-M5.3-1): the delegated path now exercises the
        # host-owned provider runtime, so the hub exposes the runtime
        # providers registry surface that ``invoke_provider`` resolves through.
        self.runtime_backend = providers_backend or _RuntimeProviderBackend()
        self.providers = _ProvidersRegistryStub(self.runtime_backend)

    def get_provider(self, name: str) -> Any:
        if self._provider_backend is None:
            raise KeyError(name)
        return self._provider_backend

    def get_registry(self, name: str) -> Any:
        if name == "personas":
            return self.personas
        raise KeyError(name)


def _delegation_rules_ir() -> MapIR:
    return MapIR(
        entries={
            "max_depth": NumberIR(1),
            "allowed_targets": ListIR(items=[StringIR(ACTOR)]),
            "forbidden_targets": ListIR(items=[]),
            "require_explicit": BooleanIR(False),
        }
    )


def _persona_ir() -> PersonaEffectiveIR:
    return PersonaEffectiveIR(
        name="DelegatedAnalyst",
        version="1.0.0",
        fields={"provider": StringIR("openai"), "model": StringIR("gpt-4")},
        governance_metadata={"delegation": _delegation_rules_ir()},
    )


def _engine_persona_model() -> EnginePersonaModel:
    return EnginePersonaModel(
        persona_id=ACTOR,
        version="1.0.0",
        cognition={"role": "analyst"},
        config={"temperature": 0.2},
    )


def _runtime_context(**overrides: Any) -> ExecutionContext:
    fields: dict[str, Any] = {
        "request_id": "req-s4",
        "timestamp": datetime.now(timezone.utc),
        "persona_id": ACTOR,
        "cluster_id": None,
        "assembly_id": None,
        "execution_id": "exec-s4-1",
        "trace_id": "trace-s4-1",
        # M.5.3 amendment (D-M5.3-1): the delegated path exercises the host
        # provider runtime, which requires the production provider-context
        # infrastructure (retired S3/S4 harness assumption; see the M.5.3
        # Evidence Re-Baselining Appendix).
        "provider_context": ProviderContext(),
        "metadata": {
            "governanceMetadata": {
                "governanceId": "gov-s4",
                "governance_schema_version": "chorais-governance:1.0.0",
                "provider_allowlist": ["openai"],
            }
        },
    }
    fields.update(overrides)
    return ExecutionContext(**fields)


def _executor(hub: Any) -> PersonaExecutor:
    with patch("chorais.runtime.persona_executor.coerce_runtime_registry_hub", lambda hub: hub):
        return PersonaExecutor(registry_hub=hub)


@pytest.fixture()
def _admission_log(tmp_path: Any, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(
        "chorais.execution.admission_runtime._ADMISSION_LOG_PATH",
        tmp_path / "admission-s4-golden.md",
    )


def _delegating_executor() -> PersonaExecutor:
    """A fresh executor over a fresh hub with the actor registered (R5)."""
    hub = _DelegationHub()
    hub.personas.register(ACTOR, _engine_persona_model())
    return _executor(hub)


class _EnvelopeCapture:
    """Capture request/response envelopes while the REAL bridge runs."""

    def __init__(self) -> None:
        self.requests: list[dict[str, Any]] = []
        self.responses: list[dict[str, Any]] = []

    def install(self, monkeypatch: pytest.MonkeyPatch) -> None:
        capture = self
        original = CognitionEngineRuntime.execute_delegation

        def _wrapped(facade: Any, envelope: dict[str, Any], **kwargs: Any) -> dict[str, Any]:
            capture.requests.append(dict(envelope))
            response = original(facade, envelope, **kwargs)
            capture.responses.append(dict(response))
            return response

        monkeypatch.setattr(
            "cognition.engine.runtime.CognitionEngineRuntime.execute_delegation", _wrapped
        )


# ---------------------------------------------------------------------------
# §9.5 fresh-hub regression guard
# ---------------------------------------------------------------------------


class TestFreshHubIdentityGuard:
    def test_two_fresh_hubs_identical_logical_inputs_identical_identity(
        self, _admission_log: None, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        capture = _EnvelopeCapture()
        capture.install(monkeypatch)

        first_executor = _delegating_executor()
        first = first_executor.execute(_persona_ir(), {"query": QUERY}, _runtime_context())
        assert first.provider_metadata["delegated"] is True

        second_executor = _delegating_executor()
        second = second_executor.execute(_persona_ir(), {"query": QUERY}, _runtime_context())
        assert second.provider_metadata["delegated"] is True

        first_request = capture.requests[0]["payload"]
        second_request = capture.requests[1]["payload"]
        first_identity = first_request["runtime_metadata"]["delegation_identity"]
        second_identity = second_request["runtime_metadata"]["delegation_identity"]
        assert first_identity == second_identity
        assert re.fullmatch(r"[0-9a-f]{64}", first_identity)

        # Identity-stable envelope ids (§9.3): the NATOS delegation envelope
        # id is derivable from the identity, not the wall clock.
        assert capture.requests[0]["id"] == f"delegation-request-{first_identity}"
        assert capture.requests[1]["id"] == f"delegation-request-{second_identity}"
        assert capture.responses[0]["id"] == f"delegation-response-{first_identity}"
        assert capture.responses[1]["id"] == f"delegation-response-{second_identity}"

    def test_guard_is_not_vacuous_across_fresh_hubs(
        self, _admission_log: None, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        capture = _EnvelopeCapture()
        capture.install(monkeypatch)

        first_executor = _delegating_executor()
        first_executor.execute(_persona_ir(), {"query": QUERY}, _runtime_context())

        second_executor = _delegating_executor()
        second_executor.execute(
            _persona_ir(), {"query": QUERY}, _runtime_context(execution_id="exec-s4-2")
        )

        first_identity = capture.requests[0]["payload"]["runtime_metadata"]["delegation_identity"]
        second_identity = capture.requests[1]["payload"]["runtime_metadata"]["delegation_identity"]
        assert first_identity != second_identity  # execution_id is a §9.1 input


# ---------------------------------------------------------------------------
# §9.3 counter ordering through the real bridge
# ---------------------------------------------------------------------------


class TestDelegationCounterOrdering:
    def test_repeat_delegations_ordered_per_execution_context(
        self, _admission_log: None, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        capture = _EnvelopeCapture()
        capture.install(monkeypatch)
        executor = _delegating_executor()
        context = _runtime_context()

        first = executor.execute(_persona_ir(), {"query": QUERY}, context)
        assert first.provider_metadata["delegated"] is True
        second = executor.execute(_persona_ir(), {"query": QUERY}, context)
        assert second.provider_metadata["delegated"] is True

        counters = [
            request["payload"]["runtime_metadata"]["delegation_counter"]
            for request in capture.requests
        ]
        assert counters == [1, 2]  # DR-1: per scena execution, monotonic
        identities = [
            request["payload"]["runtime_metadata"]["delegation_identity"]
            for request in capture.requests
        ]
        assert identities[0] != identities[1]  # counter discriminates repeats
        assert capture.requests[0]["id"] == f"delegation-request-{identities[0]}"
        assert capture.requests[1]["id"] == f"delegation-request-{identities[1]}"

    def test_fresh_execution_context_restarts_counter(
        self, _admission_log: None, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        capture = _EnvelopeCapture()
        capture.install(monkeypatch)
        executor = _delegating_executor()

        executor.execute(_persona_ir(), {"query": QUERY}, _runtime_context())
        executor.execute(_persona_ir(), {"query": QUERY}, _runtime_context())

        counters = [
            request["payload"]["runtime_metadata"]["delegation_counter"]
            for request in capture.requests
        ]
        assert counters == [1, 1]  # fresh context ⇒ fresh counter (DR-1)


# ---------------------------------------------------------------------------
# §9.4 consumers: response replay_metadata echo through the real facade
# ---------------------------------------------------------------------------


class TestResponseReplayMetadataEcho:
    def test_facade_echoes_counter_and_identity_verbatim(
        self, _admission_log: None, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        capture = _EnvelopeCapture()
        capture.install(monkeypatch)
        executor = _delegating_executor()

        result = executor.execute(_persona_ir(), {"query": QUERY}, _runtime_context())
        assert result.provider_metadata["delegated"] is True

        request_payload = capture.requests[-1]["payload"]
        response_payload = capture.responses[-1]["payload"]
        assert response_payload["replay_metadata"] == {
            "delegation_counter": request_payload["runtime_metadata"]["delegation_counter"],
            "delegation_identity": request_payload["runtime_metadata"]["delegation_identity"],
        }

    def test_response_envelope_id_derives_from_echoed_identity(
        self, _admission_log: None, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        capture = _EnvelopeCapture()
        capture.install(monkeypatch)
        executor = _delegating_executor()

        executor.execute(_persona_ir(), {"query": QUERY}, _runtime_context())

        identity = capture.requests[-1]["payload"]["runtime_metadata"]["delegation_identity"]
        assert capture.responses[-1]["id"] == f"delegation-response-{identity}"


# ---------------------------------------------------------------------------
# Output determinism on the identity-bearing path
# ---------------------------------------------------------------------------


class TestDelegatedOutputDeterminism:
    def test_delegated_output_deterministic_across_fresh_hubs(
        self, _admission_log: None
    ) -> None:
        first = _delegating_executor().execute(
            _persona_ir(), {"query": QUERY}, _runtime_context()
        )
        second = _delegating_executor().execute(
            _persona_ir(), {"query": QUERY}, _runtime_context()
        )
        assert first.output == second.output
        assert first.logs == second.logs

    def test_default_green_path_untouched_by_counter_machinery(
        self, _admission_log: None, tmp_path: Any
    ) -> None:
        from chorais.execution.mock_engine import MockProviderBackend, MockProviderRegistry

        backend = MockProviderBackend(response={"text": "in-process-ok"})
        registry = MockProviderRegistry()
        registry.register_backend("openai", backend, identity_version="1.0")
        executor = PersonaExecutor(registry)
        context = _runtime_context()

        # Plain persona (no delegation rules) — in-process path only.
        result = executor.execute(
            PersonaEffectiveIR(
                name="InProcessAnalyst",
                version="1.0.0",
                fields={"provider": StringIR("openai"), "model": StringIR("gpt-4")},
            ),
            {"query": QUERY},
            context,
        )
        assert backend.call_count == 1
        assert result.output == "in-process-ok"
        assert "delegated" not in result.provider_metadata
        metadata = executor._ensure_metadata(context)
        assert "delegation_counter" not in metadata