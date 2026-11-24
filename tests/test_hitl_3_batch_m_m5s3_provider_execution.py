"""HITL-3 Batch M — M.5.3 validation: provider execution wiring.

Validation area of the M.5.3 mandate. Proves the authorised delegated path is
provider-backed through the EXISTING host authority surfaces (DP-1, AC-1..12):

- AC-1: a valid persona produces a REAL provider-mediated response through
  the full chain Persona -> Request Assembly -> Host Execution Path
  (``invoke_provider``) -> Provider Runtime -> EBA-P return path -> Chorais.
  The deterministic harness backend emits a distinguishable transformation —
  not a fabricated/echoed/placeholder output.
- AC-2/AC-3/AC-4: single execution, transport and request-construction
  authority. The engine constructs requests and interprets responses; the
  host executes providers through ``invoke_provider`` (routing, retry and
  fallback remain host-owned); the in-process adapter authority is untouched.
- AC-5: CR-08 governance carriage — the ungoverned path refuses to execute.
- AC-6/AC-7/AC-8: D-8 identity carriage, D-7 replay-metadata echo and the
  canonical query lineage survive the full round trip.
- AC-9: representative standard-library personas (analyst, creative,
  strategist) execute end-to-end through the new path.
- AC-10/AC-11: no ownership drift, no new architecture — the transport
  delegates to the pre-existing ``invoke_provider`` runtime and the S1
  import-direction freeze is untouched (cognition never imports chorais).

D-M5.3 rulings applied: D-M5.3-1 (one behaviour — the authorised delegated
path always invokes the provider path), D-M5.3-2/3 (transport consumes
``invoke_provider``; plain-callable artefact->response-dict contract),
D-M5.3-4 (recorded response shape, raw_output carriage deferred),
D-M5.3-5 (identity/replay echo drift check BEFORE execution, loud failure).
"""

from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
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
from cognition.delegation import ActorType, DelegationRequest
from cognition.engine.contracts import PersonaModel as EnginePersonaModel
from cognition.engine.runtime import CognitionEngineRuntime
from chorais.natos.execution_identity import compute_delegation_identity
from chorais.providers.adapter import ProviderResponse
from chorais.runtime.context import ExecutionContext, ProviderContext
from chorais.runtime.errors import PersonaExecutionError
from chorais.runtime.persona_executor import PersonaExecutor

REPO_ROOT = Path(__file__).resolve().parents[1]

ACTOR = "DelegatedAnalyst@1.0.0"
QUERY = "Summarise the incident"
EXECUTION_ID = "exec-m5s3-1"
GOVERNANCE = {
    "governanceId": "gov-m5s3",
    "governance_schema_version": "chorais-governance:1.0.0",
    "provider_allowlist": ["openai"],
}


