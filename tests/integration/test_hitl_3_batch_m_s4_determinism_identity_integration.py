"""HITL-3 Batch M — M.4.4 S4 integration validation: D-8 identity over the real bridge.

Integration area of the S4 validation mandate. Proves the ratified D-8
identity lifecycle against the REAL seam chain (Chorais runtime → real
Cognition facade → back), with no mocked bridge components:

- End-to-end carriage: the request's counter/identity pair is echoed verbatim
  into the response replay_metadata (§9.3/§9.4) and survives JSON
  round-tripping (persistence expectation, §9.4).
- §9.5 fresh-hub regression guard, integrated: two fresh executor+hub pairs
  with identical logical inputs produce identical delegation identities and
  identity-derived envelope ids.
- D-7 (replay does not re-delegate): the recorded cognitive result —
  ``raw_output['delegation_response']`` — is a complete recording that
  validates and is consumed through the authoritative dematerialisation path
  with the bridge booby-trapped shut, and is locatable by recomputed identity
  (identity-stable artefact lookup per design §10).
"""

from __future__ import annotations

import json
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
from cognition.delegation import DelegationRequest, DelegationResponse
from cognition.engine.contracts import PersonaModel as EnginePersonaModel
from cognition.engine.runtime import CognitionEngineRuntime
from chorais.natos.execution_identity import compute_delegation_identity
from chorais.runtime.context import ExecutionContext, ProviderContext
from chorais.runtime.persona_executor import PersonaExecutor

ACTOR = "DelegatedAnalyst@1.0.0"
SECOND_ACTOR = "SecondAnalyst@1.0.0"
QUERY = "Summarise the incident"


# ---------------------------------------------------------------------------
# Harness (mirrors the S3 integration harness)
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


def _rules_ir(allowed: tuple[str, ...] = (ACTOR,)) -> MapIR:
    return MapIR(
        entries={
            "max_depth": NumberIR(1),
            "allowed_targets": ListIR(items=[StringIR(t) for t in allowed]),
            "forbidden_targets": ListIR(items=[]),
            "require_explicit": BooleanIR(False),
        }
    )


def _persona_ir(name: str = "DelegatedAnalyst") -> PersonaEffectiveIR:
    allowed = (f"{name}@1.0.0",)
    return PersonaEffectiveIR(
        name=name,
        version="1.0.0",
        fields={"provider": StringIR("openai"), "model": StringIR("gpt-4")},
        governance_metadata={"delegation": _rules_ir(allowed=allowed)},
    )


def _engine_persona_model(actor: str = ACTOR) -> EnginePersonaModel:
    return EnginePersonaModel(
        persona_id=actor,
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
        tmp_path / "admission-s4-integration.md",
    )


def _delegating_executor() -> PersonaExecutor:
    """A fresh executor over a fresh hub with the actor registered (R5)."""
    hub = _DelegationHub()
    hub.personas.register(ACTOR, _engine_persona_model(ACTOR))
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
            capture.requests.append(json.loads(json.dumps(envelope)))
            response = original(facade, envelope, **kwargs)
            capture.responses.append(json.loads(json.dumps(response)))
            return response

        monkeypatch.setattr(
            "cognition.engine.runtime.CognitionEngineRuntime.execute_delegation", _wrapped
        )


# ---------------------------------------------------------------------------
# End-to-end carriage over the real bridge
# ---------------------------------------------------------------------------


