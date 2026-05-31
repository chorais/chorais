from __future__ import annotations

from sutarti.engine.communication.envelope import CommunicationEnvelope
from sutarti.engine.local_service import LocalEngineService


def _workspace_entry(version: str) -> dict[str, object]:
    return {
        "workspace_id": "ws-1",
        "workspace_version": version,
        "metadata": {
            "provenance": {"source": "golden"},
            "lifecycle": {"state": "active"},
            "visibility": {"mode": "private", "exported": False},
            "export_policy": {"mode": "none"},
            "precedence": {"authoritative": True, "rank": 1},
        },
    }


def _seed_substrate(service: LocalEngineService) -> None:
    tool_runtime = service.engine.state.substrate_runtime["tool_runtime"]
    memory_runtime = service.engine.state.substrate_runtime["memory_runtime"]
    instance_id = service.engine.state.registry_hub.local_instance_id

    tool_runtime.load(
        "tool.alpha",
        {
            "tool_id": "tool.alpha",
            "tool_version": "1.0.0",
            "instance_id": instance_id,
            "metadata": {
                "provenance": {"source": "golden"},
                "lifecycle": {"state": "active"},
                "visibility": {"mode": "private", "exported": False},
                "export_policy": {"mode": "none"},
                "capabilities": ["invoke"],
            },
        },
    )
    memory_runtime.load(
        "memory.alpha",
        {
            "memory_id": "memory.alpha",
            "memory_version": "1.0.0",
            "instance_id": instance_id,
            "metadata": {
                "provenance": {"source": "golden"},
                "lifecycle": {"state": "active"},
                "visibility": {"mode": "private", "exported": False},
                "export_policy": {"mode": "none"},
                "access": {"allowed_modes": ["read", "write"]},
            },
        },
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


def test_golden_deterministic_local_api_behavior() -> None:
    left = LocalEngineService()
    right = LocalEngineService()
    left.start()
    right.start()

    _seed_substrate(left)
    _seed_substrate(right)

    left_response = left.execute_step(
        _request(
            left,
            {
                "steps": [
                    {
                        "step_id": "step.alpha",
                        "step_version": "1.0.0",
                        "priority": 1,
                        "depends_on": [],
                        "tool_id": "tool.alpha",
                        "memory_id": "memory.alpha",
                    }
                ]
            },
            logical_time=3,
        )
    )
    right_response = right.execute_step(
        _request(
            right,
            {
                "steps": [
                    {
                        "step_id": "step.alpha",
                        "step_version": "1.0.0",
                        "priority": 1,
                        "depends_on": [],
                        "tool_id": "tool.alpha",
                        "memory_id": "memory.alpha",
                    }
                ]
            },
            logical_time=3,
        )
    )

    assert left_response.payload["result"]["envelope"]["claim_hash"] == right_response.payload["result"]["envelope"]["claim_hash"]


def test_golden_deterministic_routing_and_envelope_handling() -> None:
    service = LocalEngineService()
    service.start()

    sync_response = service.run_sync_cycle(
        _request(
            service,
            {"family": "workspace", "entries": [_workspace_entry("1.0.0")], "include_checkpoint": True},
            logical_time=4,
        )
    )

    assert sync_response.payload["status"] == "ok"
    assert sync_response.metadata["operation"] == "run_sync_cycle"


def test_golden_deterministic_lifecycle() -> None:
    service = LocalEngineService()

    started = service.start()
    assert started["service_phase"] == "running"
    assert started["engine_phase"] == "ready"

    stopped = service.stop()
    assert stopped["service_phase"] == "stopped"


def test_golden_deterministic_registry_tool_memory_calls() -> None:
    service = LocalEngineService()
    service.start()
    _seed_substrate(service)

    service.run_sync_cycle(
        _request(
            service,
            {"family": "workspace", "entries": [_workspace_entry("1.0.0")]},
            logical_time=5,
        )
    )

    registry_response = service.resolve_registry(
        _request(
            service,
            {"family": "workspace", "entry_id": "ws-1"},
            logical_time=6,
        )
    )
    tool_response = service.invoke_tool(
        _request(
            service,
            {"tool_id": "tool.alpha"},
            logical_time=7,
        )
    )
    memory_response = service.read_memory(
        _request(
            service,
            {"memory_id": "memory.alpha"},
            logical_time=8,
        )
    )

    assert registry_response.payload["result"]["registry_id"] == "ws-1"
    assert tool_response.payload["result"]["substrate_id"] == "tool.alpha"
    assert memory_response.payload["result"]["substrate_id"] == "memory.alpha"


def test_golden_deterministic_local_safety_and_verification_orchestration() -> None:
    service = LocalEngineService()
    service.start()
    _seed_substrate(service)

    phases: list[str] = []
    service.safety_hooks["pre"] = [lambda _: phases.append("s-pre")]
    service.safety_hooks["post"] = [lambda _: phases.append("s-post")]
    service.verification_hooks["pre"] = [lambda _: phases.append("v-pre")]
    service.verification_hooks["post"] = [lambda _: phases.append("v-post")]

    service.invoke_tool(
        _request(
            service,
            {"tool_id": "tool.alpha"},
            logical_time=9,
        )
    )

    assert phases == ["s-pre", "v-pre", "v-post", "s-post"]
