"""HITL-3 Batch M — M.5.2 Prompt Projection and Provider Request Assembly tests.

Covers the M.5.2 stage (requests only — DP-1/DP-5: no provider execution,
no transport, no retries, no fallback anywhere in this suite):

- Golden: any valid stdlib persona materialises (M.5.1 derived surfaces) ->
  prompt builds (shared orchestrator prelude) -> projects
  (``render_text_prompt``) -> assembles into a complete provider-ready
  request artefact mirroring the canonical ``ProviderRequest`` field names.
  Carriage proven: D-8 identity echo, D-7 replay metadata, governance
  metadata, routing metadata, DR-S6-2 query lineage, behaviour state
  (D-2 position), execution parameters — without provider execution.
- Builder-chain completeness: delegated execution and request assembly build
  byte-identical prompts (single ``prepare_persona_prompt`` implementation).
- Host-seam convertibility: the artefact converts to the typed canonical
  ``ProviderRequest`` with the host assigning the wall-clock timestamp.
- Determinism: identical inputs produce byte-identical artefacts regardless
  of execution time (wall-clock excluded; ``signal.timestamp`` is ``None``
  until the M.5.3 seam assigns it).
- Dark: contract-shape violations, query-lineage absence, unresolved and
  non-persona actors, provider-routing absence (M-S9 loud-fail family).
- Integration: the REAL delegated envelope (captured from the
  ``PersonaExecutor`` scena path) feeds assembly; the delegated execution
  path and Mode B response shape remain unchanged.
"""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from unittest.mock import patch

import pytest

from cognition.delegation import ActorType, DelegationRequest
from cognition.engine.contracts import PersonaModel as EnginePersonaModel
from cognition.engine.runtime import CognitionEngineRuntime
from cognition.registry.resolve import resolve_reference

from chorais.cli.cognition_integration import run_cognition_delegation
from chorais.natos.execution_identity import compute_delegation_identity
from chorais.providers.models import ProviderRequest, ProviderSignal
from chorais.runtime.persona_executor import PersonaExecutor

REPO_ROOT = Path(__file__).resolve().parents[1]
QUERY = "Analyse the quarterly incident report"
EXECUTION_ID = "exec-m5s2-1"
STAGE_ID = "cognition.m5s2.test"
TRACE_ID = "trace-m5s2-1"

# Derived analyst materialisation (M.5.1 D-1/D-2/D-4 rules).
EXPECTED_ANALYST_WEIGHTS = {
    "logical_structure": 1.0,
    "consistency_checking": 0.9,
    "argument_decomposition": 0.8,
}
EXPECTED_ANALYST_MEMORY_FIELDS = {"contradiction_map", "structural_notes"}

# All valid core stdlib personas (any-valid-stdlib-persona breadth).
STDLIB_PERSONAS = [
    "analyst@1.0.0",
    "creative@1.0.0",
    "ethicist@1.0.0",
    "researcher@1.0.0",
    "safety_officer@1.0.0",
    "strategist@1.0.0",
]


# ---------------------------------------------------------------------------
# Harness
# ---------------------------------------------------------------------------


def _delegation_identity(actor_reference: str = "analyst@1.0.0", counter: int = 1) -> str:
    """Chorais-side identity via the authoritative identity owner (D-8)."""
    return compute_delegation_identity(
        execution_id=EXECUTION_ID,
        stage_id=STAGE_ID,
        actor_reference=actor_reference,
        actor_type=ActorType.PERSONA.value,
        context_values={"execution_id": EXECUTION_ID, "trace_id": TRACE_ID},
        execution_parameters={"requested_provider": "openai"},
        delegation_counter=counter,
    )


