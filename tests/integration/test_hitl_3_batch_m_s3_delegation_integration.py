"""HITL-3 Batch M — M.4.4 S3 integration validation: bridge wiring.

Integration area of the S3 validation mandate. Proves the delegation bridge
wires the EXISTING authoritative surfaces together (M.4.2 ownership review):

- R5 activation: actor resolution flows through the runtime-hub path —
  hub-registered adapters (both engine PersonaModel and chord PersonaIR via
  materialisation) resolve; unregistered actors fail loudly. No parallel
  registry-resolution path exists.
- The real NATOS request/response envelopes that cross the bridge hydrate
  faithfully through the SDK hydrator (V1 shape fidelity).
- X.9 refusal through full execution (gate precedence, integrated).
- Cluster arbitration and loop-state shapes are unchanged by the seam.
- Default-path determinism is unchanged.
"""

from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from unittest.mock import patch

import pytest
from chord.ir.types import (
    BooleanIR,
    ClusterIR,
    ListIR,
    MapIR,
    NumberIR,
    PersonaEffectiveIR,
    PersonaIR,
    StringIR,
)
from cognition.engine.contracts import PersonaModel as EnginePersonaModel
from cognition.engine.runtime import CognitionEngineRuntime
from chorais.execution.mock_engine import MockProviderBackend, MockProviderRegistry
from chorais.runtime.cluster_executor import ClusterExecutor
from chorais.runtime.context import ExecutionContext, ProviderContext
from chorais.runtime.errors import PersonaExecutionError, PersonaProviderError
from chorais.runtime.persona_executor import PersonaExecutor
from chorais.sdk.hydration import EnvelopeHydrator

REPO_ROOT = Path(__file__).resolve().parents[2]

ACTOR = "DelegatedAnalyst@1.0.0"
QUERY = "Summarise the incident"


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
    """Duck-typed hub standing in for the RuntimeRegistryHub."""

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


