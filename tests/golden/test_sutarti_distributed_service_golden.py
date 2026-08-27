from __future__ import annotations

from sutarti.engine.communication.envelope import CommunicationEnvelope
from sutarti.engine.communication.signer import CanonicalSigner
from sutarti.engine.distributed_service import DistributedEngineService
from sutarti.engine.substrate.contracts import canonical_projection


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


def _seed_substrate(service: DistributedEngineService) -> None:
    tool_runtime = service.engine.state.substrate_runtime["tool_runtime"]
    memory_runtime = service.engine.state.substrate_runtime["memory_runtime"]
    instance_id = service.engine.state.registry_hub.local_instance_id

    signer = CanonicalSigner()

    tool_definition = {
        "tool_id": "tool.remote.alpha",
        "tool_version": "1.0.0",
        "instance_id": instance_id,
        "metadata": {
            "provenance": {"source": "golden"},
            "lifecycle": {"state": "active"},
            "visibility": {"mode": "public", "exported": True},
            "export_policy": {"mode": "explicit_export"},
            "capabilities": ["invoke"],
        },
    }
    tool_projection = {
        **tool_definition,
        "substrate_type": "tool",
        "substrate_id": tool_definition["tool_id"],
        "substrate_version": tool_definition["tool_version"],
        "contract_version": "1.0",
        "source": "runtime",
    }
    tool_signature = signer.canonical_hash(canonical_projection(tool_projection), apply_redaction=False)

    tool_runtime.load(
        "tool.remote.alpha",
        {**tool_definition, "claim_hash": tool_signature, "signature": tool_signature},
    )

    memory_definition = {
        "memory_id": "memory.remote.alpha",
        "memory_version": "1.0.0",
        "instance_id": instance_id,
        "metadata": {
            "provenance": {"source": "golden"},
            "lifecycle": {"state": "active"},
            "visibility": {"mode": "public", "exported": True},
            "export_policy": {"mode": "explicit_export"},
            "access": {"allowed_modes": ["read", "write"]},
        },
    }
    memory_projection = {
        **memory_definition,
        "substrate_type": "memory",
        "substrate_id": memory_definition["memory_id"],
        "substrate_version": memory_definition["memory_version"],
        "contract_version": "1.0",
        "source": "runtime",
    }
    memory_signature = signer.canonical_hash(canonical_projection(memory_projection), apply_redaction=False)

    memory_runtime.load(
        "memory.remote.alpha",
        {**memory_definition, "claim_hash": memory_signature, "signature": memory_signature},
    )


def _remote_execution_payload(service: DistributedEngineService) -> dict[str, object]:
    execution_result = service.engine.state.execution_runtime.execute(
        [
            {
                "step_id": "step.remote.plan",
                "step_version": "1.0.0",
                "priority": 1,
                "depends_on": [],
            }
        ],
        logical_time=10,
        requester_instance="remote-a",
    )
    envelope = execution_result["envelope"]
    return {
        "local_envelope": envelope,
        "remote_claim": {
            "instance_id": "remote-a",
            "envelope": envelope,
            "version": "1.0",
            "capabilities": ["execute"],
            "metadata": {"lane": "stable"},
            "privacy": {"mode": "public", "exported": True},
        },
    }


def test_golden_deterministic_distributed_api_behavior() -> None:
    left = DistributedEngineService()
    right = DistributedEngineService()
    left.start()
    right.start()

    request_payload = {
        "messages": [
            {
                "mode": "push",
                "message_type": "registry_delta",
                "source": "remote-a",
                "target": None,
                "family": "workspace",
                "entries": [],
                "logical_time": 5,
            }
        ]
    }
    left_response = left.remote_registry_sync(_request(left, request_payload, logical_time=5))
    right_response = right.remote_registry_sync(_request(right, request_payload, logical_time=5))

    assert left_response.payload["result"] == right_response.payload["result"]
    assert left_response.signature_block["signer_id"] == "sutarti.engine.distributed_service"


def test_golden_deterministic_cross_instance_envelope_routing() -> None:
    service = DistributedEngineService()
    service.start()

    envelope = CommunicationEnvelope.build(
        payload={"kind": "remote"},
        metadata={
            "visibility": {"mode": "public", "exported": True},
            "transport": {"channel": "sync", "kind": "remote", "encrypted": True},
        },
        provenance={"source_instance": "remote-a", "source_component": "sync"},
        timing_metadata={"logical_time": 6},
        safety_metadata={"enforcement_profile": "integration", "privacy_mode": "public"},
    )
    signed = service.engine.state.communication_runtime["signer"].sign_envelope(
        envelope,
        require_signature=True,
        signer_id="sutarti.engine.sync",
    )

    response = service.receive_remote_envelope(
        _request(
            service,
            {
                "operation": "remote_communication_envelope",
                "envelope": signed.to_dict(),
                "expected_signer_id": "sutarti.engine.sync",
            },
            logical_time=6,
        )
    )

    result = response.payload["result"]
    assert result["signature_block"]["signer_id"] == "sutarti.engine.sync"


def test_golden_deterministic_lifecycle() -> None:
    service = DistributedEngineService()

    started = service.start()
    assert started["service_phase"] == "running"
    assert started["engine_phase"] == "ready"

    stopped = service.stop()
    assert stopped["service_phase"] == "stopped"


def test_golden_deterministic_remote_execution_and_substrate_access() -> None:
    service = DistributedEngineService()
    service.start()
    _seed_substrate(service)

    substrate_response = service.remote_substrate_access(
        _request(
            service,
            {
                "substrate_type": "tool",
                "substrate_id": "tool.remote.alpha",
                "required_capability": "invoke",
            },
            logical_time=7,
        )
    )
    execution_response = service.remote_execution(
        _request(service, _remote_execution_payload(service), logical_time=8)
    )

    assert substrate_response.payload["result"]["substrate_id"] == "tool.remote.alpha"
    assert execution_response.payload["result"]["status"] == "accepted"


def test_golden_deterministic_distributed_safety_and_verification_orchestration() -> None:
    service = DistributedEngineService()
    service.start()

    phases: list[str] = []
    service.safety_hooks["pre"] = [lambda _: phases.append("s-pre")]
    service.safety_hooks["post"] = [lambda _: phases.append("s-post")]
    service.verification_hooks["pre"] = [lambda _: phases.append("v-pre")]
    service.verification_hooks["post"] = [lambda _: phases.append("v-post")]

    service.remote_registry_sync(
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
                        "logical_time": 9,
                    }
                ]
            },
            logical_time=9,
        )
    )

    assert phases == ["s-pre", "v-pre", "v-post", "s-post"]
