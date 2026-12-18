"""HITL-3 Batch N — N6 handoff contract materialisation validation.

Work session N.10, work unit N6 (Handoff Contract Materialisation).
Authority: charter N6 (session-log.md §4 L103) + A1 lift "no
handoff-contract implementation / Scope: Batch N N6 scope only"
(session-log.md §5 L167–173) + A3 "Handoff contract APPROVED within Batch N
scope" (session-log.md §5 L215–216) + A2 binding context.

Validates the implemented response handoff contract
(.fugue/history/HITL-3/Batch-N/response-handoff-contract.md; validated
design docs/design/cognition/m5s4e-response-handoff-contract.md + F-3
amendments) across the carriage chain and the consumer contract:

- derivation: the seven-field family is authored exactly per the validated
  derivations (provider-verbatim done_reason/completion_tokens/
  prompt_eval_count; host-known completion_budget; host-derived
  truncated/completion_status/container_type), with absence semantics —
  fields appear only when their sources exist, never fabricated;
- bridge carriage: the Ollama backend authors the family into
  ProviderResponse.metadata alongside its identity metadata, and the wire
  payload (num_predict) carries the same budget value that completion_budget
  reports (single source);
- delegated golden: a governed, delegation-authorised persona executes
  end-to-end through the production transport (N1 harness precedent) and the
  full family reaches ``PersonaResult.provider_metadata`` (attachment point
  3) — including the json-truncated container distinction from a truncated
  JSON body with done_reason="length";
- absence semantics: a source-less (stub) backend crossing carries none of
  the family — the result metadata shape is unchanged, guarding the S4
  integration exact-shape semantics positively;
- consumer-producer contract: a consumer holding only provider_metadata can
  reproduce the carried container_type from the carried done_reason and the
  output text, and obtains the json-truncated distinction through the N4/N5
  consumer pipeline (conform_output / robustness_report) — closing the F-2
  fidelity caveat;
- dark: transport failure is loud (never fabricated metadata/output);
- live: one real delegated crossing against the remote endpoint (gated on
  reachability; an unreachable endpoint is recorded as a skipped live test —
  evidence gap disclosed, never fabricated).

Deterministic tests inject the poster (stub-mixin-class precedent, N-S5);
only the live test performs real network I/O.
"""

from __future__ import annotations

import urllib.request
from datetime import datetime, timezone
from typing import Any
from unittest.mock import patch

import pytest
from chord.ir.types import BooleanIR, ListIR, MapIR, NumberIR, PersonaEffectiveIR, StringIR
from cognition.engine.contracts import PersonaModel as EnginePersonaModel
from chorais.execution.admission_runtime import (
    begin_admission_trace_collection,
    end_admission_trace_collection,
    get_admission_trace_snapshot,
)
from chorais.governance_metadata_family import CANONICAL_GOVERNANCE_SCHEMA_VERSION
from chorais.providers.completion_handoff import (
    COMPLETION_METADATA_FIELDS,
    derive_completion_metadata,
)
from chorais.providers.models import ProviderBackendCapabilities, ProviderRequest, ProviderResponse, ProviderSignal
from chorais.providers.ollama_llm import DEFAULT_COMPLETION_BUDGET, OllamaLLMProviderBackend
from chorais.providers.ollama_runtime_transport import OllamaHTTPTransport, build_ollama_provider_backend
from chorais.providers.registry import ProviderRegistry
from chorais.runtime.context import ExecutionContext, ProviderContext
from chorais.runtime.errors import PersonaExecutionError, TypedProviderError
from chorais.runtime.output_conformance import conform_output
from chorais.runtime.parsing_robustness import robustness_report
from chorais.runtime.persona_executor import PersonaExecutor
from chorais.runtime.structured_consumption import classify_output

ACTOR = "HandoffAnalyst@1.0.0"
QUERY = "Summarise the incident for the operator"
GOV_ID = "gov-n6-handoff-contract"
PROVIDER = "ollama"
MODEL = "gemma4:12b"
STUB_PROVIDER = "openai"
# Deterministic endpoint — NEVER contacted (posters are injected).
INERT_ENDPOINT = "http://ollama.invalid"
# Live endpoint (AC-1 posture: remote, never localhost; Batch M §21.7).
LIVE_ENDPOINT = "http://192.168.68.86:11434"
LIVE_MODEL = "gemma4:12b"

