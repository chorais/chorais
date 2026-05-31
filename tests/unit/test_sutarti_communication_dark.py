from __future__ import annotations

import pytest

from sutarti.engine.communication import (
    CanonicalSerializer,
    CanonicalSigner,
    CanonicalVerifier,
    CommunicationContractError,
    CommunicationEnvelope,
    CommunicationSafetyError,
    LoopbackTransport,
)


def _signed_envelope() -> CommunicationEnvelope:
    envelope = CommunicationEnvelope.build(
        payload={"value": "ok"},
        metadata={
            "visibility": {
                "mode": "public",
                "exported": True,
            },
            "transport": {"channel": "test"},
        },
        provenance={"source_instance": "instance-a", "source_component": "sutarti"},
        timing_metadata={"logical_time": 3, "replay_counter": 1},
    )
    return CanonicalSigner().sign_envelope(envelope, require_signature=True)


def test_dark_tampered_payload_fails_closed() -> None:
    verifier = CanonicalVerifier()
    envelope = _signed_envelope()
    envelope.payload["value"] = "tampered"

    with pytest.raises(CommunicationContractError) as exc:
        verifier.verify_envelope(envelope, require_signature=True)

    assert exc.value.envelope.code == "E-SUT-SAFE-COMM-HASH"


def test_dark_tampered_metadata_fails_closed() -> None:
    verifier = CanonicalVerifier()
    envelope = _signed_envelope()
    envelope.metadata["visibility"]["mode"] = "private"

    with pytest.raises(CommunicationContractError) as exc:
        verifier.verify_envelope(envelope, require_signature=True)

    assert exc.value.envelope.code == "E-SUT-SAFE-COMM-HASH"


def test_dark_tampered_signature_fails_closed() -> None:
    verifier = CanonicalVerifier()
    envelope = _signed_envelope()
    envelope.signature_block["signature"] = "invalid"

    with pytest.raises(CommunicationContractError) as exc:
        verifier.verify_envelope(envelope, require_signature=True)

    assert exc.value.envelope.code == "E-SUT-SAFE-COMM-SIGNATURE"


def test_dark_non_canonical_serialization_rejected() -> None:
    serializer = CanonicalSerializer()
    non_canonical = b'{ "b":2,"a":1}'

    with pytest.raises(CommunicationContractError) as exc:
        serializer.deserialize(non_canonical, reject_non_canonical=True)

    assert exc.value.envelope.code == "E-SUT-SAFE-COMM-SERIALIZATION"


def test_dark_transport_metadata_leakage_rejected() -> None:
    transport = LoopbackTransport()
    envelope = _signed_envelope()
    envelope.metadata["transport"]["socket_fd"] = "raw"

    with pytest.raises(CommunicationSafetyError) as exc:
        transport.send(envelope)

    assert exc.value.envelope.code == "E-SUT-SAFE-COMM-TRANSPORT"


def test_dark_missing_signature_when_required_rejected() -> None:
    verifier = CanonicalVerifier()
    envelope = _signed_envelope()
    envelope.signature_block["signature"] = ""

    with pytest.raises(CommunicationContractError) as exc:
        verifier.verify_envelope(envelope, require_signature=True)

    assert exc.value.envelope.code == "E-SUT-SAFE-COMM-SIGNATURE"
