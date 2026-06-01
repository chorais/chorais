from __future__ import annotations

from pathlib import Path

from sutarti.engine.telemetry import (
    DeterministicMetrics,
    FileTelemetryExporter,
    OTLPLogsExporter,
    PrometheusOpenMetricsExporter,
    StructuredLogger,
)


def test_fastlane_minimal_otlp_determinism_check() -> None:
    logger_a = StructuredLogger()
    logger_b = StructuredLogger()

    log_a = logger_a.emit(
        level="INFO",
        message="fastlane-otlp",
        subsystem="telemetry",
        operation="fastlane",
        logical_time=1,
        metadata={"visibility": {"mode": "public", "exported": True}},
        safety_metadata={"privacy_mode": "public"},
    )
    log_b = logger_b.emit(
        level="INFO",
        message="fastlane-otlp",
        subsystem="telemetry",
        operation="fastlane",
        logical_time=1,
        metadata={"visibility": {"mode": "public", "exported": True}},
        safety_metadata={"privacy_mode": "public"},
    )

    left = OTLPLogsExporter().export([log_a])
    right = OTLPLogsExporter().export([log_b])

    assert left == right


def test_fastlane_minimal_prometheus_determinism_check() -> None:
    metrics = DeterministicMetrics()
    metrics.increment_counter("sutarti_fastlane_prom_total", labels={"subsystem": "telemetry"})

    exporter = PrometheusOpenMetricsExporter()
    left = exporter.render_text(metrics.snapshot(), mode="prometheus")
    right = exporter.render_text(metrics.snapshot(), mode="prometheus")

    assert left == right


def test_fastlane_minimal_file_export_determinism_check() -> None:
    log = StructuredLogger().emit(
        level="INFO",
        message="fastlane-file",
        subsystem="telemetry",
        operation="fastlane",
        logical_time=2,
        metadata={"visibility": {"mode": "public", "exported": True}},
        safety_metadata={"privacy_mode": "public"},
    )

    base = Path("/tmp/sutarti-tel-exp-fastlane")
    exporter = FileTelemetryExporter(base_dir=str(base), file_format="jsonl", rotate_every=10)
    path_a = exporter.export("logs", {**log, "safety_metadata": {"privacy_mode": "public"}})
    path_b = exporter.export("logs", {**log, "safety_metadata": {"privacy_mode": "public"}})

    assert path_a == path_b
