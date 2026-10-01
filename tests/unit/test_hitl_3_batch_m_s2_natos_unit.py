"""HITL-3 Batch M — M.4.4 S2 unit validation: NATOS delegation-kind taxonomy.

Unit area of the S2 validation mandate. S2 (authorisation package §1):
extend the V1 ``NatosEnvelopeType`` taxonomy with a ``# Delegation`` group
adjacent to the existing ``# Call`` group, plus the corresponding kind
registration in ``NatosEnvelopeKind``. V1-only (R1): V2 untouched, no V3,
no second delegation representation.

Governance anchors:
    - Q-M4-1 Option C: NATOS is the inter-authority lingua franca at
      boundary granularity; boundary = NATOS, internals = native.
    - R1 (M.4.2 review): Stage 2 shall extend NATOS V1
      (``chorais/natos/natos_envelope.py``); V2 is untouched.
    - M-S8: no renames — every pre-existing member keeps its exact value.
    - ADR-0092: Chorais delegates; cognition materialises/returns.
"""

from chorais.natos.natos_envelope import (
    HydrationMode,
    NatosEnvelope,
    NatosEnvelopeKind,
    NatosEnvelopeType,
    NatosFragment,
)

# Pinned pre-S2 member sets (M-S8: no renames; additions only).
PRE_S2_KINDS = {
    "RUNTIME": "runtime",
    "LANGUAGE": "language",
    "REGISTRY": "registry",
    "MEMORY": "memory",
    "CALL": "call",
    "MESSAGE": "message",
    "OUTPUT": "output",
    "ABYSS": "abyss",
}

PRE_S2_TYPES = {
    "RUNTIME_SUCCESS": "runtime.success",
    "RUNTIME_ERROR": "runtime.error",
    "RUNTIME_REPLAY": "runtime.replay",
    "RUNTIME_EVENT": "runtime.event",
    "LANGUAGE_EXPLAIN": "language.explain",
    "LANGUAGE_INSPECT": "language.inspect",
    "LANGUAGE_IR_DUMP": "language.ir_dump",
    "LANGUAGE_EFFECTIVE_IR_DUMP": "language.effective_ir_dump",
    "LANGUAGE_TRACE": "language.trace",
    "REGISTRY_PERSONA": "registry.persona",
    "REGISTRY_PROFILE": "registry.profile",
    "REGISTRY_PROVIDER": "registry.provider",
    "REGISTRY_INSPECTION": "registry.inspection",
    "MEMORY_EPHEMERAL": "memory.ephemeral",
    "MEMORY_PERSISTENT": "memory.persistent",
    "CALL_PROVIDER": "call.provider",
    "CALL_TOOL": "call.tool",
    "CALL_PERSONA": "call.persona",
    "MESSAGE_MESH": "message.mesh",
    "MESSAGE_WEBSOCKET": "message.websocket",
    "MESSAGE_CLUSTER_EVENT": "message.cluster_event",
    "MESSAGE_EVENT": "message.event",
    "OUTPUT_JSON": "output.json",
    "OUTPUT_YAML": "output.yaml",
    "OUTPUT_TEXT": "output.text",
    "OUTPUT_PROFILING": "output.profiling",
    "OUTPUT_GOVERNANCE": "output.governance",
    "OUTPUT_PRESENCE": "output.presence",
    "OUTPUT_WORKSPACE": "output.workspace",
    "OUTPUT_CLUSTER": "output.cluster",
    "OUTPUT_DETERMINISM_CHECK": "output.determinism_check",
    "OUTPUT_LINEAGE": "output.lineage",
    "OUTPUT_TEST_RESULTS": "output.test_results",
    "OUTPUT_DIAGRAM": "output.diagram",
    "OUTPUT_RUNTIME_STATUS": "output.runtime_status",
    "ABYSS_REF": "abyss.ref",
    "ABYSS_METADATA": "abyss.metadata",
}


class TestDelegationKindRegistration:
    def test_delegation_kind_member(self):
        assert NatosEnvelopeKind.DELEGATION.value == "delegation"

    def test_delegation_type_members(self):
        assert NatosEnvelopeType.DELEGATION_REQUEST.value == "delegation.request"
        assert NatosEnvelopeType.DELEGATION_RESPONSE.value == "delegation.response"

    def test_kind_count_grew_by_exactly_one(self):
        assert len(NatosEnvelopeKind) == len(PRE_S2_KINDS) + 1

    def test_type_count_grew_by_exactly_two(self):
        assert len(NatosEnvelopeType) == len(PRE_S2_TYPES) + 2


