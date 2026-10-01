"""HITL-3 Batch M — M.4.4 S2 golden validation: delegation-kind happy paths.

Golden area of the S2 validation mandate (golden = happy paths, per
tech-lead clarification 2026-09-29). Proves the ruled no-parallel-
representation position (Q-M4-1 Option C): the NATOS payload for a
delegation envelope *is* the D-3 boundary contract's canonical
representation (``cognition.delegation`` ``to_dict()`` output) — not a
mirror of it.
"""

import json

from cognition.delegation import DelegationRequest, DelegationResponse
from chorais.natos.natos_envelope import (
    NatosEnvelope,
    NatosEnvelopeKind,
    NatosEnvelopeType,
)
from chorais.sdk.hydration import EnvelopeHydrator


def _request() -> DelegationRequest:
    return DelegationRequest(
        execution_id="exec-1",
        stage_id="stage-1",
        actor_reference="Persona@1.0",
        actor_type="persona",
        query="Summarise the incident",
        context={"namespace": "default"},
        runtime_metadata={"clock": "fixed"},
        governance_metadata={"posture": "standard"},
        memory_references=["mem-ref-1"],
        execution_parameters={"max_output_tokens": 512},
    )


def _response() -> DelegationResponse:
    return DelegationResponse(
        execution_id="exec-1",
        actor_reference="Persona@1.0",
        outputs={"result": "ok"},
        traces=[{"step": "materialise"}],
        governance_outcomes={"admissible": True},
        adjudication_outcomes={},
        memory_outputs=({"write_candidates": []},),
        replay_metadata={"replay": True},
    )


def _request_envelope(request: DelegationRequest) -> NatosEnvelope:
    return NatosEnvelope.create(
        envelope_kind=NatosEnvelopeKind.DELEGATION,
        envelope_type=NatosEnvelopeType.DELEGATION_REQUEST,
        envelope_id="env-req-1",
        trace_hash="trace-1",
        metadata={"execution_id": request.execution_id},
        payload=request.to_dict(),
        created_at="2026-01-01T00:00:00+00:00",
    )


def _response_envelope(response: DelegationResponse) -> NatosEnvelope:
    return NatosEnvelope.create(
        envelope_kind=NatosEnvelopeKind.DELEGATION,
        envelope_type=NatosEnvelopeType.DELEGATION_RESPONSE,
        envelope_id="env-resp-1",
        trace_hash="trace-1",
        metadata={"execution_id": response.execution_id},
        payload=response.to_dict(),
        created_at="2026-01-01T00:00:00+00:00",
    )


class TestRequestMaterialisation:
    def test_contract_dict_is_payload_verbatim(self):
        envelope = _request_envelope(_request())
        assert envelope.payload == _request().to_dict()

    def test_envelope_dict_structure_and_sorted_keys(self):
        envelope = _request_envelope(_request())
        data = envelope.to_dict()
        assert data["envelope_kind"] == "delegation"
        assert data["envelope_type"] == "delegation.request"
        assert data["natos_version"] == "1.0.0"
        assert data["envelope_version"] == 1
        # Deterministic ordering is guaranteed at the JSON layer
        # (to_json serialises with sort_keys=True); to_dict() itself uses a
        # fixed field-insertion order by design.
        parsed = json.loads(envelope.to_json())
        assert list(parsed.keys()) == sorted(parsed.keys())

    def test_json_serialisable(self):
        envelope = _request_envelope(_request())
        parsed = json.loads(envelope.to_json())
        assert parsed["payload"] == envelope.payload


class TestResponseMaterialisation:
    def test_contract_dict_is_payload_verbatim(self):
        envelope = _response_envelope(_response())
        assert envelope.payload == _response().to_dict()

    def test_envelope_type_value(self):
        envelope = _response_envelope(_response())
        assert envelope.to_dict()["envelope_type"] == "delegation.response"


class TestCanonicalDeterminism:
    def test_identical_inputs_identical_hash(self):
        e1 = _request_envelope(_request())
        e2 = _request_envelope(_request())
        assert e1.to_canonical_hash() == e2.to_canonical_hash()

    def test_to_json_idempotent(self):
        envelope = _request_envelope(_request())
        assert envelope.to_json() == envelope.to_json()

    def test_response_hash_deterministic(self):
        e1 = _response_envelope(_response())
        e2 = _response_envelope(_response())
        assert e1.to_canonical_hash() == e2.to_canonical_hash()


class TestVersioningRoundTrip:
    def test_version_set_get_validate(self):
        envelope = _request_envelope(_request())
        envelope.set_version(2)
        assert envelope.get_version() == 2
        valid, reason = envelope.validate_version_consistency()
        assert valid is True
        assert reason == "Valid"

    def test_versioned_abyss_ref_round_trip(self):
        envelope = _request_envelope(_request())
        envelope.abyss_ref = "abyss://node_001/v1/delegation/d12345"
        envelope.set_version(2)
        versioned = envelope.get_versioned_abyss_ref()
        assert versioned == "abyss://node_001/v2/delegation/d12345"
        # Consistency holds once the versioned reference is the live ref.
        envelope.abyss_ref = versioned
        valid, _ = envelope.validate_version_consistency()
        assert valid is True


class TestHydrationRoundTrip:
    def test_request_round_trip_through_sdk_hydrator(self):
        request = _request()
        envelope = _request_envelope(request)
        hydrated = EnvelopeHydrator.hydrate_from_dict(envelope.to_dict())
        assert hydrated is not None
        assert hydrated.envelope.envelope_kind == NatosEnvelopeKind.DELEGATION
        assert hydrated.envelope.envelope_type == NatosEnvelopeType.DELEGATION_REQUEST
        assert hydrated.payload == request.to_dict()

    def test_response_round_trip_through_sdk_hydrator(self):
        response = _response()
        envelope = _response_envelope(response)
        hydrated = EnvelopeHydrator.hydrate_from_dict(envelope.to_dict())
        assert hydrated is not None
        assert hydrated.envelope.envelope_type == NatosEnvelopeType.DELEGATION_RESPONSE
        assert hydrated.payload == response.to_dict()

    def test_request_round_trip_through_json_path(self):
        envelope = _request_envelope(_request())
        hydrated = EnvelopeHydrator.hydrate_from_json(envelope.to_json())
        assert hydrated is not None
        assert hydrated.payload["query"] == "Summarise the incident"