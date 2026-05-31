from __future__ import annotations

from sutarti.engine.communication import (
    CanonicalSigner,
    CanonicalVerifier,
    CommunicationEnvelope,
)


def _fastlane_envelope() -> CommunicationEnvelope:
    envelope = CommunicationEnvelope.build(
        payload={"message": "fastlane"},
        metadata={
            "visibility": {
                "mode": "public",
                "exported": True,
            },
            "transport": {"channel": "fastlane"},
        },
        provenance={"source_instance": "instance-fastlane", "source_component": "sutarti"},
        timing_metadata={"logical_time": 1, "replay_counter": 1},
    )
    return CanonicalSigner().sign_envelope(envelope, require_signature=True)


def test_fastlane_minimal_canonicalization_check() -> None:
    envelope = _fastlane_envelope()
    projection = envelope.canonical_projection()

    assert projection["envelope_version"] == "1.0"
    assert projection["provenance"]["source_instance"] == "instance-fastlane"


def test_fastlane_minimal_hash_signature_check() -> None:
    verifier = CanonicalVerifier()
    envelope = _fastlane_envelope()

    verified = verifier.verify_envelope(envelope, require_signature=True)

    assert verified.signature_block["claim_hash"]
    assert verified.signature_block["signature"]


def test_fastlane_minimal_envelope_integrity_check() -> None:
    verifier = CanonicalVerifier()
    envelope = _fastlane_envelope()

    verifier.verify_envelope(envelope, require_signature=True)
    verifier.verify_transport_equivalence(envelope, envelope)
