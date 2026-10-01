"""HITL-3 Batch M — M.4.4 S1 golden validation: delegation contract happy paths.

Golden area of the S1 validation mandate. Golden = happy paths (per tech-lead
clarification, 2026-09-29): canonical round-trip identity for minimal and
fully-populated contracts, JSON-serialisable canonical transport dicts,
repeated-serialisation stability, and echo fidelity across the round trip.

Authoritative design:
    docs/design/cognition/delegation-boundary-design.md (§3–§4)
    docs/design/cognition/delegation-implementation-readiness.md (§3)
"""

import json

from cognition.delegation import ActorType, DelegationRequest, DelegationResponse

MINIMAL_REQUEST = DelegationRequest(
    execution_id="exec-1",
    stage_id="stage-1",
    actor_reference="Persona@1.0",
    actor_type="persona",
    query="Summarise the incident",
)

FULL_REQUEST = DelegationRequest(
    execution_id="exec-full",
    stage_id="stage-decide",
    actor_reference="Arbiter@1.0",
    actor_type=ActorType.ARBITER,
    query="Arbitrate between proposals A and B",
    context={"session": "s-1", "values": {"items": [1, 2, 3], "top_p": 0.9}},
    runtime_metadata={"namespace": "main", "posture": "chorais@1.0.0"},
    governance_metadata={"policy_version": "1.0.0", "profile_id": "gov@1.0"},
    memory_references=["mem-alpha", "mem-beta"],
    execution_parameters={
        "hooks": ["on_result"],
        "io_multiplicity": "one",
        "io_schema": {"required": ["decision"], "type": "object"},
        "metadata_rules": {"propagate": ["provenance"]},
        "model_binding": "primary",
        "signals": ["escalate"],
        "timeout_ms": 30000,
    },
)

MINIMAL_RESPONSE = DelegationResponse(
    execution_id="exec-1",
    actor_reference="Persona@1.0",
    outputs={"result": "ok"},
)

FULL_RESPONSE = DelegationResponse(
    execution_id="exec-full",
    actor_reference="Arbiter@1.0",
    outputs={"confidence": 0.82, "decision": "A"},
    traces=[
        {"chain_hash": "h1", "event_id": "t-1"},
        {"chain_hash": "h2", "event_id": "t-2"},
    ],
    governance_outcomes={"annotations": ["posture-unchanged"], "narrowed": True},
    adjudication_outcomes={"escalation": None, "verdict": "A"},
    memory_outputs=[
        {
            "declaration": "suggest_write",
            "key": "decision",
            "scope": "session",
        }
    ],
    replay_metadata={"delegation_counter": 1, "identity_hash": "stable-hash"},
)


class TestRequestRoundTrip:
    def test_minimal_round_trip_identity(self):
        assert DelegationRequest.from_dict(MINIMAL_REQUEST.to_dict()) == MINIMAL_REQUEST

    def test_full_round_trip_identity(self):
        assert DelegationRequest.from_dict(FULL_REQUEST.to_dict()) == FULL_REQUEST

    def test_round_trip_is_idempotent(self):
        once = FULL_REQUEST.to_dict()
        twice = DelegationRequest.from_dict(once).to_dict()
        assert twice == once

    def test_canonical_dict_is_json_serialisable(self):
        payload = FULL_REQUEST.to_dict()
        assert json.loads(json.dumps(payload)) == payload

    def test_canonical_keys_sorted_at_every_level(self):
        payload = FULL_REQUEST.to_dict()
        assert list(payload.keys()) == sorted(payload.keys())
        assert list(payload["execution_parameters"].keys()) == sorted(
            payload["execution_parameters"].keys()
        )
        assert list(payload["context"]["values"].keys()) == sorted(
            payload["context"]["values"].keys()
        )

    def test_tuples_rendered_as_lists(self):
        payload = FULL_REQUEST.to_dict()
        assert isinstance(payload["memory_references"], list)

    def test_actor_type_serialised_as_value_string(self):
        assert FULL_REQUEST.to_dict()["actor_type"] == "arbiter"

    def test_repeated_to_dict_is_stable(self):
        assert FULL_REQUEST.to_dict() == FULL_REQUEST.to_dict()


class TestResponseRoundTrip:
    def test_minimal_response_round_trip_identity(self):
        assert DelegationResponse.from_dict(MINIMAL_RESPONSE.to_dict()) == MINIMAL_RESPONSE

    def test_full_response_round_trip_identity(self):
        assert DelegationResponse.from_dict(FULL_RESPONSE.to_dict()) == FULL_RESPONSE

    def test_round_trip_is_idempotent(self):
        once = FULL_RESPONSE.to_dict()
        twice = DelegationResponse.from_dict(once).to_dict()
        assert twice == once

    def test_canonical_dict_is_json_serialisable(self):
        payload = FULL_RESPONSE.to_dict()
        assert json.loads(json.dumps(payload)) == payload

    def test_canonical_keys_sorted_at_every_level(self):
        payload = FULL_RESPONSE.to_dict()
        assert list(payload.keys()) == sorted(payload.keys())
        assert list(payload["memory_outputs"][0].keys()) == sorted(
            payload["memory_outputs"][0].keys()
        )

    def test_tuples_rendered_as_lists(self):
        payload = FULL_RESPONSE.to_dict()
        assert isinstance(payload["traces"], list)
        assert isinstance(payload["memory_outputs"], list)

    def test_repeated_to_dict_is_stable(self):
        assert FULL_RESPONSE.to_dict() == FULL_RESPONSE.to_dict()


class TestEchoFidelity:
    def test_full_response_echoes_full_request(self):
        assert FULL_RESPONSE.echoes(FULL_REQUEST) is True

    def test_minimal_response_echoes_minimal_request(self):
        assert MINIMAL_RESPONSE.echoes(MINIMAL_REQUEST) is True

    def test_round_trip_preserves_echo_fidelity(self):
        revived_request = DelegationRequest.from_dict(FULL_REQUEST.to_dict())
        revived_response = DelegationResponse.from_dict(FULL_RESPONSE.to_dict())
        assert revived_response.echoes(revived_request) is True


class TestCrossContractIdentityFlow:
    def test_identity_fields_flow_unchanged(self):
        """ADR-0092 §5: execution_id is echo-only; actor_reference echoes."""
        assert FULL_RESPONSE.execution_id == FULL_REQUEST.execution_id
        assert FULL_RESPONSE.actor_reference == FULL_REQUEST.actor_reference