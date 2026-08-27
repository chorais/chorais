from __future__ import annotations

from sutarti.engine.communication.envelope import CommunicationEnvelope
from sutarti.engine.distributed_service import DistributedEngineService, DistributedServiceSafetyError


def _request(service: DistributedEngineService, payload: dict[str, object], logical_time: int) -> CommunicationEnvelope:
    envelope = CommunicationEnvelope.build(
        payload=payload,
        metadata={
            "visibility": {"mode": "public", "exported": True},
            "transport": {"channel": "distributed-service", "kind": "remote", "encrypted": True},
        },
        provenance={
            "source_instance": "remote-a",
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


def test_fastlane_minimal_lifecycle_check() -> None:
    service = DistributedEngineService()

    state = service.start()
    assert state["service_phase"] == "running"


def test_fastlane_minimal_routing_check() -> None:
    service = DistributedEngineService()
    service.start()

    response = service.remote_registry_sync(
        _request(
            service,
            {
                "messages": [
                    {
                        "mode": "push",
                        "message_type": "registry_delta",
                        "source": "remote-a",
                        "target": None,
                        "family": "workspace",
                        "entries": [],
                        "logical_time": 2,
                    }
                ]
            },
            logical_time=2,
        )
    )

    assert response.payload["status"] == "ok"


def test_fastlane_minimal_envelope_canonicalization_check() -> None:
    service = DistributedEngineService()
    service.start()

    request = _request(service, {"messages": []}, logical_time=1)
    request.timing_metadata["logical_time"] = -1
    request = service.signer.sign_envelope(
        request,
        require_signature=True,
        signer_id="sutarti.engine.distributed_service.client",
    )

    try:
        service.remote_registry_sync(request)
    except DistributedServiceSafetyError as exc:
        assert exc.envelope.code == "E-SUT-DS-SAFETY"
        return

    raise AssertionError("expected DistributedServiceSafetyError")
