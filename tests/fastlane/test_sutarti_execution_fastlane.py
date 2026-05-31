from __future__ import annotations

from sutarti.engine.execution import BackoffPolicy, ExecutionEnvelopeBuilder, ExecutionScheduler, LineageBuilder, RetryPolicy


def test_fastlane_minimal_scheduling_determinism_check() -> None:
    scheduler = ExecutionScheduler(max_concurrency=1)
    steps = [
        {"step_id": "b", "step_version": "1.0.0", "priority": 0, "depends_on": ["a"]},
        {"step_id": "a", "step_version": "1.0.0", "priority": 1, "depends_on": []},
    ]

    ordered = scheduler.order(steps)
    assert [step["step_id"] for step in ordered] == ["a", "b"]


def test_fastlane_minimal_retry_backoff_determinism_check() -> None:
    retry = RetryPolicy(attempts=3, retryable_errors=("timeout",))
    backoff = BackoffPolicy(base_delay_ms=10, curve="linear")

    envelope = retry.retry_envelope(attempt=1, error_code="timeout", backoff=backoff)
    assert envelope["can_retry"] is True
    assert envelope["backoff_delay_ms"] == 20


def test_fastlane_minimal_envelope_canonicalization_check() -> None:
    builder = ExecutionEnvelopeBuilder()
    envelope = builder.build(
        payload={"steps": [{"step_id": "a", "step_version": "1.0.0"}]},
        execution_id="exec-1",
        step_id="execution.plan",
        step_version="1.0.0",
        lineage={"execution_id": "exec-1", "logical_time": 1, "records": [{"id": 1}], "chain_hash": "ok"},
        timing_metadata={"logical_time": 1},
        instance_id="local-a",
    )

    builder.verify(envelope, local_instance_id="local-a")
    assert envelope["execution_id"] == "exec-1"


def test_fastlane_minimal_lineage_correctness_check() -> None:
    builder = LineageBuilder()
    lineage = builder.build(
        {"steps": [{"step_id": "a", "step_version": "1.0.0", "depends_on": []}]},
        execution_id="exec-1",
        logical_time=2,
        source_instance="local-a",
    )

    builder.verify(lineage)
    assert lineage["execution_id"] == "exec-1"
