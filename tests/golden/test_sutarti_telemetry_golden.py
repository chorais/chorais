from __future__ import annotations

from sutarti.engine.distributed_service import DistributedEngineService
from sutarti.engine.local_service import LocalEngineService
from sutarti.engine.runtime import SutartiEngine
from sutarti.engine.telemetry import (
    CorrelationRegistry,
    DeterministicMetrics,
    DeterministicTracer,
    OTELExporter,
    PrometheusExporter,
    StructuredLogger,
)


def test_golden_deterministic_structured_logging_for_engine_events() -> None:
    left = SutartiEngine()
    right = SutartiEngine()
    left.bootstrap()
    right.bootstrap()

    left_logs = [
        {"log_id": event["log_id"], "message": event["message"], "subsystem": event["subsystem"]}
        for event in left.telemetry.logger.events
    ]
    right_logs = [
        {"log_id": event["log_id"], "message": event["message"], "subsystem": event["subsystem"]}
        for event in right.telemetry.logger.events
    ]

    assert left_logs == right_logs


def test_golden_deterministic_metrics_counters_gauges_histograms() -> None:
    left = DeterministicMetrics()
    right = DeterministicMetrics()

    for runtime in (left, right):
        runtime.increment_counter("sutarti_requests_total", labels={"subsystem": "engine"})
        runtime.increment_counter("sutarti_requests_total", 2, labels={"subsystem": "engine"})
        runtime.set_gauge("sutarti_queue_depth", 3, labels={"subsystem": "sync"})
        runtime.observe_histogram("sutarti_latency_seconds", 0.2, labels={"subsystem": "execution"})
        runtime.observe_histogram("sutarti_latency_seconds", 0.1, labels={"subsystem": "execution"})

    assert left.snapshot() == right.snapshot()


def test_golden_deterministic_trace_and_correlation_for_execution_and_sync() -> None:
    left_corr = CorrelationRegistry()
    right_corr = CorrelationRegistry()
    left_tracer = DeterministicTracer(correlation=left_corr)
    right_tracer = DeterministicTracer(correlation=right_corr)

    left_span = left_tracer.start_span(
        name="execution.route",
        subsystem="execution",
        operation="execute",
        logical_time=5,
        execution_id="exec-1",
        envelope_id="env-a",
        sync_message_id="sync-1",
    )
    right_span = right_tracer.start_span(
        name="execution.route",
        subsystem="execution",
        operation="execute",
        logical_time=5,
        execution_id="exec-1",
        envelope_id="env-a",
        sync_message_id="sync-1",
    )
    left_done = left_tracer.end_span(span_id=left_span["span_id"], logical_time=6)
    right_done = right_tracer.end_span(span_id=right_span["span_id"], logical_time=6)

    assert left_span["trace_id"] == right_span["trace_id"]
    assert left_done["span_digest"] == right_done["span_digest"]


def test_golden_deterministic_otel_and_prometheus_export_surfaces() -> None:
    logger = StructuredLogger()
    logger.emit(
        level="INFO",
        message="telemetry export",
        subsystem="telemetry",
        operation="export",
        logical_time=7,
        metadata={"visibility": {"mode": "public", "exported": True}},
        safety_metadata={"privacy_mode": "public"},
    )

    metrics = DeterministicMetrics()
    metrics.increment_counter("sutarti_export_total", labels={"subsystem": "telemetry"})

    tracer = DeterministicTracer()
    span = tracer.start_span(
        name="telemetry.export",
        subsystem="telemetry",
        operation="export",
        logical_time=7,
    )
    tracer.end_span(span_id=span["span_id"], logical_time=8)

    otel = OTELExporter().export(
        logs=list(logger.events),
        metrics=metrics.snapshot(),
        spans=list(tracer.completed_spans),
    )
    prom = PrometheusExporter().render_text(metrics.snapshot())

    assert otel["logs"][0]["log_id"] == logger.events[0]["log_id"]
    assert "sutarti_export_total" in prom


def test_golden_deterministic_engine_local_distributed_telemetry_integration() -> None:
    local = LocalEngineService()
    distributed = DistributedEngineService()

    local.start()
    distributed.start()

    assert any(event["subsystem"] == "local-service" for event in local.engine.telemetry.logger.events)
    assert any(event["subsystem"] == "distributed-service" for event in distributed.engine.telemetry.logger.events)

    local_metrics = local.metrics_exposition(mode="prometheus")
    distributed_metrics = distributed.metrics_exposition(mode="prometheus", allow_distributed=True)

    assert "sutarti_local_service_events_total" in local_metrics
    assert "sutarti_distributed_service_events_total" in distributed_metrics