class TestEndToEndIdentityCarriage:
    def test_replay_metadata_carries_counter_and_identity(
        self, _admission_log: None, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        capture = _EnvelopeCapture()
        capture.install(monkeypatch)
        executor = _delegating_executor()

        result = executor.execute(_persona_ir(), {"query": QUERY}, _runtime_context())
        assert result.provider_metadata["delegated"] is True

        request = capture.requests[-1]["payload"]
        response = capture.responses[-1]["payload"]
        assert response["replay_metadata"] == {
            "delegation_counter": request["runtime_metadata"]["delegation_counter"],
            "delegation_identity": request["runtime_metadata"]["delegation_identity"],
        }
        assert response["replay_metadata"]["delegation_counter"] == 1
        assert re.fullmatch(r"[0-9a-f]{64}", response["replay_metadata"]["delegation_identity"])

    def test_counter_and_identity_do_not_leak_into_result_metadata(
        self, _admission_log: None, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        capture = _EnvelopeCapture()
        capture.install(monkeypatch)
        executor = _delegating_executor()

        result = executor.execute(_persona_ir(), {"query": QUERY}, _runtime_context())

        assert set(result.provider_metadata) == {
            "provider",
            "model",
            "delegated",
            "delegation_execution_id",
            "actor_reference",
            "requested_provider",
            "requested_model",
        }
        # The counter lives only in the execution context runtime container
        # and the envelope mappings — never in governance or result payloads.
        assert "delegation_counter" not in result.output

    def test_replay_metadata_survives_json_persistence_round_trip(
        self, _admission_log: None, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        # §9.4 persistence expectation: the response recording round-trips
        # through canonical JSON without losing the D-8 pair.
        capture = _EnvelopeCapture()
        capture.install(monkeypatch)
        executor = _delegating_executor()
        executor.execute(_persona_ir(), {"query": QUERY}, _runtime_context())

        response_envelope = capture.responses[-1]
        serialised = json.dumps(response_envelope, sort_keys=True)
        restored = json.loads(serialised)
        payload = DelegationResponse.from_dict(restored["payload"])
        assert payload.replay_metadata["delegation_counter"] == 1
        assert re.fullmatch(r"[0-9a-f]{64}", payload.replay_metadata["delegation_identity"])


# ---------------------------------------------------------------------------
# §9.5 fresh-hub guard, integrated
# ---------------------------------------------------------------------------


class TestFreshHubGuardIntegrated:
    def test_identity_and_envelope_ids_stable_across_fresh_hub_runs(
        self, _admission_log: None, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        capture = _EnvelopeCapture()
        capture.install(monkeypatch)

        first = _delegating_executor().execute(
            _persona_ir(), {"query": QUERY}, _runtime_context()
        )
        second = _delegating_executor().execute(
            _persona_ir(), {"query": QUERY}, _runtime_context()
        )
        assert first.output == second.output

        first_request, second_request = capture.requests[0], capture.requests[1]
        first_identity = first_request["payload"]["runtime_metadata"]["delegation_identity"]
        second_identity = second_request["payload"]["runtime_metadata"]["delegation_identity"]
        assert first_identity == second_identity
        assert first_request["id"] == second_request["id"]
        assert capture.responses[0]["id"] == capture.responses[1]["id"]


# ---------------------------------------------------------------------------
# D-7: replay consumes recorded artefacts and never re-delegates
# ---------------------------------------------------------------------------


class TestReplayConsumesRecordedArtefact:
    def test_recording_validates_without_redelegation(
        self, _admission_log: None, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        capture = _EnvelopeCapture()
        capture.install(monkeypatch)
        executor = _delegating_executor()
        executor.execute(_persona_ir(), {"query": QUERY}, _runtime_context())

        request_envelope = capture.requests[-1]
        response_envelope = capture.responses[-1]

        # Replay consumer: re-materialise the recorded request, then consume
        # the recorded response through the AUTHORITATIVE dematerialisation
        # validation — with the bridge booby-trapped shut (no re-delegation).
        recorded_request = DelegationRequest.from_dict(request_envelope["payload"])

        def _boom(*args: Any, **kwargs: Any) -> Any:
            raise AssertionError("replay must not re-delegate")

        monkeypatch.setattr(
            "cognition.engine.runtime.CognitionEngineRuntime.execute_delegation", _boom
        )
        consumed = PersonaExecutor._dematerialise_delegation_response(
            response_envelope, recorded_request
        )
        assert consumed.execution_id == recorded_request.execution_id
        assert consumed.replay_metadata["delegation_counter"] == 1

    def test_recorded_artefact_locatable_by_recomputed_identity(
        self, _admission_log: None, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        # Identity-stable lookup (design §10): identical logical inputs ⇒
        # identical identity ⇒ the artefact recorded from one run is the
        # artefact a replay of that run resolves.
        capture = _EnvelopeCapture()
        capture.install(monkeypatch)
        executor = _delegating_executor()
        executor.execute(_persona_ir(), {"query": QUERY}, _runtime_context())

        request_envelope = capture.requests[-1]
        payload = request_envelope["payload"]
        recomputed = compute_delegation_identity(
            execution_id=payload["execution_id"],
            stage_id=payload["stage_id"],
            actor_reference=payload["actor_reference"],
            actor_type=payload["actor_type"],
            context_values=payload["context"],
            execution_parameters=payload["execution_parameters"],
            delegation_counter=payload["runtime_metadata"]["delegation_counter"],
        )
        assert recomputed == payload["runtime_metadata"]["delegation_identity"]
        assert request_envelope["id"] == f"delegation-request-{recomputed}"
        assert (
            capture.responses[-1]["payload"]["replay_metadata"]["delegation_identity"]
            == recomputed
        )

    def test_provider_response_records_delegation_artefact(
        self, _admission_log: None
    ) -> None:
        # The Chorais-side recording (persisted by Chorais per design §10):
        # the ProviderResponse raw_output carries the complete delegation
        # response dict including the D-8 pair.
        executor = _delegating_executor()
        context = _runtime_context()
        request = executor._build_delegation_request(
            persona_ir=_persona_ir(),
            actor_reference=ACTOR,
            provider_name="openai",
            model_name="gpt-4",
            request_payload={
                "persona": {"name": "DelegatedAnalyst", "version": "1.0.0"},
                "input": QUERY,
                "memory": [],
                "provider_config": {},
                "context": {},
            },
            context=context,
        )
        envelope = executor._materialise_delegation_request(request)
        response_envelope = executor._invoke_cognition_delegation(envelope)
        response = executor._dematerialise_delegation_response(response_envelope, request)
        provider_response = executor._delegation_provider_response(response, "openai", "gpt-4")

        recording = provider_response.raw_output["delegation_response"]
        assert recording["replay_metadata"]["delegation_counter"] == 1
        assert (
            recording["replay_metadata"]["delegation_identity"]
            == request.runtime_metadata["delegation_identity"]
        )
        assert recording["execution_id"] == request.execution_id


# ---------------------------------------------------------------------------
# Counter scoping across sequential persona executions (scena-like reuse)
# ---------------------------------------------------------------------------


class TestCounterScopingSequentialExecutions:
    def test_shared_context_counters_advance_across_personas(
        self, _admission_log: None, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        # Per DR-1 the counter scope is per scena execution: one shared
        # execution context across sequential persona nodes advances the
        # counter 1, 2 (no cluster fan-out involved).
        capture = _EnvelopeCapture()
        capture.install(monkeypatch)
        hub = _DelegationHub()
        hub.personas.register(ACTOR, _engine_persona_model(ACTOR))
        hub.personas.register(SECOND_ACTOR, _engine_persona_model(SECOND_ACTOR))
        executor = _executor(hub)
        context = _runtime_context()

        first = executor.execute(_persona_ir(ACTOR.split("@")[0]), {"query": QUERY}, context)
        second = executor.execute(
            _persona_ir(SECOND_ACTOR.split("@")[0]), {"query": QUERY}, context
        )
        assert first.provider_metadata["delegated"] is True
        assert second.provider_metadata["delegated"] is True

        counters = [
            request["payload"]["runtime_metadata"]["delegation_counter"]
            for request in capture.requests
        ]
        assert counters == [1, 2]