from __future__ import annotations

import pytest

from sutarti.engine.substrate import MemoryRuntime, SubstrateContractError, ToolRuntime


def _tool_definition(instance_id: str, *, mode: str = "private") -> dict[str, object]:
    return {
        "tool_id": "tool.alpha",
        "tool_version": "1.2.0",
        "instance_id": instance_id,
        "metadata": {
            "provenance": {"source": "dark"},
            "lifecycle": {"state": "active"},
            "visibility": {"mode": mode, "exported": False},
            "export_policy": {"mode": "none"},
            "capabilities": ["invoke"],
            "provider_metadata": {"lane": "stable"},
        },
    }


def _memory_definition(instance_id: str) -> dict[str, object]:
    return {
        "memory_id": "memory.alpha",
        "memory_version": "1.1.0",
        "instance_id": instance_id,
        "metadata": {
            "provenance": {"source": "dark"},
            "lifecycle": {"state": "active"},
            "visibility": {"mode": "private", "exported": False},
            "export_policy": {"mode": "none"},
            "access": {"allowed_modes": ["read"]},
        },
    }


def test_dark_tampered_tool_hash_rejected() -> None:
    runtime = ToolRuntime(local_instance_id="local-a")
    runtime.load("tool.alpha", _tool_definition("local-a"))
    runtime.tools["tool.alpha"]["claim_hash"] = "tampered"

    with pytest.raises(SubstrateContractError) as exc:
        runtime.resolve("tool.alpha", requester_instance="local-a", allow_private=True)

    assert exc.value.envelope.code == "E-SUT-TM-VERIFY-TOOL-HASH"


def test_dark_private_visibility_rejected_for_remote_instance() -> None:
    runtime = ToolRuntime(local_instance_id="local-a")
    runtime.load("tool.alpha", _tool_definition("local-a", mode="private"))

    with pytest.raises(SubstrateContractError) as exc:
        runtime.resolve("tool.alpha", requester_instance="remote-z", allow_private=False)

    assert exc.value.envelope.code == "E-SUT-TM-VERIFY-PRIVACY-UNAUTHORIZED"


def test_dark_incompatible_provider_claim_rejected() -> None:
    runtime = ToolRuntime(local_instance_id="local-a")
    runtime.load("tool.alpha", _tool_definition("local-a"))

    with pytest.raises(SubstrateContractError) as exc:
        runtime.resolve(
            "tool.alpha",
            requester_instance="local-a",
            provider_claim={
                "provider_version": "1.9.0",
                "metadata": {
                    "capabilities": ["observe"],
                    "lane": "stable",
                    "visibility": {"mode": "private"},
                },
            },
            allow_private=True,
        )

    assert exc.value.envelope.code == "E-SUT-TM-VERIFY-COMPAT-CAPABILITY"


def test_dark_cross_instance_reference_mismatch_rejected() -> None:
    runtime = ToolRuntime(local_instance_id="local-a")
    runtime.load("tool.alpha", _tool_definition("local-a"))
    envelope = runtime.resolve("tool.alpha", requester_instance="local-a", allow_private=True)

    with pytest.raises(SubstrateContractError) as exc:
        runtime.resolve(
            "tool.alpha",
            requester_instance="local-a",
            cross_instance_reference={
                "substrate_type": envelope["substrate_type"],
                "substrate_id": envelope["substrate_id"],
                "substrate_version": envelope["substrate_version"],
                "instance_id": envelope["instance_id"],
                "claim_hash": "tampered",
                "signature": envelope.get("signature", ""),
                "export_mode": "none",
            },
            allow_private=True,
        )

    assert exc.value.envelope.code == "E-SUT-TM-VERIFY-XI-HASH"


def test_dark_missing_required_metadata_rejected() -> None:
    runtime = MemoryRuntime(local_instance_id="local-a")

    with pytest.raises(SubstrateContractError) as exc:
        runtime.load(
            "memory.alpha",
            {
                "memory_id": "memory.alpha",
                "memory_version": "1.1.0",
                "instance_id": "local-a",
                "metadata": {
                    "lifecycle": {"state": "active"},
                    "visibility": {"mode": "private", "exported": False},
                    "export_policy": {"mode": "none"},
                    "access": {"allowed_modes": ["read"]},
                },
            },
        )

    assert exc.value.envelope.code == "E-SUT-TM-VERIFY-TOOL-METADATA-MISSING"


def test_dark_memory_access_violation_rejected() -> None:
    runtime = MemoryRuntime(local_instance_id="local-a")
    runtime.load("memory.alpha", _memory_definition("local-a"))

    with pytest.raises(SubstrateContractError) as exc:
        runtime.resolve("memory.alpha", requester_instance="local-a", access_mode="write", allow_private=True)

    assert exc.value.envelope.code == "E-SUT-TM-VERIFY-MEMORY-ACCESS"


def test_dark_explicit_export_without_export_bit_rejected() -> None:
    runtime = ToolRuntime(local_instance_id="local-a")

    with pytest.raises(SubstrateContractError) as exc:
        runtime.load(
            "tool.alpha",
            {
                "tool_id": "tool.alpha",
                "tool_version": "1.2.0",
                "instance_id": "local-a",
                "metadata": {
                    "provenance": {"source": "dark"},
                    "lifecycle": {"state": "active"},
                    "visibility": {"mode": "explicit_export", "exported": False},
                    "export_policy": {"mode": "none"},
                    "capabilities": ["invoke"],
                },
            },
        )

    assert exc.value.envelope.code == "E-SUT-TM-VERIFY-PRIVACY-MISSING-EXPORT"