# A truncated JSON body: starts_json ∧ unparseable ∧ done_reason="length"
# → container_type "json-truncated" (F-2 taxonomy) — exercises the container
# distinction end-to-end.
TRUNCATED_JSON_BODY = '{"answer": "partial", "confidence": 0.'


# ---------------------------------------------------------------------------
# Harness — mirrors tests/test_hitl_3_batch_n_n1_production_transport.py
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
    delegates to the inner backend. Recording only — no behavioural change."""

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


def _n6_poster(
    calls: list[dict[str, Any]],
    *,
    response: str = TRUNCATED_JSON_BODY,
    done_reason: str = "length",
    eval_count: int = 90,
    prompt_eval_count: int = 21,
) -> Any:
    """Deterministic poster carrying N6 completion sources (truncated JSON)."""

    def _poster(body: dict[str, Any]) -> dict[str, Any]:
        calls.append(body)
        return {
            "model": body.get("model"),
            "response": response,
            "done_reason": done_reason,
            "prompt_eval_count": prompt_eval_count,
            "eval_count": eval_count,
        }

    return _poster


def _wired_hub_with_production_backend(
    endpoint: str, *, poster: Any = None
) -> tuple[Any, _RecordingProductionBackend, list[dict[str, Any]]]:
    """Real ProviderRegistry + production transport backend (capture-wrapped).

    The returned call list records every wire body regardless of poster
    source (default N6 poster or a caller-supplied one)."""
    registry = ProviderRegistry()
    calls: list[dict[str, Any]] = []
    if poster is None:
        poster_callable = _n6_poster(calls)
    else:
        base = poster

        def poster_callable(body: dict[str, Any]) -> dict[str, Any]:
            calls.append(body)
            return base(body)

    inner = build_ollama_provider_backend(endpoint, poster=poster_callable)
    wrapper = _RecordingProductionBackend(inner)
    registry.register_backend(PROVIDER, wrapper, identity_version="1.0")
    return _DelegationHub(registry), wrapper, calls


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


def _governed_persona_ir(
    *, max_tokens: int | None = None, provider: str = PROVIDER, model: str = MODEL
) -> PersonaEffectiveIR:
    """Delegation-authorised persona; decoration carries the governed envelope
    with the target provider allowlisted."""
    fields: dict[str, Any] = {"provider": StringIR(provider), "model": StringIR(model)}
    if max_tokens is not None:
        # F-1 budget resolution: persona-field budget is an authoritative
        # source (persona_executor.py L1316–1322).
        fields["max_tokens"] = NumberIR(max_tokens)
    return PersonaEffectiveIR(
        name="HandoffAnalyst",
        version="1.0.0",
        fields=fields,
        governance_metadata={
            "delegation": _delegation_rules_ir(ACTOR),
            "governanceId": StringIR(GOV_ID),
            "governance_schema_version": StringIR(CANONICAL_GOVERNANCE_SCHEMA_VERSION),
            "provider_allowlist": ListIR(items=[StringIR(provider)]),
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
    fields: dict[str, Any] = {
        "request_id": "req-n6",
        "timestamp": datetime.now(timezone.utc),
        "persona_id": ACTOR,
        "cluster_id": None,
        "assembly_id": None,
        "execution_id": "exec-n6-1",
        "trace_id": "trace-n6-1",
        "provider_context": ProviderContext(),
        "metadata": {},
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
        tmp_path / "admission-n6-handoff-contract.md",
    )


def _minimal_provider_request(**parameters: Any) -> ProviderRequest:
    return ProviderRequest(
        provider_name=PROVIDER,
        model_name=MODEL,
        signal=ProviderSignal(text="p", source="user", timestamp=datetime.now(timezone.utc), metadata={}),
        parameters={"temperature": 0.0, **parameters},
        metadata={},
    )


def _canned_transport(payload: dict[str, Any]) -> Any:
    calls: list[dict[str, Any]] = []

    def _transport(body: dict[str, Any]) -> dict[str, Any]:
        calls.append(body)
        return payload

    _transport.calls = calls  # type: ignore[attr-defined]
    return _transport


# ---------------------------------------------------------------------------
# Derivation unit contract (pure function; absence semantics; no fabrication)
# ---------------------------------------------------------------------------


class TestDerivationContract:
    def test_complete_payload_emits_full_family_in_contract_order(self) -> None:
        raw = {"done_reason": "stop", "eval_count": 517, "prompt_eval_count": 1993}
        meta = derive_completion_metadata(raw_output=raw, output_text="plain prose", budget_sent=1024)

        assert list(meta) == list(COMPLETION_METADATA_FIELDS)
        assert meta["done_reason"] == "stop"
        assert meta["truncated"] is False
        assert meta["completion_status"] == "complete"
        assert meta["completion_tokens"] == 517
        assert meta["prompt_eval_count"] == 1993
        assert meta["completion_budget"] == 1024
        assert meta["container_type"] == "prose"

    def test_truncated_payload_classifies_truncation(self) -> None:
        raw = {"done_reason": "length", "eval_count": 512, "prompt_eval_count": 1993}
        meta = derive_completion_metadata(raw_output=raw, output_text="partial", budget_sent=512)

        assert meta["done_reason"] == "length"
        assert meta["truncated"] is True
        assert meta["completion_status"] == "truncated"
        assert meta["completion_tokens"] == 512
        assert meta["completion_budget"] == 512

    def test_truncated_json_body_carries_container_distinction(self) -> None:
        raw = {"done_reason": "length", "eval_count": 90, "prompt_eval_count": 21}
        meta = derive_completion_metadata(raw_output=raw, output_text=TRUNCATED_JSON_BODY, budget_sent=128)

        assert meta["container_type"] == "json-truncated"

    def test_provider_verbatim_fields_are_never_rewritten(self) -> None:
        # done_reason/eval_count/prompt_eval_count pass through verbatim —
        # the provider is the authority (contract §2); the host derives only
        # truncated/completion_status/container_type and supplies budget.
        raw = {"done_reason": "stop", "eval_count": 7, "prompt_eval_count": 9}
        meta = derive_completion_metadata(raw_output=raw, output_text="x", budget_sent=1024)

        assert meta["done_reason"] == raw["done_reason"]
        assert meta["completion_tokens"] == raw["eval_count"]
        assert meta["prompt_eval_count"] == raw["prompt_eval_count"]

    def test_absent_sources_emit_no_fields_never_fabricated(self) -> None:
        # No completion sources on the payload: only completion_budget (host
        # knows what it sent) and container_type (text present) appear.
        meta = derive_completion_metadata(raw_output={"model": "m"}, output_text="x", budget_sent=1024)

        assert set(meta) == {"completion_budget", "container_type"}
        assert meta["completion_budget"] == 1024
        for absent in ("done_reason", "truncated", "completion_status", "completion_tokens", "prompt_eval_count"):
            assert absent not in meta

    def test_failed_status_is_never_emitted(self) -> None:
        # "failed" is reserved for loud-failure paths (which raise); the
        # derivation emits complete/truncated only, for any provider-verbatim
        # done_reason (contract §3/§7).
        for done_reason in ("stop", "length", "load", "error"):
            meta = derive_completion_metadata(
                raw_output={"done_reason": done_reason}, output_text="x", budget_sent=1024
            )
            assert meta["completion_status"] in ("complete", "truncated")
            assert meta["completion_status"] != "failed"

    def test_thinking_channel_does_not_pollute_the_family(self) -> None:
        # Ollama payloads may carry a thinking channel; the family is derived
        # from the response text only (output contract: output_text is the
        # provider-mediated response). Label style follows the recorded F-2
        # corpus convention (**label**: — colon outside the markers).
        raw = {
            "done_reason": "stop",
            "eval_count": 42,
            "prompt_eval_count": 11,
            "thinking": "chain-of-thought content",
            "response": "**label**: value",
        }
        meta = derive_completion_metadata(raw_output=raw, output_text=raw["response"], budget_sent=1024)

        assert meta["container_type"] == "markdown-light"
        assert meta["truncated"] is False

    def test_derivation_is_pure_and_deterministic(self) -> None:
        raw = {"done_reason": "stop", "eval_count": 517, "prompt_eval_count": 1993}
        first = derive_completion_metadata(raw_output=raw, output_text="x", budget_sent=1024)
        second = derive_completion_metadata(raw_output=raw, output_text="x", budget_sent=1024)

        assert first == second
        assert list(first) == list(second)
        assert list(first) == [f for f in COMPLETION_METADATA_FIELDS if f in first]

    def test_family_tuple_is_the_single_source_of_truth(self) -> None:
        # The validated seven-field family: six proposed fields (design §2)
        # plus the F-3 ADOPT prompt_eval_count; budget_source is DEFERRED and
        # must not appear.
        assert COMPLETION_METADATA_FIELDS == (
            "completion_status",
            "done_reason",
            "truncated",
            "completion_tokens",
            "completion_budget",
            "prompt_eval_count",
            "container_type",
        )
        assert "budget_source" not in COMPLETION_METADATA_FIELDS


# ---------------------------------------------------------------------------
# Bridge carriage (backend authors the family; wire carries the same budget)
# ---------------------------------------------------------------------------


class TestBridgeCarriage:
    def test_backend_authors_family_alongside_identity_metadata(self) -> None:
        payload = {
            "model": MODEL,
            "response": "plain prose",
            "done_reason": "stop",
            "eval_count": 42,
            "prompt_eval_count": 11,
        }
        transport = _canned_transport(payload)
        backend = OllamaLLMProviderBackend(transport=transport)

        response = backend.invoke(_minimal_provider_request(max_tokens=8))

        assert response.metadata["vendor"] == "ollama"
        assert response.metadata["backend_kind"] == "llm"
        assert response.metadata["done_reason"] == "stop"
        assert response.metadata["truncated"] is False
        assert response.metadata["completion_status"] == "complete"
        assert response.metadata["completion_tokens"] == 42
        assert response.metadata["prompt_eval_count"] == 11
        assert response.metadata["completion_budget"] == 8
        assert response.metadata["container_type"] == "prose"

    def test_wire_budget_and_completion_budget_share_one_source(self) -> None:
        payload = {"model": MODEL, "response": "x", "done_reason": "stop", "eval_count": 1}
        transport = _canned_transport(payload)
        backend = OllamaLLMProviderBackend(transport=transport)

        backend.invoke(_minimal_provider_request(max_tokens=8))

        # num_predict on the wire == completion_budget in the metadata.
        assert transport.calls[0]["options"]["num_predict"] == 8

    def test_backend_default_budget_is_the_authorised_baseline(self) -> None:
        payload = {"model": MODEL, "response": "x", "done_reason": "stop", "eval_count": 1}
        transport = _canned_transport(payload)
        backend = OllamaLLMProviderBackend(transport=transport)

        response = backend.invoke(_minimal_provider_request())

        assert transport.calls[0]["options"]["num_predict"] == DEFAULT_COMPLETION_BUDGET
        assert response.metadata["completion_budget"] == DEFAULT_COMPLETION_BUDGET

    def test_source_less_payload_carries_no_completion_fields(self) -> None:
        # A payload without completion sources (absence semantics): the
        # backend authors no family fields — never fabricated.
        payload = {"model": MODEL, "response": "x"}
        transport = _canned_transport(payload)
        backend = OllamaLLMProviderBackend(transport=transport)

        response = backend.invoke(_minimal_provider_request(max_tokens=8))

        family_in_metadata = set(COMPLETION_METADATA_FIELDS) & set(response.metadata)
        assert family_in_metadata == {"completion_budget", "container_type"}

    def test_transport_failure_is_loud_never_fabricated(self) -> None:
        def _boom(body: dict[str, Any]) -> dict[str, Any]:
            raise RuntimeError("connection refused")

        backend = OllamaLLMProviderBackend(transport=_boom)
        with pytest.raises(TypedProviderError, match="Ollama LLM invocation failed"):
            backend.invoke(_minimal_provider_request())

    def test_error_body_payload_is_loud_no_partial_metadata(self) -> None:
        backend = OllamaLLMProviderBackend(transport=lambda body: {"error": "boom"})
        with pytest.raises(TypedProviderError, match="Ollama LLM transport error: boom"):
            backend.invoke(_minimal_provider_request())


# ---------------------------------------------------------------------------
# Delegated golden — full family through the production transport chain
# ---------------------------------------------------------------------------


class TestDelegatedChainGolden:
    def test_governed_delegated_crossing_carries_full_family(
        self, _admission_log: None
    ) -> None:
        hub, wrapper, wire_calls = _wired_hub_with_production_backend(INERT_ENDPOINT)
        hub.personas.register(ACTOR, _engine_persona_model())
        executor = _executor(hub)
        context = _runtime_context()

        begin_admission_trace_collection(trace_envelope_ref="trace:n6:golden")
        try:
            result = executor.execute(_governed_persona_ir(max_tokens=128), {"query": QUERY}, context)
        finally:
            snapshot = get_admission_trace_snapshot()
            end_admission_trace_collection()

        # Delegated crossing succeeded through the production transport.
        assert result.provider_metadata["delegated"] is True
        assert result.output == TRUNCATED_JSON_BODY
        assert len(wrapper.requests) == 1
        assert len(wire_calls) == 1

        # The full validated family reached the Chorais-visible result
        # surface (attachment point 3) with the exact validated values.
        assert list(k for k in COMPLETION_METADATA_FIELDS if k in result.provider_metadata) == list(
            COMPLETION_METADATA_FIELDS
        )
        assert result.provider_metadata["done_reason"] == "length"
        assert result.provider_metadata["truncated"] is True
        assert result.provider_metadata["completion_status"] == "truncated"
        assert result.provider_metadata["completion_tokens"] == 90
        assert result.provider_metadata["prompt_eval_count"] == 21
        assert result.provider_metadata["completion_budget"] == 128
        assert result.provider_metadata["container_type"] == "json-truncated"

        # Identity carriage unchanged.
        assert result.provider_metadata["actor_reference"] == ACTOR
        assert result.provider_metadata["requested_provider"] == PROVIDER
        assert result.provider_metadata["requested_model"] == MODEL

        # Wire carries the same budget value completion_budget reports
        # (single source), with the ratified pattern intact.
        assert wire_calls[0]["options"]["num_predict"] == 128
        assert wire_calls[0]["stream"] is False
        assert wire_calls[0]["think"] is False

        # Governance carriage unchanged (N2 lineage): governed at the
        # provider gate; envelope replay metadata untouched by the family.
        provider_decisions = [d for d in (snapshot.get("enforcement_decisions") or []) if d.get("call_site") == "provider"]
        assert provider_decisions and provider_decisions[-1]["allowed"] is True
        assert wrapper.requests[0]["metadata"]["governance_contract"]["governance_schema_version"] == (
            CANONICAL_GOVERNANCE_SCHEMA_VERSION
        )

    def test_complete_crossing_carries_complete_status(
        self, _admission_log: None
    ) -> None:
        calls: list[dict[str, Any]] = []
        poster = _n6_poster(
            calls,
            response="plain prose answer",
            done_reason="stop",
            eval_count=42,
            prompt_eval_count=11,
        )
        hub, _wrapper, wire_calls = _wired_hub_with_production_backend(INERT_ENDPOINT, poster=poster)
        hub.personas.register(ACTOR, _engine_persona_model())
        executor = _executor(hub)

        result = executor.execute(_governed_persona_ir(max_tokens=128), {"query": QUERY}, _runtime_context())

        assert result.provider_metadata["delegated"] is True
        assert result.provider_metadata["done_reason"] == "stop"
        assert result.provider_metadata["truncated"] is False
        assert result.provider_metadata["completion_status"] == "complete"
        assert result.provider_metadata["completion_tokens"] == 42
        assert result.provider_metadata["completion_budget"] == 128
        assert result.provider_metadata["container_type"] == "prose"
        assert len(wire_calls) == 1


# ---------------------------------------------------------------------------
# Absence semantics — source-less (stub) crossings carry no family fields
# ---------------------------------------------------------------------------


class _StubRuntimeBackend:
    """Source-less backend (S4 integration harness shape): metadata carries
    no completion sources — the family must not appear."""

    def capabilities(self) -> ProviderBackendCapabilities:
        return ProviderBackendCapabilities()

    def invoke(self, request: Any) -> ProviderResponse:
        return ProviderResponse(
            provider_name=request.provider_name,
            model_name=request.model_name,
            output_text=f"PROVIDER_EXECUTED::{request.model_name}::{len(request.signal.text)}",
            raw_output={"usage": {"prompt_tokens": len(request.signal.text), "completion_tokens": 13}},
            metadata={"deterministic": True},
        )


class _ProvidersRegistryStub:
    def __init__(self, backend: Any) -> None:
        self._backend = backend

    def get(self, name: str) -> Any:
        if name != STUB_PROVIDER:
            raise KeyError(name)
        return self._backend

    def get_capabilities(self, name: str) -> Any:
        raise KeyError(name)


class _StubDelegationHub:
    def __init__(self) -> None:
        self.personas = _PersonasRegistryStub()
        self.providers = _ProvidersRegistryStub(_StubRuntimeBackend())

    def get_provider(self, name: str) -> Any:
        raise KeyError(name)

    def get_registry(self, name: str) -> Any:
        if name == "personas":
            return self.personas
        raise KeyError(name)


class TestAbsenceSemantics:
    def test_source_less_crossing_carries_no_completion_fields(self, _admission_log: None) -> None:
        hub = _StubDelegationHub()
        hub.personas.register(ACTOR, _engine_persona_model())
        executor = _executor(hub)

        result = executor.execute(
            _governed_persona_ir(provider=STUB_PROVIDER, model="gpt-x"), {"query": QUERY}, _runtime_context()
        )

        assert result.provider_metadata["delegated"] is True
        family_present = set(COMPLETION_METADATA_FIELDS) & set(result.provider_metadata)
        assert family_present == set()

    def test_s4_integration_exact_shape_is_preserved_for_stub_backends(
        self, _admission_log: None
    ) -> None:
        # Positive guard for the S4 integration exact-shape assertion
        # (tests/integration/test_hitl_3_batch_m_s4_determinism_identity_integration.py
        # L284–292): a source-less stub crossing keeps the pre-N6 metadata
        # shape exactly.
        hub = _StubDelegationHub()
        hub.personas.register(ACTOR, _engine_persona_model())
        executor = _executor(hub)

        result = executor.execute(
            _governed_persona_ir(provider=STUB_PROVIDER, model="gpt-x"), {"query": QUERY}, _runtime_context()
        )

        assert set(result.provider_metadata) == {
            "provider",
            "model",
            "delegated",
            "delegation_execution_id",
            "actor_reference",
            "requested_provider",
            "requested_model",
        }


# ---------------------------------------------------------------------------
# Consumer-producer contract — the consumer holds only provider_metadata
# ---------------------------------------------------------------------------


class TestConsumerProducerContract:
    def test_carried_done_reason_reproduces_carried_container_type(self) -> None:
        # For every container in the F-2 taxonomy, a consumer holding only
        # (output text, carried done_reason) reproduces the carried
        # container_type (contract §9).
        cases = [
            ("plain prose answer", "stop"),
            ("**Label:** value", "stop"),
            ('{"answer": "complete"}', "stop"),
            ('{"answer": "partial", "confidence": 0.', "length"),
            ('{"answer": 1 } trailing', "stop"),
        ]
        for text, done_reason in cases:
            raw = {"done_reason": done_reason, "eval_count": 10, "prompt_eval_count": 5}
            meta = derive_completion_metadata(raw_output=raw, output_text=text, budget_sent=1024)
            consumer_view = classify_output(text, meta["done_reason"])["container"]
            assert consumer_view == meta["container_type"]

    def test_json_truncated_distinction_now_available_consumer_side(self) -> None:
        # The F-2 fidelity caveat (structured_consumption.py docstring; N3
        # contract §7): without done_reason the distinction was unavailable —
        # the carried done_reason closes it.
        text = TRUNCATED_JSON_BODY
        raw = {"done_reason": "length", "eval_count": 90, "prompt_eval_count": 21}
        meta = derive_completion_metadata(raw_output=raw, output_text=text, budget_sent=128)

        assert meta["container_type"] == "json-truncated"
        assert classify_output(text, meta["done_reason"])["container"] == "json-truncated"
        assert classify_output(text, None)["container"] == "json-malformed"

    def test_consumer_pipeline_consumes_carried_done_reason(self) -> None:
        # The N4/N5 consumer pipeline accepts the carried done_reason: the
        # conformance projection and the robustness failure/recovery layer
        # see the json-truncated container (failure layer applies exactly on
        # JSON-failure containers — N5 contract).
        text = TRUNCATED_JSON_BODY
        raw = {"done_reason": "length", "eval_count": 90, "prompt_eval_count": 21}
        meta = derive_completion_metadata(raw_output=raw, output_text=text, budget_sent=128)

        conformance = conform_output(text, done_reason=meta["done_reason"])
        assert conformance.projection.container == "json-truncated"

        report = robustness_report(text, done_reason=meta["done_reason"])
        assert report.projection.container == "json-truncated"
        assert report.parse_failure is not None
        assert report.recovery is not None

    def test_truncation_state_is_readable_from_metadata_alone(self) -> None:
        # The contract's motivating question (design §1): Chorais can know
        # when provider output is incomplete from the result surface alone.
        # Budget-vs-actual is comparable (design §2: truncation ≈ actual >=
        # budget); the derivation itself is keyed on done_reason.
        raw = {"done_reason": "length", "eval_count": 512, "prompt_eval_count": 1993}
        meta = derive_completion_metadata(raw_output=raw, output_text="partial", budget_sent=512)

        assert meta["truncated"] is True
        assert meta["completion_status"] == "truncated"
        assert meta["completion_budget"] == 512
        assert meta["completion_tokens"] >= meta["completion_budget"]


# ---------------------------------------------------------------------------
# Dark — loud failure through the delegated chain
# ---------------------------------------------------------------------------


class TestDarkHandoff:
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
# Live provider validation (AC-1 mirror through the production chain)
# ---------------------------------------------------------------------------


def _remote_reachable() -> bool:
    try:
        with urllib.request.urlopen(f"{LIVE_ENDPOINT}/api/tags", timeout=5) as response:
            return getattr(response, "status", 200) == 200
    except Exception:
        return False


@pytest.mark.skipif(
    not _remote_reachable(),
    reason=(
        "remote Ollama endpoint unreachable at validation time — live crossing "
        "not executed; evidence gap disclosed in the structured evidence "
        "artefact, never fabricated (evidence-over-momentum, execution-model §1)"
    ),
)
class TestLiveProviderValidation:
    def test_live_delegated_crossing_carries_real_completion_state(
        self, _admission_log: None
    ) -> None:
        registry = ProviderRegistry()
        transport = _RecordingNetworkTransport(LIVE_ENDPOINT, timeout_seconds=600.0)
        inner = OllamaLLMProviderBackend(transport=transport)
        wrapper = _RecordingProductionBackend(inner)
        registry.register_backend(PROVIDER, wrapper, identity_version="1.0")

        hub = _DelegationHub(registry)
        hub.personas.register(ACTOR, _engine_persona_model())
        executor = _executor(hub)
        context = _runtime_context()

        begin_admission_trace_collection(trace_envelope_ref="trace:n6:live")
        try:
            result = executor.execute(
                _governed_persona_ir(max_tokens=128), {"query": QUERY}, context
            )
        finally:
            end_admission_trace_collection()

        # One real backend call; the wire body carries the ratified pattern.
        assert len(wrapper.requests) == 1
        assert len(transport.wire_bodies) == 1
        assert transport.wire_bodies[0]["options"]["num_predict"] == 128

        # Real payload completion state reached the result surface: the
        # provider-verbatim done_reason is carried verbatim; the host-derived
        # fields agree with it; completion_budget is the resolved budget.
        metadata = result.provider_metadata
        assert metadata["delegated"] is True
        assert metadata["done_reason"] == wrapper.responses[0]["raw_output"]["done_reason"]
        assert metadata["truncated"] is (metadata["done_reason"] == "length")
        assert metadata["completion_status"] == ("truncated" if metadata["truncated"] else "complete")
        assert metadata["completion_budget"] == 128
        if "eval_count" in wrapper.responses[0]["raw_output"]:
            assert metadata["completion_tokens"] == wrapper.responses[0]["raw_output"]["eval_count"]
        # Container parity from the consumer side.
        assert classify_output(result.output, metadata["done_reason"])["container"] == metadata["container_type"]