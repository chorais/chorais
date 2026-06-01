from __future__ import annotations

from sutarti.engine.telemetry import DeterministicMetrics, DeterministicTracer, StructuredLogger


def test_fastlane_minimal_log_determinism_check() -> None:
    left = StructuredLogger()
    right = StructuredLogger()

    left_log = left.emit(
        level="INFO",
        message="fastlane",
        subsystem="telemetry",
        operation="check",
        logical_time=1,
        metadata={"visibility": {"mode": "public", "exported": True}},
        safety_metadata={"privacy_mode": "public"},
    )
    right_log = right.emit(
        level="INFO",
        message="fastlane",
        subsystem="telemetry",
        operation="check",
        logical_time=1,
        metadata={"visibility": {"mode": "public", "exported": True}},
        safety_metadata={"privacy_mode": "public"},
    )

    assert left_log["log_id"] == right_log["log_id"]


def test_fastlane_minimal_metric_determinism_check() -> None:
    left = DeterministicMetrics()
    right = DeterministicMetrics()

    left.increment_counter("sutarti_fastlane_total", labels={"subsystem": "telemetry"})
    right.increment_counter("sutarti_fastlane_total", labels={"subsystem": "telemetry"})

    assert left.snapshot() == right.snapshot()


def test_fastlane_minimal_trace_determinism_and_correlation_check() -> None:
    left = DeterministicTracer()
    right = DeterministicTracer()

    left_span = left.start_span(
        name="fastlane.trace",
        subsystem="telemetry",
        operation="trace",
        logical_time=2,
        envelope_id="env-fastlane",
    )
    right_span = right.start_span(
        name="fastlane.trace",
        subsystem="telemetry",
        operation="trace",
        logical_time=2,
        envelope_id="env-fastlane",
    )

    assert left_span["trace_id"] == right_span["trace_id"]
    assert left_span["span_id"] == right_span["span_id"]
