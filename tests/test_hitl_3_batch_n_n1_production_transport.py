"""HITL-3 Batch N — N1 production transport materialisation validation.

Work session N.6, work unit N1 (Production Transport Materialisation).
Authority: charter N1 (session-log.md §4 L93) + A3 "Production transport
wiring APPROVED" (session-log.md §5 L206–207) + A2 binding context.

Validates the production instantiation of the M.5.3-ratified real-Ollama
pattern (chorais/chorais/providers/ollama_runtime_transport.py) across the
sole provider execution authority (``invoke_provider``), the governance
carriage chain (N2 ingress writer → CR-08 → X.9), and a LIVE delegated
crossing against the real remote provider under the AC-1 posture (remote
endpoint, never localhost):

- transport contract: the ratified pattern carriage (``stream:false``,
  ``think:false``, ``num_predict`` budget) is applied at transport level and
  the backend payload shape is unchanged;
- registration: the configuration-driven factory/registration helper produces
  a conformant backend resolvable through the REAL ``ProviderRegistry`` and
  ``ProviderExecutionRuntime`` (the production resolution seam);
- delegated golden: a governed, delegation-authorised persona executes
  end-to-end through the productised chain with governance carriage captured
  at the backend request (Batch M AC-1 mirror, deterministic);
- budget carriage: ``provider_config.max_tokens`` reaches the wire as
  ``num_predict`` verbatim;
- dark: ungoverned delegated execution refuses loudly (CR-08) with zero
  transport calls; X.9 allowlist blocks before any provider call; missing
  backend registration fails loudly; transport failures are loud (never
  fabricated output); the unwired default backend still refuses loudly
  (Activation Default OFF preserved);
- live: one real delegated crossing through the production transport against
  the remote endpoint (gated on reachability; an unreachable endpoint is
  recorded as a skipped live test with the evidence gap disclosed in the
  structured evidence artefact — never fabricated).

Deterministic tests inject the poster (stub-mixin-class precedent,
N-S5); only the live test performs real network I/O.
"""

from __future__ import annotations

import urllib.request
from datetime import datetime, timezone
from typing import Any
from unittest.mock import patch

import pytest
from chord.ir.types import BooleanIR, ListIR, MapIR, NumberIR, PersonaEffectiveIR, StringIR
from cognition.engine.contracts import PersonaModel as EnginePersonaModel
from chorais.execution.provider.execution_runtime import ProviderExecutionRuntime
from chorais.execution.admission_contract import ADMISSION_AUTHORIZATION_CODE
from chorais.execution.admission_runtime import (
    begin_admission_trace_collection,
    end_admission_trace_collection,
    get_admission_trace_snapshot,
)
from chorais.governance_metadata_family import CANONICAL_GOVERNANCE_SCHEMA_VERSION
from chorais.provider.backend.interface import assert_provider_backend_conformance
from chorais.providers.ollama_llm import OllamaLLMProviderBackend
from chorais.providers.ollama_runtime_transport import (
    OllamaHTTPTransport,
    build_ollama_provider_backend,
    register_ollama_production_provider,
)
from chorais.providers.registry import ProviderRegistry
from chorais.runtime.context import ExecutionContext, ProviderContext
from chorais.runtime.errors import PersonaExecutionError, TypedProviderError
from chorais.runtime.persona_executor import PersonaExecutor

ACTOR = "TransportAnalyst@1.0.0"
QUERY = "Summarise the incident for the operator"
GOV_ID = "gov-n1-production-transport"
PROVIDER = "ollama"
MODEL = "gemma4:12b"
# Deterministic endpoint — NEVER contacted (posters are injected).
INERT_ENDPOINT = "http://ollama.invalid"
# Live endpoint (AC-1 posture: remote, never localhost; Batch M §21.7).
LIVE_ENDPOINT = "http://192.168.68.86:11434"
LIVE_MODEL = "gemma4:12b"


# ---------------------------------------------------------------------------
# Harness — mirrors tests/test_hitl_3_batch_n_n2_governance_ingress.py
# (Batch M S3 golden harness precedent)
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


