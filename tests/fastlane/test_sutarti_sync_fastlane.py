from __future__ import annotations

from sutarti.engine.sync import SyncEngineRuntime


def _workspace_entry(version: str) -> dict[str, object]:
    return {
        "workspace_id": "ws-1",
        "workspace_version": version,
        "metadata": {
            "provenance": {"source": "fastlane"},
            "lifecycle": {"state": "active"},
            "visibility": {"mode": "private", "exported": False},
            "export_policy": {"mode": "none"},
        },
    }


def test_fastlane_minimal_delta_correctness() -> None:
    engine = SyncEngineRuntime(local_instance_id="local-a")
    messages = engine.push_explicit("instance-a", "workspace", [_workspace_entry("1.0.0")], target="instance-z", logical_time=1)

    assert messages[0].message_type == "registry_delta"
    assert engine.hub.families["workspace"]["ws-1"][0]["workspace_version"] == "1.0.0"


def test_fastlane_minimal_snapshot_correctness() -> None:
    engine = SyncEngineRuntime(local_instance_id="local-a")
    messages = engine.pull_explicit(
        source="instance-a",
        family="workspace",
        remote_entries=[_workspace_entry("1.0.0")],
        target="instance-z",
        logical_time=2,
    )

    assert messages[0].message_type == "registry_snapshot"
    assert "ws-1" in engine.hub.families["workspace"]


def test_fastlane_minimal_revocation_correctness() -> None:
    engine = SyncEngineRuntime(local_instance_id="local-a")
    engine.push_explicit("instance-a", "workspace", [_workspace_entry("1.0.0")], target="instance-z", logical_time=3)
    engine.propagate_revocation(
        source="instance-a",
        family="workspace",
        registry_id="ws-1",
        logical_time=4,
        retention_until=20,
        target="instance-z",
    )

    assert engine.hub.families["workspace"]["ws-1"][0]["revoked"] is True


def test_fastlane_minimal_conflict_resolution_correctness() -> None:
    engine = SyncEngineRuntime(local_instance_id="local-a")
    engine.push_explicit(
        "instance-a",
        "workspace",
        [_workspace_entry("1.0.0"), _workspace_entry("1.1.0")],
        target="instance-z",
        logical_time=5,
    )
    engine.resolve_conflict(
        source="instance-a",
        family="workspace",
        registry_id="ws-1",
        logical_time=6,
        target="instance-z",
    )

    assert len(engine.hub.families["workspace"]["ws-1"]) == 1
