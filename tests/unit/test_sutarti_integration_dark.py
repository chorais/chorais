from __future__ import annotations

import pytest

from sutarti.engine.communication.envelope import CommunicationEnvelope
from sutarti.engine.runtime import (
    EngineCrossInstanceError,
    EngineRoutingError,
    EngineSafetyError,
    EngineVerificationError,
    SutartiEngine,
)


def test_dark_tampered_subsystem_metadata_rejected() -> None:
    engine = SutartiEngine()
    engine.bootstrap()

    engine.state.communication_runtime["envelope"].metadata = "bad"

    with pytest.raises(EngineRoutingError) as exc:
        engine.verify_engine()

    assert exc.value.envelope.code == "E-SUT-ENG-WIRING-ROUTE"


def test_dark_tampered_envelope_rejected() -> None:
    engine = SutartiEngine()
    engine.bootstrap()

    envelope = CommunicationEnvelope.build(
        payload={"mode": "push", "message_type": "registry_delta", "source": "remote-a", "family": "workspace", "entries": []},
        metadata={"visibility": {"mode": "public", "exported": True}, "transport": {"channel": "sync", "kind": "remote", "encrypted": True}},
        provenance={"source_instance": "remote-a", "source_component": "sync"},
        timing_metadata={"logical_time": 3},
        safety_metadata={"enforcement_profile": "integration", "privacy_mode": "public"},
    )
    signed = engine.state.communication_runtime["signer"].sign_envelope(
        envelope,
        require_signature=True,
        signer_id="sutarti.engine.sync",
    )
    signed.signature_block["signature"] = "tampered"

    with pytest.raises(Exception) as exc:
        engine.route("communication_to_sync", signed, logical_time=3)

    assert "E-SUT-SAFE-COMM-SIGNATURE" in str(exc.value)


def test_dark_nondeterministic_routing_rejected() -> None:
    engine = SutartiEngine()
    engine.bootstrap()

    with pytest.raises(EngineRoutingError) as exc:
        engine.route("unknown-route", {}, logical_time=1)

    assert exc.value.envelope.code == "E-SUT-ENG-ROUTE-UNKNOWN"


def test_dark_missing_safety_hooks_rejected() -> None:
    engine = SutartiEngine()
    engine.bootstrap()

    engine.state.safety_runtime = {"global": lambda _: None}

    with pytest.raises(EngineSafetyError) as exc:
        engine.verify_engine()

    assert exc.value.envelope.code == "E-SUT-ENG-WIRING-SAFETY"


def test_dark_missing_verification_hooks_rejected() -> None:
    engine = SutartiEngine()
    engine.bootstrap()

    engine.state.verification_hooks = {"global": []}

    with pytest.raises(EngineVerificationError) as exc:
        engine.verify_engine()

    assert exc.value.envelope.code == "E-SUT-ENG-WIRING-VERIFY"


def test_dark_cross_instance_mismatch_rejected() -> None:
    engine = SutartiEngine()
    engine.bootstrap()

    with pytest.raises(EngineCrossInstanceError) as exc:
        engine.route_cross_instance(
            "remote_communication_envelope",
            {},
            remote_instance_id="remote-a",
            remote_version="bad",
        )

    assert exc.value.envelope.code == "E-SUT-ENG-XI-VERSION"