def _request(**overrides: Any) -> DelegationRequest:
    fields: dict[str, Any] = {
        "execution_id": EXECUTION_ID,
        "stage_id": STAGE_ID,
        "actor_reference": "analyst@1.0.0",
        "actor_type": ActorType.PERSONA,
        "query": QUERY,
        "context": {"execution_id": EXECUTION_ID, "trace_id": TRACE_ID},
        "runtime_metadata": {
            "provider": "openai",
            "model": "gpt-4o-mini",
            "delegation_counter": 1,
            "delegation_identity": _delegation_identity(),
        },
        "governance_metadata": {
            "risk_level": "medium",
            "governance_contract": {
                "governance_schema_version": "chorais-governance:1.0.0",
                "governance_profile_id": "default",
            },
        },
        "memory_references": ("mem://incidents/q3",),
        "execution_parameters": {"temperature": 0.2},
    }
    fields.update(overrides)
    return DelegationRequest(**fields)


def _envelope(request: DelegationRequest) -> dict[str, Any]:
    """Authoritative NATOS materialisation (the real delegated envelope)."""
    return PersonaExecutor._materialise_delegation_request(request).to_dict()


def _assemble(
    envelope: Any,
    *,
    runtime_hub: Any = None,
    repo_root: Path | str = REPO_ROOT,
) -> dict[str, Any]:
    return CognitionEngineRuntime().assemble_provider_request(
        envelope, repo_root=repo_root, runtime_hub=runtime_hub
    )


def _user_section(rendered: str) -> str:
    """Extract the USER section of the projected prompt (DR-S6-5 surface)."""
    return rendered.split("USER:\n", 1)[1].split("\n\nASSISTANT:", 1)[0]


# ---------------------------------------------------------------------------
# Golden — provider-ready request assembly
# ---------------------------------------------------------------------------


