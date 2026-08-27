from __future__ import annotations

import pytest

from sutarti.engine.communication.envelope import CommunicationEnvelope
from sutarti.engine.distributed_service import (
    DistributedEngineService,
    DistributedServiceRoutingError,
    DistributedServiceSafetyError,
    DistributedServiceVerificationError,
)


def _request(
    service: DistributedEngineService,
    payload: dict[str, object],
    logical_time: int,
    source_instance: str = "remote-a",
) -> CommunicationEnvelope:
    envelope = CommunicationEnvelope.build(
        payload=payload,
        metadata={
            "visibility": {"mode": "public", "exported": True},
            "transport": {"channel": "distributed-service", "kind": "remote", "encrypted": True},
        },
        provenance={
            "source_instance": source_instance,
            "source_component": "distributed-service-client",
        },
        timing_metadata={"logical_time": logical_time},
        safety_metadata={"enforcement_profile": "distributed_service", "privacy_mode": "public"},
    )
    return service.signer.sign_envelope(
        envelope,
        require_signature=True,
        signer_id="sutarti.engine.distributed_service.client",
    )


def test_dark_tampered_request_envelope_rejected() -> None:
    service = DistributedEngineService()
    service.start()
    request = _request(service, {"messages": []}, logical_time=3)
    request.signature_block["signature"] = "tampered"

    with pytest.raises(DistributedServiceVerificationError) as exc:
        service.remote_registry_sync(request)

    assert exc.value.envelope.code == "E-SUT-DS-REQUEST-MALFORMED"


def test_dark_tampered_metadata_rejected() -> None:
    service = DistributedEngineService()
    service.start()
    request = _request(service, {"messages": []}, logical_time=4)
    request.metadata["visibility"] = {"mode": "private", "exported": False}
    request = service.signer.sign_envelope(request, require_signature=True, signer_id="sutarti.engine.distributed_service.client")

    with pytest.raises(DistributedServiceSafetyError) as exc:
        service.remote_registry_sync(request)

    assert exc.value.envelope.code == "E-SUT-DS-SAFETY-PRIVACY"


def test_dark_missing_signature_rejected() -> None:
    service = DistributedEngineService()
    service.start()
    request = CommunicationEnvelope.build(
        payload={"messages": []},
        metadata={
            "visibility": {"mode": "public", "exported": True},
            "transport": {"channel": "distributed-service", "kind": "remote", "encrypted": True},
        },
        provenance={"source_instance": "remote-a", "source_component": "distributed-service-client"},
        timing_metadata={"logical_time": 5},
        safety_metadata={"enforcement_profile": "distributed_service", "privacy_mode": "public"},
    )

    with pytest.raises(DistributedServiceVerificationError) as exc:
        service.remote_registry_sync(request)

    assert exc.value.envelope.code == "E-SUT-DS-REQUEST-MALFORMED"


def test_dark_nondeterministic_routing_rejected() -> None:
    service = DistributedEngineService()
    service.start()

    with pytest.raises(DistributedServiceRoutingError) as exc:
        service.receive_remote_envelope(
            _request(
                service,
                {
                    "operation": "unknown-operation",
                },
                logical_time=6,
            )
        )

    assert exc.value.envelope.code == "E-SUT-DS-ROUTE-NONDETERMINISTIC"


def test_dark_missing_safety_hooks_rejected() -> None:
    service = DistributedEngineService()
    service.start()
    service.safety_hooks = {"pre": [], "post": []}

    with pytest.raises(DistributedServiceSafetyError) as exc:
        service.remote_registry_sync(_request(service, {"messages": []}, logical_time=7))

    assert exc.value.envelope.code == "E-SUT-DS-SAFETY-HOOK"


def test_dark_missing_verification_hooks_rejected() -> None:
    service = DistributedEngineService()
    service.start()
    service.verification_hooks = {"pre": [], "post": []}

    with pytest.raises(DistributedServiceVerificationError) as exc:
        service.remote_registry_sync(_request(service, {"messages": []}, logical_time=8))

    assert exc.value.envelope.code == "E-SUT-DS-VERIFY-HOOK"


def test_dark_cross_instance_identity_mismatch_rejected() -> None:
    service = DistributedEngineService()
    service.start()

    with pytest.raises(DistributedServiceSafetyError) as exc:
        service.remote_registry_sync(
            _request(
                service,
                {"messages": []},
                logical_time=9,
                source_instance=service.engine.state.registry_hub.local_instance_id,
            )
        )

    assert exc.value.envelope.code == "E-SUT-DS-SAFETY-CROSS-INSTANCE"


def test_dark_transport_attestation_tamper_rejected() -> None:
    service = DistributedEngineService()
    service.start()
    request = _request(service, {"messages": []}, logical_time=11)
    request.metadata["transport"]["attestation"] = {
        **request.metadata["transport"].get("attestation", {}),
        "signature": "tampered",
    }
    request = service.signer.sign_envelope(
        request,
        require_signature=True,
        signer_id="sutarti.engine.distributed_service.client",
    )

    request.metadata["transport"]["attestation"]["signature"] = "tampered"

    with pytest.raises(DistributedServiceVerificationError) as exc:
        service.remote_registry_sync(request)

    assert exc.value.envelope.code == "E-SUT-DS-REQUEST-MALFORMED"


def test_dark_replay_freshness_rejected() -> None:
    service = DistributedEngineService()
    service.start()
    request = _request(service, {"messages": []}, logical_time=12)

    service.remote_registry_sync(request)
    with pytest.raises(DistributedServiceVerificationError) as exc:
        service.remote_registry_sync(request)

    assert exc.value.envelope.code == "E-SUT-DS-REQUEST-MALFORMED"
