from __future__ import annotations

from sutarti.engine.communication.envelope import CommunicationEnvelope
from sutarti.engine.local_service import LocalEngineService, LocalServiceSafetyError


def _request(service: LocalEngineService, payload: dict[str, object], logical_time: int) -> CommunicationEnvelope:
    envelope = CommunicationEnvelope.build(
        payload=payload,
        metadata={
            "visibility": {"mode": "private", "exported": False},
            "transport": {"channel": "local-service", "kind": "local"},
        },
        provenance={
            "source_instance": service.engine.state.registry_hub.local_instance_id,
            "source_component": "local-service-client",
        },
        timing_metadata={"logical_time": logical_time},
        safety_metadata={"enforcement_profile": "local_service", "privacy_mode": "private"},
    )
    return service.signer.sign_envelope(
        envelope,
        require_signature=True,
        signer_id="sutarti.engine.local_service.client",
    )


def test_fastlane_minimal_lifecycle_check() -> None:
    service = LocalEngineService()

    state = service.start()
    assert state["service_phase"] == "running"


def test_fastlane_minimal_routing_check() -> None:
    service = LocalEngineService()
    service.start()

    response = service.run_sync_cycle(
        _request(
            service,
            {
                "family": "workspace",
                "entries": [
                    {
                        "workspace_id": "ws-1",
                        "workspace_version": "1.0.0",
                        "metadata": {
                            "provenance": {"source": "fastlane"},
                            "lifecycle": {"state": "active"},
                            "visibility": {"mode": "private", "exported": False},
                            "export_policy": {"mode": "none"},
                        },
                    }
                ],
            },
            logical_time=2,
        )
    )

    assert response.payload["status"] == "ok"


def test_fastlane_minimal_envelope_canonicalization_check() -> None:
    service = LocalEngineService()
    service.start()

    request = _request(service, {"family": "workspace", "entries": []}, logical_time=1)
    request.timing_metadata["logical_time"] = -1
    request = service.signer.sign_envelope(
        request,
        require_signature=True,
        signer_id="sutarti.engine.local_service.client",
    )

    try:
        service.run_sync_cycle(request)
    except LocalServiceSafetyError as exc:
        assert exc.envelope.code == "E-SUT-LS-SAFETY"
        return

    raise AssertionError("expected LocalServiceSafetyError")