class _RecordingProductionBackend:
    """Capture wrapper (Batch M corpus-evidence precedent): records the
    ProviderRequest received at the backend and the response returned, then
    delegates to the real production backend. Recording only — no behavioural
    change (D-M5.3 semantics are exercised through the inner backend)."""

    def __init__(self, inner: Any) -> None:
        self._inner = inner
        self.requests: list[dict[str, Any]] = []
        self.responses: list[dict[str, Any]] = []

    def capabilities(self) -> Any:
        return self._inner.capabilities()

    def invoke(self, request: Any) -> Any:
        self.requests.append(
            {
                "provider_name": request.provider_name,
                "model_name": request.model_name,
                "parameters": dict(request.parameters),
                "metadata": dict(request.metadata),
                "signal_metadata": dict(request.signal.metadata),
            }
        )
        response = self._inner.invoke(request)
        self.responses.append(
            {
                "output_text": response.output_text,
                "raw_output": dict(response.raw_output),
                "metadata": dict(response.metadata),
            }
        )
        return response


class _RecordingNetworkTransport(OllamaHTTPTransport):
    """Live-transport capture: records the exact wire body, then performs the
    real POST via the default poster (no duplicated network logic)."""

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
        self.wire_bodies: list[dict[str, Any]] = []

    def _post_generate(self, body: dict[str, Any]) -> dict[str, Any]:
        self.wire_bodies.append(body)
        return super()._post_generate(body)


def _deterministic_poster() -> tuple[list[dict[str, Any]], Any]:
    calls: list[dict[str, Any]] = []

    def _poster(body: dict[str, Any]) -> dict[str, Any]:
        calls.append(body)
        return {
            "model": body.get("model"),
            "response": (
                f"OLLAMA_RUNTIME::{body.get('model')}::"
                f"{len(body.get('prompt', ''))} chars"
            ),
            "done_reason": "stop",
            "prompt_eval_count": 11,
            "eval_count": 42,
        }

    return calls, _poster


class _DelegationHub:
    def __init__(self, providers_registry: Any) -> None:
        self.personas = _PersonasRegistryStub()
        self.providers = providers_registry

    def get_provider(self, name: str) -> Any:
        raise KeyError(name)

    def get_registry(self, name: str) -> Any:
        if name == "personas":
            return self.personas
        raise KeyError(name)


def _delegation_rules_ir(actor: str) -> MapIR:
    return MapIR(
        entries={
            "max_depth": NumberIR(1),
            "allowed_targets": ListIR(items=[StringIR(actor)]),
            "forbidden_targets": ListIR(items=[]),
            "require_explicit": BooleanIR(False),
        }
    )


def _governed_persona_ir(*, max_tokens: int | None = None) -> PersonaEffectiveIR:
    """Delegation-authorised persona; decoration carries the governed envelope
    with the production provider allowlisted."""
    fields: dict[str, Any] = {"provider": StringIR(PROVIDER), "model": StringIR(MODEL)}
    if max_tokens is not None:
        # F-1 budget resolution: persona-field budget is an authoritative
        # source (persona_executor.py L1316–1322).
        fields["max_tokens"] = NumberIR(max_tokens)
    return PersonaEffectiveIR(
        name="TransportAnalyst",
        version="1.0.0",
        fields=fields,
        governance_metadata={
            "delegation": _delegation_rules_ir(ACTOR),
            "governanceId": StringIR(GOV_ID),
            "governance_schema_version": StringIR(CANONICAL_GOVERNANCE_SCHEMA_VERSION),
            "provider_allowlist": ListIR(items=[StringIR(PROVIDER)]),
        },
    )


def _schemaless_delegated_persona_ir() -> PersonaEffectiveIR:
    """Delegation-authorised but without an authoritative schema (CR-08 case)."""
    return PersonaEffectiveIR(
        name="SchemalessTransport",
        version="1.0.0",
        fields={"provider": StringIR(PROVIDER), "model": StringIR(MODEL)},
        governance_metadata={"delegation": _delegation_rules_ir("SchemalessTransport@1.0.0")},
    )


def _blocked_allowlist_persona_ir() -> PersonaEffectiveIR:
    return PersonaEffectiveIR(
        name="RestrictedTransport",
        version="1.0.0",
        fields={"provider": StringIR(PROVIDER), "model": StringIR(MODEL)},
        governance_metadata={
            "delegation": _delegation_rules_ir("RestrictedTransport@1.0.0"),
            "governanceId": StringIR("gov-n1-restricted"),
            "governance_schema_version": StringIR(CANONICAL_GOVERNANCE_SCHEMA_VERSION),
            "provider_allowlist": ListIR(items=[StringIR("other-provider")]),
        },
    )


