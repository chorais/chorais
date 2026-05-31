from __future__ import annotations

import pytest

from sutarti.engine.execution import (
    BackoffPolicy,
    CrossInstanceExecutionError,
    ExecutionContractError,
    ExecutionEnvelopeBuilder,
    ExecutorRuntime,
    RetryDeterminismError,
    SchedulingDeterminismError,
)
from sutarti.engine.substrate import MemoryRuntime, ToolRuntime


def _runtime() -> ExecutorRuntime:
    tool_runtime = ToolRuntime(local_instance_id="local-a")
    memory_runtime = MemoryRuntime(local_instance_id="local-a")
    tool_runtime.load(
        "tool.alpha",
        {
            "tool_id": "tool.alpha",
            "tool_version": "1.0.0",
            "instance_id": "local-a",
            "metadata": {
                "provenance": {"source": "dark"},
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
            "instance_id": "local-a",
            "metadata": {
                "provenance": {"source": "dark"},
                "lifecycle": {"state": "active"},
                "visibility": {"mode": "private", "exported": False},
                "export_policy": {"mode": "none"},
                "access": {"allowed_modes": ["read", "write"]},
            },
        },
    )
    return ExecutorRuntime(
        local_instance_id="local-a",
        substrate_runtime={
            "tool_runtime": tool_runtime,
            "memory_runtime": memory_runtime,
            "state": None,
        },
    )


def _steps() -> list[dict[str, object]]:
    return [
        {
            "step_id": "step.alpha",
            "step_version": "1.0.0",
            "priority": 1,
            "depends_on": [],
            "tool_id": "tool.alpha",
            "memory_id": "memory.alpha",
        }
    ]


def test_dark_tampered_lineage_rejected_with_deterministic_envelope() -> None:
    runtime = _runtime()
    result = runtime.execute(_steps(), logical_time=3, requester_instance="logical-root")
    lineage = dict(result["lineage"])
    lineage["chain_hash"] = "tampered"

    with pytest.raises(ExecutionContractError) as exc:
        runtime.lineage_builder.verify(lineage)

    assert exc.value.envelope.code == "E-SUT-EXEC-LINEAGE-TAMPERED"


def test_dark_tampered_hash_rejected_with_deterministic_envelope() -> None:
    runtime = _runtime()
    result = runtime.execute(_steps(), logical_time=4, requester_instance="logical-root")
    envelope = dict(result["envelope"])
    envelope["claim_hash"] = "tampered"

    with pytest.raises(ExecutionContractError) as exc:
        runtime.envelope_builder.verify(envelope, local_instance_id="local-a")

    assert exc.value.envelope.code == "E-SUT-EXEC-HASH-MISMATCH"


def test_dark_tampered_signature_rejected_with_deterministic_envelope() -> None:
    builder = ExecutionEnvelopeBuilder()
    envelope = builder.build(
        payload={"steps": []},
        execution_id="exec-1",
        step_id="execution.plan",
        step_version="1.0.0",
        lineage={"execution_id": "exec-1", "logical_time": 1, "records": [{"id": 1}], "chain_hash": "ok"},
        timing_metadata={"logical_time": 1},
        instance_id="remote-z",
    )
    envelope["signature"] = "tampered"

    with pytest.raises(ExecutionContractError) as exc:
        builder.verify(envelope, local_instance_id="local-a")

    assert exc.value.envelope.code == "E-SUT-EXEC-SIGNATURE-MISMATCH"


def test_dark_nondeterministic_scheduling_rejected() -> None:
    runtime = _runtime()
    steps = [{"step_id": "step.alpha", "step_version": "1.0.0", "nondeterministic": True}]

    with pytest.raises(SchedulingDeterminismError) as exc:
        runtime.execute(steps, logical_time=5, requester_instance="logical-root")

    assert exc.value.envelope.code == "E-SUT-EXEC-SCHED-NONDETERMINISTIC"


def test_dark_nondeterministic_retry_backoff_rejected() -> None:
    runtime = _runtime()
    runtime.backoff_policy = BackoffPolicy(base_delay_ms=10, curve="linear", jitter=True)

    with pytest.raises(RetryDeterminismError) as exc:
        runtime.execute(_steps(), logical_time=6, requester_instance="logical-root")

    assert exc.value.envelope.code == "E-SUT-EXEC-RETRY-BACKOFF-NONDETERMINISTIC"


def test_dark_cross_instance_mismatch_rejected() -> None:
    runtime = _runtime()
    result = runtime.execute(_steps(), logical_time=7, requester_instance="logical-root")

    remote_claim = {
        "instance_id": "remote-z",
        "version": "1.0",
        "envelope": dict(result["envelope"]),
        "capabilities": ["execute"],
        "metadata": {"lane": "stable"},
        "privacy": {"mode": "private", "exported": False},
    }

    with pytest.raises(CrossInstanceExecutionError) as exc:
        runtime.verify_cross_instance_claim(result["envelope"], remote_claim)

    assert exc.value.envelope.code == "E-SUT-EXEC-PRIVACY-VIOLATION"


def test_dark_malformed_envelope_rejected() -> None:
    builder = ExecutionEnvelopeBuilder()

    with pytest.raises(ExecutionContractError) as exc:
        builder.verify({}, local_instance_id="local-a")

    assert exc.value.envelope.code == "E-SUT-EXEC-ENVELOPE-MALFORMED"