class TestGoldenRequestAssembly:
    def test_analyst_produces_complete_provider_ready_request(self) -> None:
        artefact = _assemble(_envelope(_request()))

        # Canonical ProviderRequest field-name parity (plain-dict contract).
        assert set(artefact) == {
            "provider_name",
            "model_name",
            "signal",
            "parameters",
            "metadata",
        }
        assert artefact["provider_name"] == "openai"
        assert artefact["model_name"] == "gpt-4o-mini"

        signal = artefact["signal"]
        assert set(signal) == {"text", "metadata", "source", "timestamp"}
        assert signal["source"] == "system"
        assert signal["timestamp"] is None  # host assigns at the M.5.3 seam
        assert signal["text"].startswith("SYSTEM:\n")
        assert signal["text"].endswith("\n\nASSISTANT:\n")
        assert signal["metadata"]["persona_id"] == "analyst"
        # Stdlib personas materialise the manifest version form ("1.0"),
        # not the directory form ("1.0.0") — the artefact echoes the
        # materialised model verbatim.
        assert signal["metadata"]["version"] == "1.0"
        assert signal["metadata"]["projection"] == {
            "builder": "PersonaPromptBuilder",
            "renderer": "render_text_prompt",
        }

        # DR-S6-5: the USER section is the query and nothing else.
        assert _user_section(signal["text"]) == QUERY

        metadata = artefact["metadata"]
        assert metadata["execution_id"] == EXECUTION_ID
        assert metadata["stage_id"] == STAGE_ID
        assert metadata["actor_reference"] == "analyst@1.0.0"
        assert metadata["actor_type"] == "persona"
        assert metadata["query"] == QUERY  # DR-S6-2 lineage surface

        # D-8 identity echo / D-7 replay carriage — verbatim, never re-derived.
        assert metadata["replay_metadata"] == {
            "delegation_counter": 1,
            "delegation_identity": _delegation_identity(),
        }

        # Governance carriage (resolved context + verbatim contract echo).
        assert metadata["governance"] == {
            "profile_id": "default",
            "policy_version": "chorais-governance:1.0.0",
            "risk_level": "medium",
            "governance_contract": {
                "governance_schema_version": "chorais-governance:1.0.0",
                "governance_profile_id": "default",
            },
        }

        # Routing carriage (host-owned routing, echoed as resolved).
        assert metadata["routing"] == {"provider": "openai", "model": "gpt-4o-mini"}

        # Behaviour-state carriage (D-2 position: modes carried, triggers
        # stay engine-derived — triggered_modes remains [] by design).
        assert metadata["behaviour_state"]["active_modes"] == ["strict_analysis"]
        assert metadata["behaviour_state"]["triggered_modes"] == []

        assert metadata["memory_references"] == ["mem://incidents/q3"]

        # Execution parameters propagate verbatim (no cognition-owned defaults).
        assert artefact["parameters"] == {"temperature": 0.2}

        # The structured prompt is the canonical builder output with the
        # M.5.1 derived surfaces and S6 query lineage.
        prompt = metadata["prompt"]
        assert prompt["prompt_type"] == "persona"
        assert prompt["query"] == QUERY
        # Effective weights = declared base weights + the WeightComposition
        # engine's fixed biases (M.3 finding: +0.1 intent/risk biases).
        effective_weights = dict(prompt["weights"])
        assert effective_weights.pop("intent_bias") == 0.1
        assert effective_weights.pop("risk_bias") == 0.1
        assert effective_weights == EXPECTED_ANALYST_WEIGHTS
        assert prompt["persona"]["persona_id"] == "analyst"
        assert prompt["cognition"]["governance"] == {
            "profile_id": "default",
            "policy_version": "chorais-governance:1.0.0",
        }
        assert set(prompt["memory_snapshot"]["state"]) == EXPECTED_ANALYST_MEMORY_FIELDS

    @pytest.mark.parametrize("reference", STDLIB_PERSONAS)
    def test_any_valid_stdlib_persona_produces_provider_ready_request(
        self, reference: str
    ) -> None:
        request = _request(
            actor_reference=reference,
            runtime_metadata={
                "provider": "openai",
                "delegation_counter": 1,
                "delegation_identity": _delegation_identity(actor_reference=reference),
            },
        )
        artefact = _assemble(_envelope(request))

        assert set(artefact) == {
            "provider_name",
            "model_name",
            "signal",
            "parameters",
            "metadata",
        }
        assert artefact["provider_name"] == "openai"
        assert artefact["model_name"] is None  # model absent -> contract-optional
        assert _user_section(artefact["signal"]["text"]) == QUERY
        assert artefact["signal"]["timestamp"] is None

        metadata = artefact["metadata"]
        assert metadata["execution_id"] == EXECUTION_ID
        assert metadata["stage_id"] == STAGE_ID
        assert metadata["actor_reference"] == reference
        assert metadata["actor_type"] == "persona"
        assert metadata["query"] == QUERY
        assert metadata["replay_metadata"]["delegation_counter"] == 1
        assert metadata["replay_metadata"]["delegation_identity"] == _delegation_identity(
            actor_reference=reference
        )
        assert metadata["governance"]["risk_level"] == "medium"
        assert metadata["routing"] == {"provider": "openai"}
        assert isinstance(metadata["behaviour_state"], dict)
        assert metadata["behaviour_state"]["triggered_modes"] == []
        prompt = metadata["prompt"]
        assert prompt["query"] == QUERY
        assert prompt["persona"]["version"] == "1.0"

    def test_artefact_converts_to_canonical_provider_request(self) -> None:
        artefact = _assemble(_envelope(_request()))
        signal = artefact["signal"]

        # Host-side conversion at the M.5.3 seam: the host assigns the
        # wall-clock timestamp; every other field converts as carried.
        provider_request = ProviderRequest(
            provider_name=artefact["provider_name"],
            model_name=artefact["model_name"],
            signal=ProviderSignal(
                text=signal["text"],
                metadata=signal["metadata"],
                source=signal["source"],
                timestamp=datetime.now(timezone.utc),
            ),
            parameters=artefact["parameters"],
            metadata=artefact["metadata"],
        )
        converted = provider_request.to_dict()
        assert converted["provider_name"] == artefact["provider_name"]
        assert converted["model_name"] == artefact["model_name"]
        assert converted["signal"]["text"] == signal["text"]
        assert converted["signal"]["source"] == signal["source"]
        assert converted["signal"]["metadata"] == signal["metadata"]
        assert converted["parameters"] == artefact["parameters"]
        assert converted["metadata"] == artefact["metadata"]

    def test_execution_and_assembly_build_identical_prompts(self) -> None:
        envelope = _envelope(_request())
        runtime = CognitionEngineRuntime()
        artefact = runtime.assemble_provider_request(envelope, repo_root=REPO_ROOT)
        response = runtime.execute_delegation(envelope, repo_root=REPO_ROOT)

        # Single prelude implementation: the delegated execution output and
        # the assembled request carry the same structured prompt.
        executed_prompt = response["payload"]["outputs"]["selected_output"]["prompt"]
        assert executed_prompt == artefact["metadata"]["prompt"]

    def test_identity_less_request_assembles_with_empty_replay_carriage(self) -> None:
        # Non-seam callers carry no counters; the echo stays empty exactly as
        # the response contract treats them (permissive facade parity). The
        # Chorais NATOS materialiser itself loud-fails on identity absence
        # (D-8 §9.6), so the facade-level raw envelope is constructed here.
        request = _request(runtime_metadata={"provider": "local"})
        envelope = {
            "envelope_kind": "delegation",
            "envelope_type": "delegation.request",
            "payload": request.to_dict(),
        }
        artefact = _assemble(envelope)
        assert artefact["metadata"]["replay_metadata"] == {}