class TestPreS2TaxonomyStability:
    """M-S8: no renames — every pre-existing member is unchanged."""

    def test_all_pre_s2_kinds_unchanged(self):
        for name, value in PRE_S2_KINDS.items():
            member = NatosEnvelopeKind[name]
            assert member.value == value, f"{name} changed value"

    def test_all_pre_s2_types_unchanged(self):
        for name, value in PRE_S2_TYPES.items():
            member = NatosEnvelopeType[name]
            assert member.value == value, f"{name} changed value"

    def test_new_members_are_the_only_additions(self):
        new_kinds = {m.name for m in NatosEnvelopeKind} - set(PRE_S2_KINDS)
        new_types = {m.name for m in NatosEnvelopeType} - set(PRE_S2_TYPES)
        assert new_kinds == {"DELEGATION"}
        assert new_types == {"DELEGATION_REQUEST", "DELEGATION_RESPONSE"}


class TestTaxonomyAdjacencyAndConsistency:
    def test_delegation_type_group_adjacent_to_call_group(self):
        types = list(NatosEnvelopeType)
        call_idx = types.index(NatosEnvelopeType.CALL_PERSONA)
        request_idx = types.index(NatosEnvelopeType.DELEGATION_REQUEST)
        response_idx = types.index(NatosEnvelopeType.DELEGATION_RESPONSE)
        assert request_idx == call_idx + 1
        assert response_idx == request_idx + 1

    def test_delegation_kind_adjacent_to_call_kind(self):
        kinds = list(NatosEnvelopeKind)
        assert kinds.index(NatosEnvelopeKind.DELEGATION) == (
            kinds.index(NatosEnvelopeKind.CALL) + 1
        )

    def test_every_type_prefix_maps_to_a_kind(self):
        kind_values = {k.value for k in NatosEnvelopeKind}
        prefixes = {t.value.split(".")[0] for t in NatosEnvelopeType}
        assert prefixes == kind_values

    def test_delegation_kind_has_at_least_one_type(self):
        delegation_types = [
            t for t in NatosEnvelopeType
            if t.value.startswith("delegation.")
        ]
        assert {t.name for t in delegation_types} == {
            "DELEGATION_REQUEST",
            "DELEGATION_RESPONSE",
        }


class TestDelegationEnvelopeConstruction:
    def test_create_request_envelope(self):
        envelope = NatosEnvelope.create(
            envelope_kind=NatosEnvelopeKind.DELEGATION,
            envelope_type=NatosEnvelopeType.DELEGATION_REQUEST,
            envelope_id="env-req-1",
            trace_hash="trace-1",
            metadata={"execution_id": "exec-1"},
            payload={"query": "Summarise the incident"},
        )
        assert envelope.envelope_kind == NatosEnvelopeKind.DELEGATION
        assert envelope.envelope_type == NatosEnvelopeType.DELEGATION_REQUEST
        assert envelope.natos_version == "1.0.0"
        assert envelope.envelope_version == 1
        assert envelope.fragments == {}
        assert envelope.abyss_ref is None

    def test_create_response_envelope(self):
        envelope = NatosEnvelope.create(
            envelope_kind=NatosEnvelopeKind.DELEGATION,
            envelope_type=NatosEnvelopeType.DELEGATION_RESPONSE,
            envelope_id="env-resp-1",
            trace_hash="trace-1",
            metadata={"execution_id": "exec-1"},
            payload={"outputs": {"result": "ok"}},
        )
        assert envelope.envelope_type == NatosEnvelopeType.DELEGATION_RESPONSE

    def test_delegation_envelope_with_fragments_is_version_consistent(self):
        envelope = NatosEnvelope.create(
            envelope_kind=NatosEnvelopeKind.DELEGATION,
            envelope_type=NatosEnvelopeType.DELEGATION_REQUEST,
            envelope_id="env-frag-1",
            trace_hash="trace-1",
            metadata={},
            payload={"query": "q"},
            fragments={"governance": NatosFragment(
                fragment_kind="governance", data={}
            )},
        )
        envelope.set_fragment_version("governance", 1)
        valid, reason = envelope.validate_version_consistency()
        assert valid is True
        assert reason == "Valid"

    def test_hydration_mode_enum_untouched(self):
        assert HydrationMode.METADATA_ONLY.value == "metadata_only"
        assert HydrationMode.FULL_PAYLOAD.value == "full_payload"
        assert HydrationMode.LAZY.value == "lazy"