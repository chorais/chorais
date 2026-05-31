from __future__ import annotations

from sutarti.engine.substrate import MemoryRuntime, ToolRuntime


def _tool_definition(instance_id: str, *, version: str = "1.2.0") -> dict[str, object]:
    return {
        "tool_id": "tool.alpha",
        "tool_version": version,
        "instance_id": instance_id,
        "metadata": {
            "provenance": {"source": "golden"},
            "lifecycle": {"state": "active"},
            "visibility": {"mode": "private", "exported": False},
            "export_policy": {"mode": "none"},
            "capabilities": ["invoke", "observe"],
            "eligibility": {"actor": "sutarti"},
            "provider_metadata": {"lane": "stable"},
        },
    }


def _memory_definition(instance_id: str, *, version: str = "1.4.0") -> dict[str, object]:
    return {
        "memory_id": "memory.alpha",
        "memory_version": version,
        "instance_id": instance_id,
        "metadata": {
            "provenance": {"source": "golden"},
            "lifecycle": {"state": "active"},
            "visibility": {"mode": "private", "exported": False},
            "export_policy": {"mode": "none"},
            "access": {"allowed_modes": ["read", "write"]},
            "read_policy": {"actor": "sutarti"},
            "write_policy": {"actor": "sutarti"},
        },
    }


def _provider_claim() -> dict[str, object]:
    return {
        "provider_version": "1.9.0",
        "metadata": {
            "capabilities": ["invoke", "observe", "read", "write"],
            "lane": "stable",
            "visibility": {"mode": "private"},
        },
    }


def test_golden_tool_and_memory_are_deterministic() -> None:
    tool_runtime_a = ToolRuntime(local_instance_id="local-a")
    tool_runtime_b = ToolRuntime(local_instance_id="local-b")
    memory_runtime_a = MemoryRuntime(local_instance_id="local-a")
    memory_runtime_b = MemoryRuntime(local_instance_id="local-b")

    tool_runtime_a.load("tool.alpha", _tool_definition("local-a"))
    tool_runtime_b.load("tool.alpha", _tool_definition("local-b"))
    memory_runtime_a.load("memory.alpha", _memory_definition("local-a"))
    memory_runtime_b.load("memory.alpha", _memory_definition("local-b"))

    tool_a = tool_runtime_a.resolve("tool.alpha", requester_instance="local-a", allow_private=True)
    tool_b = tool_runtime_b.resolve("tool.alpha", requester_instance="local-b", allow_private=True)
    memory_a = memory_runtime_a.resolve("memory.alpha", requester_instance="local-a", access_mode="read", allow_private=True)
    memory_b = memory_runtime_b.resolve("memory.alpha", requester_instance="local-b", access_mode="read", allow_private=True)

    assert tool_a["substrate_type"] == tool_b["substrate_type"]
    assert tool_a["substrate_id"] == tool_b["substrate_id"]
    assert tool_a["substrate_version"] == tool_b["substrate_version"]
    assert memory_a["substrate_type"] == memory_b["substrate_type"]
    assert memory_a["substrate_id"] == memory_b["substrate_id"]
    assert memory_a["substrate_version"] == memory_b["substrate_version"]


def test_golden_provider_compatibility_is_deterministic() -> None:
    tool_runtime = ToolRuntime(local_instance_id="local-a")
    memory_runtime = MemoryRuntime(local_instance_id="local-a")
    provider_claim = _provider_claim()

    tool_runtime.load("tool.alpha", _tool_definition("local-a"))
    memory_runtime.load("memory.alpha", _memory_definition("local-a"))

    tool_envelope = tool_runtime.resolve(
        "tool.alpha",
        requester_instance="local-a",
        provider_claim=provider_claim,
        required_capability="invoke",
        requested_version="1.1.0",
        allow_private=True,
    )
    memory_envelope = memory_runtime.resolve(
        "memory.alpha",
        requester_instance="local-a",
        provider_claim=provider_claim,
        access_mode="read",
        requested_version="1.3.0",
        allow_private=True,
    )

    assert tool_envelope["substrate_id"] == "tool.alpha"
    assert memory_envelope["substrate_id"] == "memory.alpha"


def test_golden_cross_instance_validation_is_deterministic() -> None:
    runtime = ToolRuntime(local_instance_id="local-a")
    runtime.load("tool.alpha", _tool_definition("local-a"))
    envelope = runtime.resolve("tool.alpha", requester_instance="local-a", allow_private=True)

    reference = {
        "substrate_type": envelope["substrate_type"],
        "substrate_id": envelope["substrate_id"],
        "substrate_version": envelope["substrate_version"],
        "instance_id": envelope["instance_id"],
        "claim_hash": envelope["claim_hash"],
        "signature": envelope.get("signature", ""),
        "export_mode": "none",
    }

    resolved = runtime.resolve(
        "tool.alpha",
        requester_instance="local-a",
        cross_instance_reference=reference,
        allow_private=True,
    )
    assert resolved["claim_hash"] == envelope["claim_hash"]


def test_golden_safety_and_verification_hooks_execute() -> None:
    runtime = MemoryRuntime(local_instance_id="local-a")
    phases: list[str] = []

    runtime.register_safety_hook("pre", lambda _: phases.append("s-pre"))
    runtime.register_verification_hook("pre", lambda _: phases.append("v-pre"))
    runtime.register_verification_hook("post", lambda _: phases.append("v-post"))
    runtime.register_safety_hook("post", lambda _: phases.append("s-post"))

    runtime.load("memory.alpha", _memory_definition("local-a"))
    runtime.resolve("memory.alpha", requester_instance="local-a", access_mode="read", allow_private=True)

    assert phases == ["s-pre", "v-pre", "v-post", "s-post", "s-pre", "v-pre", "v-post", "s-post"]


def test_golden_identical_behavior_across_runtimes_and_instances() -> None:
    runtime_a = MemoryRuntime(local_instance_id="instance-a")
    runtime_b = MemoryRuntime(local_instance_id="instance-b")

    runtime_a.load("memory.alpha", _memory_definition("instance-a", version="1.5.0"))
    runtime_b.load("memory.alpha", _memory_definition("instance-b", version="1.5.0"))

    read_a = runtime_a.resolve("memory.alpha", requester_instance="instance-a", access_mode="read", allow_private=True)
    read_b = runtime_b.resolve("memory.alpha", requester_instance="instance-b", access_mode="read", allow_private=True)

    assert read_a["substrate_id"] == read_b["substrate_id"]
    assert read_a["substrate_version"] == read_b["substrate_version"]
