from __future__ import annotations

from sutarti.engine.execution import ExecutorRuntime
from sutarti.engine.substrate import MemoryRuntime, ToolRuntime


def _steps() -> list[dict[str, object]]:
    return [
        {
            "step_id": "step.prepare",
            "step_version": "1.0.0",
            "priority": 2,
            "depends_on": [],
            "tool_id": "tool.alpha",
            "memory_id": "memory.alpha",
        },
        {
            "step_id": "step.execute",
            "step_version": "1.0.0",
            "priority": 1,
            "depends_on": ["step.prepare"],
            "tool_id": "tool.alpha",
        },
    ]


def _tool_definition(instance_id: str) -> dict[str, object]:
    return {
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
    }


def _memory_definition(instance_id: str) -> dict[str, object]:
    return {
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
    }


def _runtime(local_instance_id: str) -> ExecutorRuntime:
    tool_runtime = ToolRuntime(local_instance_id=local_instance_id)
    memory_runtime = MemoryRuntime(local_instance_id=local_instance_id)
    tool_runtime.load("tool.alpha", _tool_definition(local_instance_id))
    memory_runtime.load("memory.alpha", _memory_definition(local_instance_id))
    return ExecutorRuntime(
        local_instance_id=local_instance_id,
        substrate_runtime={
            "tool_runtime": tool_runtime,
            "memory_runtime": memory_runtime,
            "state": None,
        },
    )


def test_golden_deterministic_scheduling_and_dependency_resolution() -> None:
    runtime_a = _runtime("instance-a")
    runtime_b = _runtime("instance-b")

    result_a = runtime_a.execute(_steps(), logical_time=7, requester_instance="logical-root")
    result_b = runtime_b.execute(_steps(), logical_time=7, requester_instance="logical-root")

    assert [step["step_id"] for step in result_a["ordered_steps"]] == ["step.prepare", "step.execute"]
    assert result_a["ordered_steps"] == result_b["ordered_steps"]
    assert result_a["schedule"] == result_b["schedule"]


def test_golden_deterministic_retry_and_backoff_behavior() -> None:
    runtime_a = _runtime("instance-a")
    runtime_b = _runtime("instance-b")

    result_a = runtime_a.execute(_steps(), logical_time=9, requester_instance="logical-root")
    result_b = runtime_b.execute(_steps(), logical_time=9, requester_instance="logical-root")

    assert result_a["retry_plan"] == result_b["retry_plan"]
    assert result_a["backoff_metadata"] == result_b["backoff_metadata"]


def test_golden_deterministic_envelope_and_lineage() -> None:
    runtime = _runtime("instance-a")
    result = runtime.execute(_steps(), logical_time=11, requester_instance="logical-root")

    envelope = result["envelope"]
    lineage = result["lineage"]

    assert envelope["execution_id"] == result["execution_id"]
    assert envelope["lineage_metadata"]["chain_hash"] == lineage["chain_hash"]
    assert envelope["timing_metadata"]["logical_time"] == 11


def test_golden_identical_execution_behavior_across_runtimes_and_instances() -> None:
    runtime_a = _runtime("instance-a")
    runtime_b = _runtime("instance-b")

    result_a = runtime_a.execute(_steps(), logical_time=13, requester_instance="logical-root")
    result_b = runtime_b.execute(_steps(), logical_time=13, requester_instance="logical-root")

    assert result_a["execution_id"] == result_b["execution_id"]
    assert result_a["lineage"]["chain_hash"] == result_b["lineage"]["chain_hash"]
    assert result_a["envelope"]["claim_hash"] == result_b["envelope"]["claim_hash"]


def test_golden_execution_safety_and_verification_hooks() -> None:
    runtime = _runtime("instance-a")
    phases: list[str] = []

    runtime.register_safety_hook("pre", lambda _: phases.append("s-pre"))
    runtime.register_verification_hook("pre", lambda _: phases.append("v-pre"))
    runtime.register_verification_hook("post", lambda _: phases.append("v-post"))
    runtime.register_safety_hook("post", lambda _: phases.append("s-post"))

    runtime.execute(_steps(), logical_time=15, requester_instance="logical-root")

    assert phases == ["s-pre", "v-pre", "v-post", "s-post"]