def _engine_persona_model(persona_id: str = ACTOR) -> EnginePersonaModel:
    return EnginePersonaModel(
        persona_id=persona_id,
        version="1.0.0",
        cognition={"role": "analyst"},
        config={"temperature": 0.2},
    )


def _runtime_context(**overrides: Any) -> ExecutionContext:
    """Production-gap context: no governance metadata authored."""
    fields: dict[str, Any] = {
        "request_id": "req-n1",
        "timestamp": datetime.now(timezone.utc),
        "persona_id": ACTOR,
        "cluster_id": None,
        "assembly_id": None,
        "execution_id": "exec-n1-1",
        "trace_id": "trace-n1-1",
        "provider_context": ProviderContext(),
        "metadata": {},
    }
    fields.update(overrides)
    return ExecutionContext(**fields)


def _executor(hub: Any) -> PersonaExecutor:
    with patch("chorais.runtime.persona_executor.coerce_runtime_registry_hub", lambda hub: hub):
        return PersonaExecutor(registry_hub=hub)


def _wired_hub_with_production_backend(
    endpoint: str, *, poster: Any = None
) -> tuple[Any, _RecordingProductionBackend, list[dict[str, Any]]]:
    """Real ProviderRegistry + production transport backend (capture-wrapped).

    Returns (hub, wrapper, poster_calls). The wrapper delegates to the
    helper-built production backend; the poster is injected (deterministic).
    """
    registry = ProviderRegistry()
    calls, poster_callable = _deterministic_poster()
    if poster is not None:
        poster_callable = poster
    inner = build_ollama_provider_backend(endpoint, poster=poster_callable)
    wrapper = _RecordingProductionBackend(inner)
    registry.register_backend(PROVIDER, wrapper, identity_version="1.0")
    return _DelegationHub(registry), wrapper, calls


