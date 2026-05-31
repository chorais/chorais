from __future__ import annotations

from sutarti.engine.communication import (
    CanonicalSerializer,
    CanonicalSigner,
    CanonicalVerifier,
    CommunicationEnvelope,
    LoopbackTransport,
    RemoteTransport,
    equivalent_across_transports,
)


def _build_envelope() -> CommunicationEnvelope:
    return CommunicationEnvelope.build(
        payload={"z": 2.0, "a": "e\u0301", "nested": {"b": 2, "a": 1}},
        metadata={
            "visibility": {
                "mode": "public",
                "exported": True,
            },
            "transport": {"channel": "test"},
        },
        provenance={"source_instance": "instance-a", "source_component": "sutarti"},
        timing_metadata={"logical_time": 7, "replay_counter": 1},
        safety_metadata={"enforcement_profile": "default", "privacy_mode": "public"},
    )


def test_golden_canonical_serialization_is_deterministic() -> None:
    serializer_a = CanonicalSerializer()
    serializer_b = CanonicalSerializer()
    payload = {"b": 2.0, "a": "e\u0301", "nested": {"z": 9, "a": 1}}

    first = serializer_a.serialize(payload)
    second = serializer_b.serialize(payload)

    assert first == second
    assert serializer_a.deserialize(first) == serializer_b.deserialize(second)


def test_golden_canonical_envelope_build_is_deterministic() -> None:
    first = _build_envelope()
    second = _build_envelope()

    assert first.envelope_id == second.envelope_id
    assert first.canonical_projection() == second.canonical_projection()


def test_golden_hashes_match_across_runtime_instances() -> None:
    envelope = _build_envelope()
    signer_a = CanonicalSigner()
    signer_b = CanonicalSigner()

    hash_a = signer_a.canonical_hash(envelope.canonical_projection(), apply_redaction=False)
    hash_b = signer_b.canonical_hash(envelope.canonical_projection(), apply_redaction=False)

    assert hash_a == hash_b


def test_golden_envelopes_are_equivalent_across_transports() -> None:
    signer = CanonicalSigner()
    verifier = CanonicalVerifier()

    local_envelope = signer.sign_envelope(_build_envelope())
    remote_envelope = signer.sign_envelope(_build_envelope())

    local_transport = LoopbackTransport()
    remote_transport = RemoteTransport()

    left = local_transport.send(local_envelope)
    right = remote_transport.send(remote_envelope)

    assert equivalent_across_transports(left, right)
    verifier.verify_transport_equivalence(left, right)


def test_golden_signatures_verify_with_hooks() -> None:
    signer = CanonicalSigner()
    verifier = CanonicalVerifier()
    envelope = signer.sign_envelope(_build_envelope(), require_signature=True)

    observed: list[str] = []
    verifier.register_hook("pre", lambda _: observed.append("pre"))
    verifier.register_hook("post", lambda _: observed.append("post"))

    verified = verifier.verify_envelope(envelope, require_signature=True)

    assert verified.signature_block["signature"]
    assert observed == ["pre", "post"]
