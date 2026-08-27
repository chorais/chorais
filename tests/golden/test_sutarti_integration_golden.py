from __future__ import annotations

from sutarti.engine.communication.envelope import CommunicationEnvelope
from sutarti.engine.runtime import SutartiEngine


def _workspace_entry(version: str) -> dict[str, object]:
    return {
        "workspace_id": "ws-1",
        "workspace_version": version,
        "metadata": {
            "provenance": {"source": "golden"},
            "lifecycle": {"state": "active"},
            "visibility": {"mode": "private", "exported": False},
            "export_policy": {"mode": "none"},
            "precedence": {"authoritative": True, "rank": 5},
        },
    }


def _execution_steps() -> list[dict[str, object]]:
    return [
        {
            "step_id": "step.prepare",
            "step_version": "1.0.0",
            "priority": 1,
            "depends_on": [],
            "tool_id": "tool.alpha",
            "memory_id": "memory.alpha",
        }
    ]


def _seed_substrate(engine: SutartiEngine) -> None:
    tool_runtime = engine.state.substrate_runtime["tool_runtime"]
    memory_runtime = engine.state.substrate_runtime["memory_runtime"]
    instance_id = engine.state.registry_hub.local_instance_id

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


def test_golden_deterministic_engine_lifecycle() -> None:
    left = SutartiEngine().bootstrap()
    right = SutartiEngine().bootstrap()

    assert left.phase == "ready"
    assert right.phase == "ready"
    assert left.lifecycle_history == right.lifecycle_history


def test_golden_deterministic_subsystem_wiring() -> None:
    left = SutartiEngine().bootstrap()
    right = SutartiEngine().bootstrap()

    assert sorted(left.route_table.keys()) == sorted(right.route_table.keys())
    assert set(left.verification_hooks.keys()) == set(right.verification_hooks.keys())


def test_golden_deterministic_routing() -> None:
    left_engine = SutartiEngine()
    right_engine = SutartiEngine()
    left_engine.bootstrap()
    right_engine.bootstrap()

    _seed_substrate(left_engine)
    _seed_substrate(right_engine)

    left_sync = left_engine.route(
        "registry_to_sync",
        {"family": "workspace", "entries": [_workspace_entry("1.0.0")], "include_checkpoint": True},
        logical_time=4,
        source_instance="instance-a",
        target_instance="instance-z",
    )
    right_sync = right_engine.route(
        "registry_to_sync",
        {"family": "workspace", "entries": [_workspace_entry("1.0.0")], "include_checkpoint": True},
        logical_time=4,
        source_instance="instance-a",
        target_instance="instance-z",
    )

    assert [item.to_registry_payload() for item in left_sync] == [item.to_registry_payload() for item in right_sync]

    left_exec = left_engine.route(
        "execution_to_communication",
        {"steps": _execution_steps()},
        logical_time=5,
        source_instance="instance-a",
    )
    right_exec = right_engine.route(
        "execution_to_communication",
        {"steps": _execution_steps()},
        logical_time=5,
        source_instance="instance-a",
    )

    assert left_exec["execution"]["envelope"]["claim_hash"] == right_exec["execution"]["envelope"]["claim_hash"]


def test_golden_deterministic_cross_instance_routing() -> None:
    engine = SutartiEngine()
    engine.bootstrap()

    envelope = CommunicationEnvelope.build(
        payload={"kind": "remote"},
        metadata={"visibility": {"mode": "public", "exported": True}, "transport": {"channel": "sync", "kind": "remote", "encrypted": True}},
        provenance={"source_instance": "remote-a", "source_component": "sync"},
        timing_metadata={"logical_time": 6},
        safety_metadata={"enforcement_profile": "integration", "privacy_mode": "public"},
    )
    signed = engine.state.communication_runtime["signer"].sign_envelope(
        envelope,
        require_signature=True,
        signer_id="sutarti.engine.sync",
    )

    verified = engine.route_cross_instance(
        "remote_communication_envelope",
        signed,
        remote_instance_id="remote-a",
        remote_version="1.0",
        expected_signer_id="sutarti.engine.sync",
    )

    assert verified["signature_block"]["signer_id"] == "sutarti.engine.sync"


def test_golden_deterministic_safety_verification_orchestration() -> None:
    engine = SutartiEngine()
    engine.bootstrap()
    _seed_substrate(engine)

    phases: list[str] = []
    engine.state.safety_runtime["global"] = lambda payload: phases.append(f"s-{payload['phase']}")
    hooks = engine.state.verification_hooks
    hooks["global"][0] = lambda payload: phases.append(f"v-{payload['phase']}")
    hooks["global"][1] = lambda payload: phases.append(f"v-{payload['phase']}")

    engine.route(
        "execution_to_substrate",
        {"steps": _execution_steps()},
        logical_time=7,
        source_instance="instance-a",
    )

    assert phases == ["s-pre", "v-pre", "v-post", "s-post"]