@pytest.fixture()
def _admission_log(tmp_path: Any, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(
        "chorais.execution.admission_runtime._ADMISSION_LOG_PATH",
        tmp_path / "admission-n1-production-transport.md",
    )


def _persona_decisions(snapshot: dict[str, Any]) -> list[dict[str, Any]]:
    return [d for d in snapshot.get("enforcement_decisions") or [] if d.get("call_site") == "persona"]


def _provider_decisions(snapshot: dict[str, Any]) -> list[dict[str, Any]]:
    return [d for d in snapshot.get("enforcement_decisions") or [] if d.get("call_site") == "provider"]


def _remote_reachable() -> bool:
    try:
        with urllib.request.urlopen(f"{LIVE_ENDPOINT}/api/tags", timeout=5) as response:
            return getattr(response, "status", 200) == 200
    except Exception:
        return False


# ---------------------------------------------------------------------------
# Transport contract (deterministic — injected poster)
# ---------------------------------------------------------------------------


class TestTransportContract:
    def test_ratified_pattern_carriage_applied_at_transport(self) -> None:
        calls, poster = _deterministic_poster()
        transport = OllamaHTTPTransport(INERT_ENDPOINT, poster=poster)

        raw = transport(
            {
                "model": MODEL,
                "prompt": "p",
                "stream": True,
                "options": {"temperature": 0.0, "num_predict": 512},
            }
        )

        assert raw["response"] == f"OLLAMA_RUNTIME::{MODEL}::1 chars"
        assert raw["done_reason"] == "stop"
        assert len(calls) == 1
        body = calls[0]
        # Ratified pattern: non-streaming, thinking disabled, budget carriage.
        assert body["stream"] is False
        assert body["think"] is False
        assert body["options"]["num_predict"] == 512
        assert body["options"]["temperature"] == 0.0
        # Endpoint preserved on the transport (never silently rewritten).
        assert transport.endpoint == INERT_ENDPOINT

    def test_num_predict_default_carried_when_unspecified(self) -> None:
        from chorais.providers.ollama_llm import DEFAULT_COMPLETION_BUDGET

        calls, poster = _deterministic_poster()
        transport = OllamaHTTPTransport(INERT_ENDPOINT, poster=poster)
        transport({"model": MODEL, "prompt": "p"})
        assert calls[0]["options"]["num_predict"] == DEFAULT_COMPLETION_BUDGET

    def test_missing_endpoint_refuses_loudly(self) -> None:
        with pytest.raises(TypedProviderError, match="non-empty endpoint"):
            OllamaHTTPTransport("   ")

    def test_backend_error_payload_is_loud(self) -> None:
        # Loud-failure semantics are enforced at the backend (the ratified
        # pattern): an Ollama error body never becomes fabricated output.
        backend = build_ollama_provider_backend(
            INERT_ENDPOINT, poster=lambda body: {"error": "boom"}
        )
        with pytest.raises(TypedProviderError, match="Ollama LLM transport error: boom"):
            backend.invoke(_minimal_provider_request())

    def test_backend_non_mapping_payload_is_loud(self) -> None:
        def _bad_poster(body: dict[str, Any]) -> Any:
            return ["not-a-mapping"]

        backend = build_ollama_provider_backend(INERT_ENDPOINT, poster=_bad_poster)
        with pytest.raises(TypedProviderError, match="non-mapping payload"):
            backend.invoke(_minimal_provider_request())

    def test_backend_poster_failure_is_wrapped_loud(self) -> None:
        def _boom(body: dict[str, Any]) -> dict[str, Any]:
            raise RuntimeError("connection refused")

        backend = build_ollama_provider_backend(INERT_ENDPOINT, poster=_boom)
        with pytest.raises(TypedProviderError, match="Ollama LLM invocation failed"):
            backend.invoke(_minimal_provider_request())

    def test_transport_default_poster_network_failure_is_loud(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        # Hermetic exercise of the REAL transport failure path (default
        # poster): a network-level failure raises loudly, never fabricated.
        import urllib.error

        def _raise_url_error(*_args: Any, **_kwargs: Any) -> Any:
            raise urllib.error.URLError("connection refused")

        monkeypatch.setattr("urllib.request.urlopen", _raise_url_error)
        transport = OllamaHTTPTransport(INERT_ENDPOINT)
        with pytest.raises(TypedProviderError, match="production transport request failed"):
            transport({"model": MODEL, "prompt": "p"})


# ---------------------------------------------------------------------------
# Factory and registration (real ProviderRegistry — production resolution seam)
# ---------------------------------------------------------------------------


class TestFactoryAndRegistration:
    def test_factory_binds_production_transport_and_conformance(self) -> None:
        backend = build_ollama_provider_backend(INERT_ENDPOINT, poster=lambda body: {"response": "x"})
        assert isinstance(backend, OllamaLLMProviderBackend)
        assert isinstance(backend._transport, OllamaHTTPTransport)
        assert backend._transport.endpoint == INERT_ENDPOINT
        assert_provider_backend_conformance(backend)

    def test_registration_helper_registers_resolvable_conformant_backend(self) -> None:
        registry = ProviderRegistry()
        _, poster = _deterministic_poster()
        backend = register_ollama_production_provider(
            registry,
            PROVIDER,
            INERT_ENDPOINT,
            identity_version="1.0",
            poster=poster,
        )

        resolved = registry.get(PROVIDER)
        assert resolved is backend
        assert_provider_backend_conformance(resolved)
        capabilities = registry.get_capabilities(PROVIDER)
        assert capabilities is not None

    def test_registered_backend_resolves_through_execution_runtime(self) -> None:
        registry = ProviderRegistry()
        _, poster = _deterministic_poster()
        backend = register_ollama_production_provider(
            registry,
            PROVIDER,
            INERT_ENDPOINT,
            identity_version="1.0",
            poster=poster,
        )

        # Production shape: context.registry is the hub-like carrier whose
        # .providers is the ProviderRegistry (execution_runtime.py L140–156).
        class _HubCarrier:
            def __init__(self, providers: Any) -> None:
                self.providers = providers

        class _ContextCarrier:
            def __init__(self, hub: Any) -> None:
                self.registry = hub

        resolved = ProviderExecutionRuntime()._resolve_backend(
            _ContextCarrier(_HubCarrier(registry)), PROVIDER
        )
        assert resolved is backend

    def test_unwired_default_backend_refuses_loudly(self) -> None:
        # Activation Default OFF: without an injected transport the existing
        # backend keeps its loud missing-transport refusal.
        backend = OllamaLLMProviderBackend()
        request = _minimal_provider_request()
        with pytest.raises(TypedProviderError, match="not configured"):
            backend.invoke(request)


def _minimal_provider_request() -> Any:
    from chorais.providers.models import ProviderRequest, ProviderSignal

    return ProviderRequest(
        provider_name=PROVIDER,
        model_name=MODEL,
        signal=ProviderSignal(text="p", source="user", timestamp=datetime.now(timezone.utc), metadata={}),
        parameters={"temperature": 0.0, "max_tokens": 8},
        metadata={},
    )


# ---------------------------------------------------------------------------
# Delegated golden — governed crossing through the production transport
# ---------------------------------------------------------------------------


class TestDelegatedChainGolden:
    def test_governed_delegated_crossing_through_production_transport(
        self, _admission_log: None
    ) -> None:
        hub, wrapper, wire_calls = _wired_hub_with_production_backend(INERT_ENDPOINT)
        hub.personas.register(ACTOR, _engine_persona_model())
        executor = _executor(hub)
        context = _runtime_context()

        begin_admission_trace_collection(trace_envelope_ref="trace:n1:golden")
        try:
            result = executor.execute(_governed_persona_ir(), {"query": QUERY}, context)
        finally:
            snapshot = get_admission_trace_snapshot()
            end_admission_trace_collection()

        # Delegated crossing succeeded through the production transport.
        assert result.provider_metadata["delegated"] is True
        assert result.output.startswith(f"OLLAMA_RUNTIME::{MODEL}::")
        assert len(wrapper.requests) == 1
        assert len(wire_calls) == 1

        # Governance consistency — carriage captured at the backend request
        # (AC-1 mirror): schema, identity, D-M5.3-8 contract actor_type.
        request_metadata = wrapper.requests[0]["metadata"]
        assert request_metadata["governance_contract"]["governance_schema_version"] == (
            CANONICAL_GOVERNANCE_SCHEMA_VERSION
        )
        assert request_metadata["governance_contract"]["governanceId"] == GOV_ID
        assert request_metadata["actor_type"] == "persona"
        assert request_metadata["delegation_counter"] == 1

        # Ratified pattern at the wire: non-streaming, thinking disabled,
        # prompt carries the query, default budget as num_predict.
        body = wire_calls[0]
        assert body["stream"] is False
        assert body["think"] is False
        assert body["model"] == MODEL
        assert QUERY in body["prompt"]
        assert body["options"]["num_predict"] == 1024

        # X.9: the crossing was governed at the provider gate (allowlist
        # admits the production provider) — not ungoverned-default.
        provider_decisions = _provider_decisions(snapshot)
        assert provider_decisions and provider_decisions[-1]["allowed"] is True
        assert "accepted" in str(provider_decisions[-1]["reason"])

        # Host authority recorded the execution (traceability-first).
        assert context.provider_info["provider"] == PROVIDER
        assert context.provider_info["model"] == MODEL

    def test_persona_field_budget_reaches_wire_as_num_predict(
        self, _admission_log: None
    ) -> None:
        # F-1: the completion budget is configuration-driven — persona
        # expansion config, persona fields, provider-context config, then the
        # authorised default (persona_executor.py L1304–1347). Caller-supplied
        # input-level provider_config is ignored on the delegated path
        # (recorded Batch M §21.7 provider-config lineage finding), so the
        # budget is authored on the persona.
        hub, wrapper, wire_calls = _wired_hub_with_production_backend(INERT_ENDPOINT)
        hub.personas.register(ACTOR, _engine_persona_model())
        executor = _executor(hub)

        result = executor.execute(
            _governed_persona_ir(max_tokens=128), {"query": QUERY}, _runtime_context()
        )

        assert result.provider_metadata["delegated"] is True
        assert wrapper.requests[0]["parameters"]["max_tokens"] == 128
        assert wire_calls[0]["options"]["num_predict"] == 128


# ---------------------------------------------------------------------------
# Dark — governance and failure paths over the production transport
# ---------------------------------------------------------------------------


class TestDarkProductionTransport:
    def test_ungoverned_delegated_execution_refuses_with_zero_transport_calls(
        self, _admission_log: None
    ) -> None:
        hub, _wrapper, wire_calls = _wired_hub_with_production_backend(INERT_ENDPOINT)
        hub.personas.register("SchemalessTransport@1.0.0", _engine_persona_model("SchemalessTransport@1.0.0"))
        executor = _executor(hub)

        with pytest.raises(PersonaExecutionError, match="Cognition delegation failed"):
            executor.execute(_schemaless_delegated_persona_ir(), {"query": QUERY}, _runtime_context())

        assert wire_calls == []

    def test_allowlist_blocks_provider_before_any_transport_call(
        self, _admission_log: None
    ) -> None:
        hub, _wrapper, wire_calls = _wired_hub_with_production_backend(INERT_ENDPOINT)
        hub.personas.register("RestrictedTransport@1.0.0", _engine_persona_model("RestrictedTransport@1.0.0"))
        executor = _executor(hub)

        with pytest.raises(PersonaExecutionError, match="Cognition delegation failed"):
            executor.execute(_blocked_allowlist_persona_ir(), {"query": QUERY}, _runtime_context())

        assert wire_calls == []

    def test_missing_backend_registration_fails_loudly(self, _admission_log: None) -> None:
        registry = ProviderRegistry()  # nothing registered
        hub = _DelegationHub(registry)
        hub.personas.register(ACTOR, _engine_persona_model())
        executor = _executor(hub)

        with pytest.raises(PersonaExecutionError, match="Cognition delegation failed") as excinfo:
            executor.execute(_governed_persona_ir(), {"query": QUERY}, _runtime_context())
        assert excinfo.value.__cause__ is not None

    def test_transport_failure_is_loud_never_fabricated(self, _admission_log: None) -> None:
        def _boom(body: dict[str, Any]) -> dict[str, Any]:
            raise RuntimeError("connection refused")

        registry = ProviderRegistry()
        inner = build_ollama_provider_backend(INERT_ENDPOINT, poster=_boom)
        registry.register_backend(PROVIDER, inner, identity_version="1.0")
        hub = _DelegationHub(registry)
        hub.personas.register(ACTOR, _engine_persona_model())
        executor = _executor(hub)

        with pytest.raises(PersonaExecutionError, match="Cognition delegation failed") as excinfo:
            executor.execute(_governed_persona_ir(), {"query": QUERY}, _runtime_context())
        assert excinfo.value.__cause__ is not None


# ---------------------------------------------------------------------------
# Live provider validation (AC-1 mirror through the productised chain)
# ---------------------------------------------------------------------------


@pytest.mark.skipif(
    not _remote_reachable(),
    reason=(
        "remote Ollama endpoint unreachable at validation time — live crossing "
        "not executed; evidence gap disclosed in the structured evidence "
        "artefact, never fabricated (evidence-over-momentum, execution-model §1)"
    ),
)
class TestLiveProviderValidation:
    def test_live_delegated_crossing_real_ollama(self, _admission_log: None) -> None:
        registry = ProviderRegistry()
        transport = _RecordingNetworkTransport(LIVE_ENDPOINT, timeout_seconds=600.0)
        inner = OllamaLLMProviderBackend(transport=transport)
        wrapper = _RecordingProductionBackend(inner)
        registry.register_backend(PROVIDER, wrapper, identity_version="1.0")

        hub = _DelegationHub(registry)
        hub.personas.register(ACTOR, _engine_persona_model())
        executor = _executor(hub)
        context = _runtime_context()

        begin_admission_trace_collection(trace_envelope_ref="trace:n1:live")
        try:
            result = executor.execute(
                _governed_persona_ir(max_tokens=128), {"query": QUERY}, context
            )
        finally:
            snapshot = get_admission_trace_snapshot()
            end_admission_trace_collection()

        # One real backend call; the wire body carries the ratified pattern.
        assert len(wrapper.requests) == 1
        assert len(transport.wire_bodies) == 1
        body = transport.wire_bodies[0]
        assert body["stream"] is False
        assert body["think"] is False
        assert body["model"] == LIVE_MODEL
        assert QUERY in body["prompt"]
        assert body["options"]["num_predict"] == 128

        # Governance carriage captured at the backend request (AC-1 mirror).
        request_metadata = wrapper.requests[0]["metadata"]
        assert request_metadata["governance_contract"]["governance_schema_version"] == (
            CANONICAL_GOVERNANCE_SCHEMA_VERSION
        )
        assert request_metadata["governance_contract"]["governanceId"] == GOV_ID
        assert request_metadata["actor_type"] == "persona"

        # Real model-mediated output: non-empty, model-shaped, not a stub
        # marker, with the Ollama done_reason recorded (fidelity evidence).
        response = wrapper.responses[0]
        assert isinstance(response["output_text"], str) and response["output_text"].strip()
        assert "OLLAMA_RUNTIME" not in response["output_text"]
        assert "PROVIDER_EXECUTED" not in response["output_text"]
        assert "cli:" not in response["output_text"]
        assert "done_reason" in response["raw_output"]

        # The crossing was governed at the provider gate.
        provider_decisions = _provider_decisions(snapshot)
        assert provider_decisions and provider_decisions[-1]["allowed"] is True

        # Host authority recorded the execution.
        assert context.provider_info["provider"] == PROVIDER
        assert result.provider_metadata["delegated"] is True