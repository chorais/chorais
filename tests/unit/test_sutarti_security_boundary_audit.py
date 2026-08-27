from __future__ import annotations

import pytest

from sutarti.engine.communication import (
    CanonicalSigner,
    CommunicationContractError,
    CommunicationEnvelope,
    CommunicationSafetyError,
    RemoteTransport,
)


def test_envelope_signer_rejects_chorais_identity_hash_mismatch() -> None:
    envelope = CommunicationEnvelope.build(
        payload={"kind": "audit"},
        metadata={
            "visibility": {"mode": "public", "exported": True},
            "chorais_identity": {"hash": "trusted-hash"},
            "chorais_identity_hash": "forged-hash",
            "transport": {"kind": "remote", "channel": "audit", "encrypted": True},
        },
        provenance={"source_instance": "remote-a", "source_component": "audit"},
        timing_metadata={"logical_time": 1, "replay_counter": 1},
        safety_metadata={"enforcement_profile": "audit", "privacy_mode": "public"},
    )

    with pytest.raises(CommunicationContractError) as exc:
        CanonicalSigner().sign_envelope(envelope, require_signature=True, signer_id="sutarti.audit")

    assert exc.value.envelope.code == "E-SUT-SAFE-COMM-HASH"


def test_remote_transport_rejects_unencrypted_envelope() -> None:
    envelope = CommunicationEnvelope.build(
        payload={"kind": "audit"},
        metadata={
            "visibility": {"mode": "public", "exported": True},
            "transport": {"kind": "remote", "channel": "audit", "encrypted": False},
        },
        provenance={"source_instance": "remote-a", "source_component": "audit"},
        timing_metadata={"logical_time": 2, "replay_counter": 1},
        safety_metadata={"enforcement_profile": "audit", "privacy_mode": "public"},
    )

    with pytest.raises(CommunicationSafetyError) as exc:
        RemoteTransport().send(envelope)

    assert exc.value.envelope.code == "E-SUT-SAFE-COMM-TRANSPORT"