# ---------------------------------------------------------------------------
# Determinism
# ---------------------------------------------------------------------------


class TestAssemblyDeterminism:
    def test_identical_inputs_produce_identical_artefacts(self) -> None:
        envelope = _envelope(_request())
        first = _assemble(envelope)
        second = CognitionEngineRuntime().assemble_provider_request(
            envelope, repo_root=REPO_ROOT
        )

        first_json = json.dumps(first, sort_keys=True, default=str)
        second_json = json.dumps(second, sort_keys=True, default=str)
        assert first_json == second_json
        # Wall-clock exclusion (D-8): no timestamp is baked into the artefact.
        assert first["signal"]["timestamp"] is None
        assert "created_at" not in first

    def test_fresh_resolution_is_equally_deterministic(self) -> None:
        envelope = _envelope(_request())
        first = _assemble(envelope)
        second = _assemble(envelope)
        assert first == second


# ---------------------------------------------------------------------------
# Dark — loud failures (M-S9 family)
# ---------------------------------------------------------------------------


class TestAssemblyDark:
    def test_non_mapping_envelope_fails_type_loud(self) -> None:
        with pytest.raises(TypeError, match="delegation envelope must be a mapping"):
            _assemble("not-a-mapping")

    def test_wrong_envelope_kind_fails_loud(self) -> None:
        envelope = _envelope(_request())
        envelope["envelope_kind"] = "response"
        with pytest.raises(ValueError, match="envelope_kind must be 'delegation'"):
            _assemble(envelope)

    def test_wrong_envelope_type_fails_loud(self) -> None:
        envelope = _envelope(_request())
        envelope["envelope_type"] = "delegation.response"
        with pytest.raises(ValueError, match="envelope_type must be 'delegation.request'"):
            _assemble(envelope)

    def test_non_mapping_payload_fails_type_loud(self) -> None:
        envelope = {
            "envelope_kind": "delegation",
            "envelope_type": "delegation.request",
            "payload": "not-a-mapping",
        }
        with pytest.raises(TypeError, match="payload must be a mapping"):
            _assemble(envelope)

    def test_missing_required_request_key_fails_loud(self) -> None:
        payload = _envelope(_request())["payload"]
        del payload["query"]
        with pytest.raises(ValueError, match="missing required key: query"):
            _assemble({"envelope_kind": "delegation", "envelope_type": "delegation.request", "payload": payload})

    def test_unknown_request_key_fails_loud(self) -> None:
        payload = _envelope(_request())["payload"]
        payload["bogus"] = 1
        with pytest.raises(ValueError, match="unknown key: bogus"):
            _assemble({"envelope_kind": "delegation", "envelope_type": "delegation.request", "payload": payload})

    def test_unresolvable_actor_fails_loud(self) -> None:
        request = _request(actor_reference="ghost@9.9.9")
        with pytest.raises(ValueError, match="ghost@9.9.9"):
            _assemble(_envelope(request))

    def test_non_persona_actor_fails_loud(self) -> None:
        # A cluster actor resolves, but provider-ready persona request
        # assembly requires a PersonaModel (S7: one actor per delegation).
        request = _request(
            actor_reference="mediator@1.0.0",
            actor_type=ActorType.CLUSTER,
        )
        with pytest.raises(ValueError, match="did not resolve to a PersonaModel"):
            _assemble(_envelope(request))

    @pytest.mark.parametrize("provider", [None, "", "   "])
    def test_missing_provider_routing_fails_loud(self, provider: Any) -> None:
        runtime_metadata = {
            "delegation_counter": 1,
            "delegation_identity": _delegation_identity(),
        }
        if provider is not None:
            runtime_metadata["provider"] = provider
        request = _request(runtime_metadata=runtime_metadata)
        with pytest.raises(ValueError, match="no provider routing"):
            _assemble(_envelope(request))

    def test_blank_query_fails_loud(self) -> None:
        # Query-lineage absence: the canonical task input is contract-required
        # and never silently normalised (M-S9; DR-S6-2).
        with pytest.raises(ValueError, match="query"):
            _request(query="   ")


