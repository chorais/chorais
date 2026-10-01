"""HITL-3 Batch M — M.4.4 S4 unit validation: D-8 determinism identity lifecycle.

Unit area of the S4 validation mandate. Covers, in isolation from full
execution (readiness §9, RATIFIED as DR-1):

- Delegation identity determinism: identical logical inputs (including the
  counter) yield identical identities; every §9.1 input discriminates.
- §9.2 exclusion: wall-clock lifecycle values are normalised out of the hash
  representation only — operational payloads are untouched (M-S9, x8133
  ``_stable_meta`` precedent).
- §9.3 counter lifecycle: Chorais-assigned, per-scena-execution monotonic
  ordinal (DR-1), incremented only on the authorised delegation path
  (DR-S3 default-green).
- §9.6 failure semantics: identity computation failure fails loudly — no
  silent fallback, no default identity (M-S9).
- Stable delegation envelope ids (D-8 §9.3) and replay-echo validation
  (§9.4) at the seam.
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
from cognition.delegation import ActorType, DelegationRequest, DelegationResponse
from chorais.natos.execution_identity import (
    DELEGATION_IDENTITY_INPUTS,
    compute_delegation_identity,
    compute_stable_values_hash,
)
from chorais.runtime.context import ExecutionContext
from chorais.runtime.persona_executor import PersonaExecutor

ACTOR = "DelegatedAnalyst@1.0.0"
QUERY = "Summarise the incident"


# ---------------------------------------------------------------------------
# Harness (mirrors the S3 unit harness)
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
) -> PersonaEffectiveIR:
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
        "request_id": "req-s4",
        "timestamp": datetime.now(timezone.utc),
        "persona_id": ACTOR,
        "cluster_id": None,
        "assembly_id": None,
        "execution_id": "exec-s4-1",
        "trace_id": "trace-s4-1",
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


def _identity_kwargs(**overrides: Any) -> dict[str, Any]:
    kwargs: dict[str, Any] = {
        "execution_id": "exec-s4-1",
        "stage_id": "stage-1",
        "actor_reference": ACTOR,
        "actor_type": "persona",
        "context_values": {"execution_id": "exec-s4-1", "trace_id": "trace-s4-1"},
        "execution_parameters": {"temperature": 0.2, "max_tokens": 128},
        "delegation_counter": 1,
    }
    kwargs.update(overrides)
    return kwargs


def _seam_request(context: Any = None) -> tuple[Any, DelegationRequest]:
    context = context if context is not None else _runtime_context()
    executor = _executor()
    request = executor._build_delegation_request(
        persona_ir=_persona_ir(),
        actor_reference=ACTOR,
        provider_name="openai",
        model_name="gpt-4",
        request_payload=_request_payload(),
        context=context,
    )
    return executor, request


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
# Identity determinism and §9.1 input coverage
# ---------------------------------------------------------------------------


class TestDelegationIdentityDeterminism:
    def test_identical_inputs_yield_identical_identity(self) -> None:
        first = compute_delegation_identity(**_identity_kwargs())
        second = compute_delegation_identity(**_identity_kwargs())
        assert first == second
        assert re.fullmatch(r"[0-9a-f]{64}", first)

    def test_identity_inputs_register_pins_section_9_1(self) -> None:
        # §9.1: exactly the seven stable-field inputs, in sorted order.
        assert DELEGATION_IDENTITY_INPUTS == (
            "actor_reference",
            "actor_type",
            "context_values",
            "delegation_counter",
            "execution_id",
            "execution_parameters",
            "stage_id",
        )

    def test_every_identity_input_discriminates(self) -> None:
        baseline = compute_delegation_identity(**_identity_kwargs())
        variants = [
            _identity_kwargs(execution_id="exec-s4-other"),
            _identity_kwargs(stage_id="stage-2"),
            _identity_kwargs(actor_reference="OtherActor@1.0.0"),
            _identity_kwargs(actor_type="cluster"),
            _identity_kwargs(
                context_values={"execution_id": "exec-s4-1", "trace_id": "other-trace"}
            ),
            _identity_kwargs(execution_parameters={"temperature": 0.7}),
            _identity_kwargs(delegation_counter=2),
        ]
        for variant in variants:
            assert compute_delegation_identity(**variant) != baseline

    def test_identity_independent_of_input_dict_insertion_order(self) -> None:
        first = compute_delegation_identity(
            **_identity_kwargs(
                context_values={"trace_id": "t", "execution_id": "e"},
                execution_parameters={"max_tokens": 1, "temperature": 0.0},
            )
        )
        second = compute_delegation_identity(
            **_identity_kwargs(
                context_values={"execution_id": "e", "trace_id": "t"},
                execution_parameters={"temperature": 0.0, "max_tokens": 1},
            )
        )
        assert first == second

    def test_runtime_metadata_is_not_an_identity_input(self) -> None:
        # D-8 circularity rule: the identity is computed BEFORE it is placed
        # into runtime_metadata; runtime_metadata cannot feed the hash.
        kwargs = _identity_kwargs()
        identity = compute_delegation_identity(**kwargs)
        # Adding identity-carriage keys to context_values WOULD change the
        # hash — so the seam must exclude runtime_metadata from context
        # values, which this pins by hashing the request context only (the
        # seam test recomputes from request.context and matches).
        assert identity == compute_delegation_identity(**kwargs)


# ---------------------------------------------------------------------------
# §9.2 exclusion: wall-clock normalisation, operational preservation
# ---------------------------------------------------------------------------


class TestWallClockExclusion:
    def test_datetime_in_context_values_normalised_out_of_hash(self) -> None:
        with_stamp = compute_delegation_identity(
            **_identity_kwargs(
                context_values={
                    "execution_id": "e",
                    "recorded_at": datetime(2026, 9, 30, 12, 0, 0, tzinfo=timezone.utc),
                }
            )
        )
        other_stamp = compute_delegation_identity(
            **_identity_kwargs(
                context_values={
                    "execution_id": "e",
                    "recorded_at": datetime(2030, 1, 1, 0, 0, 0, tzinfo=timezone.utc),
                }
            )
        )
        assert with_stamp == other_stamp

    def test_lifecycle_stamped_dataclass_normalised_out_of_hash(self) -> None:
        from dataclasses import dataclass

        @dataclass
        class _Lifecycle:
            creation_timestamp: datetime
            update_timestamp: datetime

        @dataclass
        class _Carrier:
            value: str
            lifecycle: _Lifecycle

        base = compute_stable_values_hash(
            {
                "entry": _Carrier(
                    value="v",
                    lifecycle=_Lifecycle(
                        creation_timestamp=datetime(2026, 1, 1, tzinfo=timezone.utc),
                        update_timestamp=datetime(2026, 1, 2, tzinfo=timezone.utc),
                    ),
                )
            }
        )
        stamped = compute_stable_values_hash(
            {
                "entry": _Carrier(
                    value="v",
                    lifecycle=_Lifecycle(
                        creation_timestamp=datetime(2030, 6, 1, tzinfo=timezone.utc),
                        update_timestamp=datetime(2030, 6, 2, tzinfo=timezone.utc),
                    ),
                )
            }
        )
        assert base == stamped

    def test_normalisation_does_not_mutate_caller_payloads(self) -> None:
        # M-S9: the hash representation is normalised; the caller's objects
        # stay operationally present and untouched.
        stamp = datetime(2026, 9, 30, tzinfo=timezone.utc)
        values: dict[str, Any] = {
            "recorded_at": stamp,
            "nested": {"at": [stamp]},
        }
        compute_stable_values_hash(values)
        assert values["recorded_at"] is stamp
        assert values["nested"]["at"][0] is stamp
        assert isinstance(values["nested"]["at"], list)


# ---------------------------------------------------------------------------
# §9.3 counter lifecycle at the seam (per scena execution, DR-1)
# ---------------------------------------------------------------------------


class TestDelegationCounterLifecycle:
    def test_counter_monotonic_within_one_execution_context(self) -> None:
        context = _runtime_context()
        counters = []
        identities = []
        for _ in range(3):
            _, request = _seam_request(context)
            counters.append(request.runtime_metadata["delegation_counter"])
            identities.append(request.runtime_metadata["delegation_identity"])
        assert counters == [1, 2, 3]
        assert len(set(identities)) == 3  # counter discriminates repeats

    def test_counter_resets_per_fresh_execution_context(self) -> None:
        # DR-1: counter scope is per scena execution — a fresh execution
        # context starts from zero again.
        _, first = _seam_request(_runtime_context())
        _, second = _seam_request(_runtime_context())
        assert first.runtime_metadata["delegation_counter"] == 1
        assert second.runtime_metadata["delegation_counter"] == 1

    def test_default_path_never_touches_the_counter(self) -> None:
        # DR-S3 default-green: no authored delegation rules ⇒ the in-process
        # path is taken and the counter is never assigned.
        executor = _executor()
        context = _runtime_context()
        result = executor._execute_via_delegation(
            persona_ir=_persona_ir(with_delegation=False),
            provider_name="openai",
            model_name="gpt-4",
            request_payload=_request_payload(),
            context=context,
        )
        assert result is None
        metadata = executor._ensure_metadata(context)
        assert "delegation_counter" not in metadata

    def test_unauthorised_profile_never_touches_the_counter(self) -> None:
        executor = _executor()
        context = _runtime_context()
        result = executor._execute_via_delegation(
            persona_ir=_persona_ir(rules=_rules_ir(max_depth=0)),
            provider_name="openai",
            model_name="gpt-4",
            request_payload=_request_payload(),
            context=context,
        )
        assert result is None
        metadata = executor._ensure_metadata(context)
        assert "delegation_counter" not in metadata

    def test_counter_state_container_placement(self) -> None:
        # S4 sourcing decision: the counter lives at the metadata TOP LEVEL —
        # ``metadata['runtime']`` is a per-persona-execution snapshot
        # (wholesale-replaced by ``_initialize_context``), while the counter
        # is per-scena-execution state (DR-1).
        executor = _executor()
        context = _runtime_context()
        executor._build_delegation_request(
            persona_ir=_persona_ir(),
            actor_reference=ACTOR,
            provider_name="openai",
            model_name="gpt-4",
            request_payload=_request_payload(),
            context=context,
        )
        metadata = executor._ensure_metadata(context)
        assert metadata["delegation_counter"] == 1


# ---------------------------------------------------------------------------
# Seam request carriage and identity recomputation (no hidden inputs)
# ---------------------------------------------------------------------------


class TestSeamRequestCarriage:
    def test_request_carries_counter_and_identity(self) -> None:
        _, request = _seam_request()
        counter = request.runtime_metadata["delegation_counter"]
        identity = request.runtime_metadata["delegation_identity"]
        assert counter == 1
        assert re.fullmatch(r"[0-9a-f]{64}", identity)

    def test_identity_recomputable_from_request_fields_only(self) -> None:
        # No hidden inputs: recomputing the identity from the materialised
        # request's own §9.1 fields must reproduce the carried identity.
        _, request = _seam_request()
        recomputed = compute_delegation_identity(
            execution_id=request.execution_id,
            stage_id=request.stage_id,
            actor_reference=request.actor_reference,
            actor_type=request.actor_type.value,
            context_values=dict(request.context),
            execution_parameters=dict(request.execution_parameters),
            delegation_counter=request.runtime_metadata["delegation_counter"],
        )
        assert recomputed == request.runtime_metadata["delegation_identity"]

    def test_counter_and_identity_do_not_leak_into_governance_or_query(self) -> None:
        _, request = _seam_request()
        assert "delegation_counter" not in request.governance_metadata
        assert "delegation_identity" not in request.governance_metadata
        assert request.query == QUERY
        assert set(request.execution_parameters) == {
            "temperature",
            "max_tokens",
            "requested_provider",
            "requested_model",
        }


# ---------------------------------------------------------------------------
# Stable delegation envelope ids (§9.3) and §9.6 materialisation gate
# ---------------------------------------------------------------------------


class TestStableEnvelopeIdentity:
    def test_request_envelope_id_derives_from_identity(self) -> None:
        _, request = _seam_request()
        identity = request.runtime_metadata["delegation_identity"]
        envelope = PersonaExecutor._materialise_delegation_request(request)
        assert envelope.id == f"delegation-request-{identity}"

    def test_same_request_materialises_to_same_envelope_id(self) -> None:
        _, request = _seam_request()
        first = PersonaExecutor._materialise_delegation_request(request)
        second = PersonaExecutor._materialise_delegation_request(request)
        assert first.id == second.id

    def test_counter_discriminates_envelope_ids(self) -> None:
        context = _runtime_context()
        _, first = _seam_request(context)
        _, second = _seam_request(context)
        first_id = PersonaExecutor._materialise_delegation_request(first).id
        second_id = PersonaExecutor._materialise_delegation_request(second).id
        assert first_id != second_id

    def test_materialisation_without_identity_fails_loudly(self) -> None:
        # §9.6: no silent fallback, no default identity.
        _, request = _seam_request()
        stripped = DelegationRequest(
            execution_id=request.execution_id,
            stage_id=request.stage_id,
            actor_reference=request.actor_reference,
            actor_type=request.actor_type,
            query=request.query,
            context=request.context,
            runtime_metadata={
                key: value
                for key, value in request.runtime_metadata.items()
                if key != "delegation_identity"
            },
            governance_metadata=request.governance_metadata,
            memory_references=request.memory_references,
            execution_parameters=request.execution_parameters,
        )
        with pytest.raises(ValueError, match="delegation identity"):
            PersonaExecutor._materialise_delegation_request(stripped)


# ---------------------------------------------------------------------------
# §9.6 failure semantics (loud, typed per the S1 secondary defaults)
# ---------------------------------------------------------------------------


class TestIdentityFailureSemantics:
    def test_non_string_execution_id_fails_loudly(self) -> None:
        with pytest.raises(TypeError, match="execution_id"):
            compute_delegation_identity(**_identity_kwargs(execution_id=7))

    def test_empty_stage_id_fails_loudly(self) -> None:
        with pytest.raises(ValueError, match="stage_id"):
            compute_delegation_identity(**_identity_kwargs(stage_id="   "))

    def test_non_string_actor_reference_fails_loudly(self) -> None:
        with pytest.raises(TypeError, match="actor_reference"):
            compute_delegation_identity(**_identity_kwargs(actor_reference=None))

    def test_empty_actor_type_fails_loudly(self) -> None:
        with pytest.raises(ValueError, match="actor_type"):
            compute_delegation_identity(**_identity_kwargs(actor_type=""))

    def test_bool_counter_fails_loudly(self) -> None:
        with pytest.raises(TypeError, match="delegation_counter"):
            compute_delegation_identity(**_identity_kwargs(delegation_counter=True))

    def test_non_int_counter_fails_loudly(self) -> None:
        with pytest.raises(TypeError, match="delegation_counter"):
            compute_delegation_identity(**_identity_kwargs(delegation_counter="1"))

    def test_zero_counter_fails_loudly(self) -> None:
        # Counter 0 means "no delegation" (DR-S3 sub-ruling 2).
        with pytest.raises(ValueError, match="delegation_counter"):
            compute_delegation_identity(**_identity_kwargs(delegation_counter=0))

    def test_non_mapping_context_values_fails_loudly(self) -> None:
        with pytest.raises(TypeError, match="context_values"):
            compute_delegation_identity(**_identity_kwargs(context_values=["nope"]))

    def test_non_mapping_execution_parameters_fails_loudly(self) -> None:
        with pytest.raises(TypeError, match="execution_parameters"):
            compute_delegation_identity(**_identity_kwargs(execution_parameters=7))

    def test_stable_values_hash_requires_mapping(self) -> None:
        with pytest.raises(TypeError, match="mapping"):
            compute_stable_values_hash("not-a-mapping")

    def test_counter_corruption_in_context_fails_loudly(self) -> None:
        executor = _executor()
        context = _runtime_context(metadata={"delegation_counter": "corrupt"})
        with pytest.raises(TypeError, match="delegation_counter must be an int"):
            executor._build_delegation_request(
                persona_ir=_persona_ir(),
                actor_reference=ACTOR,
                provider_name="openai",
                model_name="gpt-4",
                request_payload=_request_payload(),
                context=context,
            )

    def test_bool_counter_in_context_fails_loudly(self) -> None:
        executor = _executor()
        context = _runtime_context(metadata={"delegation_counter": True})
        with pytest.raises(TypeError, match="delegation_counter must be an int"):
            executor._build_delegation_request(
                persona_ir=_persona_ir(),
                actor_reference=ACTOR,
                provider_name="openai",
                model_name="gpt-4",
                request_payload=_request_payload(),
                context=context,
            )


# ---------------------------------------------------------------------------
# §9.4 replay-echo validation at dematerialisation
# ---------------------------------------------------------------------------


class TestReplayEchoValidation:
    def _echoing_response(self, request: DelegationRequest, **overrides: Any) -> DelegationResponse:
        replay_metadata = {
            key: request.runtime_metadata[key]
            for key in ("delegation_counter", "delegation_identity")
            if key in request.runtime_metadata
        }
        replay_metadata.update(overrides)
        return DelegationResponse(
            execution_id=request.execution_id,
            actor_reference=request.actor_reference,
            outputs={"output": "cognitive result"},
            replay_metadata=replay_metadata,
        )

    def test_faithful_echo_dematerialises(self) -> None:
        _, request = _seam_request()
        response = self._echoing_response(request)
        dematerialised = PersonaExecutor._dematerialise_delegation_response(
            _response_envelope_dict(response), request
        )
        assert dematerialised.replay_metadata["delegation_counter"] == 1
        assert (
            dematerialised.replay_metadata["delegation_identity"]
            == request.runtime_metadata["delegation_identity"]
        )

    def test_counter_drift_fails_loudly(self) -> None:
        _, request = _seam_request()
        response = self._echoing_response(request, delegation_counter=99)
        with pytest.raises(ValueError, match="replay drift"):
            PersonaExecutor._dematerialise_delegation_response(
                _response_envelope_dict(response), request
            )

    def test_identity_drift_fails_loudly(self) -> None:
        _, request = _seam_request()
        response = self._echoing_response(
            request, delegation_identity="0" * 64
        )
        with pytest.raises(ValueError, match="replay drift"):
            PersonaExecutor._dematerialise_delegation_response(
                _response_envelope_dict(response), request
            )

    def test_missing_echo_fails_loudly(self) -> None:
        # A request that carries the D-8 pair must receive it back — the
        # pre-S4 empty-replay_metadata shape is no longer acceptable.
        _, request = _seam_request()
        response = DelegationResponse(
            execution_id=request.execution_id,
            actor_reference=request.actor_reference,
            outputs={"output": "cognitive result"},
            replay_metadata={},
        )
        with pytest.raises(ValueError, match="replay drift"):
            PersonaExecutor._dematerialise_delegation_response(
                _response_envelope_dict(response), request
            )

    def test_request_without_d8_pair_skips_replay_validation(self) -> None:
        # Pre-S4 request shapes (no counter/identity carried) are not subject
        # to replay echo validation — the S3 path stays green.
        request = DelegationRequest(
            execution_id="exec-s4-legacy",
            stage_id="stage-1",
            actor_reference=ACTOR,
            actor_type=ActorType.PERSONA,
            query=QUERY,
            runtime_metadata={"provider": "openai", "model": "gpt-4"},
        )
        response = DelegationResponse(
            execution_id=request.execution_id,
            actor_reference=request.actor_reference,
            outputs={"output": "cognitive result"},
            replay_metadata={},
        )
        dematerialised = PersonaExecutor._dematerialise_delegation_response(
            _response_envelope_dict(response), request
        )
        assert dematerialised.replay_metadata == {}