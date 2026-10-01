"""HITL-3 Batch M — M.4.4 S3 unit validation: delegation seam decision mechanics.

Unit area of the S3 validation mandate. Covers, in isolation from full
execution:

- DelegationProfile extraction from authored governance metadata (R4: the
  authoritative policy type is derived through GovernanceProfile — no second
  policy system).
- The DR-S3 authorisation predicate (sub-rulings 1-4: actor_reference target
  identity, bridge-crossing max_depth, require_explicit, exact match,
  forbidden-wins, default-green).
- DelegationRequest construction semantics at the seam (identity derivation,
  verbatim query, D-4 values-in-context, D-5 governance mirror, D-8 stable
  runtime metadata).
- NATOS delegation envelope materialisation/dematerialisation (D-2/Q-M4-1).
- Facade envelope validation and DelegationRequest -> ExecutionContext
  translation (F2: no third ExecutionContext).
"""

from __future__ import annotations

import re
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
    PersonaIR,
    StringIR,
)
from cognition.delegation import ActorType, DelegationRequest, DelegationResponse
from cognition.engine.contracts import ExecutionContext as EngineExecutionContext
from cognition.engine.contracts import GovernanceContext as EngineGovernanceContext
from cognition.engine.contracts import PersonaModel as EnginePersonaModel
from chorais.runtime.context import ExecutionContext
from chorais.runtime.errors import PersonaProviderError
from chorais.runtime.persona_executor import PersonaExecutor

REPO_ROOT = Path(__file__).resolve().parents[2]

ACTOR = "DelegatedAnalyst@1.0.0"


# ---------------------------------------------------------------------------
# Harness
# ---------------------------------------------------------------------------


def _rules_ir(
    *,
    max_depth: Any = 1,
    allowed: tuple[str, ...] = (ACTOR,),
    forbidden: tuple[str, ...] = (),
    require_explicit: bool = False,
) -> MapIR:
    return MapIR(
        entries={
            "max_depth": NumberIR(max_depth),
            "allowed_targets": ListIR(items=[StringIR(t) for t in allowed]),
            "forbidden_targets": ListIR(items=[StringIR(t) for t in forbidden]),
            "require_explicit": BooleanIR(require_explicit),
        }
    )


