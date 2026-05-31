from __future__ import annotations

from sutarti.engine.sync import SyncEngineRuntime


def _workspace_entry(version: str) -> dict[str, object]:
    return {
        "workspace_id": "ws-1",
        "workspace_version": version,
        "metadata": {
            "provenance": {"source": "golden"},
            "lifecycle": {"state": "active"},
            "visibility": {"mode": "private", "exported": False},
            "export_policy": {"mode": "none"},
            "precedence": {"authoritative": True, "rank": 10},
        },
    }


def test_golden_snapshot_and_delta_are_deterministic() -> None:
    engine_a = SyncEngineRuntime(local_instance_id="local-a")
    engine_b = SyncEngineRuntime(local_instance_id="local-b")

    delta_a = engine_a.push_explicit(
        "instance-a",
        "workspace",
        [_workspace_entry("1.0.0")],
        target="instance-z",
        logical_time=5,
        include_checkpoint=True,
    )
    delta_b = engine_b.push_explicit(
        "instance-a",
        "workspace",
        [_workspace_entry("1.0.0")],
        target="instance-z",
        logical_time=5,
        include_checkpoint=True,
    )

    assert [item.to_registry_payload() for item in delta_a] == [item.to_registry_payload() for item in delta_b]


def test_golden_conflict_resolution_is_deterministic() -> None:
    engine = SyncEngineRuntime(local_instance_id="local-a")
    engine.push_explicit(
        "instance-a",
        "workspace",
        [_workspace_entry("1.0.0"), _workspace_entry("1.1.0")],
        target="instance-z",
        logical_time=7,
        include_checkpoint=False,
    )

    engine.resolve_conflict(
        source="instance-a",
        family="workspace",
        registry_id="ws-1",
        logical_time=8,
        target="instance-z",
    )

    assert len(engine.hub.families["workspace"]["ws-1"]) == 1


def test_golden_revocation_propagation_is_deterministic() -> None:
    engine = SyncEngineRuntime(local_instance_id="local-a")
    engine.push_explicit(
        "instance-a",
        "workspace",
        [_workspace_entry("1.0.0")],
        target="instance-z",
        logical_time=10,
    )

    revocation = engine.propagate_revocation(
        source="instance-a",
        family="workspace",
        registry_id="ws-1",
        logical_time=11,
        retention_until=99,
        target="instance-z",
    )

    assert revocation.message_type == "registry_revocation"
    assert engine.hub.families["workspace"]["ws-1"][0]["revoked"] is True


def test_golden_identical_behavior_across_runtimes_and_instances() -> None:
    runtime_a = SyncEngineRuntime(local_instance_id="runtime-a")
    runtime_b = SyncEngineRuntime(local_instance_id="runtime-b")

    runtime_a.push_periodic(
        source="instance-a",
        family="workspace",
        entries=[_workspace_entry("1.0.0")],
        cadence=3,
        logical_time=12,
        target="instance-z",
    )
    runtime_b.push_periodic(
        source="instance-b",
        family="workspace",
        entries=[_workspace_entry("1.0.0")],
        cadence=3,
        logical_time=12,
        target="instance-z",
    )

    assert runtime_a.hub.families["workspace"]["ws-1"][0]["workspace_version"] == "1.0.0"
    assert runtime_b.hub.families["workspace"]["ws-1"][0]["workspace_version"] == "1.0.0"