# ---------------------------------------------------------------------------
# Harness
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
    """New-protocol deterministic backend (AC-1 evidence surface).

    Conforms to the runtime ``ProviderBackend`` protocol so the delegated
    path's host-owned provider execution (``invoke_provider``) resolves it
    through the hub providers registry. Output is a distinguishable
    deterministic transformation of the request — NOT a prompt echo, a
    fabricated response or a deterministic placeholder (AC-1).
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


class _AbsentProvidersRegistry:
    """Providers registry with NO backends (provider-absence scenarios)."""

    def get(self, name: str) -> Any:
        raise KeyError(name)

    def get_capabilities(self, name: str) -> Any:
        raise KeyError(name)


class _DelegationHub:
    """Duck-typed hub: R5 persona resolution + runtime providers registry."""

    def __init__(self, providers_backend: Any = None) -> None:
        self.personas = _PersonasRegistryStub()
        self.runtime_backend = providers_backend or _RuntimeProviderBackend()
        self.providers = _ProvidersRegistryStub(self.runtime_backend)

    def get_provider(self, name: str) -> Any:
        raise KeyError(name)

    def get_registry(self, name: str) -> Any:
        if name == "personas":
            return self.personas
        raise KeyError(name)


def _delegation_rules_ir(actor: str = ACTOR) -> MapIR:
    return MapIR(
        entries={
            "max_depth": NumberIR(1),
            "allowed_targets": ListIR(items=[StringIR(actor)]),
            "forbidden_targets": ListIR(items=[]),
            "require_explicit": BooleanIR(False),
        }
    )


def _persona_ir(name: str = "DelegatedAnalyst", model: str = "gpt-4") -> PersonaEffectiveIR:
    return PersonaEffectiveIR(
        name=name,
        version="1.0.0",
        fields={"provider": StringIR("openai"), "model": StringIR(model)},
        governance_metadata={"delegation": _delegation_rules_ir(f"{name}@1.0.0")},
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
        "request_id": "req-m5s3",
        "timestamp": datetime.now(timezone.utc),
        "persona_id": ACTOR,
        "cluster_id": None,
        "assembly_id": None,
        "execution_id": EXECUTION_ID,
        "trace_id": "trace-m5s3-1",
        "provider_context": ProviderContext(),
        "metadata": {"governanceMetadata": dict(GOVERNANCE)},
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
        tmp_path / "admission-m5s3.md",
    )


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


def _materialised_request(
    *,
    actor: str = ACTOR,
    governance_metadata: Any = None,
    counter: int = 1,
) -> Any:
    """A host-materialised delegation request with the D-8 pair assigned."""
    execution_parameters = {
        "temperature": 0.0,
        "max_tokens": 512,
        "requested_provider": "openai",
        "requested_model": "gpt-4",
    }
    identity = compute_delegation_identity(
        execution_id=EXECUTION_ID,
        stage_id="persona",
        actor_reference=actor,
        actor_type=ActorType.PERSONA.value,
        context_values={},
        execution_parameters=execution_parameters,
        delegation_counter=counter,
    )
    return DelegationRequest(
        execution_id=EXECUTION_ID,
        stage_id="persona",
        actor_reference=actor,
        actor_type=ActorType.PERSONA,
        query=QUERY,
        context={},
        runtime_metadata={
            "provider": "openai",
            "model": "gpt-4",
            "delegation_counter": counter,
            "delegation_identity": identity,
        },
        governance_metadata=(
            governance_metadata
            if governance_metadata is not None
            else {"governance_contract": dict(GOVERNANCE)}
        ),
        memory_references=[],
        execution_parameters=execution_parameters,
    )


# ---------------------------------------------------------------------------
# Unit: transport contract, CR-08 gate, drift gates, response interpretation
# ---------------------------------------------------------------------------


class TestProviderTransportUnit:
    # Supersession (applied ECOS-D:5, 2026-10-21, per AD-ECOS-D-5-CS-01):
    # the delegated-provider execution mechanism moved from
    # PersonaExecutor._delegated_provider_execution to
    # chorais.runtime.delegated_provider.execute_delegated_provider_request
    # (single shared substrate — host path and CLI Mode B transport execute
    # ONE mechanism). The invoke_provider injection point for the delegated
    # path therefore moved to chorais.runtime.delegated_provider.invoke_provider;
    # all delegated-path patches in this class target that module. The host
    # path pins require_governance_carriage=True (CR-08 unchanged).
    def _artefact(self, hub: Any, request: Any) -> dict[str, Any]:
        envelope = PersonaExecutor._materialise_delegation_request(request)
        return CognitionEngineRuntime().assemble_provider_request(
            envelope.to_dict(), repo_root=REPO_ROOT, runtime_hub=hub
        )

    def test_transport_builds_canonical_provider_request(
        self, _admission_log: None, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        hub = _DelegationHub()
        hub.personas.register(ACTOR, _engine_persona_model())
        request = _materialised_request()
        artefact = self._artefact(hub, request)
        context = _runtime_context()
        executor = _executor(hub)
        transport = executor._build_delegation_provider_transport(
            provider_name="openai",
            model_name="gpt-4",
            request=request,
            context=context,
        )

        captured: dict[str, Any] = {}

        def _spy(ctx: Any, provider: str, provider_request: dict[str, Any]) -> ProviderResponse:
            captured["context"] = ctx
            captured["provider"] = provider
            captured["request"] = provider_request
            return ProviderResponse(
                provider_name="openai",
                model_name="gpt-4",
                output_text="PROVIDER OUTPUT",
                raw_output={"usage": {"prompt_tokens": 7, "completion_tokens": 3}},
                metadata={"deterministic": True},
            )

        monkeypatch.setattr("chorais.runtime.delegated_provider.invoke_provider", _spy)
        result = transport(artefact)

        # DP-1/AC-4: the transport delegates to the single provider authority.
        assert captured["provider"] == "openai"
        assert captured["context"] is context
        provider_request = captured["request"]
        assert provider_request["prompt"] == artefact["signal"]["text"]
        assert provider_request["model"] == "gpt-4"
        assert provider_request["provider_config"] == {"temperature": 0.0, "max_tokens": 512}
        # Delegation carriage into the provider runtime (AC-5/AC-6/AC-8).
        carriage = provider_request["metadata"]
        assert carriage["delegation_execution_id"] == EXECUTION_ID
        assert carriage["actor_reference"] == ACTOR
        assert carriage["actor_type"] == "persona"
        assert carriage["delegation_counter"] == request.runtime_metadata["delegation_counter"]
        assert carriage["delegation_identity"] == request.runtime_metadata["delegation_identity"]
        assert carriage["query"] == QUERY
        assert carriage["governance_contract"]["governance_schema_version"] == (
            "chorais-governance:1.0.0"
        )
        # No provider_allowlist override — the context gate stays authoritative.
        assert "provider_allowlist" not in carriage
        # D-M5.3-3: the returned dict mirrors the canonical ProviderResponse.
        assert result == {
            "provider_name": "openai",
            "model_name": "gpt-4",
            "output_text": "PROVIDER OUTPUT",
            "raw_output": {"usage": {"prompt_tokens": 7, "completion_tokens": 3}},
            "metadata": {"deterministic": True},
        }

    def test_transport_response_is_isolated_from_provider_response(
        self, _admission_log: None, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        hub = _DelegationHub()
        hub.personas.register(ACTOR, _engine_persona_model())
        request = _materialised_request()
        artefact = self._artefact(hub, request)
        executor = _executor(hub)
        transport = executor._build_delegation_provider_transport(
            provider_name="openai",
            model_name="gpt-4",
            request=request,
            context=_runtime_context(),
        )
        response = ProviderResponse(
            provider_name="openai",
            model_name="gpt-4",
            output_text="OUT",
            raw_output={"k": [1]},
            metadata={"m": {"inner": 1}},
        )
        monkeypatch.setattr(
            "chorais.runtime.delegated_provider.invoke_provider", lambda *a, **k: response
        )
        result = transport(artefact)

        # deepcopy isolation (D-M5.3-3): mutating the source response must
        # not mutate the returned carriage.
        response.raw_output["k"].append(2)
        response.metadata["m"]["inner"] = 99
        assert result["raw_output"] == {"k": [1]}
        assert result["metadata"] == {"m": {"inner": 1}}

    def test_cr08_gate_refuses_ungoverned_artefact_before_execution(
        self, _admission_log: None, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        hub = _DelegationHub()
        hub.personas.register(ACTOR, _engine_persona_model())
        # No authored governance contract on the request -> ungoverned artefact.
        request = _materialised_request(governance_metadata={})
        artefact = self._artefact(hub, request)
        executor = _executor(hub)
        transport = executor._build_delegation_provider_transport(
            provider_name="openai",
            model_name="gpt-4",
            request=request,
            context=_runtime_context(),
        )

        def _must_not_execute(*args: Any, **kwargs: Any) -> ProviderResponse:
            raise AssertionError("ungoverned delegated execution must not reach the provider")

        monkeypatch.setattr(
            "chorais.runtime.delegated_provider.invoke_provider", _must_not_execute
        )
        with pytest.raises(ValueError, match="CR-08"):
            transport(artefact)

    def test_routing_drift_fails_loudly_before_execution(
        self, _admission_log: None, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        hub = _DelegationHub()
        hub.personas.register(ACTOR, _engine_persona_model())
        request = _materialised_request()
        artefact = self._artefact(hub, request)
        artefact["provider_name"] = "other-provider"
        executor = _executor(hub)
        transport = executor._build_delegation_provider_transport(
            provider_name="openai",
            model_name="gpt-4",
            request=request,
            context=_runtime_context(),
        )

        def _must_not_execute(*args: Any, **kwargs: Any) -> ProviderResponse:
            raise AssertionError("routing drift must not reach the provider")

        monkeypatch.setattr(
            "chorais.runtime.delegated_provider.invoke_provider", _must_not_execute
        )
        with pytest.raises(ValueError, match="routing drift"):
            transport(artefact)

    def test_replay_echo_drift_fails_loudly_before_execution(
        self, _admission_log: None, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        hub = _DelegationHub()
        hub.personas.register(ACTOR, _engine_persona_model())
        request = _materialised_request()
        artefact = self._artefact(hub, request)
        artefact["metadata"]["replay_metadata"] = {
            "delegation_counter": 99,
            "delegation_identity": "0" * 64,
        }
        executor = _executor(hub)
        transport = executor._build_delegation_provider_transport(
            provider_name="openai",
            model_name="gpt-4",
            request=request,
            context=_runtime_context(),
        )

        def _must_not_execute(*args: Any, **kwargs: Any) -> ProviderResponse:
            raise AssertionError("echo drift must not reach the provider")

        monkeypatch.setattr(
            "chorais.runtime.delegated_provider.invoke_provider", _must_not_execute
        )
        with pytest.raises(ValueError, match="replay drift"):
            transport(artefact)


class TestResponseInterpretationUnit:
    def test_valid_response_interprets_to_contract_outputs(self) -> None:
        outputs = CognitionEngineRuntime._interpret_provider_response(
            {
                "provider_name": "openai",
                "model_name": "gpt-4",
                "output_text": "MODEL ANSWER",
                "raw_output": {"usage": {}},
                "metadata": {"deterministic": True},
            }
        )
        # D-M5.3-4: recorded response shape; raw_output carriage deferred.
        assert outputs == {
            "output": "MODEL ANSWER",
            "provider": {
                "provider_name": "openai",
                "model_name": "gpt-4",
                "metadata": {"deterministic": True},
            },
        }
        assert "raw_output" not in outputs["provider"]

    def test_non_mapping_response_fails_loudly(self) -> None:
        with pytest.raises(TypeError, match="provider response must be a mapping"):
            CognitionEngineRuntime._interpret_provider_response("nope")

    def test_missing_or_empty_provider_name_fails_loudly(self) -> None:
        with pytest.raises(ValueError, match="non-empty string provider_name"):
            CognitionEngineRuntime._interpret_provider_response(
                {"output_text": "text", "model_name": None}
            )
        with pytest.raises(ValueError, match="non-empty string provider_name"):
            CognitionEngineRuntime._interpret_provider_response(
                {"provider_name": "  ", "output_text": "text", "model_name": None}
            )

    def test_non_string_output_text_fails_loudly(self) -> None:
        with pytest.raises(ValueError, match="string output_text"):
            CognitionEngineRuntime._interpret_provider_response(
                {"provider_name": "openai", "output_text": 123}
            )

    def test_non_string_model_name_fails_loudly(self) -> None:
        with pytest.raises(ValueError, match="string or None"):
            CognitionEngineRuntime._interpret_provider_response(
                {"provider_name": "openai", "output_text": "text", "model_name": 7}
            )


# ---------------------------------------------------------------------------
# Golden: provider-backed delegated execution end to end
# ---------------------------------------------------------------------------


class TestGoldenProviderBackedDelegation:
    def test_full_chain_returns_real_provider_mediated_response(
        self, _admission_log: None, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        capture = _EnvelopeCapture()
        capture.install(monkeypatch)
        hub = _DelegationHub()
        hub.personas.register(ACTOR, _engine_persona_model())
        executor = _executor(hub)

        result = executor.execute(_persona_ir(), {"query": QUERY}, _runtime_context())

        # AC-1: the full chain produced a real provider-mediated response.
        assert result.provider_metadata["delegated"] is True
        assert result.output.startswith("PROVIDER_EXECUTED::gpt-4::")
        assert hub.runtime_backend.call_count == 1
        # AC-8: the canonical query lineage reached the provider prompt.
        assert QUERY in hub.runtime_backend.calls[0]["prompt"]
        request_payload = capture.requests[-1]["payload"]
        # AC-6: the host-assigned D-8 pair travelled into provider execution.
        call_metadata = hub.runtime_backend.calls[0]["metadata"]
        assert call_metadata["delegation_counter"] == (
            request_payload["runtime_metadata"]["delegation_counter"]
        )
        assert call_metadata["delegation_identity"] == (
            request_payload["runtime_metadata"]["delegation_identity"]
        )
        # AC-7/D-8: the response echoes the pair verbatim (D-M5.3-4 shape).
        response_payload = capture.responses[-1]["payload"]
        assert response_payload["replay_metadata"] == {
            "delegation_counter": request_payload["runtime_metadata"]["delegation_counter"],
            "delegation_identity": request_payload["runtime_metadata"]["delegation_identity"],
        }
        assert response_payload["outputs"]["provider"]["provider_name"] == "openai"
        assert response_payload["outputs"]["output"] == result.output

    def test_delegated_execution_records_host_provider_info(
        self, _admission_log: None
    ) -> None:
        hub = _DelegationHub()
        hub.personas.register(ACTOR, _engine_persona_model())
        executor = _executor(hub)
        context = _runtime_context()

        result = executor.execute(_persona_ir(), {"query": QUERY}, context)

        assert result.provider_metadata["delegated"] is True
        # AC-2/AC-3: provider_info is written by the host authority
        # (``invoke_provider``) — proof the delegated execution ran the
        # host-owned provider runtime, not an engine-managed transport.
        assert context.provider_info["provider"] == "openai"
        assert context.provider_info["model"] == "gpt-4"
        assert context.provider_info["last_response_metadata"] == {"deterministic": True}

    def test_in_process_adapter_authority_untouched_by_delegation(
        self, _admission_log: None
    ) -> None:
        hub = _DelegationHub()
        hub.personas.register(ACTOR, _engine_persona_model())
        executor = _executor(hub)

        # AC-2: the delegated path must not exercise the in-process adapter
        # authority (``invoke_provider_backend``) — booby-trap it shut.
        def _must_not_run(*args: Any, **kwargs: Any) -> Any:
            raise AssertionError("delegated path must not use the in-process adapter authority")

        with patch(
            "chorais.runtime.persona_executor.invoke_provider_backend", _must_not_run
        ):
            result = executor.execute(_persona_ir(), {"query": QUERY}, _runtime_context())

        assert result.provider_metadata["delegated"] is True
        assert hub.runtime_backend.call_count == 1

    def test_response_envelope_deterministic_for_fixed_inputs(
        self, _admission_log: None, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        capture = _EnvelopeCapture()
        capture.install(monkeypatch)
        first_hub = _DelegationHub()
        first_hub.personas.register(ACTOR, _engine_persona_model())
        first_executor = _executor(first_hub)
        first_executor.execute(_persona_ir(), {"query": QUERY}, _runtime_context())
        second_hub = _DelegationHub()
        second_hub.personas.register(ACTOR, _engine_persona_model())
        second_executor = _executor(second_hub)
        second_executor.execute(_persona_ir(), {"query": QUERY}, _runtime_context())

        first_envelope = capture.responses[0]
        second_envelope = capture.responses[1]
        # D-8/D-7: identical inputs produce identical bridge identities and
        # replay artefacts — envelope id, trace hash and payload are stable
        # regardless of execution time (created_at wall-clock excluded).
        assert first_envelope["id"] == second_envelope["id"]
        assert first_envelope["trace_hash"] == second_envelope["trace_hash"]
        assert first_envelope["payload"] == second_envelope["payload"]

    @pytest.mark.parametrize("stdlib_persona", ["analyst", "creative", "strategist"])
    def test_stdlib_personas_execute_end_to_end(
        self, _admission_log: None, stdlib_persona: str
    ) -> None:
        # AC-9: representative standard-library personas materialise through
        # the stdlib resolver (empty hub personas -> stdlib fallback) and
        # execute end to end through the provider-backed delegated path.
        hub = _DelegationHub()
        executor = _executor(hub)
        result = executor.execute(
            _persona_ir(name=stdlib_persona), {"query": QUERY}, _runtime_context()
        )

        assert result.provider_metadata["delegated"] is True
        assert result.provider_metadata["actor_reference"] == f"{stdlib_persona}@1.0.0"
        assert result.output.startswith("PROVIDER_EXECUTED::gpt-4::")
        assert hub.runtime_backend.call_count == 1
        assert QUERY in hub.runtime_backend.calls[0]["prompt"]


# ---------------------------------------------------------------------------
# Mode B: the transport-less stub path is unchanged
# ---------------------------------------------------------------------------


class TestModeBStubPath:
    def test_transportless_delegation_keeps_prompt_producing_stub(
        self, _admission_log: None
    ) -> None:
        hub = _DelegationHub()
        hub.personas.register(ACTOR, _engine_persona_model())
        request = _materialised_request()
        envelope = PersonaExecutor._materialise_delegation_request(request)

        response_envelope = CognitionEngineRuntime().execute_delegation(
            envelope.to_dict(), repo_root=REPO_ROOT, runtime_hub=hub
        )

        payload = response_envelope["payload"]
        # Mode B / stub marker: the prompt-producing persona execution output
        # (selected-output payload), not a provider interpretation. The
        # hub-registered engine model keeps its registered persona_id.
        assert "selected_output" in payload["outputs"]
        assert payload["outputs"]["selected_persona_id"] == ACTOR
        # D-8 echo unchanged on the stub path.
        assert payload["replay_metadata"] == {
            "delegation_counter": request.runtime_metadata["delegation_counter"],
            "delegation_identity": request.runtime_metadata["delegation_identity"],
        }
        # No provider execution occurred (no transport was passed).
        assert hub.runtime_backend.call_count == 0


# ---------------------------------------------------------------------------
# Dark: provider absence, backend failure, malformed responses, CR-08
# ---------------------------------------------------------------------------


class TestDarkProviderExecution:
    def test_provider_absence_fails_loudly(
        self, _admission_log: None, tmp_path: Any
    ) -> None:
        hub = _DelegationHub()
        hub.personas.register(ACTOR, _engine_persona_model())
        hub.providers = _AbsentProvidersRegistry()
        executor = _executor(hub)

        with pytest.raises(PersonaExecutionError, match="Cognition delegation failed") as excinfo:
            executor.execute(_persona_ir(), {"query": QUERY}, _runtime_context())
        assert excinfo.value.__cause__ is not None

    def test_backend_failure_surfaces_loudly(
        self, _admission_log: None, tmp_path: Any
    ) -> None:
        class _FailingBackend:
            def capabilities(self) -> Any:
                from chorais.providers.models import ProviderBackendCapabilities

                return ProviderBackendCapabilities()

            def invoke(self, request: Any) -> Any:
                raise RuntimeError("provider exploded")

        hub = _DelegationHub(providers_backend=_FailingBackend())
        hub.personas.register(ACTOR, _engine_persona_model())
        executor = _executor(hub)

        with pytest.raises(PersonaExecutionError, match="Cognition delegation failed") as excinfo:
            executor.execute(_persona_ir(), {"query": QUERY}, _runtime_context())
        assert excinfo.value.__cause__ is not None

    def test_malformed_provider_response_fails_loudly(
        self, _admission_log: None, tmp_path: Any
    ) -> None:
        class _DictReturningBackend:
            """Backend violating the typed contract (strict_response gate)."""

            def capabilities(self) -> Any:
                from chorais.providers.models import ProviderBackendCapabilities

                return ProviderBackendCapabilities()

            def invoke(self, request: Any) -> Any:
                return {"output": "not-a-ProviderResponse"}

        hub = _DelegationHub(providers_backend=_DictReturningBackend())
        hub.personas.register(ACTOR, _engine_persona_model())
        executor = _executor(hub)

        with pytest.raises(PersonaExecutionError, match="Cognition delegation failed") as excinfo:
            executor.execute(_persona_ir(), {"query": QUERY}, _runtime_context())
        assert excinfo.value.__cause__ is not None

    def test_ungoverned_context_refuses_delegated_provider_execution(
        self, _admission_log: None
    ) -> None:
        hub = _DelegationHub()
        hub.personas.register(ACTOR, _engine_persona_model())
        executor = _executor(hub)
        # CR-08 (tranche-critical): an ungoverned execution context carries no
        # governance contract into the artefact — the delegated provider path
        # must refuse to execute (the ungoverned-default path never becomes
        # the operational execution path).
        ungoverned = _runtime_context(metadata={})

        with pytest.raises(PersonaExecutionError, match="refusing to execute ungoverned"):
            executor.execute(_persona_ir(), {"query": QUERY}, ungoverned)

        assert hub.runtime_backend.call_count == 0

    def test_governance_allowlist_mismatch_blocks_before_provider(
        self, _admission_log: None
    ) -> None:
        hub = _DelegationHub()
        hub.personas.register(ACTOR, _engine_persona_model())
        executor = _executor(hub)
        blocked = _runtime_context(
            metadata={
                "governanceMetadata": {
                    "governanceId": "gov-m5s3",
                    "governance_schema_version": "chorais-governance:1.0.0",
                    "provider_allowlist": ["other-provider"],
                }
            }
        )

        from chorais.runtime.errors import PersonaProviderError

        with pytest.raises(PersonaProviderError, match="admission gate blocked"):
            executor.execute(_persona_ir(), {"query": QUERY}, blocked)

        assert hub.runtime_backend.call_count == 0