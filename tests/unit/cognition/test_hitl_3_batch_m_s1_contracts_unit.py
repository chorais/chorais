"""HITL-3 Batch M — M.4.4 S1 unit validation: delegation contract family.

Unit area of the S1 validation mandate (unit / integration / golden / dark).

Covers construction and per-field semantics of the boundary-owned delegation
contracts (D-3 caveat; ADR-0092): required-field enforcement, actor_type
coercion, sequence coercion, frozen immutability, response echo semantics and
mapping type discipline.

Authoritative design:
    docs/design/cognition/delegation-boundary-design.md (§3–§4)
    docs/design/cognition/delegation-implementation-readiness.md (§3)

Approved secondary defaults (tech lead, 2026-09-29):
    - TypeError for type violations, ValueError for semantically-invalid values.
    - ``query`` validated non-empty-after-strip, stored verbatim.
    - ``echoes()`` raises TypeError on non-request inputs.
    - ``traces`` permissive; ``memory_outputs`` mappings-only.
"""

import pytest
from dataclasses import FrozenInstanceError

from cognition.delegation import ActorType, DelegationRequest, DelegationResponse


def _request(**overrides):
    payload = {
        "execution_id": "exec-1",
        "stage_id": "stage-1",
        "actor_reference": "Persona@1.0",
        "actor_type": ActorType.PERSONA,
        "query": "Summarise the incident",
    }
    payload.update(overrides)
    return DelegationRequest(**payload)


def _response(**overrides):
    payload = {
        "execution_id": "exec-1",
        "actor_reference": "Persona@1.0",
        "outputs": {"result": "ok"},
    }
    payload.update(overrides)
    return DelegationResponse(**payload)


class TestDelegationRequestConstruction:
    def test_minimal_construction_uses_documented_defaults(self):
        request = _request()
        assert request.execution_id == "exec-1"
        assert request.stage_id == "stage-1"
        assert request.actor_reference == "Persona@1.0"
        assert request.actor_type is ActorType.PERSONA
        assert request.query == "Summarise the incident"
        assert request.context == {}
        assert request.runtime_metadata == {}
        assert request.governance_metadata == {}
        assert request.memory_references == ()
        assert request.execution_parameters == {}

    def test_full_construction_all_ten_fields(self):
        request = DelegationRequest(
            execution_id="exec-full",
            stage_id="stage-decide",
            actor_reference="Cluster@2.0",
            actor_type="cluster",
            query="q",
            context={"session": "s-1", "values": {"top_p": 0.9}},
            runtime_metadata={"posture": "chorais@1.0.0"},
            governance_metadata={"profile_id": "gov@1.0"},
            memory_references=["mem-1", "mem-2"],
            execution_parameters={"io_schema": {"type": "object"}},
        )
        assert request.actor_type is ActorType.CLUSTER
        assert request.context["values"]["top_p"] == 0.9
        assert request.runtime_metadata == {"posture": "chorais@1.0.0"}
        assert request.governance_metadata == {"profile_id": "gov@1.0"}
        assert request.memory_references == ("mem-1", "mem-2")
        assert request.execution_parameters["io_schema"] == {"type": "object"}

    def test_actor_type_coercion_from_string(self):
        assert _request(actor_type="arbiter").actor_type is ActorType.ARBITER

    def test_actor_type_enum_passthrough_unchanged(self):
        assert _request(actor_type=ActorType.ARBITER).actor_type is ActorType.ARBITER

    def test_memory_references_coerced_to_tuple(self):
        coerced = _request(memory_references=["a", "b"]).memory_references
        assert coerced == ("a", "b")
        assert isinstance(coerced, tuple)

    def test_mappings_are_frozen(self):
        request = _request(context={"k": {"nested": 1}})
        with pytest.raises(TypeError):
            request.context["injected"] = "x"
        with pytest.raises(TypeError):
            request.context["k"]["nested"] = 2

    def test_default_mappings_are_independent_per_instance(self):
        first = _request()
        second = _request()
        assert first.context == second.context
        assert first.context is not second.context