def _rules_ir() -> MapIR:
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
        governance_metadata={"delegation": _rules_ir()},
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
        "request_id": "req-s3",
        "timestamp": datetime.now(timezone.utc),
        "persona_id": ACTOR,
        "cluster_id": None,
        "assembly_id": None,
        "execution_id": "exec-s3-1",
        "trace_id": "trace-s3-1",
        # M.5.3 amendment (D-M5.3-1): the delegated path exercises the host
        # provider runtime, which requires the production provider-context
        # infrastructure (retired S3/S4 harness assumption; see the M.5.3
        # Evidence Re-Baselining Appendix).
        "provider_context": ProviderContext(),
        "metadata": {
            "governanceMetadata": {
                "governanceId": "gov-s3",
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
        tmp_path / "admission-s3-integration.md",
    )


# ---------------------------------------------------------------------------
# R5 activation: runtime-hub actor resolution
# ---------------------------------------------------------------------------


class TestR5HubActivation:
    def test_hub_registered_engine_model_resolves_and_delegates(
        self, _admission_log: None
    ) -> None:
        hub = _DelegationHub()
        hub.personas.register(ACTOR, _engine_persona_model())
        executor = _executor(hub)

        result = executor.execute(_persona_ir(), {"query": QUERY}, _runtime_context())

        assert result.provider_metadata["delegated"] is True
        # M.5.3 (D-M5.3-1 amendment): the delegated result is the
        # provider-mediated output; the hub-registered engine model executed
        # through the real bridge and the actor identity echoed back.
        assert result.output.startswith("PROVIDER_EXECUTED::gpt-4::")
        assert result.provider_metadata["actor_reference"] == ACTOR

    def test_hub_registered_chord_persona_ir_materialises(
        self, _admission_log: None
    ) -> None:
        hub = _DelegationHub()
        hub.personas.register(
            ACTOR,
            PersonaIR(name="DelegatedAnalyst", version="1.0.0", cognition={}, config={}),
        )
        executor = _executor(hub)

        result = executor.execute(_persona_ir(), {"query": QUERY}, _runtime_context())

        assert result.provider_metadata["delegated"] is True
        # M.5.3 (D-M5.3-1 amendment): the delegated result is the
        # provider-mediated output. The chord PersonaIR materialises through
        # the engine's normalising loader and executes through the real
        # bridge; the actor identity echoed in the response remains the
        # contract's actor ref.
        assert result.output.startswith("PROVIDER_EXECUTED::gpt-4::")
        assert result.provider_metadata["actor_reference"] == ACTOR

    def test_unregistered_actor_fails_loudly(self, _admission_log: None) -> None:
        hub = _DelegationHub()
        executor = _executor(hub)

        missing = PersonaEffectiveIR(
            name="MissingActor",
            version="1.0.0",
            fields={"provider": StringIR("openai"), "model": StringIR("gpt-4")},
            governance_metadata={
                "delegation": MapIR(
                    entries={
                        "max_depth": NumberIR(1),
                        "allowed_targets": ListIR(items=[StringIR("MissingActor@1.0.0")]),
                        "forbidden_targets": ListIR(items=[]),
                        "require_explicit": BooleanIR(False),
                    }
                )
            },
        )
        with pytest.raises(PersonaExecutionError, match="Cognition delegation failed") as excinfo:
            executor.execute(missing, {"query": QUERY}, _runtime_context())
        assert excinfo.value.__cause__ is not None


# ---------------------------------------------------------------------------
# Envelope crossing capture + SDK hydrator fidelity
# ---------------------------------------------------------------------------


class TestEnvelopeCrossingFidelity:
    def test_real_bridge_envelopes_hydrate_faithfully(
        self, _admission_log: None, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        hub = _DelegationHub()
        hub.personas.register(ACTOR, _engine_persona_model())
        executor = _executor(hub)

        captured: dict[str, Any] = {}
        original = CognitionEngineRuntime.execute_delegation

        def _capture(self_facade: Any, envelope: Any, **kwargs: Any) -> Any:
            captured["request"] = envelope
            response = original(self_facade, envelope, **kwargs)
            captured["response"] = response
            return response

        monkeypatch.setattr(
            "cognition.engine.runtime.CognitionEngineRuntime.execute_delegation", _capture
        )

        result = executor.execute(_persona_ir(), {"query": QUERY}, _runtime_context())

        assert result.provider_metadata["delegated"] is True

        request_hydrated = EnvelopeHydrator.hydrate_from_dict(captured["request"])
        assert request_hydrated is not None
        assert request_hydrated.envelope.envelope_kind.value == "delegation"
        assert request_hydrated.envelope.envelope_type.value == "delegation.request"
        assert request_hydrated.envelope.envelope_version == 1
        assert request_hydrated.payload["actor_reference"] == ACTOR
        assert request_hydrated.payload["query"] == QUERY
        assert request_hydrated.payload["execution_id"] == "exec-s3-1"

        response_hydrated = EnvelopeHydrator.hydrate_from_dict(captured["response"])
        assert response_hydrated is not None
        assert response_hydrated.envelope.envelope_type.value == "delegation.response"
        assert response_hydrated.payload["execution_id"] == "exec-s3-1"
        assert response_hydrated.payload["actor_reference"] == ACTOR

    def test_envelopes_round_trip_through_json(self, _admission_log: None) -> None:
        hub = _DelegationHub()
        hub.personas.register(ACTOR, _engine_persona_model())
        executor = _executor(hub)
        facade = CognitionEngineRuntime()

        from cognition.delegation import ActorType, DelegationRequest

        from chorais.natos.execution_identity import compute_delegation_identity

        # D-8 (§9.3, RATIFIED as DR-1; S4): delegation requests carry the
        # Chorais-assigned counter and computed identity. Amended per the
        # S6 smoke-amend precedent — the S3 minimal request predates the
        # ratified S4 carriage and the §9.6 materialisation gate.
        counter = 1
        identity = compute_delegation_identity(
            execution_id="exec-s3-1",
            stage_id="stage-1",
            actor_reference=ACTOR,
            actor_type=ActorType.PERSONA.value,
            context_values={},
            execution_parameters={},
            delegation_counter=counter,
        )
        request = DelegationRequest(
            execution_id="exec-s3-1",
            stage_id="stage-1",
            actor_reference=ACTOR,
            actor_type=ActorType.PERSONA,
            query=QUERY,
            runtime_metadata={
                "delegation_counter": counter,
                "delegation_identity": identity,
            },
        )
        envelope = PersonaExecutor._materialise_delegation_request(request)
        # D-8 (§9.3; S4): the envelope id derives from the delegation identity.
        assert envelope.id == f"delegation-request-{identity}"
        hydrated = EnvelopeHydrator.hydrate_from_json(envelope.to_json())
        assert hydrated is not None
        assert hydrated.payload == request.to_dict()

        response_envelope = facade.execute_delegation(
            envelope.to_dict(), repo_root=REPO_ROOT, runtime_hub=hub
        )
        hydrated_response = EnvelopeHydrator.hydrate_from_dict(response_envelope)
        assert hydrated_response is not None
        assert hydrated_response.envelope.envelope_type.value == "delegation.response"
        # D-8 (§9.4; S4): the facade echoes the pair into replay_metadata.
        assert response_envelope["payload"]["replay_metadata"] == {
            "delegation_counter": counter,
            "delegation_identity": identity,
        }


# ---------------------------------------------------------------------------
# Gate precedence + cluster arbitration through the full stack
# ---------------------------------------------------------------------------


class TestIntegratedGateAndArbitration:
    def test_admission_refusal_through_full_execute(
        self, _admission_log: None, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        hub = _DelegationHub()
        hub.personas.register(ACTOR, _engine_persona_model())
        executor = _executor(hub)

        blocked_context = _runtime_context(
            metadata={
                "governanceMetadata": {
                    "governanceId": "gov-s3",
                    "governance_schema_version": "chorais-governance:1.0.0",
                    "provider_allowlist": ["other-provider"],
                }
            }
        )
        with pytest.raises(PersonaProviderError, match="admission gate blocked"):
            executor.execute(_persona_ir(), {"query": QUERY}, blocked_context)

    def test_cluster_arbitration_shape_unchanged(
        self, _admission_log: None, tmp_path: Any
    ) -> None:
        hub = _DelegationHub()
        hub.personas.register(ACTOR, _engine_persona_model())
        executor = _executor(hub)
        cluster_executor = ClusterExecutor(executor)

        cluster_ir = ClusterIR(name="ReviewCluster", version="1.0.0", cognition={}, config={})
        context = _runtime_context(
            persona_id=None,
            cluster_id="review-cluster",
            metadata={
                "governanceMetadata": {
                    "governanceId": "gov-s3",
                    "governance_schema_version": "chorais-governance:1.0.0",
                    "provider_allowlist": ["openai"],
                },
                "persona_irs": {"p1": _persona_ir(), "p2": _persona_ir()},
            },
        )
        result = cluster_executor.execute(cluster_ir, {"query": QUERY}, context)

        assert set(result.arbitration_metadata) == {
            "strategy",
            "selected_persona",
            "attempted_personas",
            "successful_personas",
            "failed_personas",
        }
        assert result.arbitration_metadata["strategy"] == "first_non_empty"
        assert result.arbitration_metadata["failed_personas"] == []
        assert result.safety_violations == []

    def test_default_path_repeat_runs_identical(
        self, _admission_log: None, tmp_path: Any
    ) -> None:
        backend = MockProviderBackend(response={"text": "stable"})
        registry = MockProviderRegistry()
        registry.register_backend("openai", backend, identity_version="1.0")
        executor = PersonaExecutor(registry)

        plain = PersonaEffectiveIR(
            name="InProcessAnalyst",
            version="1.0.0",
            fields={"provider": StringIR("openai"), "model": StringIR("gpt-4")},
        )
        first = executor.execute(plain, {"query": QUERY}, _runtime_context())
        second = executor.execute(plain, {"query": QUERY}, _runtime_context())

        assert first.output == second.output == "stable"
        assert backend.call_count == 2