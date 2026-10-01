"""HITL-3 Batch M — M.4.4 S1 dark validation: delegation contract failure modes.

Dark area of the S1 validation mandate. Dark = failure modes, bad inputs,
errors (per tech-lead clarification, 2026-09-29). The boundary contract must
fail loudly and deterministically: no silent defaults, no silent data loss,
no half-materialised contracts at an authority seam.

Approved error taxonomy (tech lead, 2026-09-29):
    - TypeError   for type violations (wrong kind of value).
    - ValueError  for structurally-valid but semantically-invalid values
      (missing required keys, unknown keys, empty identifiers, invalid enum
      values).
"""

import pytest
from dataclasses import FrozenInstanceError

from cognition.delegation import DelegationRequest, DelegationResponse


def _request_payload(**overrides):
    payload = {
        "execution_id": "exec-1",
        "stage_id": "stage-1",
        "actor_reference": "Persona@1.0",
        "actor_type": "persona",
        "query": "Summarise the incident",
    }
    payload.update(overrides)
    return payload


def _response_payload(**overrides):
    payload = {
        "execution_id": "exec-1",
        "actor_reference": "Persona@1.0",
        "outputs": {"result": "ok"},
    }
    payload.update(overrides)
    return payload


class TestRequestFromDictFailureModes:
    @pytest.mark.parametrize(
        "missing_key",
        ["execution_id", "stage_id", "actor_reference", "actor_type", "query"],
    )
    def test_missing_required_key_rejected(self, missing_key):
        payload = _request_payload()
        del payload[missing_key]
        with pytest.raises(ValueError, match="missing required key"):
            DelegationRequest.from_dict(payload)

    def test_unknown_key_rejected(self):
        with pytest.raises(ValueError, match="unknown key"):
            DelegationRequest.from_dict(_request_payload(surprise="x"))

    def test_non_mapping_payload_rejected(self):
        with pytest.raises(TypeError, match="payload must be a mapping"):
            DelegationRequest.from_dict(["not", "a", "mapping"])

    def test_none_payload_rejected(self):
        with pytest.raises(TypeError, match="payload must be a mapping"):
            DelegationRequest.from_dict(None)

    def test_invalid_actor_type_string_rejected(self):
        with pytest.raises(ValueError, match="actor_type must be one of"):
            DelegationRequest.from_dict(_request_payload(actor_type="wizard"))

    def test_none_actor_type_rejected(self):
        with pytest.raises(ValueError, match="actor_type must be ActorType or one of"):
            DelegationRequest.from_dict(_request_payload(actor_type=None))

    def test_non_string_query_rejected(self):
        with pytest.raises(TypeError, match="query must be a string"):
            DelegationRequest.from_dict(_request_payload(query=7))


class TestResponseFromDictFailureModes:
    @pytest.mark.parametrize(
        "missing_key", ["execution_id", "actor_reference", "outputs"]
    )
    def test_missing_echo_or_output_key_rejected(self, missing_key):
        payload = _response_payload()
        del payload[missing_key]
        with pytest.raises(ValueError, match="missing required key"):
            DelegationResponse.from_dict(payload)

    def test_unknown_key_rejected(self):
        with pytest.raises(ValueError, match="unknown key"):
            DelegationResponse.from_dict(_response_payload(extra="x"))

    def test_non_mapping_payload_rejected(self):
        with pytest.raises(TypeError, match="payload must be a mapping"):
            DelegationResponse.from_dict("not-a-mapping")

    def test_none_payload_rejected(self):
        with pytest.raises(TypeError, match="payload must be a mapping"):
            DelegationResponse.from_dict(None)

    def test_non_mapping_outputs_rejected(self):
        with pytest.raises(TypeError, match="outputs must be a mapping"):
            DelegationResponse.from_dict(_response_payload(outputs=["list"]))

    def test_none_context_in_request_rejected(self):
        with pytest.raises(TypeError, match="context must be a mapping"):
            DelegationRequest.from_dict(_request_payload(context=None))

    def test_non_mapping_memory_outputs_element_rejected(self):
        with pytest.raises(TypeError, match="memory_outputs elements must be mappings"):
            DelegationResponse.from_dict(_response_payload(memory_outputs=[1]))


class TestConstructionFailureModes:
    @pytest.mark.parametrize(
        "field", ["execution_id", "stage_id", "actor_reference", "query"]
    )
    def test_none_required_field_rejected(self, field):
        with pytest.raises(TypeError, match=f"{field} must be a string"):
            DelegationRequest(**_request_payload(**{field: None}))

    @pytest.mark.parametrize("field", ["execution_id", "stage_id", "actor_reference"])
    def test_empty_required_field_rejected(self, field):
        with pytest.raises(ValueError, match=f"{field} must be non-empty"):
            DelegationRequest(**_request_payload(**{field: ""}))

    def test_empty_query_rejected(self):
        with pytest.raises(ValueError, match="query must be non-empty"):
            DelegationRequest(**_request_payload(query=""))

    def test_whitespace_query_rejected(self):
        with pytest.raises(ValueError, match="query must be non-empty"):
            DelegationRequest(**_request_payload(query=" \t "))

    def test_none_execution_id_in_response_rejected(self):
        with pytest.raises(TypeError, match="execution_id must be a string"):
            DelegationResponse(**_response_payload(execution_id=None))


class TestImmutabilityFailureModes:
    def test_request_mutation_rejected(self):
        request = DelegationRequest(**_request_payload())
        with pytest.raises(FrozenInstanceError):
            request.query = "rewritten"

    def test_response_mutation_rejected(self):
        response = DelegationResponse(**_response_payload())
        with pytest.raises(FrozenInstanceError):
            response.execution_id = "exec-2"

    def test_frozen_request_mapping_mutation_rejected(self):
        request = DelegationRequest(**_request_payload(), context={"k": "v"})
        with pytest.raises(TypeError):
            request.context["k"] = "injected"


class TestEchoFailureModes:
    def test_echo_mismatch_on_execution_id(self):
        request = DelegationRequest(**_request_payload())
        response = DelegationResponse(**_response_payload(execution_id="exec-OTHER"))
        assert response.echoes(request) is False

    def test_echo_mismatch_on_actor_reference(self):
        request = DelegationRequest(**_request_payload())
        response = DelegationResponse(**_response_payload(actor_reference="Cluster@1.0"))
        assert response.echoes(request) is False

    def test_echo_rejects_non_request(self):
        response = DelegationResponse(**_response_payload())
        with pytest.raises(TypeError, match="request must be a DelegationRequest"):
            response.echoes("not a request")