class TestDelegationRequestValidation:
    @pytest.mark.parametrize("field", ["execution_id", "stage_id", "actor_reference"])
    def test_empty_required_text_field_rejected(self, field):
        with pytest.raises(ValueError, match=f"{field} must be non-empty"):
            _request(**{field: ""})

    @pytest.mark.parametrize(
        "field", ["execution_id", "stage_id", "actor_reference", "query"]
    )
    def test_none_required_field_rejected(self, field):
        with pytest.raises(TypeError, match=f"{field} must be a string"):
            _request(**{field: None})

    def test_whitespace_only_query_rejected(self):
        with pytest.raises(ValueError, match="query must be non-empty"):
            _request(query="   ")

    def test_query_stored_verbatim(self):
        assert _request(query="  spaced  ").query == "  spaced  "

    def test_invalid_actor_type_string_rejected(self):
        with pytest.raises(ValueError, match="actor_type must be one of"):
            _request(actor_type="PERSONA")

    def test_non_string_actor_type_rejected(self):
        with pytest.raises(ValueError, match="actor_type must be ActorType or one of"):
            _request(actor_type=42)

    @pytest.mark.parametrize(
        "field", ["context", "runtime_metadata", "governance_metadata", "execution_parameters"]
    )
    def test_non_mapping_field_rejected(self, field):
        with pytest.raises(TypeError, match=f"{field} must be a mapping"):
            _request(**{field: ["not", "a", "mapping"]})

    def test_non_str_memory_reference_element_rejected(self):
        with pytest.raises(TypeError, match="memory_references elements must be strings"):
            _request(memory_references=["ok", 7])

    def test_bare_string_memory_references_rejected(self):
        with pytest.raises(TypeError, match="not a bare string"):
            _request(memory_references="mem-1")

    def test_non_sequence_memory_references_rejected(self):
        with pytest.raises(TypeError, match="memory_references must be a sequence"):
            _request(memory_references={"mem-1": True})


class TestDelegationResponseConstruction:
    def test_minimal_construction_uses_documented_defaults(self):
        response = _response()
        assert response.execution_id == "exec-1"
        assert response.actor_reference == "Persona@1.0"
        assert response.outputs == {"result": "ok"}
        assert response.traces == ()
        assert response.governance_outcomes == {}
        assert response.adjudication_outcomes == {}
        assert response.memory_outputs == ()
        assert response.replay_metadata == {}

    def test_empty_outputs_allowed(self):
        assert _response(outputs={}).outputs == {}

    def test_traces_coerced_to_tuple(self):
        response = _response(traces=[{"event": "a"}, "ref-2"])
        assert response.traces == ({"event": "a"}, "ref-2")
        assert isinstance(response.traces, tuple)

    def test_bare_string_traces_rejected(self):
        with pytest.raises(TypeError):
            _response(traces="trace-1")

    def test_non_mapping_governance_outcomes_rejected(self):
        with pytest.raises(TypeError):
            _response(governance_outcomes="gov")

    def test_non_mapping_adjudication_outcomes_rejected(self):
        with pytest.raises(TypeError):
            _response(adjudication_outcomes=42)

    def test_non_mapping_replay_metadata_rejected(self):
        with pytest.raises(TypeError):
            _response(replay_metadata=[])

    def test_non_mapping_memory_outputs_element_rejected(self):
        with pytest.raises(TypeError, match="memory_outputs elements must be mappings"):
            _response(memory_outputs=[{"key": "k"}, "nope"])

    def test_memory_outputs_coerced_to_tuple(self):
        response = _response(memory_outputs=[{"scope": "session", "key": "k"}])
        assert response.memory_outputs == ({"scope": "session", "key": "k"},)
        assert isinstance(response.memory_outputs, tuple)


class TestImmutability:
    def test_request_frozen(self):
        with pytest.raises(FrozenInstanceError):
            _request().query = "rewritten"

    def test_response_frozen(self):
        with pytest.raises(FrozenInstanceError):
            _response().execution_id = "exec-2"

    def test_frozen_mapping_rejects_mutation(self):
        with pytest.raises(TypeError):
            _response().outputs["injected"] = "x"


class TestEchoSemantics:
    def test_echoes_true_on_matching_identity(self):
        assert _response().echoes(_request()) is True

    def test_echoes_false_on_execution_id_mismatch(self):
        assert _response(execution_id="exec-2").echoes(_request()) is False

    def test_echoes_false_on_actor_reference_mismatch(self):
        assert _response(actor_reference="Arbiter@1.0").echoes(_request()) is False

    def test_echoes_rejects_non_request(self):
        with pytest.raises(TypeError, match="request must be a DelegationRequest"):
            _response().echoes({"execution_id": "exec-1"})