# ---------------------------------------------------------------------------
# Integration — real delegated envelope + unchanged delegated path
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
    def get_registry(self, name: str) -> Any:
        if name == "personas":
            return self.personas
        raise KeyError(name)

    def __init__(self) -> None:
        self.personas = _PersonasRegistryStub()
        # M.5.3 amendment (D-M5.3-1): the delegated path now exercises the
        # host-owned provider runtime, so the hub exposes the runtime
        # providers registry surface that ``invoke_provider`` resolves through.
        self.runtime_backend = _RuntimeProviderBackend()
        self.providers = _ProvidersRegistryStub(self.runtime_backend)


def _hub_persona() -> EnginePersonaModel:
    return EnginePersonaModel(
        persona_id="DelegatedAnalyst@1.0.0",
        version="1.0.0",
        cognition={"role": "analyst"},
        config={"temperature": 0.2},
    )


class TestDelegatedEnvelopeIntegration:
    def test_real_delegated_envelope_feeds_assembly_with_identity_echo(
        self, tmp_path: Any, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        """The REAL scena-path delegation envelope assembles as-is.

        M.5.3 note (D-M5.3-1): the delegated path now executes the host-owned
        provider runtime during this test; the request-envelope and assembly
        assertions below are unchanged.
        """
        monkeypatch.setattr(
            "chorais.execution.admission_runtime._ADMISSION_LOG_PATH",
            tmp_path / "admission-m5s2.md",
        )
        hub = _DelegationHub()
        hub.personas.register("DelegatedAnalyst@1.0.0", _hub_persona())

        captured: list[dict[str, Any]] = []
        original = CognitionEngineRuntime.execute_delegation

        def _capture(facade: Any, envelope: dict[str, Any], **kwargs: Any) -> dict[str, Any]:
            captured.append(dict(envelope))
            return original(facade, envelope, **kwargs)

        monkeypatch.setattr(
            "cognition.engine.runtime.CognitionEngineRuntime.execute_delegation", _capture
        )

        with patch(
            "chorais.runtime.persona_executor.coerce_runtime_registry_hub", lambda hub: hub
        ):
            executor = PersonaExecutor(registry_hub=hub)
        executor.execute(
            _delegating_persona_ir(), {"query": QUERY}, _delegating_runtime_context()
        )
        assert captured, "the real delegated path must have crossed the bridge"

        real_envelope = captured[0]
        artefact = _assemble(real_envelope, runtime_hub=hub)

        payload = real_envelope["payload"]
        assert artefact["metadata"]["execution_id"] == payload["execution_id"]
        assert artefact["metadata"]["actor_reference"] == payload["actor_reference"]
        assert artefact["metadata"]["replay_metadata"] == {
            "delegation_counter": payload["runtime_metadata"]["delegation_counter"],
            "delegation_identity": payload["runtime_metadata"]["delegation_identity"],
        }
        assert artefact["metadata"]["routing"] == {
            "provider": payload["runtime_metadata"]["provider"],
            "model": payload["runtime_metadata"]["model"],
        }
        assert artefact["provider_name"] == payload["runtime_metadata"]["provider"]
        assert artefact["model_name"] == payload["runtime_metadata"]["model"]
        assert artefact["metadata"]["query"] == payload["query"]
        assert _user_section(artefact["signal"]["text"]) == payload["query"]

    def test_mode_b_delegated_path_response_shape_unchanged(self) -> None:
        hub = _DelegationHub()
        hub.personas.register("DelegatedAnalyst@1.0.0", _hub_persona())
        response, response_envelope = run_cognition_delegation(
            query=QUERY,
            actor_reference="DelegatedAnalyst@1.0.0",
            provider="openai",
            execution_id=EXECUTION_ID,
            trace_id=TRACE_ID,
            runtime_hub=hub,
            repo_root=REPO_ROOT,
        )

        assert response_envelope["natos_version"] == "1.0.0"
        assert response_envelope["envelope_kind"] == "delegation"
        assert response_envelope["envelope_type"] == "delegation.response"
        assert response_envelope["envelope_version"] == 1
        payload = response_envelope["payload"]
        assert payload["execution_id"] == EXECUTION_ID
        assert payload["actor_reference"] == "DelegatedAnalyst@1.0.0"
        assert payload["replay_metadata"]["delegation_counter"] == 1
        assert payload["replay_metadata"]["delegation_identity"]
        assert response_envelope["id"] == (
            f"delegation-response-{payload['replay_metadata']['delegation_identity']}"
        )
        assert response.execution_id == EXECUTION_ID


# ---------------------------------------------------------------------------
# Delegating-scena harness helpers (mirror the S4 golden harness)
# ---------------------------------------------------------------------------


def _delegating_persona_ir() -> Any:
    from chord.ir.types import (
        BooleanIR,
        ListIR,
        MapIR,
        NumberIR,
        PersonaEffectiveIR,
        StringIR,
    )

    return PersonaEffectiveIR(
        name="DelegatedAnalyst",
        version="1.0.0",
        fields={"provider": StringIR("openai"), "model": StringIR("gpt-4")},
        governance_metadata={
            "delegation": MapIR(
                entries={
                    "max_depth": NumberIR(1),
                    "allowed_targets": ListIR(items=[StringIR("DelegatedAnalyst@1.0.0")]),
                    "forbidden_targets": ListIR(items=[]),
                    "require_explicit": BooleanIR(False),
                }
            )
        },
    )


def _delegating_runtime_context() -> Any:
    from datetime import datetime as _dt

    from chorais.runtime.context import ExecutionContext, ProviderContext

    return ExecutionContext(
        request_id="req-m5s2",
        timestamp=_dt.now(timezone.utc),
        persona_id="DelegatedAnalyst@1.0.0",
        cluster_id=None,
        assembly_id=None,
        execution_id=EXECUTION_ID,
        trace_id=TRACE_ID,
        # M.5.3 amendment (D-M5.3-1): the delegated path exercises the host
        # provider runtime, which requires the production provider-context
        # infrastructure (retired S3/S4 harness assumption; see the M.5.3
        # Evidence Re-Baselining Appendix).
        provider_context=ProviderContext(),
        metadata={
            "governanceMetadata": {
                "governanceId": "gov-m5s2",
                "governance_schema_version": "chorais-governance:1.0.0",
                "provider_allowlist": ["openai"],
            }
        },
    )