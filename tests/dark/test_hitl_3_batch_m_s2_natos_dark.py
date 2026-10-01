"""HITL-3 Batch M — M.4.4 S2 dark validation: delegation-kind failure modes.

Dark area of the S2 validation mandate (dark = failure modes, bad inputs,
errors, per tech-lead clarification 2026-09-29). Authority boundaries must
fail loudly: unknown kind/type values are rejected at every parse boundary;
version-consistency violations are detected and reported with reasons.
"""

import pytest

from chorais.natos.natos_envelope import (
    NatosEnvelope,
    NatosEnvelopeKind,
    NatosEnvelopeType,
    NatosFragment,
)
from chorais.sdk.hydration import EnvelopeHydrator


def _request_envelope(**overrides):
    kwargs = dict(
        envelope_kind=NatosEnvelopeKind.DELEGATION,
        envelope_type=NatosEnvelopeType.DELEGATION_REQUEST,
        envelope_id="env-req-1",
        trace_hash="trace-1",
        metadata={"execution_id": "exec-1"},
        payload={"query": "q"},
        created_at="2026-01-01T00:00:00+00:00",
    )
    kwargs.update(overrides)
    return NatosEnvelope.create(**kwargs)


class TestUnknownValueRejection:
    """Unknown enum values fail loudly at every parse boundary (no silent drop)."""

    @pytest.mark.parametrize(
        "bad_kind",
        ["delegations", "delegation.request", "Delegate", "", "delegation "],
    )
    def test_unknown_kind_value_rejected(self, bad_kind):
        with pytest.raises(ValueError):
            NatosEnvelopeKind(bad_kind)

    @pytest.mark.parametrize(
        "bad_type",
        [
            "delegation",
            "delegation.ack",
            "delegation.request.extra",
            "request.response",
            "DELEGATION.REQUEST",
            "runtime.nonexistent",
        ],
    )
    def test_unknown_type_value_rejected(self, bad_type):
        with pytest.raises(ValueError):
            NatosEnvelopeType(bad_type)

    def test_unknown_type_rejected_case_sensitively(self):
        with pytest.raises(ValueError):
            NatosEnvelopeType("Delegation.Request")


class TestHydrationParseBoundaryRejection:
    def test_hydrate_rejects_unknown_envelope_type(self):
        payload = _request_envelope().to_dict()
        payload["envelope_type"] = "delegation.unknown"
        assert EnvelopeHydrator.hydrate_from_dict(payload) is None

    def test_hydrate_rejects_unknown_envelope_kind(self):
        payload = _request_envelope().to_dict()
        payload["envelope_kind"] = "delegations"
        assert EnvelopeHydrator.hydrate_from_dict(payload) is None

    def test_hydrate_rejects_missing_required_key(self):
        payload = _request_envelope().to_dict()
        del payload["id"]
        assert EnvelopeHydrator.hydrate_from_dict(payload) is None

    def test_hydrate_json_path_rejects_malformed_json(self):
        assert EnvelopeHydrator.hydrate_from_json("{not json") is None

    def test_hydrate_json_path_returns_none_on_invalid_type(self):
        payload = _request_envelope().to_dict()
        payload["envelope_type"] = 42
        assert EnvelopeHydrator.hydrate_from_dict(payload) is None


class TestVersionConsistencyFailureModes:
    def test_zero_envelope_version_invalid(self):
        envelope = _request_envelope()
        envelope.envelope_version = 0
        valid, reason = envelope.validate_version_consistency()
        assert valid is False
        assert "Invalid envelope version" in reason

    def test_fragment_version_above_envelope_version_invalid(self):
        envelope = _request_envelope(
            fragments={"governance": NatosFragment("governance", {})}
        )
        envelope.set_version(1)
        envelope.set_fragment_version("governance", 2)
        valid, reason = envelope.validate_version_consistency()
        assert valid is False
        assert "Fragment" in reason

    def test_negative_fragment_version_invalid(self):
        envelope = _request_envelope(
            fragments={"governance": NatosFragment("governance", {})}
        )
        envelope.set_fragment_version("governance", -1)
        valid, reason = envelope.validate_version_consistency()
        assert valid is False
        assert "Invalid fragment version" in reason

    def test_abyss_ref_version_mismatch_invalid(self):
        envelope = _request_envelope()
        envelope.abyss_ref = "abyss://node_001/v1/delegation/d12345"
        envelope.set_version(2)
        valid, reason = envelope.validate_version_consistency()
        assert valid is False
        assert "Abyss version" in reason

    def test_unparseable_abyss_ref_version_does_not_crash(self):
        envelope = _request_envelope()
        envelope.abyss_ref = "abyss://node_001/notaversion/delegation/d12345"
        valid, _ = envelope.validate_version_consistency()
        assert valid is True  # version unextractable -> check skipped


class TestPayloadShapeFailureModes:
    """V1 kind registration carries no payload-content schema for ANY kind;
    these tests pin that delegation kinds behave identically to the existing
    families (conformance is test-level, not runtime-enforced) and that
    nothing in S2 introduced payload validation that could silently drop
    governed delegation payloads."""

    def test_empty_payload_envelope_constructs_like_other_kinds(self):
        delegation_env = _request_envelope(payload={})
        runtime_env = NatosEnvelope.create(
            envelope_kind=NatosEnvelopeKind.RUNTIME,
            envelope_type=NatosEnvelopeType.RUNTIME_SUCCESS,
            envelope_id="env-rt-1",
            trace_hash="t",
            metadata={},
            payload={},
        )
        assert delegation_env.payload == runtime_env.payload == {}