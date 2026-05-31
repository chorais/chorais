from __future__ import annotations

import pytest

from sutarti.engine.communication.envelope import CommunicationEnvelope
from sutarti.engine.local_service import (
    LocalEngineService,
    LocalServiceRoutingError,
    LocalServiceSafetyError,
    LocalServiceVerificationError,
)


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


def test_dark_tampered_request_envelope_rejected() -> None:
    service = LocalEngineService()
    service.start()
    request = _request(service, {"family": "workspace", "entries": []}, logical_time=3)
    request.signature_block["signature"] = "tampered"

    with pytest.raises(LocalServiceVerificationError) as exc:
        service.run_sync_cycle(request)

    assert exc.value.envelope.code == "E-SUT-LS-REQUEST-MALFORMED"


def test_dark_tampered_metadata_rejected() -> None:
    service = LocalEngineService()
    service.start()
    request = _request(service, {"family": "workspace", "entries": []}, logical_time=4)
    request.metadata["visibility"] = {"mode": "public", "exported": True}
    request = service.signer.sign_envelope(request, require_signature=True, signer_id="sutarti.engine.local_service.client")

    with pytest.raises(LocalServiceSafetyError) as exc:
        service.run_sync_cycle(request)

    assert exc.value.envelope.code == "E-SUT-LS-SAFETY-PRIVACY"


def test_dark_missing_signature_rejected() -> None:
    service = LocalEngineService()
    service.start()
    request = CommunicationEnvelope.build(
        payload={"tool_id": "tool.alpha"},
        metadata={
            "visibility": {"mode": "private", "exported": False},
            "transport": {"channel": "local-service", "kind": "local"},
        },
        provenance={"source_instance": service.engine.state.registry_hub.local_instance_id, "source_component": "local-service-client"},
        timing_metadata={"logical_time": 5},
        safety_metadata={"enforcement_profile": "local_service", "privacy_mode": "private"},
    )

    with pytest.raises(LocalServiceVerificationError) as exc:
        service.invoke_tool(request)

    assert exc.value.envelope.code == "E-SUT-LS-REQUEST-MALFORMED"


def test_dark_nondeterministic_routing_rejected() -> None:
    service = LocalEngineService()
    service.start()

    with pytest.raises(LocalServiceRoutingError) as exc:
        service.resolve_registry(
            _request(
                service,
                {"family": "workspace"},
                logical_time=6,
            )
        )

    assert exc.value.envelope.code == "E-SUT-LS-ROUTE-REGISTRY"


def test_dark_missing_safety_hooks_rejected() -> None:
    service = LocalEngineService()
    service.start()
    service.safety_hooks = {"pre": [], "post": []}

    with pytest.raises(LocalServiceSafetyError) as exc:
        service.run_sync_cycle(_request(service, {"family": "workspace", "entries": []}, logical_time=7))

    assert exc.value.envelope.code == "E-SUT-LS-SAFETY-HOOK"


def test_dark_missing_verification_hooks_rejected() -> None:
    service = LocalEngineService()
    service.start()
    service.verification_hooks = {"pre": [], "post": []}

    with pytest.raises(LocalServiceVerificationError) as exc:
        service.run_sync_cycle(_request(service, {"family": "workspace", "entries": []}, logical_time=8))

    assert exc.value.envelope.code == "E-SUT-LS-VERIFY-HOOK"
