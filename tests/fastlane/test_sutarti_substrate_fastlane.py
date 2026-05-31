from __future__ import annotations

from sutarti.engine.substrate import MemoryRuntime, ToolRuntime


def _tool_definition() -> dict[str, object]:
    return {
        "tool_id": "tool.alpha",
        "tool_version": "1.0.0",
        "instance_id": "local-a",
        "metadata": {
            "provenance": {"source": "fastlane"},
            "lifecycle": {"state": "active"},
            "visibility": {"mode": "private", "exported": False},
            "export_policy": {"mode": "none"},
            "capabilities": ["invoke"],
            "eligibility": {"actor": "sutarti"},
            "provider_metadata": {"lane": "stable"},
        },
    }


def _memory_definition() -> dict[str, object]:
    return {
        "memory_id": "memory.alpha",
        "memory_version": "1.0.0",
        "instance_id": "local-a",
        "metadata": {
            "provenance": {"source": "fastlane"},
            "lifecycle": {"state": "active"},
            "visibility": {"mode": "private", "exported": False},
            "export_policy": {"mode": "none"},
            "access": {"allowed_modes": ["read", "write"]},
            "read_policy": {"actor": "sutarti"},
            "write_policy": {"actor": "sutarti"},
        },
    }


def test_fastlane_minimal_tool_resolution_correctness() -> None:
    runtime = ToolRuntime(local_instance_id="local-a")
    runtime.load("tool.alpha", _tool_definition())

    resolved = runtime.resolve("tool.alpha", requester_instance="local-a", required_capability="invoke", allow_private=True)
    assert resolved["substrate_id"] == "tool.alpha"


def test_fastlane_minimal_memory_resolution_correctness() -> None:
    runtime = MemoryRuntime(local_instance_id="local-a")
    runtime.load("memory.alpha", _memory_definition())

    resolved = runtime.resolve("memory.alpha", requester_instance="local-a", access_mode="read", allow_private=True)
    assert resolved["substrate_id"] == "memory.alpha"


def test_fastlane_minimal_eligibility_correctness() -> None:
    tool_runtime = ToolRuntime(local_instance_id="local-a")
    memory_runtime = MemoryRuntime(local_instance_id="local-a")
    tool_runtime.load("tool.alpha", _tool_definition())
    memory_runtime.load("memory.alpha", _memory_definition())

    assert tool_runtime.invocation_eligible("tool.alpha", {"actor": "sutarti"}) is True
    assert memory_runtime.read_eligible("memory.alpha", {"actor": "sutarti"}) is True


def test_fastlane_minimal_provider_compatibility_correctness() -> None:
    runtime = ToolRuntime(local_instance_id="local-a")
    runtime.load("tool.alpha", _tool_definition())

    resolved = runtime.resolve(
        "tool.alpha",
        requester_instance="local-a",
        provider_claim={
            "provider_version": "1.0.1",
            "metadata": {
                "capabilities": ["invoke", "read", "write"],
                "lane": "stable",
                "visibility": {"mode": "private"},
            },
        },
        allow_private=True,
    )

    assert resolved["substrate_version"] == "1.0.0"


def test_fastlane_minimal_verify_correctness() -> None:
    runtime = MemoryRuntime(local_instance_id="local-a")
    payload = _memory_definition()

    runtime.verify(payload)
    assert payload["memory_id"] == "memory.alpha"
