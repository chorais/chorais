from __future__ import annotations

from pathlib import Path

from sutarti.engine.telemetry import (
    DeterministicMetrics,
    DeterministicTracer,
    ExportGovernance,
    FileTelemetryExporter,
    InProcessExporter,
    OTLPLogsExporter,
    OTLPMetricsExporter,
    OTLPTracesExporter,
    PrometheusOpenMetricsExporter,
    StructuredLogger,
)


def _emit_baseline_events(base_dir: Path) -> dict[str, object]:
    inproc = InProcessExporter()
    file_exporter = FileTelemetryExporter(base_dir=str(base_dir), file_format="jsonl", rotate_every=10)
    governance = ExportGovernance(
        inprocess_exporter=inproc,
        file_exporter=file_exporter,
        otlp_logs_exporter=OTLPLogsExporter(),
        otlp_metrics_exporter=OTLPMetricsExporter(),
        otlp_traces_exporter=OTLPTracesExporter(),
    )

    logger = StructuredLogger(export_governance=governance)
    metrics = DeterministicMetrics(export_governance=governance)
    tracer = DeterministicTracer(export_governance=governance)

    log = logger.emit(
        level="INFO",
        message="exporters golden",
        subsystem="telemetry",
        operation="golden",
        logical_time=11,
        metadata={"visibility": {"mode": "public", "exported": True}},
        safety_metadata={"privacy_mode": "public"},
        envelope_id="env-golden",
    )
    metrics.increment_counter("sutarti_exporter_events_total", labels={"subsystem": "telemetry"})
    span = tracer.start_span(
        name="telemetry.exporters.golden",
        subsystem="telemetry",
        operation="golden",
        logical_time=11,
        envelope_id="env-golden",
    )
    completed = tracer.end_span(span_id=span["span_id"], logical_time=12)

    otlp_logs = OTLPLogsExporter().export([log])
    otlp_metrics = OTLPMetricsExporter().export(metrics.snapshot())
    otlp_traces = OTLPTracesExporter().export([completed])
    prom = PrometheusOpenMetricsExporter().render_text(metrics.snapshot(), mode="prometheus")

    return {
        "inproc": inproc.snapshot(),
        "otlp_logs": otlp_logs,
        "otlp_metrics": otlp_metrics,
        "otlp_traces": otlp_traces,
        "prom": prom,
    }


def test_golden_deterministic_otlp_logs_metrics_traces() -> None:
    left = _emit_baseline_events(Path("/tmp/sutarti-tel-exp-golden-left"))
    right = _emit_baseline_events(Path("/tmp/sutarti-tel-exp-golden-right"))

    assert left["otlp_logs"] == right["otlp_logs"]
    assert left["otlp_metrics"] == right["otlp_metrics"]
    assert left["otlp_traces"] == right["otlp_traces"]


def test_golden_deterministic_prometheus_openmetrics_exposition() -> None:
    metrics = DeterministicMetrics()
    metrics.increment_counter("sutarti_prometheus_total", labels={"subsystem": "telemetry"})

    exporter = PrometheusOpenMetricsExporter()
    prom = exporter.render_text(metrics.snapshot(), mode="prometheus")
    openmetrics = exporter.render_text(metrics.snapshot(), mode="openmetrics")

    assert "# TYPE sutarti_prometheus_total counter" in prom
    assert openmetrics.endswith("# EOF\n")


def test_golden_deterministic_file_exports_and_routing() -> None:
    base_dir = Path("/tmp/sutarti-tel-exp-routing")
    output = _emit_baseline_events(base_dir)

    logs_file = base_dir / "logs-0000.jsonl"
    metrics_file = base_dir / "metrics-0000.jsonl"
    traces_file = base_dir / "traces-0000.jsonl"

    assert logs_file.exists()
    assert metrics_file.exists()
    assert traces_file.exists()
    assert "logs" in output["inproc"]


def test_golden_deterministic_sampling_filtering_routing() -> None:
    inproc = InProcessExporter()
    governance = ExportGovernance(inprocess_exporter=inproc, sample_rate=0.5)

    record = {
        "log_id": "abc123",
        "timestamp": "2026-01-01T00:00:13Z",
        "logical_time": 13,
        "level": "INFO",
        "message": "sampling",
        "subsystem": "telemetry",
        "correlation_ids": {"trace_id": "0" * 32, "span_id": "0" * 16},
        "metadata": {"visibility": {"mode": "public", "exported": True}},
        "safety_metadata": {"privacy_mode": "public"},
    }

    allowed_first = governance.should_export("logs", record)
    allowed_second = governance.should_export("logs", record)
    assert allowed_first == allowed_second
