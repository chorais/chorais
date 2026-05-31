from __future__ import annotations

from sutarti.engine.runtime import EngineSafetyError, SutartiEngine


def test_fastlane_minimal_lifecycle_check() -> None:
    state = SutartiEngine().bootstrap()

    assert state.phase == "ready"


def test_fastlane_minimal_routing_check() -> None:
    engine = SutartiEngine()
    engine.bootstrap()

    messages = engine.route(
        "registry_to_sync",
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
        source_instance="instance-a",
        target_instance="instance-z",
    )

    assert messages[0].message_type == "registry_delta"


def test_fastlane_minimal_safety_verification_check() -> None:
    engine = SutartiEngine()
    engine.bootstrap()

    try:
        engine.route("registry_to_sync", {"family": "workspace", "entries": []}, logical_time=-1)
    except EngineSafetyError as exc:
        assert exc.envelope.code == "E-SUT-ENG-SAFETY"
        return

    raise AssertionError("expected EngineSafetyError")
