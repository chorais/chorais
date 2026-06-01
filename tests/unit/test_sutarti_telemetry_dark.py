from __future__ import annotations

import pytest

from sutarti.engine.telemetry import CorrelationRegistry, DeterministicMetrics, DeterministicTracer, OTELExporter, PrometheusExporter, StructuredLogger
from sutarti.engine.telemetry.errors import TelemetryCorrelationError, TelemetryError, TelemetryExportError, TelemetrySafetyError, TelemetryVerificationError


def test_dark_private_log_payload_rejected() -> None:
    logger = StructuredLogger()

    with pytest.raises(TelemetrySafetyError) as exc:
        logger.emit(
            level="INFO",
            message="secret payload",
            subsystem="telemetry",
            operation="log",
            logical_time=1,
            metadata={"visibility": {"mode": "private", "exported": False}, "token": "abc"},
            safety_metadata={"privacy_mode": "private"},
        )

    assert exc.value.envelope.code == "E-SUT-TEL-SAFETY-PRIVACY"


def test_dark_malformed_log_envelope_rejected() -> None:
    logger = StructuredLogger()

    with pytest.raises(TelemetryVerificationError) as exc:
        logger.emit(
            level="INVALID",
            message="bad level",
            subsystem="telemetry",
            operation="log",
            logical_time=2,
            metadata={"visibility": {"mode": "public", "exported": True}},
            safety_metadata={"privacy_mode": "public"},
        )

    assert exc.value.envelope.code == "E-SUT-TEL-VERIFY-LOG"


def test_dark_nondeterministic_metric_labels_rejected() -> None:
    metrics = DeterministicMetrics()

    with pytest.raises(TelemetryError) as exc:
        metrics.increment_counter("sutarti_metric_total", labels={"timestamp": "123"})

    assert exc.value.envelope.code == "E-SUT-TEL-METRIC-MALFORMED"


def test_dark_malformed_trace_metadata_rejected() -> None:
    tracer = DeterministicTracer()

    with pytest.raises(TelemetryCorrelationError) as exc:
        tracer.start_span(
            name="bad-span",
            subsystem="telemetry",
            operation="trace",
            logical_time=-1,
        )

    assert exc.value.envelope.code == "E-SUT-TEL-CORR-CONFLICT"


def test_dark_broken_correlation_chain_rejected() -> None:
    correlation = CorrelationRegistry()
    correlation.execution_to_trace["exec-a"] = "0" * 32

    with pytest.raises(TelemetryCorrelationError) as exc:
        correlation.correlation_ids(
            subsystem="execution",
            operation="dispatch",
            logical_time=4,
            execution_id="exec-a",
        )

    assert exc.value.envelope.code == "E-SUT-TEL-CORR-CONFLICT"


def test_dark_invalid_export_payloads_rejected() -> None:
    with pytest.raises(TelemetryExportError) as otel_exc:
        OTELExporter(transport="invalid").export(logs=[], metrics={}, spans=[])

    with pytest.raises(TelemetryExportError) as prom_exc:
        PrometheusExporter().render_text({}, mode="invalid")

    assert otel_exc.value.envelope.code == "E-SUT-TEL-EXPORT-OTEL"
    assert prom_exc.value.envelope.code == "E-SUT-TEL-EXPORT-PROM"