def _persona_ir(
    *,
    with_delegation: bool = True,
    rules: MapIR | None = None,
) -> PersonaIR | PersonaEffectiveIR:
    governance_metadata: dict[str, Any] = {}
    if with_delegation:
        governance_metadata["delegation"] = rules if rules is not None else _rules_ir()
    return PersonaEffectiveIR(
        name="DelegatedAnalyst",
        version="1.0.0",
        fields={"provider": StringIR("openai"), "model": StringIR("gpt-4")},
        governance_metadata=governance_metadata,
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


def _executor() -> PersonaExecutor:
    with patch("chorais.runtime.persona_executor.coerce_runtime_registry_hub", lambda hub: hub):
        return PersonaExecutor(registry_hub=object())


def _request_payload(input_data: Any = "Summarise the incident") -> dict[str, Any]:
    return {
        "persona": {"name": "DelegatedAnalyst", "version": "1.0.0"},
        "input": input_data,
        "memory": [{"id": "mem-1", "value": "prior context"}, "raw-value"],
        "provider_config": {"temperature": 0.2, "max_tokens": 128},
        "context": {},
    }


def _response_envelope_dict(response: DelegationResponse) -> dict[str, Any]:
    payload = response.to_dict()
    return {
        "natos_version": "1.0.0",
        "envelope_kind": "delegation",
        "envelope_type": "delegation.response",
        "envelope_version": 1,
        "id": "delegation-response-fixed",
        "trace_hash": "trace-fixed",
        "created_at": "2026-01-01T00:00:00+00:00",
        "metadata": {"execution_id": response.execution_id},
        "payload": payload,
    }


# ---------------------------------------------------------------------------
# Policy extraction (R4)
# ---------------------------------------------------------------------------


class TestDelegationPolicyExtraction:
    def test_plain_persona_ir_has_no_policy(self) -> None:
        plain = PersonaIR(name="Analyst", version="1.0.0", cognition={}, config={})
        assert PersonaExecutor._delegation_policy(plain) is None

    def test_effective_ir_without_delegation_key_has_no_policy(self) -> None:
        assert PersonaExecutor._delegation_policy(_persona_ir(with_delegation=False)) is None

    def test_authored_rules_derive_authoritative_profile(self) -> None:
        profile = PersonaExecutor._delegation_policy(
            _persona_ir(
                rules=_rules_ir(
                    max_depth=2,
                    allowed=("Zeta@1.0", "Alpha@2.0", "Alpha@2.0"),
                    forbidden=("Blocked@1.0",),
                    require_explicit=True,
                )
            )
        )
        assert profile.max_depth == 2
        assert profile.allowed_targets == ("Alpha@2.0", "Zeta@1.0")
        assert profile.forbidden_targets == ("Blocked@1.0",)
        assert profile.require_explicit is True

    def test_non_mapping_delegation_value_fails_loudly(self) -> None:
        with pytest.raises(ValueError, match="delegation.*must be a mapping"):
            PersonaExecutor._delegation_policy(
                _persona_ir(rules=ListIR(items=[StringIR("not-a-map")]))
            )

    def test_malformed_max_depth_fails_loudly(self) -> None:
        rules = MapIR(
            entries={
                "max_depth": StringIR("abc"),
                "allowed_targets": ListIR(items=[]),
                "forbidden_targets": ListIR(items=[]),
                "require_explicit": BooleanIR(False),
            }
        )
        with pytest.raises(ValueError):
            PersonaExecutor._delegation_policy(_persona_ir(rules=rules))

    def test_negative_max_depth_fails_loudly(self) -> None:
        rules = _rules_ir(max_depth=-1)
        with pytest.raises(ValueError, match="max_depth must be >= 0"):
            PersonaExecutor._delegation_policy(_persona_ir(rules=rules))


# ---------------------------------------------------------------------------
# Authorisation predicate (DR-S3 sub-rulings 1-4)
# ---------------------------------------------------------------------------


class TestDelegationAuthorisation:
    def _profile(self, **kwargs: Any) -> Any:
        from chorais.runtime.orchestration import DelegationProfile

        return DelegationProfile(**kwargs)

    def test_default_profile_prohibits_delegation(self) -> None:
        assert self._profile().max_depth == 0
        assert (
            PersonaExecutor._delegation_authorised(self._profile(), ACTOR, _runtime_context())
            is False
        )

    def test_max_depth_one_authorises(self) -> None:
        profile = self._profile(max_depth=1)
        assert (
            PersonaExecutor._delegation_authorised(profile, ACTOR, _runtime_context()) is True
        )

    def test_forbidden_target_wins_even_when_allowed(self) -> None:
        profile = self._profile(max_depth=1, allowed_targets=(ACTOR,), forbidden_targets=(ACTOR,))
        assert (
            PersonaExecutor._delegation_authorised(profile, ACTOR, _runtime_context()) is False
        )

    def test_allowed_targets_require_exact_match(self) -> None:
        profile = self._profile(max_depth=1, allowed_targets=("Other@1.0",))
        assert (
            PersonaExecutor._delegation_authorised(profile, ACTOR, _runtime_context()) is False
        )
        assert (
            PersonaExecutor._delegation_authorised(profile, "Other@1.0", _runtime_context())
            is True
        )

    def test_empty_allowed_targets_are_unrestricted(self) -> None:
        profile = self._profile(max_depth=1, allowed_targets=())
        assert (
            PersonaExecutor._delegation_authorised(profile, "Anything@9.9", _runtime_context())
            is True
        )

    def test_require_explicit_demands_execution_flag(self) -> None:
        profile = self._profile(max_depth=1, require_explicit=True)
        assert (
            PersonaExecutor._delegation_authorised(profile, ACTOR, _runtime_context()) is False
        )
        flagged = _runtime_context(execution_flags={"delegation": True})
        assert PersonaExecutor._delegation_authorised(profile, ACTOR, flagged) is True

    def test_explicit_flag_harmless_without_require_explicit(self) -> None:
        profile = self._profile(max_depth=1, require_explicit=False)
        flagged = _runtime_context(execution_flags={"delegation": True})
        assert PersonaExecutor._delegation_authorised(profile, ACTOR, flagged) is True

    def test_explicit_carrier_ignores_non_dict_flags(self) -> None:
        assert PersonaExecutor._delegation_explicit(_runtime_context()) is False
        assert PersonaExecutor._delegation_explicit(_runtime_context(execution_flags=None)) is False


# ---------------------------------------------------------------------------
# Request construction at the seam
# ---------------------------------------------------------------------------


class TestDelegationRequestConstruction:
    def test_full_field_mapping(self) -> None:
        executor = _executor()
        request = executor._build_delegation_request(
            persona_ir=_persona_ir(),
            actor_reference=ACTOR,
            provider_name="openai",
            model_name="gpt-4",
            request_payload=_request_payload(),
            context=_runtime_context(),
        )
        assert request.execution_id == "exec-s3-1"
        assert request.stage_id == ACTOR  # persona_id fallback
        assert request.actor_reference == ACTOR
        assert request.actor_type is ActorType.PERSONA
        assert request.query == "Summarise the incident"
        assert request.context["execution_id"] == "exec-s3-1"
        assert request.context["trace_id"] == "trace-s3-1"
        # D-4 values-in-context: both entry shapes preserved as values
        assert list(request.context["memory_values"]) == [
            {"id": "mem-1", "value": "prior context"},
            "raw-value",
        ]
        assert list(request.memory_references) == ["mem-1"]
        # D-8 (§9.3, RATIFIED as DR-1; S4): the seam now also carries the
        # Chorais-assigned per-execution delegation counter and the computed
        # delegation identity. Amended per the S6 smoke-amend precedent —
        # the S3 "stable runtime metadata only" pin predates the ratified
        # S4 counter carriage (S3 report §5.5 recorded the envelope-id half
        # of the same deferral).
        assert request.runtime_metadata["provider"] == "openai"
        assert request.runtime_metadata["model"] == "gpt-4"
        assert request.runtime_metadata["delegation_counter"] == 1
        assert re.fullmatch(r"[0-9a-f]{64}", request.runtime_metadata["delegation_identity"])
        # D-5: governance envelope mirrors the X.9 derivation (contract
        # freezing represents sequences as tuples)
        assert request.governance_metadata == {
            "governance_contract": {
                "governanceId": "gov-s3",
                "governance_schema_version": "chorais-governance:1.0.0",
                "provider_allowlist": ("openai",),
            }
        }
        assert request.execution_parameters == {
            "temperature": 0.2,
            "max_tokens": 128,
            "requested_provider": "openai",
            "requested_model": "gpt-4",
        }

    def test_stage_id_derivation_order(self) -> None:
        executor = _executor()
        clustered = executor._build_delegation_request(
            persona_ir=_persona_ir(),
            actor_reference=ACTOR,
            provider_name="openai",
            model_name="gpt-4",
            request_payload=_request_payload(),
            context=_runtime_context(cluster_id="cluster-9", assembly_id="asm-3"),
        )
        assert clustered.stage_id == "cluster-9"
        assembled = executor._build_delegation_request(
            persona_ir=_persona_ir(),
            actor_reference=ACTOR,
            provider_name="openai",
            model_name="gpt-4",
            request_payload=_request_payload(),
            context=_runtime_context(cluster_id=None, assembly_id="asm-3"),
        )
        assert assembled.stage_id == "asm-3"
        bare = executor._build_delegation_request(
            persona_ir=_persona_ir(),
            actor_reference=ACTOR,
            provider_name="openai",
            model_name="gpt-4",
            request_payload=_request_payload(),
            context=_runtime_context(
                cluster_id=None, assembly_id=None, persona_id=None
            ),
        )
        assert bare.stage_id == "persona"

    def test_execution_id_falls_back_to_request_id(self) -> None:
        executor = _executor()
        request = executor._build_delegation_request(
            persona_ir=_persona_ir(),
            actor_reference=ACTOR,
            provider_name="openai",
            model_name="gpt-4",
            request_payload=_request_payload(),
            context=_runtime_context(execution_id=None),
        )
        assert request.execution_id == "req-s3"

    def test_missing_execution_identity_fails_loudly(self) -> None:
        executor = _executor()
        with pytest.raises(ValueError, match="non-empty execution identity"):
            executor._build_delegation_request(
                persona_ir=_persona_ir(),
                actor_reference=ACTOR,
                provider_name="openai",
                model_name="gpt-4",
                request_payload=_request_payload(),
                context=_runtime_context(execution_id=None, request_id=None),
            )

    def test_query_stored_verbatim(self) -> None:
        executor = _executor()
        request = executor._build_delegation_request(
            persona_ir=_persona_ir(),
            actor_reference=ACTOR,
            provider_name="openai",
            model_name="gpt-4",
            request_payload=_request_payload(input_data="  padded query  "),
            context=_runtime_context(),
        )
        assert request.query == "  padded query  "

    def test_structured_input_renders_query_via_prompt_source(self) -> None:
        executor = _executor()
        request = executor._build_delegation_request(
            persona_ir=_persona_ir(),
            actor_reference=ACTOR,
            provider_name="openai",
            model_name="gpt-4",
            request_payload=_request_payload(input_data={"query": "structured question"}),
            context=_runtime_context(),
        )
        assert request.query == "structured question"


# ---------------------------------------------------------------------------
# NATOS materialisation / dematerialisation (D-2, Q-M4-1)
# ---------------------------------------------------------------------------


class TestDelegationEnvelopeMaterialisation:
    def test_request_envelope_shape_and_payload_verbatim(self) -> None:
        request = _executor()._build_delegation_request(
            persona_ir=_persona_ir(),
            actor_reference=ACTOR,
            provider_name="openai",
            model_name="gpt-4",
            request_payload=_request_payload(),
            context=_runtime_context(),
        )
        envelope = PersonaExecutor._materialise_delegation_request(request)
        assert envelope.envelope_kind.value == "delegation"
        assert envelope.envelope_type.value == "delegation.request"
        assert envelope.envelope_version == 1
        assert envelope.id.startswith("delegation-request-")
        assert envelope.metadata["execution_id"] == request.execution_id
        assert envelope.metadata["stage_id"] == request.stage_id
        assert envelope.metadata["actor_reference"] == request.actor_reference
        assert envelope.payload == request.to_dict()


class TestDelegationResponseDematerialisation:
    def _response(
        self,
        execution_id: str = "exec-s3-1",
        actor: str = ACTOR,
        request: Any = None,
    ) -> DelegationResponse:
        # D-8 (§9.3/§9.4; S4): responses consumed at the boundary echo the
        # delegation counter/identity the request carried — the real facade
        # echoes verbatim, so the harness mirrors that when a request is
        # supplied (amended per the S6 smoke-amend precedent).
        replay_metadata: dict[str, Any] = {}
        if request is not None:
            replay_metadata = {
                key: request.runtime_metadata[key]
                for key in ("delegation_counter", "delegation_identity")
                if key in request.runtime_metadata
            }
        return DelegationResponse(
            execution_id=execution_id,
            actor_reference=actor,
            outputs={"output": "cognitive result"},
            replay_metadata=replay_metadata,
        )

    def test_valid_response_dematerialises(self) -> None:
        request = _executor()._build_delegation_request(
            persona_ir=_persona_ir(),
            actor_reference=ACTOR,
            provider_name="openai",
            model_name="gpt-4",
            request_payload=_request_payload(),
            context=_runtime_context(),
        )
        response = PersonaExecutor._dematerialise_delegation_response(
            _response_envelope_dict(self._response(request=request)), request
        )
        assert response.execution_id == "exec-s3-1"
        assert response.outputs["output"] == "cognitive result"

    def test_wrong_envelope_kind_rejected(self) -> None:
        request = _executor()._build_delegation_request(
            persona_ir=_persona_ir(),
            actor_reference=ACTOR,
            provider_name="openai",
            model_name="gpt-4",
            request_payload=_request_payload(),
            context=_runtime_context(),
        )
        bad = _response_envelope_dict(self._response())
        bad["envelope_kind"] = "runtime"
        with pytest.raises(ValueError, match="envelope_kind must be 'delegation'"):
            PersonaExecutor._dematerialise_delegation_response(bad, request)

    def test_wrong_envelope_type_rejected(self) -> None:
        request = _executor()._build_delegation_request(
            persona_ir=_persona_ir(),
            actor_reference=ACTOR,
            provider_name="openai",
            model_name="gpt-4",
            request_payload=_request_payload(),
            context=_runtime_context(),
        )
        bad = _response_envelope_dict(self._response())
        bad["envelope_type"] = "delegation.request"
        with pytest.raises(ValueError, match="envelope_type must be 'delegation.response'"):
            PersonaExecutor._dematerialise_delegation_response(bad, request)

    def test_identity_drift_rejected(self) -> None:
        request = _executor()._build_delegation_request(
            persona_ir=_persona_ir(),
            actor_reference=ACTOR,
            provider_name="openai",
            model_name="gpt-4",
            request_payload=_request_payload(),
            context=_runtime_context(),
        )
        drifted = _response_envelope_dict(self._response(execution_id="exec-other"))
        with pytest.raises(ValueError, match="identity drift"):
            PersonaExecutor._dematerialise_delegation_response(drifted, request)

    def test_non_mapping_envelope_rejected(self) -> None:
        with pytest.raises(TypeError, match="NATOS envelope dict"):
            PersonaExecutor._dematerialise_delegation_response(["not", "a", "dict"], None)


# ---------------------------------------------------------------------------
# Facade envelope validation (cognition boundary)
# ---------------------------------------------------------------------------


def _request_envelope_dict(request: DelegationRequest) -> dict[str, Any]:
    return {
        "natos_version": "1.0.0",
        "envelope_kind": "delegation",
        "envelope_type": "delegation.request",
        "envelope_version": 1,
        "id": "delegation-request-fixed",
        "trace_hash": "trace-fixed",
        "created_at": "2026-01-01T00:00:00+00:00",
        "metadata": {"execution_id": request.execution_id},
        "payload": request.to_dict(),
    }


def _delegation_request() -> DelegationRequest:
    return DelegationRequest(
        execution_id="exec-s3-1",
        stage_id="stage-1",
        actor_reference=ACTOR,
        actor_type=ActorType.PERSONA,
        query="Summarise the incident",
    )


class TestFacadeEnvelopeValidation:
    def _facade(self) -> Any:
        from cognition.engine.runtime import CognitionEngineRuntime

        return CognitionEngineRuntime()

    def test_non_mapping_envelope_rejected(self) -> None:
        with pytest.raises(TypeError, match="must be a mapping"):
            self._facade().execute_delegation("not-a-mapping", repo_root=REPO_ROOT)

    def test_wrong_envelope_kind_rejected(self) -> None:
        envelope = _request_envelope_dict(_delegation_request())
        envelope["envelope_kind"] = "output"
        with pytest.raises(ValueError, match="envelope_kind must be 'delegation'"):
            self._facade().execute_delegation(envelope, repo_root=REPO_ROOT)

    def test_wrong_envelope_type_rejected(self) -> None:
        envelope = _request_envelope_dict(_delegation_request())
        envelope["envelope_type"] = "delegation.response"
        with pytest.raises(ValueError, match="envelope_type must be 'delegation.request'"):
            self._facade().execute_delegation(envelope, repo_root=REPO_ROOT)

    def test_non_mapping_payload_rejected(self) -> None:
        envelope = _request_envelope_dict(_delegation_request())
        envelope["payload"] = "not-a-mapping"
        with pytest.raises(TypeError, match="payload must be a mapping"):
            self._facade().execute_delegation(envelope, repo_root=REPO_ROOT)

    def test_missing_required_request_key_rejected(self) -> None:
        envelope = _request_envelope_dict(_delegation_request())
        del envelope["payload"]["query"]
        with pytest.raises(ValueError, match="missing required key: query"):
            self._facade().execute_delegation(envelope, repo_root=REPO_ROOT)

    def test_unknown_request_key_rejected(self) -> None:
        envelope = _request_envelope_dict(_delegation_request())
        envelope["payload"]["unexpected"] = True
        with pytest.raises(ValueError, match="unknown key: unexpected"):
            self._facade().execute_delegation(envelope, repo_root=REPO_ROOT)

    def test_invalid_actor_type_rejected(self) -> None:
        envelope = _request_envelope_dict(_delegation_request())
        envelope["payload"]["actor_type"] = "warlord"
        with pytest.raises(ValueError, match="actor_type"):
            self._facade().execute_delegation(envelope, repo_root=REPO_ROOT)

    def test_unresolvable_actor_reference_fails_loudly(self) -> None:
        from cognition.registry.resolve import ArtifactNotFoundError

        request = DelegationRequest(
            execution_id="exec-s3-1",
            stage_id="stage-1",
            actor_reference="NoSuchActor@9.9",
            actor_type=ActorType.PERSONA,
            query="q",
        )
        with pytest.raises(ArtifactNotFoundError):
            self._facade().execute_delegation(
                _request_envelope_dict(request), repo_root=REPO_ROOT
            )


# ---------------------------------------------------------------------------
# Facade request -> engine context translation (F2)
# ---------------------------------------------------------------------------


class TestFacadeContextTranslation:
    def _context(self, request: DelegationRequest) -> EngineExecutionContext:
        from cognition.engine.runtime import CognitionEngineRuntime

        return CognitionEngineRuntime._delegation_execution_context(request)

    def test_minimal_request_defaults(self) -> None:
        context = self._context(_delegation_request())
        assert context.execution_id == "exec-s3-1"
        assert context.request_id == "stage-1"
        assert context.user_intent == "Summarise the incident"
        assert context.input_payload["query"] == "Summarise the incident"
        assert context.risk_level == "low"
        assert context.cluster_type is None
        assert context.governance.profile_id == "default"
        assert context.governance.policy_version == "1.0.0"
        assert context.governance.rights == {}
        assert context.determinism_seed == "exec-s3-1"
        assert context.routing_metadata == {}
        assert context.metadata == {}

    def test_governance_envelope_populates_governance_context(self) -> None:
        request = DelegationRequest(
            execution_id="exec-s3-1",
            stage_id="stage-1",
            actor_reference=ACTOR,
            actor_type=ActorType.PERSONA,
            query="q",
            governance_metadata={
                "governance_contract": {
                    "governanceId": "gov-s3",
                    "governance_schema_version": "chorais-governance:1.0.0",
                    "governance_profile_id": "gov-profile-7",
                    "execution_allowed": True,
                },
                "risk_level": "high",
            },
        )
        context = self._context(request)
        assert context.governance.profile_id == "gov-profile-7"
        assert context.governance.policy_version == "chorais-governance:1.0.0"
        assert context.governance.rights["execution_allowed"] is True
        assert context.risk_level == "high"

    def test_runtime_metadata_drives_routing_and_seed(self) -> None:
        request = DelegationRequest(
            execution_id="exec-s3-1",
            stage_id="stage-1",
            actor_reference=ACTOR,
            actor_type=ActorType.PERSONA,
            query="q",
            runtime_metadata={
                "provider": "openai",
                "model": "gpt-4",
                "determinism_seed": "seed-42",
            },
            context={"memory_values": [{"id": "mem-1", "value": "prior"}]},
            memory_references=["mem-1"],
        )
        context = self._context(request)
        assert context.routing_metadata == {"provider": "openai", "model": "gpt-4"}
        assert context.determinism_seed == "seed-42"
        assert context.input_payload["memory_references"] == ["mem-1"]
        assert context.metadata["memory_values"] == ({"id": "mem-1", "value": "prior"},)

    def test_governance_rights_engine_context_is_contract_shaped(self) -> None:
        context = self._context(_delegation_request())
        assert isinstance(context.governance, EngineGovernanceContext)


# ---------------------------------------------------------------------------
# Delegated provider-response assembly
# ---------------------------------------------------------------------------


class TestDelegationProviderResponseAssembly:
    def test_output_string_key_preferred(self) -> None:
        response = DelegationResponse(
            execution_id="exec-s3-1",
            actor_reference=ACTOR,
            outputs={"output": "plain result", "extra": 1},
        )
        provider_response = PersonaExecutor._delegation_provider_response(
            response, "openai", "gpt-4"
        )
        assert provider_response.output_text == "plain result"
        assert provider_response.provider_name == "openai"
        assert provider_response.model_name == "gpt-4"
        assert provider_response.metadata["delegated"] is True
        assert provider_response.metadata["actor_reference"] == ACTOR
        assert provider_response.raw_output["delegation_response"]["execution_id"] == "exec-s3-1"

    def test_mapping_outputs_render_canonical_json(self) -> None:
        response = DelegationResponse(
            execution_id="exec-s3-1",
            actor_reference=ACTOR,
            outputs={"selected_persona_id": ACTOR, "ranked_persona_ids": [ACTOR]},
        )
        provider_response = PersonaExecutor._delegation_provider_response(
            response, "openai", "gpt-4"
        )
        assert '"selected_persona_id"' in provider_response.output_text
        assert ACTOR in provider_response.output_text