from __future__ import annotations

from sutarti.engine.execution import ExecutionEnvelopeBuilder


def test_golden_strict_identity_and_replay_elevation_is_deterministic() -> None:
    left = ExecutionEnvelopeBuilder(delegation_mode="strict")
    right = ExecutionEnvelopeBuilder(delegation_mode="strict")

    input_metadata = {
        "chorais_identity": {"hash": "abc123"},
        "chorais_replay": {"counter": 9},
        "chorais_provenance": {"source": "chorais"},
    }

    left_env = left.build(
        payload={"steps": [{"step_id": "a"}]},
        execution_id="exec-1",
        step_id="execution.plan",
        step_version="1.0.0",
        lineage={"execution_id": "exec-1", "logical_time": 1, "records": [{"id": 1}], "chain_hash": "ok"},
        input_metadata=input_metadata,
        timing_metadata={"logical_time": 1},
        instance_id="remote-a",
    )
    right_env = right.build(
        payload={"steps": [{"step_id": "a"}]},
        execution_id="exec-1",
        step_id="execution.plan",
        step_version="1.0.0",
        lineage={"execution_id": "exec-1", "logical_time": 1, "records": [{"id": 1}], "chain_hash": "ok"},
        input_metadata=input_metadata,
        timing_metadata={"logical_time": 1},
        instance_id="remote-a",
    )

    assert left_env["claim_hash"] == "abc123"
    assert left_env["signature"] == "abc123"
    assert left_env["metadata"]["chorais_replay"] == right_env["metadata"]["chorais_replay"]
    assert left_env["metadata"]["chorais_provenance"] == right_env["metadata"]["chorais_provenance"]
