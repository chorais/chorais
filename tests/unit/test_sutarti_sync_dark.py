from __future__ import annotations

import pytest

from sutarti.engine.sync import SyncContractError, SyncEngineRuntime, SyncMessage, SyncSafetyError


def _workspace_entry(version: str) -> dict[str, object]:
    return {
        "workspace_id": "ws-1",
        "workspace_version": version,
        "metadata": {
            "provenance": {"source": "dark"},
            "lifecycle": {"state": "active"},
            "visibility": {"mode": "private", "exported": False},
            "export_policy": {"mode": "none"},
            "precedence": {"authoritative": True, "rank": 1},
        },
    }


def test_dark_tampered_delta_rejected_with_deterministic_envelope() -> None:
    engine = SyncEngineRuntime(local_instance_id="local-a")
    message = engine.protocol.build_registry_delta(
        mode="push",
        source="instance-a",
        family="workspace",
        entries=[_workspace_entry("1.0.0")],
        target="instance-z",
        logical_time=1,
    )
    message.claim_hash = "tampered"

    with pytest.raises(SyncContractError) as exc:
        engine.dispatch([message])

    assert exc.value.envelope.code == "E-SUT-SAFE-HASH-MISMATCH"


def test_dark_tampered_snapshot_rejected_with_deterministic_envelope() -> None:
    engine = SyncEngineRuntime(local_instance_id="local-a")
    message = engine.protocol.build_registry_snapshot(
        mode="pull",
        source="instance-z",
        family="workspace",
        entries=[_workspace_entry("1.0.0")],
        target="instance-a",
        logical_time=2,
    )
    message.signature = "tampered"

    with pytest.raises(SyncContractError) as exc:
        engine.dispatch([message])

    assert exc.value.envelope.code == "E-SUT-SAFE-SIGNATURE-MISMATCH"


def test_dark_missing_signer_id_rejected_with_deterministic_envelope() -> None:
    engine = SyncEngineRuntime(local_instance_id="local-a")
    message = engine.protocol.build_registry_delta(
        mode="push",
        source="instance-a",
        family="workspace",
        entries=[_workspace_entry("1.0.0")],
        target="instance-z",
        logical_time=2,
    )
    message.signer_id = ""

    with pytest.raises(SyncContractError) as exc:
        engine.dispatch([message])

    assert exc.value.envelope.code == "E-SUT-SAFE-MISSING-SIGNATURE"


def test_dark_tampered_revocation_rejected_with_deterministic_envelope() -> None:
    engine = SyncEngineRuntime(local_instance_id="local-a")
    engine.push_explicit("instance-a", "workspace", [_workspace_entry("1.0.0")], target="instance-z", logical_time=3)
    message = engine.protocol.build_registry_revocation(
        mode="push",
        source="instance-a",
        family="workspace",
        registry_id="ws-1",
        target="instance-z",
        logical_time=4,
    )
    message.claim_hash = "tampered"

    with pytest.raises(SyncContractError) as exc:
        engine.dispatch([message])

    assert exc.value.envelope.code == "E-SUT-SAFE-HASH-MISMATCH"


def test_dark_nondeterministic_event_sequence_rejected() -> None:
    engine = SyncEngineRuntime(local_instance_id="local-a")
    engine.enqueue_event({"event_id": "ev", "logical_time": 9, "family": "workspace", "entries": []})
    engine.enqueue_event({"event_id": "ev", "logical_time": 9, "family": "workspace", "entries": []})

    with pytest.raises(SyncSafetyError) as exc:
        engine.process_event_queue(source="instance-a", target="instance-z")

    assert exc.value.envelope.code == "E-SUT-SAFE-SYNC-CONFLICT"


def test_dark_stale_revocation_resurrection_rejected() -> None:
    engine = SyncEngineRuntime(local_instance_id="local-a")
    engine.push_explicit("instance-a", "workspace", [_workspace_entry("1.0.0")], target="instance-z", logical_time=5)
    engine.propagate_revocation(
        source="instance-a",
        family="workspace",
        registry_id="ws-1",
        logical_time=6,
        retention_until=20,
        target="instance-z",
    )

    with pytest.raises(SyncSafetyError) as exc:
        engine.propagate_revocation(
            source="instance-a",
            family="workspace",
            registry_id="ws-1",
            logical_time=5,
            retention_until=20,
            target="instance-z",
        )

    assert exc.value.envelope.code == "E-SUT-SAFE-SYNC-REVOCATION"


def test_dark_invalid_conflict_resolution_rejected() -> None:
    engine = SyncEngineRuntime(local_instance_id="local-a")

    with pytest.raises(SyncContractError) as exc:
        engine.resolve_conflict(
            source="instance-a",
            family="workspace",
            registry_id="",
            logical_time=7,
            target="instance-z",
        )

    assert exc.value.envelope.code == "E-SUT-SAFE-SYNC-REVOCATION"


def test_dark_malformed_sync_message_rejected() -> None:
    engine = SyncEngineRuntime(local_instance_id="local-a")
    message = SyncMessage(
        mode="bad-mode",
        message_type="registry_delta",
        source="instance-a",
        family="workspace",
        entries=[_workspace_entry("1.0.0")],
    )

    with pytest.raises(SyncContractError) as exc:
        engine.dispatch([message])

    assert exc.value.envelope.code == "E-SUT-SAFE-SYNC-CONFLICT"
